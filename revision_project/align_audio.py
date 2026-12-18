#!/usr/bin/env python3
"""align_audio.py — derive per-scene char->time anchors from the real TTS WAVs.

For each scene it detects silence gaps >= MIN_GAP in final_<sid>.wav (the pauses
the voice actually makes at sentence ends), matches them in order to the sentence
punctuation positions ("。") in tts, and stores

    scenes.json  ->  scene["align"] = [[char_idx, sec], ...]

including [0, first_speech_onset] and [len(tts), last_speech_end].
board_helpers._locate warps every cue/reveal time through these anchors, so
subtitles and card pops line up with the actual audio instead of a linear
character model. Scenes whose gap/punct counts cannot be matched monotonically
keep align=null (linear fallback).
"""
import json, math, os, struct, wave

BASE = os.path.dirname(os.path.abspath(__file__))
SR_HOP = 0.010          # 10 ms hops
MIN_GAP = 0.25          # silence longer than this = sentence pause
MIN_ONSET = 0.02        # ignore <20ms blips at the edges
PUNCT = "。？！"


def read_wav_mono(path):
    with wave.open(path, "rb") as w:
        n, sw, ch, sr = w.getnframes(), w.getsampwidth(), w.getnchannels(), w.getframerate()
        raw = w.readframes(n)
    if sw == 2:
        data = struct.unpack("<%dh" % (n * ch), raw)
    elif sw == 4:
        data = struct.unpack("<%di" % (n * ch), raw)
        data = [x >> 16 for x in data]
    else:
        raise ValueError(f"unsupported sample width {sw}")
    if ch > 1:
        data = [sum(data[i:i + ch]) / ch for i in range(0, len(data), ch)]
    return list(data), sr


def speech_gaps(samples, sr):
    """Return (onset, offset, [(gap_start, gap_end), ...]) in seconds."""
    hop = max(1, int(sr * SR_HOP))
    win = hop * 2
    rms = []
    for i in range(0, len(samples) - win, hop):
        chunk = samples[i:i + win]
        rms.append(math.sqrt(sum(x * x for x in chunk) / len(chunk)))
    if not rms:
        return 0.0, 0.0, []
    peak = max(rms)
    thr = peak * 0.03
    if thr <= 0:
        return 0.0, 0.0, []
    voiced = [r > thr for r in rms]
    # onset / offset of speech
    try:
        first = voiced.index(True)
        last = len(voiced) - 1 - voiced[::-1].index(True)
    except ValueError:
        return 0.0, 0.0, []
    onset, offset = first * SR_HOP, (last + 1) * SR_HOP
    # internal gaps
    gaps, run = [], None
    for i in range(first, last + 1):
        if not voiced[i]:
            if run is None:
                run = i
        else:
            if run is not None:
                g = (i - run) * SR_HOP
                if g >= MIN_GAP:
                    gaps.append((run * SR_HOP, i * SR_HOP))
                run = None
    if run is not None:
        g = (last + 1 - run) * SR_HOP
        if g >= MIN_GAP:
            gaps.append((run * SR_HOP, (last + 1) * SR_HOP))
    return onset, offset, gaps


def match_anchors(tts, onset, offset, gaps, dur):
    puncts = [i + 1 for i, c in enumerate(tts) if c in PUNCT]  # char AFTER the mark
    anchors = [[0, round(onset, 3)]]
    if puncts and gaps:
        np_ = len(puncts)
        # sentence-end pauses are the LONGEST gaps; commas make shorter ones.
        # take the np_ longest gaps, keep them in time order, pair 1:1 with the
        # sentence marks in text order (both sequences are monotone).
        ranked = sorted(range(len(gaps)), key=lambda i: -(gaps[i][1] - gaps[i][0]))[:np_]
        chosen = sorted(ranked)
        # if we had to drop some gaps, also drop the unmatched puncts evenly
        if len(chosen) < np_:
            keep = {int(round(k * (len(chosen) - 1) / (np_ - 1))) for k in range(len(chosen))} if len(chosen) > 1 else {0}
            puncts = [p for k, p in enumerate(puncts) if k in keep][: len(chosen)]
        for j, gi in enumerate(chosen):
            if j < len(puncts):
                anchors.append([puncts[j], round(gaps[gi][0], 3)])
    anchors.append([len(tts), round(min(offset, dur), 3)])
    # enforce strictly increasing char & time
    clean = []
    for c, t in anchors:
        if clean and (c <= clean[-1][0] or t <= clean[-1][1]):
            if c <= clean[-1][0]:
                continue
            t = max(t, clean[-1][1] + 0.01)
        clean.append([c, t])
    return clean if len(clean) >= 2 else None


def main():
    scenes = json.load(open(os.path.join(BASE, "scenes.json")))
    tl = {x["id"]: x for x in json.load(open(os.path.join(BASE, "timeline.json")))}
    report = []
    for sc in scenes:
        sid = sc["id"]
        wav = os.path.join(BASE, "audio", f"final_{sid}.wav")
        if not os.path.exists(wav):
            sc["align"] = None
            report.append(f"{sid}: no wav")
            continue
        samples, sr = read_wav_mono(wav)
        onset, offset, gaps = speech_gaps(samples, sr)
        anchors = match_anchors(sc["tts"], onset, offset, gaps, float(tl[sid]["dur"]))
        sc["align"] = anchors
        if anchors:
            report.append(f"{sid}: {len(anchors)} anchors, {len(gaps)} gaps, "
                          f"speech {onset:.2f}-{offset:.2f}s / dur {tl[sid]['dur']:.1f}s")
        else:
            report.append(f"{sid}: ALIGN FAILED (gaps={len(gaps)}) -> linear fallback")
    with open(os.path.join(BASE, "scenes.json"), "w", encoding="utf-8") as f:
        json.dump(scenes, f, ensure_ascii=False, indent=1)
    print("\n".join(report))
    ok = sum(1 for sc in scenes if sc.get("align"))
    print(f"\n{ok}/{len(scenes)} scenes aligned")


if __name__ == "__main__":
    main()
