"""Forced-align exact TTS script text to generated voice audio.

Requires the optional WhisperX package:
    pip install whisperx

Run after build_voice.py and before build_player.py:
    python scripts/align_subtitles.py PROJECT_DIR --language zh

The script aligns each original TTS part against its corresponding audio slice,
then writes timestamped verbatim subtitle cues into scenes.json. Cue times are
relative to timeline.voice_start, matching the HTML player's subtitle clock.
"""
import argparse
import json
import os
import re
import sys
from typing import Iterable

CJK_RE = re.compile(r"[\u3400-\u9fff]")
LATIN_RE = re.compile(r"[A-Za-z0-9]")
CLOSING_PUNCT = set("，。；：！？、,.!?;:)]}】》」』”’")
OPENING_PUNCT = set("([{【《「『“‘")


def _join_words(words: list[str]) -> str:
    """Join aligner tokens without inserting spaces between CJK characters."""
    out = ""
    for raw in words:
        token = str(raw or "")
        if not token:
            continue
        token = token.strip()
        if not token:
            continue
        if not out:
            out = token
            continue
        prev = out[-1]
        first = token[0]
        if first in CLOSING_PUNCT or prev in OPENING_PUNCT:
            out += token
        elif CJK_RE.search(prev) or CJK_RE.search(first):
            out += token
        elif LATIN_RE.search(prev) and LATIN_RE.search(first):
            out += " " + token
        else:
            out += token
    return out


def _token_char_count(token: str) -> int:
    return len(token.strip())


def _merge_protected_terms(words: list[dict], terms: Iterable[str]) -> list[dict]:
    """Combine multi-token academic terms so caption wrapping cannot split them."""
    term_tokens = [tuple(x.casefold().split()) for x in terms if x and x.strip()]
    term_tokens.sort(key=len, reverse=True)
    result, i = [], 0
    while i < len(words):
        match = None
        for term in term_tokens:
            candidate = words[i:i + len(term)]
            if len(candidate) != len(term):
                continue
            normalized = tuple(
                re.sub(r"^\W+|\W+$", "", str(x.get("word", "")).strip()).casefold()
                for x in candidate
            )
            if normalized == term:
                match = candidate
                break
        if match:
            result.append({
                "word": _join_words([x["word"] for x in match]),
                "start": match[0]["start"],
                "end": match[-1]["end"],
            })
            i += len(match)
        else:
            result.append(words[i])
            i += 1
    return result


def group_aligned_words(words: Iterable[dict], offset: float = 0.0,
                        max_chars: int = 30, max_duration: float = 5.0,
                        min_duration: float = 0.65,
                        protected_terms: Iterable[str] = ()) -> list[dict]:
    """Group aligned words into short phrase captions without splitting tokens."""
    valid = []
    for item in words:
        token = str(item.get("word", "")).strip()
        start, end = item.get("start"), item.get("end")
        if token and start is not None and end is not None and float(end) > float(start):
            valid.append({"word": token, "start": float(start), "end": float(end)})
    valid.sort(key=lambda x: (x["start"], x["end"]))
    valid = _merge_protected_terms(valid, protected_terms)
    groups = []
    current = []

    def flush():
        nonlocal current
        if not current:
            return
        text = _join_words([x["word"] for x in current]).strip()
        start = current[0]["start"] + offset
        end = current[-1]["end"] + offset
        if text and end > start:
            groups.append({"start": round(start, 3), "end": round(end, 3), "text": text})
        current = []

    for word in valid:
        candidate = current + [word]
        candidate_text = _join_words([x["word"] for x in candidate])
        candidate_duration = candidate[-1]["end"] - candidate[0]["start"]
        has_sentence_end = bool(word["word"] and word["word"][-1] in "。！？.!?")
        too_long = len(candidate_text) > max_chars
        too_slow = candidate_duration > max_duration
        if current and (too_long or too_slow):
            flush()
            candidate = [word]
        current = candidate
        if has_sentence_end:
            flush()
    flush()

    # Merge tiny captions into a neighbour when the result remains readable.
    merged = []
    for cue in groups:
        if merged and cue["end"] - cue["start"] < min_duration:
            prior = merged[-1]
            combined = _join_words([prior["text"], cue["text"]]).strip()
            if len(combined) <= max_chars and cue["end"] - prior["start"] <= max_duration:
                prior["text"] = combined
                prior["end"] = cue["end"]
                continue
        merged.append(cue)
    return merged


def _align_part(whisperx, model, metadata, audio, transcript: str, device: str,
                max_chars: int, max_duration: float,
                protected_terms: Iterable[str] = ()) -> list[dict]:
    duration = len(audio) / 16000.0
    result = whisperx.align(
        [{"text": transcript, "start": 0.0, "end": duration}],
        model, metadata, audio, device,
        return_char_alignments=False,
    )
    words = result.get("word_segments") or []
    if not words:
        words = [
            word
            for segment in (result.get("segments") or [])
            for word in (segment.get("words") or [])
        ]
    duration = len(audio) / 16000.0
    # If even one spoken token lacks timing, show the exact TTS part as one
    # conservative caption. Never silently drop words or invent their timings.
    if not words or any(w.get("start") is None or w.get("end") is None for w in words):
        return [{"start": 0.0, "end": duration, "text": transcript, "_fallback": True}]
    cues = group_aligned_words(words, max_chars=max_chars, max_duration=max_duration,
                                protected_terms=protected_terms)
    if not cues:
        return [{"start": 0.0, "end": duration, "text": transcript, "_fallback": True}]
    return cues


def align_project(project: str, language: str = "zh", device: str = "cpu",
                  max_chars: int = 30, max_duration: float = 5.0) -> dict:
    base = os.path.abspath(project)
    scenes_path = os.path.join(base, "scenes.json")
    timeline_path = os.path.join(base, "timeline.json")
    voice_path = os.path.join(base, "audio", "voice.mp3")
    for required in (scenes_path, timeline_path, voice_path):
        if not os.path.exists(required):
            raise FileNotFoundError(f"Required file not found: {required}")

    with open(scenes_path, encoding="utf-8") as f:
        scenes = json.load(f)
    with open(timeline_path, encoding="utf-8") as f:
        timeline = {x["id"]: x for x in json.load(f)}
    with open(os.path.join(base, "project.json"), encoding="utf-8") as f:
        meta = json.load(f)
    protected_terms = meta.get("protected_terms", [
        "Manufacturing Overhead", "Direct Materials", "Direct Labour",
        "Cost of Goods Sold", "Work in Progress", "Cash Generating Unit",
        "Statement of Financial Position", "Statement of Profit or Loss",
        "Separate Legal Entity", "Perpetual Succession",
    ])
    if any(x.get("estimated") for x in timeline.values()):
        raise ValueError("Forced alignment requires a real timeline. Run build_voice.py after all TTS WAVs exist.")

    try:
        import whisperx
    except ImportError as exc:
        raise RuntimeError("WhisperX is optional. Install it with: pip install whisperx") from exc

    audio = whisperx.load_audio(voice_path)  # WhisperX returns mono 16 kHz audio.
    model, metadata = whisperx.load_align_model(language_code=language, device=device)
    report = {"language": language, "scenes": 0, "captions": 0, "fallback_scenes": []}

    for scene in scenes:
        sid = scene["id"]
        tl = timeline[sid]
        parts = scene.get("parts") or [scene["tts"]]
        if "".join(parts) != scene["tts"]:
            raise ValueError(f"Scene {sid}: ''.join(parts) must exactly equal tts.")
        part_durs = tl.get("part_durs") or []
        # build_voice.py accepts either one complete final_{id}.wav or the
        # individual final_{id}_pN.wav chunks. Match whichever layout it used.
        if len(part_durs) == 1 and len(parts) > 1:
            parts = [scene["tts"]]
        elif len(part_durs) != len(parts):
            raise ValueError(f"Scene {sid}: timeline part_durs do not match scenes.parts.")
        part_gap = float(tl.get("part_gap", 0.0))
        cursor = 0.0
        cues = []
        for part_index, (part_text, part_duration) in enumerate(zip(parts, part_durs)):
            duration = float(part_duration)
            if duration <= 0:
                raise ValueError(f"Scene {sid}, part {part_index + 1}: invalid part duration.")
            absolute_start = float(tl["voice_start"]) + cursor
            start_sample = max(0, int(round(absolute_start * 16000)))
            end_sample = min(len(audio), int(round((absolute_start + duration) * 16000)))
            part_audio = audio[start_sample:end_sample]
            if len(part_audio) < 1600:
                raise ValueError(f"Scene {sid}, part {part_index + 1}: audio slice is unexpectedly short.")
            aligned = _align_part(
                whisperx, model, metadata, part_audio, part_text, device,
                max_chars=max_chars, max_duration=max_duration,
                protected_terms=protected_terms
            )
            for cue in aligned:
                if cue.get("_fallback"):
                    report["fallback_scenes"].append(sid)
                cue_start = cursor + cue["start"]
                cue_end = cursor + cue["end"]
                if cue_end <= cue_start or cue_start >= float(tl["dur"]):
                    continue
                cues.append({
                    "start": round(max(0.0, cue_start), 3),
                    "end": round(min(float(tl["dur"]), cue_end), 3),
                    "text": cue["text"],
                })
            cursor += duration + (part_gap if part_index < len(parts) - 1 else 0.0)

        cues.sort(key=lambda x: x["start"])
        # Remove accidental overlaps caused by aligner rounding while preserving
        # the original word order and exact spoken text.
        for i in range(1, len(cues)):
            if cues[i]["start"] < cues[i - 1]["end"]:
                cues[i]["start"] = round(cues[i - 1]["end"], 3)
        scene["cues"] = [c for c in cues if c["end"] > c["start"]]
        report["scenes"] += 1
        report["captions"] += len(scene["cues"])
        print(f"[{sid}] {len(scene['cues'])} aligned captions")

    with open(scenes_path, "w", encoding="utf-8") as f:
        json.dump(scenes, f, ensure_ascii=False, indent=2)
        f.write("\n")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project")
    parser.add_argument("--language", default=None, help="WhisperX alignment language, e.g. zh or en")
    parser.add_argument("--device", default="cpu", choices=("cpu", "cuda"))
    parser.add_argument("--max-chars", type=int, default=30)
    parser.add_argument("--max-duration", type=float, default=5.0)
    args = parser.parse_args()
    with open(os.path.join(args.project, "project.json"), encoding="utf-8") as f:
        meta = json.load(f)
    language = args.language or meta.get("subtitle_language", "zh")
    if args.max_chars < 8 or args.max_duration <= 0:
        parser.error("--max-chars must be >= 8 and --max-duration must be positive")
    report = align_project(args.project, language, args.device, args.max_chars, args.max_duration)
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
