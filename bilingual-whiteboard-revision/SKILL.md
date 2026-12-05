---
name: bilingual-whiteboard-revision
description: Build a self-contained 9:16 vertical "teacher writing on a whiteboard" revision animation (single offline HTML first, MP4 only after approval) with synchronized bilingual English-first + Chinese voiceover, sequential block reveals, live yellow tracking, and ducked Lo-Fi BGM. Supports QUICK mode (3–5 min rapid comprehension at natural 1.0x pace) and FULL mode (complete multi-board walkthrough). Use whenever a user provides lecture notes, exam guides, or revision templates and wants a whiteboard explainer video/animation, bilingual revision player, or synchronized audio-visual study cards.
---

# Bilingual Whiteboard Revision (9:16 HTML + Voiceover + Lo-Fi BGM)

Turn lecture notes into a phone-ready **540×960 whiteboard animation** where blocks appear **in the exact order they are narrated**, English key terms lead visually and verbally, Chinese supports right after, and the narrator stays at **native 1.0x original pitch** (never sped up or chipmunk-shifted to fit a time limit).

## Read These References Before Building
1. **`references/ui-design-system.md`** — **Mandatory UI spec**: exact pixel zones (canvas `y=132..786`), font stack, every font size/weight, what to bold, color tokens, dark-header contrast law, `.hl-static` vs `.live-hl` highlighting, card/table recipes and column-width math, player chrome, and pop/write/draw + marker pen choreography. Do not invent a different visual style.
2. **`references/authoring-and-sync.md`** — **Mandatory pacing & sync spec**: QUICK-mode character-weight budgets (calibrated `4.73 weight-units/s`), AV-order enforcement, bilingual phrasing, TTS chunking & filter-safe wording, and the native-sample-rate / `preservesPitch` rules.

---

## Step 0 — Pick the Mode & Confirm Scope

| Mode | When to use | Boards | Speech / board | Total script weight |
|---|---|---|---|---|
| **`quick`** | User wants a **3–5 minute** fast-understanding review | **8–10** | **18–35 s** (warn > 42 s) | **820 / 1,100 / 1,390 units** for **3 / 4 / 5 min** |
| **`full`** | User wants **every item & calculation explained** | **As many as needed** (split dense topics into `a/b`, separate `Format A–D`) | **45–150 s** | Unlimited; governed by legibility (canvas bottom ≤ 786px) |

- Stick **strictly** to the user's syllabus/notes; never invent off-syllabus theory. If numeric templates contain `XXX,XXX` blanks, use clean reconciling illustrative integers and say so.
- Ask 2–4 short questions only if scope, duration/mode, or deliverable preference is genuinely unspecified.
- **Deliverable order**: present the single self-contained **HTML player** first. Export MP4 (1080×1920 H.264 + AAC via `imageio-ffmpeg`) or a mixed audio MP3 **only after the user confirms**.

---

## Non-Negotiable Rules (Hard Gates)

1. **Original voice, no pitch/speed distortion**:
   - Read every TTS WAV's real sample rate (often **24,000 Hz**). **Never** treat 24 kHz samples as 44.1 kHz.
   - Keep voice assembly and MP3 encoding at native sample rate with **zero resampling**; apply only linear RMS gain + edge-silence trim.
   - Default `playbackRate = 1`; `preservesPitch = true` (+ `moz` / `webkit`) on both `<audio>` elements so `1x → 1.1x → 1.25x → 1.5x` changes tempo only.
2. **Visual reveal order == narration order**:
   - Author the board DOM first, then narrate it top-to-bottom, left-to-right.
   - Every `.anim` block uses a verbatim anchor phrase from `tts`. `build_player.py` runs `BoardScript.validate_all()` and **fails the build** if any DOM anchor is out of spoken order; never bypass this check.
   - Row-by-row comparisons use `.bi-table` rows, not whole-column dumps.
3. **English first, Chinese second**:
   - On screen: `bi(en, zh)` stacks bold English over muted grey Chinese; `ii(en, zh)` places grey Chinese inline after English in tight calculation-table cells.
   - In narration: say each key term in **English first, then Chinese**. In FULL mode, speak through **everything** on the board; in QUICK mode, keep Chinese to one crisp line per block.
4. **UI & legibility**:
   - Use `assets/player_template.html` CSS as-is plus small per-scene sizing tweaks in `extra.css`.
   - Canvas content must end **≤ y 786px** (above `#subbox`), stay within `x ≤ 534px`, table column widths ≤ 470px, and dark `#1E2430` headers must use `#FFFFFF` EN / `#CBD5E1` ZH text.
   - Inline everything (CSS, JS, SVG, base64 MP3s); no CDN fonts/scripts/images (sandboxed preview has no network).
5. **TTS quota & filter discipline**:
   - Audition with `add_voice` once; use only the user-selected `voice_id`.
   - Split `parts` at sentence boundaries (~400–700 chars) with `"".join(parts) == tts`.
   - Max **10 TTS calls/turn** (failures count): plan ≤ 8–9 calls/turn. Neutralize metaphorical Chinese verbs (`削减/损耗/放弃/将组织划分为/全生命周期`) if filtered, keeping English technical terms intact. If quota exhausts mid-way, stop and ask the user to reply "继续".

---

## Project Layout (Copy `examples/quick_demo/` as Starter)

```
my_revision/
├── project.json      # title, course_code, course_sub, voice_tag, mode ("quick"|"full"), overlay & end_card copy
├── scenes.json       # [{id, chip, pill, group, hot?, head_en, head_zh, head_anchor?, tts, parts, cues:[[phrase,en,zh],...]}]
├── build_boards.py   # uses board_helpers.BoardScript / bi / ii to emit boards.html
├── extra.css         # optional scene-specific font/padding/grid-width tweaks
├── boards.html       # generated by build_boards.py
├── timeline.json     # generated by build_voice.py
└── audio/
    ├── final_{id}.wav  OR  final_{id}_p1.wav, final_{id}_p2.wav, ...
    ├── voice.mp3       # generated by build_voice.py
    └── bgm.mp3         # generated by build_bgm.py
```

---

## 7-Step Build Pipeline

Let `SK` be this skill's directory and `P` the project directory.

### 1. Author `project.json` + `scenes.json`
- Set `"mode": "quick"` (enforces `quick_max_sec`, default 305 s) or `"full"`.
- Write `tts` + `parts` within the mode's weight budget (`board_helpers.text_weight`).

### 2. Pre-TTS budget & layout pass (zero TTS quota)
```bash
python3 "$SK/scripts/build_voice.py" "$P" --estimate
# Edit $P/build_boards.py (import from "$SK/scripts/board_helpers.py"), then:
python3 "$P/build_boards.py"
python3 "$SK/scripts/build_player.py" "$P"
python3 "$SK/scripts/qa_player.py" "$P/whiteboard_revision.html"
```
- For `quick`: trim/split until estimated `TOTAL` is **180–300 s** and every board is **≤ 165 weight units (~35 s)**.
- Inspect `qa_shots/*.png` and fix every overflow/contrast warning **before** spending TTS calls.

### 3. Generate TTS clips with the chosen voice
Call `generate_speech` for each `parts[k]` → `$P/audio/final_{id}_p{k+1}.wav` (or whole short scene → `final_{id}.wav`).

### 4. Assemble original-voice master + true timeline
```bash
python3 "$SK/scripts/build_voice.py" "$P"
python3 "$P/build_boards.py"     # regenerate so frac/at use REAL part_durs if your script reads timeline.json
```
Must print `complete=True`. Verify `TOTAL` (and for `quick`, ≤ 305 s).

### 5. Generate ducked Lo-Fi BGM (exact same duration)
```bash
python3 "$SK/scripts/build_bgm.py" "$P"
```

### 6. Pack single-file HTML
```bash
python3 "$SK/scripts/build_player.py" "$P"
```
Must print `audio_embedded=True` with zero AV-order errors.

### 7. Final QA on real audio, then present
```bash
python3 "$SK/scripts/qa_player.py" "$P/whiteboard_revision.html"
```
Must end with **`QA PASSED ✅`**:
- Zero JS/audio errors; `voice.duration ≈ bgm.duration ≈ TOTAL`; `preservesPitch: True`; `rate: 1`.
- All boards `maxB <= 786`, no table/title clipping, no dark text on dark headers.
- Live playback unpaused with voice–BGM drift `< 0.08 s`.
- Visually open at least the densest table screenshots from `qa_shots/`, then call `present_file` on the HTML.

---

## Included Toolkit
- `assets/player_template.html` — complete 9:16 player (all UI tokens/components, marker pen, eraser, `.live-hl` tracking, chips, segbar, CC/BGM/speed controls, `preservesPitch`, `window.__seek(t)` & `window.__seekTo(t, keep)`).
- `assets/silence_1s.mp3` — placeholder for pre-TTS layout previews.
- `scripts/board_helpers.py` — `weight`, `text_weight`, `estimate_seconds`, `bi`, `ii`, `BoardScript` (`el`, `path`, `svg_path`, `scene`, `validate_all`).
- `scripts/build_voice.py` — native-sample-rate WAV assembly + RMS normalization + real/estimated `timeline.json`.
- `scripts/build_bgm.py` — memory-safe streamed 74 BPM Lo-Fi BGM with 20 Hz sidechain ducking.
- `scripts/build_player.py` — validates AV order, computes cue times, derives top groups, embeds base64 audio → one offline HTML.
- `scripts/qa_player.py` — headless Chromium layout/contrast/audio/sync QA + per-board screenshots.
- `examples/quick_demo/` — working 3-board QUICK-mode reference project (real audio, passes full QA).
