"""Assemble TTS WAV chunks -> native-sample-rate voice.mp3 + timeline.json.

NEVER resamples implicitly. Every clip's real sample rate is read and asserted equal;
assembly and timeline math run at the native rate so original pitch & tempo are preserved.

Usage:
    python3 build_voice.py PROJECT_DIR [--estimate]
Expected in PROJECT_DIR:
    scenes.json          [{id, tts, parts: [...], ...}, ...]
    audio/final_{id}.wav OR audio/final_{id}_p1.wav, _p2.wav, ...
Outputs:
    timeline.json        (real if all clips exist; estimated when --estimate or missing clips)
    audio/voice.mp3      (written ONLY when all clips exist; exits 0 with complete=false otherwise)
"""
import argparse, json, os, sys
import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board_helpers import text_weight, estimate_seconds, NATIVE_WPS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--estimate", action="store_true", help="Write estimated timeline.json even without WAVs")
    ap.add_argument("--pre", type=float, default=0.35)
    ap.add_argument("--post", type=float, default=0.35)
    ap.add_argument("--gap", type=float, default=0.22)
    ap.add_argument("--cl", type=float, default=None, help="MP3 VARIABLE compression level (24kHz VBR: 0.65≈45kbps, 0.70≈41kbps). Use 0.70 for >12min videos to keep single HTML <20MB (NEVER use CONSTANT: libsndfile CBR writes corrupt frames at low bitrates).")
    args = ap.parse_args()

    base = os.path.abspath(args.project)
    aud = os.path.join(base, "audio")
    scenes = json.load(open(os.path.join(base, "scenes.json"), encoding="utf-8"))

    native_sr = None
    trimmed = {}
    complete = True
    tot_w = sum(text_weight(sc["tts"]) for sc in scenes)
    print(f"Total script weight = {tot_w:.1f} units -> native 1.0x estimate = {estimate_seconds(scenes[0]['tts'])*0 + tot_w/NATIVE_WPS:.1f}s")

    for sc in scenes:
        sid = sc["id"]
        full_path = os.path.join(aud, f"final_{sid}.wav")
        if os.path.exists(full_path):
            files = [full_path]
        else:
            parts = sc.get("parts") or [sc["tts"]]
            files = [os.path.join(aud, f"final_{sid}_p{i}.wav") for i in range(1, len(parts) + 1)]
        segs = []
        for f in files:
            if not os.path.exists(f):
                complete = False
                segs.append(None)
                continue
            d, s = sf.read(f, dtype="float32")
            if d.ndim > 1:
                d = d.mean(axis=1)
            if native_sr is None:
                native_sr = s
            if s != native_sr:
                raise ValueError(f"Sample-rate mismatch in {f}: {s} Hz vs {native_sr} Hz. "
                                 f"Resample explicitly with scipy BEFORE concatenating; never assume 44100 Hz.")
            peak = float(np.max(np.abs(d))) + 1e-9
            thr = max(10 ** (-50 / 20), peak * 10 ** (-42 / 20))
            idx = np.where(np.abs(d) > thr)[0]
            st = max(0, int(idx[0]) - int(0.04 * s)) if len(idx) else 0
            en = min(len(d), int(idx[-1]) + int(0.08 * s)) if len(idx) else len(d)
            d = d[st:en].copy()
            rms = float(np.sqrt(np.mean(d ** 2))) + 1e-9
            if rms > 1e-5:
                g = min(3.0, (10 ** (-18.5 / 20)) / rms)  # linear gain only — no pitch/tempo DSP
                d *= g
                pk = float(np.max(np.abs(d)))
                if pk > 0.94:
                    d *= 0.94 / pk
            segs.append(d)
        trimmed[sid] = segs

    sr = native_sr or 24000
    gap = np.zeros(int(round(args.gap * sr)), dtype=np.float32)
    pre_pad = np.zeros(int(round(args.pre * sr)), dtype=np.float32)
    post_pad = np.zeros(int(round(args.post * sr)), dtype=np.float32)
    fade_n = int(0.25 * sr)

    timeline = []
    t = 0.0
    vpath = os.path.join(aud, "voice.mp3")
    os.makedirs(aud, exist_ok=True)
    kw = dict(compression_level=args.cl, bitrate_mode="VARIABLE") if args.cl is not None else {}
    if complete and os.path.exists(vpath):
        os.remove(vpath)  # break any hardlink before truncating
    vf = sf.SoundFile(vpath, "w", samplerate=sr, channels=1, format="MP3", subtype="MPEG_LAYER_III", **kw) if complete else None
    try:
        for si, sc in enumerate(scenes):
            sid = sc["id"]
            parts = sc.get("parts") or [sc["tts"]]
            segs = trimmed[sid]
            if complete:
                part_durs = [round(len(d) / sr, 4) for d in segs]
                speech_dur = sum(part_durs) + args.gap * (len(segs) - 1)
            else:
                part_durs = [round(len(d) / sr, 4) if d is not None else round(estimate_seconds(p), 4)
                             for d, p in zip(segs, parts)]
                speech_dur = sum(part_durs) + args.gap * (len(segs) - 1)
            entry = {
                "id": sid,
                "start": round(t, 4),
                "voice_start": round(t + args.pre, 4),
                "dur": round(speech_dur, 4),
                "part_durs": part_durs,
                "part_gap": args.gap,
                "weight": round(text_weight(sc["tts"]), 1),
                "estimated": not complete and any(d is None for d in segs),
                "end": round(t + args.pre + speech_dur + args.post, 4),
            }
            timeline.append(entry)
            flag = "EST" if entry["estimated"] else "REAL"
            print(f"[{flag}] {sid:6s} speech={speech_dur:6.2f}s weight={entry['weight']:6.1f} start={entry['start']:7.2f}s")
            if vf:
                vf.write(pre_pad)
                for i, d in enumerate(segs):
                    if i > 0:
                        vf.write(gap)
                    if si == len(scenes) - 1 and i == len(segs) - 1 and len(d) > fade_n:
                        d[-fade_n:] *= np.linspace(1, 0, fade_n, dtype=np.float32)
                    vf.write(np.ascontiguousarray(d))
                vf.write(post_pad)
            t = entry["end"]
    finally:
        if vf:
            vf.close()

    json.dump(timeline, open(os.path.join(base, "timeline.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"TOTAL = {t:.2f}s ({int(t // 60)}:{t % 60:04.1f}) | complete={complete} | native_sr={sr}")
    if complete:
        print(f"Wrote {vpath} ({os.path.getsize(vpath) / 1048576:.2f} MB)")
    elif not args.estimate:
        print("Some WAVs missing: wrote partial-estimate timeline.json for layout QA only. Re-run after TTS completes.")


if __name__ == "__main__":
    main()
