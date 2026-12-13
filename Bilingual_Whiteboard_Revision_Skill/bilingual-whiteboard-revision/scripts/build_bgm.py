"""Generate a seamless Lo-Fi BGM loop, sidechain-duck it under voice.mp3, stream to audio/bgm.mp3.

Memory-safe: float32 + 10-second streaming chunks (<150 MB peak even for 30-minute lessons).
Matches voice.mp3 exact duration in seconds regardless of voice sample rate.

Usage:
    python3 build_bgm.py PROJECT_DIR [--bpm 74] [--seed 2224]
"""
import argparse, os
import numpy as np
import soundfile as sf
from scipy.signal import butter, sosfilt, sosfilt_zi, lfilter
from scipy.ndimage import maximum_filter1d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--bpm", type=float, default=74.0)
    ap.add_argument("--seed", type=int, default=2224)
    ap.add_argument("--cl", type=float, default=None, help="MP3 VARIABLE compression level (44.1kHz VBR: 0.70≈34kbps). Use 0.70 for >12min videos to keep single HTML <20MB (NEVER use CONSTANT: libsndfile CBR writes corrupt frames at low bitrates).")
    args = ap.parse_args()

    aud = os.path.join(os.path.abspath(args.project), "audio")
    vpath = os.path.join(aud, "voice.mp3")
    sr = 44100
    vinfo = sf.info(vpath)
    N, vsr = vinfo.frames, vinfo.samplerate
    NB = int(round(N * sr / vsr))  # CRITICAL: convert voice frames -> seconds -> 44.1kHz frames
    print(f"voice.mp3: {vsr} Hz, {N / vsr:.2f}s -> BGM samples @ {sr} Hz = {NB}")

    beat = 60.0 / args.bpm
    bar = 4 * beat
    loop_len = 4 * bar
    chords = [
        ([174.61, 220.00, 261.63, 329.63, 392.00], 87.31),   # Fmaj9
        ([220.00, 261.63, 329.63, 392.00, 493.88], 110.00),  # Am9
        ([146.83, 220.00, 261.63, 349.23, 329.63], 73.42),   # Dm9
        ([196.00, 246.94, 293.66, 329.63, 392.00], 98.00),   # G6/9
    ]
    n_loop = int(np.ceil(loop_len * sr))
    pad = np.zeros(n_loop, dtype=np.float32)
    bass = np.zeros(n_loop, dtype=np.float32)
    perc = np.zeros(n_loop, dtype=np.float32)
    rng = np.random.default_rng(args.seed)

    def add_note(buf, start_s, dur_s, freq, amp, kind="ep"):
        i0 = int(start_s * sr)
        n = min(int(dur_s * sr), len(buf) - i0)
        if n <= 0:
            return
        tt = np.arange(n, dtype=np.float32) / sr
        if kind == "ep":
            sig = np.sin(2 * np.pi * freq * tt) + 0.28 * np.sin(2 * np.pi * 2 * freq * tt + 0.2) + 0.07 * np.sin(2 * np.pi * 3 * freq * tt + 0.5)
            env = np.minimum(1.0, tt / 0.025) * np.exp(-tt / (dur_s * 0.55))
            rel = int(0.25 * sr)
            if n > rel:
                env[-rel:] *= np.linspace(1, 0, rel, dtype=np.float32)
            buf[i0:i0 + n] += (amp * sig * env * (1 + 0.06 * np.sin(2 * np.pi * 3.2 * tt))).astype(np.float32)
        else:
            sig = np.sin(2 * np.pi * freq * tt) + 0.22 * np.sin(2 * np.pi * 2 * freq * tt)
            buf[i0:i0 + n] += (amp * sig * np.minimum(1.0, tt / 0.015) * np.exp(-tt / (dur_s * 0.7))).astype(np.float32)

    sos_hp = butter(2, 7000, "hp", fs=sr, output="sos")
    sos_bp = butter(2, [900, 4500], "bp", fs=sr, output="sos")
    for b in range(4):
        notes, root = chords[b]
        t0 = b * bar
        for off, dsc, amp in [(0.0, 2.2, 0.055), (2.5 * beat, 1.3, 0.035)]:
            for f in notes:
                add_note(pad, t0 + off, beat * dsc, f, amp, "ep")
        add_note(bass, t0, beat * 1.7, root, 0.14, "bass")
        add_note(bass, t0 + 2.5 * beat, beat * 1.2, root * 1.5 if b == 3 else root, 0.10, "bass")
        for k in range(8):
            i0 = int((t0 + k * 0.5 * beat) * sr)
            nh = int(0.045 * sr)
            if i0 + nh <= n_loop:
                noise = rng.standard_normal(nh).astype(np.float32)
                perc[i0:i0 + nh] += ((0.012 if k % 2 == 0 else 0.018) * sosfilt(sos_hp, noise) * np.exp(-np.arange(nh) / sr / 0.012)).astype(np.float32)
        for k in [0, 2]:
            i0 = int((t0 + k * beat) * sr)
            nk = int(0.16 * sr)
            if i0 + nk <= n_loop:
                tt = np.arange(nk, dtype=np.float32) / sr
                perc[i0:i0 + nk] += (0.09 * np.sin(2 * np.pi * (46 * tt + 45 * 0.035 * (1 - np.exp(-tt / 0.035)))) * np.exp(-tt / 0.055)).astype(np.float32)
        for k in [1, 3]:
            i0 = int((t0 + k * beat) * sr)
            ns = int(0.11 * sr)
            if i0 + ns <= n_loop:
                noise = rng.standard_normal(ns).astype(np.float32)
                perc[i0:i0 + ns] += (0.018 * sosfilt(sos_bp, noise) * np.exp(-np.arange(ns) / sr / 0.035)).astype(np.float32)

    pad = sosfilt(butter(2, 2600, "lp", fs=sr, output="sos"), pad).astype(np.float32)
    loop = pad + bass + perc
    del pad, bass, perc

    # 20 Hz sidechain envelope from voice.mp3 (chunked read)
    ctrl_v = vsr // 20
    ctrl_b = sr // 20
    n_ctrl = N // ctrl_v
    rms = np.zeros(n_ctrl, dtype=np.float32)
    with sf.SoundFile(vpath, "r") as vf:
        for i in range(n_ctrl):
            blk = vf.read(ctrl_v, dtype="float32")
            rms[i] = float(np.sqrt(np.mean(blk ** 2)))
    act = np.clip((rms - 0.008) / 0.03, 0.0, 1.0)
    hold = maximum_filter1d(act, size=11)
    alpha = float(np.exp(-0.05 / 0.12))
    smooth = lfilter([1 - alpha], [1, -alpha], hold).astype(np.float32)
    del rms, act, hold

    bpath = os.path.join(aud, "bgm.mp3")
    sos_lp = butter(1, 3500, "lp", fs=sr, output="sos")
    zi_lp = sosfilt_zi(sos_lp) * 0.0
    chunk_n = 10 * sr
    fi, fo = int(0.8 * sr), int(2.5 * sr)
    loop_pos, pos = 0, 0
    kw = dict(compression_level=args.cl, bitrate_mode="VARIABLE") if args.cl is not None else {}
    if os.path.exists(bpath):
        os.remove(bpath)  # break any hardlink before truncating
    with sf.SoundFile(bpath, "w", samplerate=sr, channels=1, format="MP3", subtype="MPEG_LAYER_III", **kw) as bf:
        while pos < NB:
            m = min(chunk_n, NB - pos)
            idx = (loop_pos + np.arange(m)) % n_loop
            blk = loop[idx].copy()
            loop_pos = int((loop_pos + m) % n_loop)
            hiss, zi_lp = sosfilt(sos_lp, rng.standard_normal(m).astype(np.float32) * 0.0012, zi=zi_lp)
            blk += hiss.astype(np.float32)
            c0 = pos // ctrl_b
            c1 = min(n_ctrl, c0 + int(np.ceil(m / ctrl_b)) + 1)
            gain_ctrl = (0.95 - 0.66 * smooth[c0:c1]).astype(np.float32)
            gain = np.interp(np.arange(m), np.arange(len(gain_ctrl)) * ctrl_b, gain_ctrl).astype(np.float32)
            blk *= gain
            # vectorized fade-in / fade-out
            gpos = pos + np.arange(m)
            fin = np.clip(gpos / max(1, fi), 0.0, 1.0).astype(np.float32)
            fout = np.clip((NB - 1 - gpos) / max(1, fo), 0.0, 1.0).astype(np.float32)
            blk *= fin * fout
            bf.write(np.ascontiguousarray(blk))
            pos += m

    binfo = sf.info(bpath)
    print(f"Wrote {bpath}: {binfo.frames / binfo.samplerate:.2f}s ({os.path.getsize(bpath) / 1048576:.2f} MB)")


if __name__ == "__main__":
    main()
