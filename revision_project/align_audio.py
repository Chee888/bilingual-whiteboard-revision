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


def text_weight(s):
    """Same weighting as board_helpers (CJK heavy, latin light) for rate prediction."""
    w = 0.0
    for c in s:
        o = ord(c)
        if 0x4E00 <= o <= 0x9FFF or 0x3400 <= o <= 0x4DBF or 0x3040 <= o <= 0x30FF:
            w += 1.0
        elif c.isascii() and (c.isalpha() or c.isdigit()):
            w += 0.45
        elif c in "，。；：、！？·—…（）()\t\n ":
            w += 0.15
        else:
            w += 0.3
    return max(0.01, w)


def match_anchors(tts, onset, offset, gaps, dur):
    """Align sentence-end punctuation to real speech pauses.

    Predict each punctuation's time with the text-weight rate model, then run a
    monotone DP over (puncts x gaps): matching costs |pred - gap|, skipping a
    punct costs SKIP_P (only used when no gap sits near the prediction),
    skipping a gap is cheap. This avoids the old longest-gap heuristic, which
    mis-paired when pause lengths varied (caused up to 20s of desync).
    """
    puncts = [i + 1 for i, c in enumerate(tts) if c in PUNCT]
    anchors = [[0, round(onset, 3)]]
    if puncts and gaps:
        span = max(0.5, offset - onset)
        W = text_weight(tts)
        pred = []
        for pi in puncts:
            pred.append(onset + (text_weight(tts[:pi]) / W) * span)
        gtimes = [g[0] for g in gaps]
        n, m = len(puncts), len(gaps)
        SKIP_P, SKIP_G = 3.0, 0.30
        from functools import lru_cache

        @lru_cache(maxsize=None)
        def f(i, j):
            if i == n:
                return 0.0
            if j == m:
                return SKIP_P * (n - i)
            match = abs(pred[i] - gtimes[j]) + f(i + 1, j + 1)
            skip_p = SKIP_P + f(i + 1, j)
            skip_g = SKIP_G + f(i, j + 1)
            return min(match, skip_p, skip_g)

        # backtrack
        i = j = 0
        pairs = []
        while i < n and j < m:
            match = abs(pred[i] - gtimes[j]) + f(i + 1, j + 1)
            skip_p = SKIP_P + f(i + 1, j)
            skip_g = SKIP_G + f(i, j + 1)
            best = min(match, skip_p, skip_g)
            if best == match:
                pairs.append((i, j)); i += 1; j += 1
            elif best == skip_p:
                i += 1
            else:
                j += 1
        for i, j in pairs:
            anchors.append([puncts[i], round(gtimes[j], 3)])
    anchors.append([len(tts), round(min(offset, dur), 3)])
    # strictly increasing char & time
    clean = []
    for c, t in anchors:
        if clean and c < clean[-1][0]:
            continue
        if clean and c == clean[-1][0]:
            # same char (e.g. final punct matched a gap): prefer the later,
            # offset-derived time so the scene end anchor is not stolen
            if t > clean[-1][1]:
                clean[-1][1] = t
            continue
        if clean and t <= clean[-1][1]:
            t = clean[-1][1] + 0.05
        clean.append([c, t])
    # rate sanity: drop anchors that make any segment absurdly fast/slow
    def seg_rate(a, b):
        return (b[0] - a[0]) / max(0.05, b[1] - a[1])  # weight-less chars/s approx
    changed = True
    while changed and len(clean) > 2:
        changed = False
        for k in range(1, len(clean) - 1):
            r_prev = seg_rate(clean[k - 1], clean[k])
            r_next = seg_rate(clean[k], clean[k + 1])
            # per-second char rate bounds (mixed EN/ZH speech: ~1.8 .. 11 chars/s)
            if r_prev > 14 or r_next > 14 or (r_prev < 1.2 and k > 1):
                clean.pop(k)
                changed = True
                break
    return clean if len(clean) >= 2 else None


def main():
    scenes = json.load(open(os.path.join(BASE, "scenes.json")))
    tl = {x["id"]: x for x in json.load(open(os.path.join(BASE, "timeline.json")))}
    report = []
    HAND = set()  # s01/s01b hand anchors were tied to pre-redo audio — void after theory-block re-TTS
    for sc in scenes:
        sid = sc["id"]
        if sid in HAND:
            report.append(f"{sid}: kept hand-crafted anchors ({len(sc.get('align') or [])})")
            continue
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
