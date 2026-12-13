---
name: bilingual-whiteboard-revision
description: Build self-contained teacher-whiteboard revision animations (offline HTML first, MP4 only after approval) in BOTH Landscape 16:9 PPT fullscreen (1280×720) and Portrait 9:16 (540×960) with English-first academic screens and Mandarin-first Chinese voiceover that naturally retains key English exam terminology, sequential top-to-bottom full-board reveals, selective red-pen circles / underlines (no yellow highlighter or yellow live-highlight backgrounds), and ducked Lo-Fi BGM. Supports QUICK mode (3–5 min rapid comprehension at natural 1.0x pace) and FULL mode (complete walkthrough, one topic/section per board). ALWAYS ask landscape vs portrait first. Use whenever a user provides lecture notes, exam guides, or revision templates and wants a whiteboard explainer video/animation, PPT-style revision slides with voiceover, bilingual revision player, or synchronized audio-visual study boards.
---

# Bilingual Whiteboard Revision (Landscape 16:9 & Portrait 9:16 · HTML + Voiceover + Lo-Fi BGM)

Turn lecture notes into a **whiteboard revision animation** where blocks appear **in the exact order they are narrated**, key numbers get **hand-circled in red pen**, key terms receive **font-level emphasis (bold, colour and selective underline) without background highlighting**, every board fills **top-to-bottom with no dead lower space**, English leads visually for exam preparation, while spoken narration is primarily natural Mandarin with important English academic terms woven into the explanation, and narration stays at **native 1.0x original pitch** (never sped up or chipmunk-shifted to fit a time limit).

## Read These References Before Building
1. **`references/visual-teaching-methodology.md`** — **Mandatory teaching design spec**: concept simplification, English-first academic screens, concept-to-visual selection, speech-aligned subtitles, active-recall checkpoints, and source fidelity.
2. **`references/ui-design-system.md`** — **Mandatory UI spec**: exact portrait & landscape pixel zones, CSS tokens, font sizes/weights, bolding rules, color tokens, dark-header contrast law, `.fill-col` grow-only distribution, 3-layer cards, calculation-table column math, red-pen circle / underline spec and synchronized font-level emphasis (no marker backgrounds), and player chrome. Do not invent a different visual style.
3. **`references/authoring-and-sync.md`** — **Mandatory pacing & sync spec**: QUICK-mode weight budgets (`4.73 units/s`), one-topic-per-board & orientation height budgets, AV-order + nested-annotation anchoring laws, bilingual phrasing, TTS chunking & filter-safe wording, and native-sample-rate / `preservesPitch` rules.

---

## Step 0 — ALWAYS Ask Orientation First (`ask_user`)

**Before writing any script or board, call `ask_user`** (never silently default to portrait):

1. **版面方向 / Orientation** (required):
   - **`landscape` — 横版 16:9 PPT 全屏 (1280×720)**: classroom/projector PPT, desktop study, wide tables & side-by-side comparisons. Supports `⛶` / **`F`** fullscreen. Export (if approved): `1920×1080`.
   - **`portrait` — 直版 9:16 手机全屏 (540×960)**: phone / Reels / Shorts / TikTok study. Export (if approved): `1080×1920`.
2. **讲解模式 / Mode**: `quick` (3–5 min rapid review) vs `full` (every item & calculation explained).
3. **Source scope & voice**: which lecture notes / exam guide / questions; audition voice via `add_voice` once if not yet chosen this session (max 10 `generate_speech` calls/turn).

Record the answer in `project.json` (`"orientation": "landscape"` or `"portrait"`). `build_player.py` refuses to build without a valid `"orientation"` and outputs **`whiteboard_landscape.html`** or **`whiteboard_portrait.html`**.

| Mode | When to use | Boards | Speech / board | Total script weight |
|---|---|---|---|---|
| **`quick`** | User wants a **3–5 minute** fast-understanding review | **8–10** | **18–35 s** (warn > 42 s) | **820 / 1,100 / 1,390 units** for **3 / 4 / 5 min** |
| **`full`** | User wants **every item & calculation explained** | **As many as needed** (split every dense topic & step) | **45–150 s** | Unlimited; governed by no-overflow legibility |

- **Deliverable order**: present the single self-contained **HTML player** first. Export MP4 (H.264 + AAC via `imageio-ffmpeg`) or mixed MP3 **only after explicit user confirmation**.
- Stick **strictly** to the user's syllabus/notes; never invent off-syllabus theory. If templates have `XXX,XXX` blanks, use clean reconciling illustrative integers and state that they are illustrative.

---

## Intelligent Visual Component Selection (v2)

Before authoring each board, identify the concept relationship and select the simplest matching visual. Use the reusable helpers in `scripts/board_helpers.py` where suitable:

- `visual_mind_map(...)` for a topic with major branches.
- `visual_flow(...)` for ordered processes and procedures.
- `visual_decision(...)` for conditional rules and YES/NO outcomes.
- `visual_compare(...)` for matched side-by-side distinctions.
- `visual_bars(...)` for percentage/proportion comparisons (only use source-supported or clearly labeled illustrative values).
- `visual_scenario(...)` for a concrete business situation with actors/objects and an outcome.

Each helper returns an animated, speech-anchored HTML component. For progressive reveal, supply a verbatim `anchor` field on every branch, step, comparison row, bar item and scenario actor; use `yes_anchor`, `no_anchor`, or `outcome_anchor` for decision outcomes. Each child anchor must follow the parent and previous child in spoken order. Omitted child anchors retain backwards-compatible parent timing. Use one dominant visual per board by default. Do not force every visual type into every lesson. The mapping and data shapes are documented in `references/visual-teaching-methodology.md` §13.

## Optional generated graphic pictures

When a concept benefits from a visual, the skill can generate a relevant illustration using the available image-generation tool (or use a user-provided image). Examples: a supply chain, factory, customer journey, or visual analogy. Integrate graphics into the same whiteboard aesthetic, use them only where they help comprehension, and do not invent syllabus facts. If the user requests a specific graphic or is unsure about its appearance, ask about consequential ambiguities and follow the image tool’s option-selection rules. Otherwise generate only the visual needed for the lesson.

- For precise numbers, formulae, labels, arrows, charts, and data relationships, use editable HTML/SVG and the semantic visual helpers rather than relying on text or quantitative details in AI-generated pictures. Preserve question-to-answer data colors.
- Embed visual assets locally as data URIs so the delivered single HTML works offline; provide meaningful `alt` text, keep file size reasonable, and do not obstruct text, subtitles, pen animations or controls. Place the image in narrated reveal order and retain one topic per board.
- Images must not squeeze content or reduce required font sizes; split the board if necessary. Run layout/audio QA and visually inspect each image and its placement. Use images selectively, never as a substitute for highlighting every card’s key terms.

---

## Non-Negotiable Rules (Hard Gates)

1. **One topic / one section per board**:
   - Never squeeze 2 independent syllabus items or exam steps onto one page to reduce slide count. 6 topics → ≥ 6 boards. Multi-step calculations (`Format A` Step 1 & Step 2, `COQ`, `TCO + CPA`) → split into `(1/2)`, `(2/2)` boards.
2. **Top-to-bottom full fill, larger type & wider gaps — NEVER squish**:
   - `bs.scene(sid, body)` wraps content in `.fill-col` automatically: cards/grids grow (`flex:1 0 auto`) and multi-row lists/tables grow 2× (`flex:2 0 auto`) so the bottom takeaway sits at the bottom of the canvas (**target 95–100% fill**, QA minimum **82%**).
   - `.fill-col` **never shrinks below natural content height**. If a board overflows, **split the board or shorten labels** — never shrink content below portrait `14px EN / 13px ZH` or landscape `18px EN / 16.5px ZH`, and never tighten gaps below portrait `10px` / landscape `13px`.
   - Keep sparse cards from looking hollow by adding an **English case/evidence line (`.en-sub`)** and **KPI/tag pills (`.tag-row`)** for the SAME topic.
3. **Teacher pen annotations on every board (`bs.hl` / `bs.ul` / `bs.circle`)**:
   - Circle **decisive numbers & conclusions** (`800,000`, `Gap = 0 ✓`, `SPI 0.08`, `80–90%`, `(15,000)`) with `bs.circle(...)` — the red marker pen physically draws a continuous closed loop when spoken.
   - Do not use yellow/pink/sky marker swipes or any highlight background. `bs.hl` remains enabled for font-level emphasis only. Use clean typography, spacing, labels and restrained data-identity colours. Red circles/underlines may remain selective when they clarify a key number or condition.
   - Circles and underlines must be **continuous, unbroken strokes**: one SVG subpath per mark, closed loop for circles, rounded joins/caps, and a solid stroke once the drawing finishes. Never use a segmented/dotted path or multiple disconnected `M` subpaths for one annotation. Inspect animation at start/mid/end and after seek/replay for gaps or clipping.
   - Underline **trap conditions & qualifiers** (`Lower = Better`, `design stage`, `after delivery`) with `bs.ul(...)` — hand-drawn wavy stroke.
   - Use `bs.hl` for **font-level emphasis only** on important terms: bold, restrained text colour and selective underline. It appears when its narration anchor is spoken. Never use a background band, marker swipe or paragraph wash. Keep emphasis selective and bold both the English term and its Chinese gloss. Nested anchors must follow parent block anchor in spoken order (see §3 of `authoring-and-sync.md`).
   - **Seamless sub-scene splits (zero re-TTS)**: to split one continuous narration into `(1/2)` / `(2/2)` slides without re-generating audio, cut at a sentence boundary `c`: slide A keeps `voice_start`, `end = voice_start + sec(c)`; slide B sets `"seamless": true`, `start = voice_start_B = voice_start_A + sec(c)`, `end = original end`, with `tts`/`parts`/`part_durs` sliced at `c`. The player skips the eraser on `seamless` slides so audio plays straight through across the slide switch.

4. **Traceable question-to-answer data colors**:
   - Assign each distinct input or scenario a consistent `.datum-blue`, `.datum-purple`, `.datum-green`, `.datum-red`, or `.datum-orange` identity. Repeat that same color wherever the same input occurs in question, formula, intermediate working and answer; carry the mapping across split pages. Label each input so colors are not the only cue. Do not confuse a derived result with an input; use a neutral bold result or a labeled new color, retaining source colors on the terms used to calculate it. Never suggest a complete result belongs to only one input when it combines several.
   - On dark headers use white text with an underline, preserving identification via labels; ensure readability, and split crowded content rather than reduce font size. Manually verify bilingual labels, readable spacing and consistent data colors; there must be no marker backgrounds or yellow highlight fills; `bs.hl` remains a timed text-only emphasis.

4. **Original voice, no pitch/speed distortion**:
   - Read every TTS WAV's real sample rate (often **24,000 Hz**). **Never** treat 24 kHz samples as 44.1 kHz.
   - Assemble & encode voice at native sample rate with **zero resampling** (linear RMS gain + edge-silence trim only). BGM sample count `NB = round(voice_frames * 44100 / voice_sr)`.
   - Default `playbackRate = 1`; `preservesPitch = true` (+ `moz` / `webkit`) on both `<audio>` elements; speed button cycles `1x → 1.1x → 1.25x → 1.5x` (tempo only).
5. **Visual reveal order == narration order**:
   - Author DOM top-to-bottom, left-to-right first, then narrate that exact order.
   - Every `.anim` block/annotation uses a **verbatim anchor phrase** from `tts`. `build_player.py` runs `BoardScript.validate_all()` and **fails the build** on out-of-order anchors; never bypass this check.
   - Bottom `.takeaway` anchors to a closing phrase **at/after the last table/card anchor**. Dimension-by-dimension comparisons use `.bi-table` row reveals, not whole-column dumps.
6. **English-first exam screen + Mandarin-first voice-over**:
   - On screen, all titles, definitions, labels, formulas, explanations and quiz options are primarily **English**.
   - Add Chinese only as a short parenthetical gloss after selected key terms, e.g. `Manufacturing Overhead（制造间接费用）`. Do not duplicate every English sentence as a full Chinese paragraph.
   - Narration must be primarily natural Mandarin Chinese. Explain concepts, definitions, processes and calculations in Chinese, while naturally inserting and clearly pronouncing important English academic terms exactly as written in the source. Do not narrate the whole lesson in English and then translate it into Chinese. FULL mode explains all important content; QUICK mode gives concise concept-first explanations.
7. **Self-contained & high-contrast UI**:
   - Inline all CSS/JS/SVG/base64 MP3s; zero CDN fonts/scripts/images (preview runs without network).
   - Dark `#1E2430` table headers use `#FFFFFF` EN / `#CBD5E1` ZH; numbers right-aligned with `tabular-nums`, negatives as `(60,000)`.
8. **TTS quota & filter discipline**:
   - Use only the user-selected `voice_id`. Split `parts` at sentence boundaries (~400–700 chars) with `"".join(parts) == tts`.
   - Max **10 TTS calls/turn** (failures count): plan ≤ 8–9 calls/turn. If filtered, soften metaphorical Chinese verbs (`削减/损耗/放弃/将组织划分为/全生命周期`) while keeping English technical terms exact. If quota runs out, stop and ask the user to reply "继续".

---

## Project Layout (Copy `examples/landscape_demo/` or `examples/quick_demo/`)

```
my_revision/
├── project.json      # title, course_code, course_sub, orientation ("landscape"|"portrait"), mode ("quick"|"full"), overlay & end_card
├── scenes.json       # [{id, chip, pill, group, head_en, head_zh, tts, parts, cues:[{start,end,text},...]}]
├── build_boards.py   # uses BoardScript / bi / ii / hl / ul / circle → boards.html
├── extra.css         # optional small per-scene tweaks (respect font floors & min gaps!)
├── boards.html       # generated by build_boards.py
├── timeline.json     # generated by build_voice.py
└── audio/
    ├── final_{id}.wav  OR  final_{id}_p1.wav, final_{id}_p2.wav, ...
    ├── voice.mp3       # generated by build_voice.py (native sample rate)
    └── bgm.mp3         # generated by build_bgm.py (44.1 kHz, ducked, exact same seconds)
```

---

## Quick Board Authoring Snippet (`build_boards.py`)

```python
import sys, json
sys.path.insert(0, f"{SK}/scripts")
from board_helpers import BoardScript, bi, ii

bs = BoardScript(f"{P}/scenes.json", f"{P}/timeline.json")  # auto-reads orientation from project.json
sid = "s1"

# 1. Definition bar: pops first (off=-0.25), pen highlights key term 0.12s into the phrase
term = bs.hl(sid, "Target Costing", "<b>Target Costing</b>", off=0.12)
b1 = bs.el("div", bi(f"{term} = Price − Target Profit", "目标成本 = 目标售价 − 目标利润"),
           sid, "Target Costing", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)

# 2. Panel with underline + circled decisive ratio + case line + KPI tags
cond = bs.ul(sid, "design stage", "<b>design stage</b>", off=0.15)
pct  = bs.circle(sid, "百分之八十到九十", "80–90%", off=-0.15)
b2 = bs.el("div",
    bi(f"Cost lock-in at {cond}", "成本在设计阶段锁定")
    + f'<div class="en-sub"><b>{pct}</b> of LCC is committed before production starts</div>'
    + '<div class="tag-row"><span class="tag red">Exam trap</span><span class="tag">VE &gt; Kaizen</span></div>',
    sid, "design stage", cls="panel", track=True)

# 3. Bottom takeaway anchored to the CLOSING phrase of the narration
b3 = bs.el("div", bi("<b>Exam link:</b> Spend RM1 in design to save RM7 later", "产前多花 1 令吉设计，省下产后 7 令吉"),
           sid, "省下产后", cls="takeaway", track=True)

open(f"{P}/boards.html", "w", encoding="utf-8").write(bs.scene(sid, b1 + b2 + b3))
```

For calculation tables in **landscape**, use **single-line `ii()`** top rule bar + `.calc-table` (≤ 7–8 rows) + **single-line `ii()`** bottom takeaway, and wrap key numeric cells with `bs.circle(sid, spoken_number_phrase, "800,000", off=-0.20)`. See `references/ui-design-system.md` §6.

---

## 7-Step Build Pipeline

Let `SK` be this skill's directory and `P` the project directory; `ORIENT=$(python3 -c "import json;print(json.load(open('$P/project.json'))['orientation'])")`.

### 1. Author `project.json` + `scenes.json`
- Set `"orientation": "landscape" | "portrait"` (from Step 0 `ask_user`) and `"mode": "quick" | "full"`.
- Plan **one topic/section per board**; write `tts` + `parts` within the mode's weight budget (`board_helpers.text_weight`).

### 2. Pre-TTS budget & layout pass (zero TTS quota)
```bash
python3 -m unittest discover -s "$SK/scripts" -p 'test_*.py'
python3 "$SK/scripts/build_voice.py" "$P" --estimate
python3 "$P/build_boards.py"
python3 "$SK/scripts/build_player.py" "$P"
python3 "$SK/scripts/qa_player.py" "$P/whiteboard_${ORIENT}.html"
```
- For `quick`: trim/split until estimated `TOTAL` is **180–300 s** and every board is **≤ 165 weight units (~35 s)**.
- Inspect `qa_shots/*.png` and fix **every** overflow / underfill / overlap / font / contrast failure **before** spending TTS calls.

### 3. Generate TTS clips with the chosen voice
Call `generate_speech` for each `parts[k]` → `$P/audio/final_{id}_p{k+1}.wav` (≤ 9 calls per turn).

### 4. Assemble original-voice master + real timeline
```bash
python3 "$SK/scripts/build_voice.py" "$P"
python3 "$P/build_boards.py"     # re-run so frac/at use REAL part_durs
```
Must print `complete=True`. Verify `TOTAL` (for `quick`, ≤ 305 s).

### 4A. Align exact spoken subtitles (recommended for every real-audio build)
Install the optional aligner once:
```bash
pip install whisperx
```
Then align each original TTS part against its exact script text and audio slice:
```bash
python3 "$SK/scripts/align_subtitles.py" "$P" --language zh --device cpu --max-chars 30
```
- Use `--language zh` for Mandarin-led bilingual narration; use `--language en` for English-led narration. Set `"subtitle_language": "zh"` in `project.json` to make the choice persistent.
- The script writes `{start,end,text}` cues into `scenes.json`. Times are relative to each scene's `voice_start`, exactly as expected by the player.
- Default maximum is 30 characters per caption phrase, keeping each displayed row short; the player wraps naturally to at most two visible lines. Use a lower value for narrow portrait layouts.
- Protect multi-word exam terminology with `"protected_terms"` in `project.json`, e.g. `["Manufacturing Overhead", "Direct Materials", "Cash Generating Unit"]`.
- If alignment cannot timestamp every token reliably, the script shows the exact TTS part as one conservative caption and records the scene in `fallback_scenes`. It never silently drops spoken words or fabricates word timings.
- Re-run this step whenever the voice audio or narration text changes. Run it before `build_player.py`.
- WhisperX is optional; the visual/player build and unit tests do not require it.

### 5. Generate ducked Lo-Fi BGM (exact same duration)
```bash
# Short videos (<= 12 min): default VBR quality
python3 "$SK/scripts/build_bgm.py" "$P"

# Long FULL videos (> 12 min): keep single-file HTML < 20 MB so in-app preview/download never fails!
# --cl uses libsndfile VARIABLE (VBR with gapless Xing header; native sample rates, zero resampling).
# NEVER use CONSTANT CBR in libsndfile at low bitrates (writes corrupt frames / wrong duration).
python3 "$SK/scripts/build_voice.py" "$P" --cl 0.70   # 24 kHz voice ≈ 41 kbps VBR (from WAVs)
python3 "$SK/scripts/build_bgm.py" "$P" --cl 0.70     # 44.1 kHz Lo-Fi BGM ≈ 34 kbps VBR (from synth)
```
- **File-size gate**: if the packed HTML exceeds **20 MB**, the in-app viewer/download may return `file not found`. Re-encode from lossless WAVs/synth with `--cl 0.70` (25 min ≈ 17.6 MB) and re-run `qa_player.py` (`voiceDur ≈ bgmDur ≈ TOTAL`, zero audio errors).

### 6. Pack single-file HTML
```bash
python3 "$SK/scripts/build_player.py" "$P"
```
Must print `audio_embedded=True` with zero AV-order errors.

### 7. Final QA on real audio, visual check, then present
```bash
python3 "$SK/scripts/qa_player.py" "$P/whiteboard_${ORIENT}.html"
```
Must end with **`QA PASSED ✅`**:
- Every board fills **≥ 82%** (target ~100%) of `.canvas` with zero `OVERFLOW`, `OVERLAP`, `TEXT_SPILL`, `SMALL_FONT`, `TIGHT_GAP`, or `DARK_HEADER`.
- `voice.duration ≈ bgm.duration ≈ TOTAL`; `preservesPitch: True`; default `rate: 1`; live voice–BGM drift `< 0.08 s`; zero JS errors.
- With real embedded audio, browser QA also seeks into the first quiz section, verifies voice/BGM stop at the section boundary with the quiz visible, then answers and confirms playback resumes beyond that boundary. Estimated/silent layout fixtures do not count as real-audio pause/resume verification.
- **Visually open** the densest board screenshot AND one mid-annotation frame (red pen mid-circle / synchronized font-level term emphasis), then call `present_file` on `whiteboard_${ORIENT}.html`.

---

## Included Toolkit
- `assets/player_template.html` — dual-orientation player (`{{ORIENT}}` / `{{ORIENT_JSON}}`), all UI tokens/components, `.fill-col`, `.hl-pen` / `.ul-svg` / `.circ-svg` with pen-following animation, eraser, `.live-hl` tracking, chips, segbar, CC/BGM/speed/fullscreen (`F`) controls, `preservesPitch`, `window.__seek(t)` & `window.__seekTo(t, keep)`.
- `assets/silence_1s.mp3` — placeholder for pre-TTS layout previews.
- `scripts/board_helpers.py` — `weight`, `text_weight`, `estimate_seconds`, `bi`, `ii`, `BoardScript` (`el`, `hl`, `ul`, `circle`, `path`, `svg_path`, `scene`, `validate_all`).
- `scripts/build_voice.py` — native-sample-rate WAV assembly + RMS normalization + real/estimated `timeline.json`.
- `scripts/align_subtitles.py` — optional WhisperX forced alignment of exact TTS text to word/phrase timestamps; writes verbatim `{start,end,text}` cues.
- `scripts/build_bgm.py` — memory-safe streamed 74 BPM Lo-Fi BGM with 20 Hz sidechain ducking.
- `scripts/build_player.py` — enforces orientation + AV order, computes cue times, derives top groups, embeds base64 audio → `whiteboard_{orientation}.html`.
- Fullscreen uses the browser Fullscreen API; embedded viewers must grant `allow="fullscreen" allowfullscreen` on their iframe. If blocked, the player displays a clear notice. Open the standalone HTML in a browser tab or use F11 for true browser fullscreen.
- `scripts/qa_player.py` — orientation-aware headless Chromium QA (fill, overflow, overlap, text spill, font floor, gap floor, dark-header luminance, audio/pitch/drift) + exact-stage screenshots.
- `examples/quick_demo/` — working 3-board **portrait** QUICK-mode reference (real audio, red circles/underlines and synchronized font-level emphasis, passes full QA).
- `examples/landscape_demo/` — working 3-board **landscape 16:9** reference of the same content (passes full QA).


---

## Intelligent Visual Learning Upgrade (v2)

**Primary goal: help learners understand a new concept quickly, revise it efficiently, and recall the correct English academic wording in examinations.** Do not optimize for animation quantity or text density.

Before authoring any board, follow `references/visual-teaching-methodology.md`. This is mandatory and takes priority over decorative board patterns.

### Teaching rules
1. **Concept before content volume**: identify the core idea, why it matters, its essential parts/relationship, one practical situation, and the exam takeaway. Explain in the simplest accurate way.
2. **English-first screen + Mandarin-first narration**: all academic titles, definitions, labels, formulae, and quiz options use English. Add concise Chinese glosses in parentheses after selected key terms, e.g. `Manufacturing Overhead（制造间接费用）`. Spoken narration must be primarily Mandarin Chinese, naturally incorporating important English exam terminology. Do not read a full English explanation and then repeat it in Chinese.
3. **FULL mode overview**: begin with an overall mind map, then teach each branch in a separate coherent section. Return to the map during the final recap.
4. **Visual intelligence**: choose a visual based on the concept (illustrated scene, process flow, decision tree, chart, timeline, formula diagram, hierarchy, or comparison). Do not force every scene into cards or mind maps.
5. **Practical grounding**: when a concept is abstract, show a simple business situation first, then map visible objects/actions to the correct academic terminology. Label invented figures as illustrative.
6. **Section checkpoints**: add an interactive A–D question after each major section when supported by the player. Shuffle options per attempt while preserving answer correctness; reveal an explanation after selection. If interaction is not implemented, use an honest pause-and-think card, not fake controls.
7. **Uncluttered boards**: one learning objective and one dominant visual focus per board. Remove repeated text, unnecessary jargon, and decorative motion that competes with the concept.

### Subtitle and player requirements
- **All subtitles must be horizontally centered** (`text-align:center`) in the subtitle safe area in both portrait and landscape. Center the subtitle container and each caption line; never left-align captions. Keep the existing safe-area separation and exact speech synchronization.
- Subtitles must reproduce the narration exactly, including any English technical terms spoken within Mandarin explanation. The board remains English-first; subtitles follow the actual voice.
- For new projects, use timestamped cues with `start`, `end`, and `text` (verbatim spoken phrase). Do not place a translated duplicate under exact-speech captions. Existing `en`/`zh` cue pairs remain backward-compatible.
- Use word/phrase-level timestamps from TTS or forced alignment against the final audio. Do not rely on uniform character-weight timing for subtitle display.
- Break captions at natural phrase boundaries. Keep technical terms intact and use a configurable per-line character limit; normally one short phrase across no more than two lines.
- Increase subtitle type responsively and allocate a dedicated safe area that never covers the title, key diagram, formula, active annotation, or controls.
- Fullscreen must use the browser Fullscreen API on the largest appropriate player container, then recalculate the stage scale on `fullscreenchange`, resize, and orientation changes. If embedded in an iframe, document and handle the host's fullscreen permission requirement; do not claim CSS can bypass browser or iframe restrictions.
- Preserve playback position, audio continuity, subtitle state, and scene state when entering or leaving fullscreen.

### Source and exam fidelity
- Never display PDF page numbers, page references, source labels, citations, “PDF content”, “based on the notes”, or any source-origin footer on the teaching board or player. Source material is for internal accuracy only.
- Source material remains authoritative. Distinguish source facts, clarifications, and illustrative examples.
- Never invent syllabus rules, statutory percentages, formulae, or official values.
- Keep exact English exam terminology visible even when the narration explains it in Chinese.
- **Never mention the source or how the lesson was prepared in the spoken narration or subtitles.** Do not say “according to the PDF”, “based on the provided document”, “in these notes”, or similar source-referencing phrases. Teach directly as a lecturer; source material is for accuracy only and must never become part of the lesson dialogue.
- End each section with a concise exam-focused takeaway.

### 6A. Interactive section-end quizzes

For each major section, add one short English-first A–D application question using `visual_quiz`. Keep the card at the end of the section's narration and do not add quiz speech to the TTS transcript.

```python
visual_quiz(
    bs, "s1", "final spoken anchor phrase",
    "Which cost is an indirect production cost?",
    [
        {"id": "a", "text": "Flour used in one loaf"},
        {"id": "b", "text": "Factory electricity"},
        {"id": "c", "text": "Direct labour"},
        {"id": "d", "text": "Packaging traced to one order"},
    ],
    "b",
    "Factory electricity supports production generally and is shared across products."
)
```

- Exactly four options; every option has a stable, unique `id`. The `correct` field stores that ID, never the visible letter.
- The player randomizes option order on load and retry, then assigns A/B/C/D to the new positions. Correctness remains attached to the stable ID.
- After selection, disable all options, highlight the correct answer, show concise reasoning, and offer Retry / Continue.
- For scenes with quiz data, playback pauses at the section boundary until the learner answers and chooses Continue. The final section's Continue opens the lesson end card.
- Add `"quiz": { ... }` to the matching scene definition and render a matching `visual_quiz(...)` card in its board. `build_player.py` validates that configured quiz scenes have a corresponding card.
- Keep questions focused on one concept or a short business scenario. Do not use a trick question or ambiguous distractors. If a lesson has no appropriate checkpoint for a minor subsection, use one at the end of the major section instead.


## Latest user-critical teaching and visual rules (highest priority)

These rules override any older conflicting examples or styling notes in this skill:

1. **Every academic visual must be bilingual.** Every mind-map node, branch, flowchart step, decision label, comparison row/cell, chart category, diagram label, formula label and key concept must show its English wording plus its Chinese meaning. For short Chinese meanings, place them beside the English in parentheses, e.g. `Capital Allowance（资本津贴）`. For longer Chinese meanings, put the Chinese translation on a separate line immediately below the English. Never leave a mind map or diagram English-only.
2. **Keep the English exam term intact.** Do not replace English with Chinese. English first, Chinese directly beside it or directly below it. Apply this consistently to all visual helpers and hand-authored HTML/SVG.
3. **Subtitle alignment is always centered.** All live narration subtitles must be horizontally centered in portrait and landscape. Center the text itself, not merely the subtitle box. Preserve exact spoken wording and audio timestamps.
4. **No source/page references in the student-facing video.** Do not show PDF page numbers, source-page labels, citations, file names, source footers, “PDF content”, or statements about where the material came from. Never say these things in narration either.
5. **Teach the concept clearly before calculations.** Explain what situation/problem the concept describes, what the concept means, and how the parts relate. Use a simple source-supported example or the original worked question to make the idea concrete. Avoid jumping between definitions, formulas and results without a clear sequence.
6. **Working must be step-by-step and animated.** Present one step at a time in the exact calculation order. Reveal each figure only when it is explained; identify what the number represents, where it comes from in the question, why it is used, the operation being performed, and what the intermediate/final result means. Do not dump the whole calculation at once or show unexplained numbers. Use a clear visual/graphic alongside the working when it helps explain the relationship. Do not invent figures or examples absent from the supplied material.
7. **Preserve the complete original question.** When teaching a worked question, reproduce the entire question exactly as supplied, including all wording, assumptions, figures, subparts and requirements. Do not shorten, paraphrase, omit details, or replace it with a newly invented scenario. Then solve it in clearly numbered steps. If a question is too dense for one board, split it across boards without changing or omitting its text.
8. **Remove yellow highlighting.** Do not use yellow highlight swipes, marker backgrounds or yellow live-block backgrounds. Keep `bs.hl` as synchronized font-level emphasis (bold, restrained colour and underline), not a background effect. Retain selective red circles/underlines where useful; do not decorate every term.
9. **Restore the first-version strengths instead of continually redesigning.** Before changing implementation, compare V2 with the original first-version implementation and its history (use the V2 branch's Git history and compare against `main` read-only if that is where the first version lives). Identify features the user intentionally established in V1 and which V2 lost or weakened. Restore those features selectively without changing `main`, breaking V2 improvements, or inventing a new design system. Report the comparison and any restored features.
10. **Optimize for fast understanding.** The goal is for students to quickly understand the concept and then recognise/use the English exam terminology. Do not add process commentary, source explanations, or decorative complexity that distracts from learning.
