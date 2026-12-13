"""Pack boards + timeline + cues + audio into one self-contained 9:16 HTML player.

Usage:
    python3 build_player.py PROJECT_DIR [--out OUTPUT.html]

Expected in PROJECT_DIR:
    project.json    player metadata & overlay copy (see examples/demo/project.json)
    scenes.json     scene definitions + tts + parts + cues
    timeline.json   produced by build_voice.py
    boards.html     <section class="scene" ...> blocks produced with board_helpers.py
    extra.css       (optional) scene-specific sizing overrides
    audio/voice.mp3, audio/bgm.mp3   (optional before TTS: falls back to 1s silent mp3 for layout QA)
"""
import argparse, base64, html, json, os, sys

SKILL_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from board_helpers import BoardScript


def mmss(sec: float) -> str:
    sec = int(round(sec))
    return f"{sec // 60}:{sec % 60:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--out", default=None)
    args = ap.parse_args()
    base = os.path.abspath(args.project)

    meta = json.load(open(os.path.join(base, "project.json"), encoding="utf-8"))
    orient = meta.get("orientation")
    if orient not in ("landscape", "portrait"):
        raise ValueError("project.json MUST set \"orientation\": \"landscape\" (16:9 PPT 1280x720) or \"portrait\" (9:16 540x960). "
                         "Per SKILL.md Step 0, always ask the user which orientation they want BEFORE building.")
    scenes = json.load(open(os.path.join(base, "scenes.json"), encoding="utf-8"))
    tl_list = json.load(open(os.path.join(base, "timeline.json"), encoding="utf-8"))
    TL = {x["id"]: x for x in tl_list}
    boards_html = open(os.path.join(base, "boards.html"), encoding="utf-8").read()
    extra_css_path = os.path.join(base, "extra.css")
    extra_css = open(extra_css_path, encoding="utf-8").read() if os.path.exists(extra_css_path) else ""

    bs = BoardScript(os.path.join(base, "scenes.json"), os.path.join(base, "timeline.json"))
    warnings = bs.validate_all(boards_html)
    for w in warnings:
        print("WARN:", w)

    scenes_out, cues_out = [], {}
    for sc in scenes:
        sid = sc["id"]
        tl = TL[sid]
        scenes_out.append({
            "id": sid, "pill": sc["pill"], "group": sc["group"],
            "hot": bool(sc.get("hot", False)),
            "head_en": sc["head_en"], "head_zh": sc.get("head_zh", ""),
            "allow_partial": bool(sc.get("allow_partial", False)),
            "seamless": bool(sc.get("seamless", False)),
            "quiz": bool(sc.get("quiz")),
            "start": tl["start"], "voice_start": tl["voice_start"], "dur": tl["dur"], "end": tl["end"],
        })
        c_list = []
        previous_end = -1.0
        for cue in sc.get("cues", []):
            # Preferred v2 format: {"start": 12.34, "end": 14.10, "text": "verbatim spoken phrase"}.
            # Legacy timestamped en/zh pairs and [anchor_phrase, en, zh] cues remain supported.
            # Timestamp values are seconds relative to the scene timeline.
            if isinstance(cue, dict) and "start" in cue:
                start = float(cue["start"])
                end = float(cue["end"]) if cue.get("end") is not None else None
                # v2 preferred field: "text" is the verbatim spoken caption.
                # Legacy "en"/"zh" pairs remain supported for existing projects.
                if "text" in cue:
                    en, zh = cue.get("text", ""), ""
                else:
                    en, zh = cue.get("en", ""), cue.get("zh", "")
                if start < 0 or start >= float(tl["dur"]):
                    raise ValueError(f"Subtitle start outside scene duration in {sid}: {cue}")
                if end is not None and (end <= start or end > float(tl["dur"]) + 0.05):
                    raise ValueError(f"Invalid subtitle interval in scene {sid}: {cue}")
                if end is not None and start < previous_end - 0.03:
                    raise ValueError(f"Overlapping timestamped subtitles in scene {sid}: {cue}")
                if end is not None:
                    previous_end = end
                if not (en or zh):
                    raise ValueError(f"Subtitle cue has no text in scene {sid}: {cue}")
                c_list.append([round(start, 3), en, zh, round(end, 3) if end is not None else None])
            else:
                # Backward-compatible legacy cue: [anchor_phrase, English, Chinese].
                phrase, en, zh = cue[0], cue[1], cue[2]
                sec, _ = bs._locate(sid, phrase)
                c_list.append([round(max(0.0, sec - 0.25), 3), en, zh, None])
        c_list.sort(key=lambda item: item[0])
        cues_out[sid] = c_list

    # Every scene configured with quiz data must have exactly one matching interactive card.
    for sc in scenes:
        if sc.get("quiz"):
            marker = f'data-scene-id="{html.escape(sc["id"], quote=True)}"'
            if marker not in boards_html or 'class="quiz-card' not in boards_html:
                raise ValueError(f"Scene {sc['id']} defines a quiz but its board has no visual_quiz() card.")
    # Derive top progress groups in first-appearance order
    meta_groups = {g["id"]: g for g in meta.get("groups", [])}
    groups_out = []
    for sc in scenes_out:
        if not groups_out or groups_out[-1]["id"] != sc["group"]:
            mg = meta_groups.get(sc["group"], {})
            groups_out.append({"id": sc["group"], "start": sc["start"], "end": sc["end"],
                               "hot": bool(mg.get("hot", sc["hot"]))})
        else:
            groups_out[-1]["end"] = sc["end"]
            groups_out[-1]["hot"] = groups_out[-1]["hot"] or sc["hot"]

    total = scenes_out[-1]["end"]
    real_audio = not any(t.get("estimated") for t in tl_list)
    vpath, bpath = os.path.join(base, "audio", "voice.mp3"), os.path.join(base, "audio", "bgm.mp3")
    if real_audio and os.path.exists(vpath):
        voice_bytes = open(vpath, "rb").read()
        bgm_bytes = open(bpath, "rb").read() if os.path.exists(bpath) else voice_bytes
    else:
        real_audio = False
        silent = open(os.path.join(SKILL_DIR, "assets", "silence_1s.mp3"), "rb").read()
        voice_bytes = bgm_bytes = silent
    voice_b64 = base64.b64encode(voice_bytes).decode("ascii")
    bgm_b64 = base64.b64encode(bgm_bytes).decode("ascii")

    chips_html = "".join(
        f'<button class="chip" data-idx="{i}" title="{html.escape(sc["pill"])} · {html.escape(sc["head_en"])}">{html.escape(sc["chip"])}</button>'
        for i, sc in enumerate(scenes)
    )

    ov = meta.get("overlay", {})
    features = ov.get("features", [
        "✓ English key terms first · 中文重点紧跟在后",
        "✓ 一页一主题 · 从上到下贯通填满 · 讲到哪亮哪",
        "✓ 1.0x 原声不变调 · 可切 1.1x / 1.25x / 1.5x 快刷",
    ])
    feats_html = "".join(f"<div>{html.escape(f)}</div>" for f in features)
    end = meta.get("end_card", {})
    mode = meta.get("mode", "full")

    if mode == "quick":
        max_s = float(meta.get("quick_max_sec", 305))
        if real_audio and total > max_s:
            raise ValueError(f"QUICK MODE OVERRUN: real total {total:.1f}s > {max_s:.0f}s. "
                             f"Cut script weight / split less detail — NEVER speed up or pitch-shift the voice to fit.")
        if total > max_s:
            print(f"WARN QUICK MODE: estimated total {total:.1f}s exceeds {max_s:.0f}s budget; trim script before TTS.")
        for t in tl_list:
            if t["dur"] > 42:
                print(f"WARN QUICK MODE: scene {t['id']} speech={t['dur']:.1f}s > 42s; split board or trim detail.")

    tpl = open(os.path.join(SKILL_DIR, "assets", "player_template.html"), encoding="utf-8").read()
    repl = {
        "{{TITLE}}": html.escape(meta.get("title", "Whiteboard Revision")),
        "{{ORIENT}}": orient,
        "{{ORIENT_JSON}}": json.dumps(orient),
        "{{COURSE_CODE}}": html.escape(meta.get("course_code", "COURSE")),
        "{{COURSE_SUB}}": html.escape(meta.get("course_sub", "Revision")),
        "{{VOICE_TAG}}": html.escape(meta.get("voice_tag", "")),
        "{{SCENES_HTML}}": boards_html,
        "{{CHIPS_HTML}}": chips_html,
        "{{TOTAL_1X}}": mmss(total),
        "{{TOTAL_11X}}": mmss(total / 1.1),
        "{{OV_TAG}}": html.escape(ov.get("tag", "QUICK WHITEBOARD REVISION" if mode == "quick" else "FULL BOARD WALKTHROUGH")),
        "{{OV_TITLE}}": ov.get("title", meta.get("title", "Whiteboard Revision")),
        "{{OV_FEATURES_HTML}}": feats_html,
        "{{OV_HINT}}": html.escape(ov.get("hint", "点击开始（1.0x 原声配音＋Lo-Fi BGM，请开声音）")),
        "{{VOICE_B64}}": voice_b64,
        "{{BGM_B64}}": bgm_b64,
        "{{SCENES_JSON}}": json.dumps(scenes_out, ensure_ascii=False),
        "{{CUES_JSON}}": json.dumps(cues_out, ensure_ascii=False),
        "{{GROUPS_JSON}}": json.dumps(groups_out, ensure_ascii=False),
        "{{END_TAG_JSON}}": json.dumps(end.get("tag", "REVISION DONE · 复习完成"), ensure_ascii=False),
        "{{END_TITLE_JSON}}": json.dumps(end.get("title", "Active Recall Time!<br>合上讲义，开口复述"), ensure_ascii=False),
        "{{END_SUB_JSON}}": json.dumps(end.get("sub", "Hide the notes → recite each English key term + formula in your own words."), ensure_ascii=False),
        "{{END_HINT_JSON}}": json.dumps(end.get("hint", "点击重看 · 或点下方章节针对性复习"), ensure_ascii=False),
        "{{EXTRA_CSS}}": "\n" + extra_css + "\n",
    }
    for k, v in repl.items():
        tpl = tpl.replace(k, v)
    leftovers = [tok for tok in set(repl.keys()) if tok in tpl]
    if "{{" in tpl:
        import re
        unknown = set(re.findall(r"\{\{[A-Z0-9_]+\}\}", tpl))
        if unknown:
            raise ValueError(f"Unreplaced template tokens: {unknown}")

    out = args.out or meta.get("output") or os.path.join(base, f"whiteboard_{orient}.html")
    open(out, "w", encoding="utf-8").write(tpl)
    print(f"Wrote {out} ({os.path.getsize(out) / 1048576:.2f} MB) | mode={mode}/{orient} | audio_embedded={real_audio} | total={mmss(total)} ({total:.2f}s)")


if __name__ == "__main__":
    main()
