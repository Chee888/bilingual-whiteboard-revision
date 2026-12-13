# Authoring, Pacing & Audio-Visual Sync Guide

How to write scripts and boards so the lesson **never sounds rushed**, **keeps the original voice pitch**, **fills the board cleanly in either orientation**, and **reveals visuals & pen annotations in the exact order they are spoken**.

---

## 0. Ask Orientation First, Then Choose Mode

**Before building any project, call `ask_user` first** to confirm:
1. **Orientation**: `landscape` (**横版 16:9 PPT 全屏 · 1280×720**) vs `portrait` (**直版 9:16 手机全屏 · 540×960**). Never silently assume portrait. Write the choice into `project.json` → `"orientation"`.
2. **Mode**: Quick (3–5 min) vs Full, plus the source notes/syllabus and voice audition choice.

### One Topic / One Section per Board (applies to BOTH orientations)
- **Never cram 2 independent topics/sections onto one board** to save slides. 6 syllabus items → at least 6 boards; multi-step exam calculations (`Format A` Step 1 + Step 2, `TCO` + `CPA`, `COQ` 4 categories) → split into `(1/2)`, `(2/2)` boards.
- **Landscape height budget**: `.canvas` is **470px tall** (1200px wide). A single-line `def-bar` + single-line `takeaway` + 6-row `calc-table` + 2-line table header fits comfortably at ~100% fill. Two 2-line banners + 12 table rows **overflows** in landscape → split by step instead.
- **Portrait height budget**: `.canvas` is **674px tall** (500px wide). Two 1-line rule cards + ~12 table rows + 2-line takeaway fits at 100% fill; concept boards should use 3–4 rich 3-layer cards (see `references/ui-design-system.md`).
- The `.fill-col` wrapper grows blocks to fill spare height but **never shrinks rows below natural content height**. Overflow is never solved by shrinking fonts — split the board.

### Seamless Multi-Slide Splitting Over One Continuous Voice Track
When one narration segment covers two dense sub-topics (e.g. `Format A` rules + Step 1, then Step 2 + VE), split it into two `<section class="scene">` slides **without cutting or re-encoding `voice.mp3`**:
1. Pick a verbatim sentence boundary `marker` at char index `c` in `tts`; compute `sec(c)` with `BoardScript._locate` logic (using real `part_durs` + intra-part weight interpolation).
2. **Part A**: `tts[:c]`, `start = orig.start`, `voice_start = orig.voice_start`, `end = orig.voice_start + sec(c)`, `dur = end - voice_start`.
3. **Part B** (`"seamless": true`): `tts[c:]`, `start = voice_start = orig.voice_start + sec(c)`, `end = orig.end`, `dur = end - voice_start`. Slice `parts` / `part_durs` proportionally so `"".join(parts) == tts` holds on both halves.
4. On `seamless` slides the player **skips the 0.30s eraser sweep** and switches sections at `start` while `voice.mp3` + `bgm.mp3` keep playing uninterrupted. Give Part B's first block `off = -0.08` so it pops in immediately as the slide appears.
5. **Column-pass narration trap**: if the speaker reads *all Current values* then *all Revised values*, use **side-by-side Left (Current) → Right (Revised) tables** rather than nesting Revised anchors inside early rows (which would violate DOM-order validation).

---

## 1. Choose the Mode First

| | **QUICK Mode (3–5 min)** | **FULL Mode (12–25+ min)** |
|---|---|---|
| Goal | Rapid conceptual understanding + exam skeleton before class/test | Complete walkthrough of every board item & calculation table |
| `project.json` → `"mode"` | `"quick"` | `"full"` |
| Boards | **8–10 boards** | **As many as needed** (split every dense topic: `Q1a/Q1b`, `Q3a/Q3b`, `Format A–D`) |
| Speech per board | **18–35 s** (hard warn > 42 s) | **45–150 s** (split into TTS chunks of ≤ 700 chars) |
| Animated blocks / board | **4–6 blocks** | **6–14 blocks** (tables reveal section-by-section or row-group by row-group) |
| Depth rule | English key term + **one-line** Chinese essence + 1 case number + 1 matched KPI/tool. Cut secondary history/background. | Speak through **everything** shown on screen top-to-bottom, left-to-right; Chinese may be briefer than English terms, but nothing on screen is skipped. |
| Default speed | **1.0x original voice** | **1.0x original voice** (user may manually switch to 1.1x/1.25x/1.5x; pitch locked) |

---

## 2. QUICK Mode Pacing Budget (Why v1 Felt Too Fast & How to Prevent It)

Never fit a 3–5 minute video by speeding up audio or cramming 90 seconds of speech onto one board. Fit it by **budgeting script weight before calling TTS**.

### Character-weight formula (implemented in `board_helpers.weight`)
- CJK ideograph (`一`–`鿿`): **1.00**
- CJK punctuation (`，。；：！？、`): **0.95** (models natural comma/full-stop pauses)
- Latin/digit alphanumeric char: **0.42**
- Whitespace: **0.10** · Other symbols: **0.15**

**Calibrated native 1.0x pace = `4.73 weight-units / second`** (measured across 7,183 weight units / 1,518 s of real 24 kHz TTS audio; pre-TTS estimates land within ±7% of real durations).

### Total script budgets (9 boards, ~0.7 s pre/post roll per board ≈ 6.3 s overhead)

| Target total length | Speech seconds | **Total script weight budget** | Avg weight / board (9 boards) | Rough equivalent / board |
|---|---:|---:|---:|---|
| **3:00** | ~174 s | **≤ 820 units** | **~90 units** | ~55–70 Chinese chars + 2–3 spoken English terms |
| **4:00** (sweet spot) | ~234 s | **≤ 1,100 units** | **~122 units** | ~80–105 Chinese chars + 3–4 spoken English terms |
| **5:00** (hard max) | ~294 s | **≤ 1,390 units** | **~154 units** | ~110–140 Chinese chars + 4–5 spoken English terms |

If using **8 boards** instead of 9, add ~12% per board. If **10 boards**, subtract ~10% per board.
**Per-board ceiling in Quick mode: ≤ 165 weight units (~35 s speech).** If a board exceeds 165 units, either split it into `a`/`b` boards (and drop a lower-priority board elsewhere) or tighten the Chinese explanation.

### Pre-TTS budget check (zero TTS quota spent)
```bash
python3 scripts/build_voice.py /path/to/project --estimate
```
Read the printed `TOTAL = ...` and per-board `speech=` / `weight=` lines. Trim until `TOTAL` sits inside **180–300 s** before generating a single TTS clip.

---

## 3. Audio-Visual Order Law (Visual Reveal Order == Speech Order)

The #1 sync rule: **the student must never hear about block C while block B is still invisible or block A pops late.**

### Authoring workflow
1. **Design the board's DOM top-to-bottom, left-to-right first** (4–6 blocks in Quick mode):
   `Block 1 (definition)` → `Block 2` → `Block 3` → `Block 4` → `Takeaway`.
2. **Write the narration as a literal walkthrough of that DOM order.** Each block gets a short **anchor phrase** (2–6 words) that appears **verbatim** in `tts` at the exact moment you start talking about that block.
3. Pass that anchor to `bs.el(..., sid, "Anchor Phrase", track=True)`. The helper computes `data-frac` / `data-off` from the real audio chunk durations and stamps `data-anchor` on the element.
4. **Automatic build-time enforcement**: `bs.validate_all(boards_html)` (called automatically by `build_player.py`) scans every `data-anchor` in DOM order and:
   - Raises `AV ORDER VIOLATION` if any anchor's character index in `tts` is earlier than a previous element's anchor.
   - Raises `anchor phrase not found verbatim in tts` if an anchor was paraphrased.
   - Warns if two consecutive blocks start `< 0.9 s` apart (so pop animations don't pile up).

### Two-column comparison rule
- If the voice compares **dimension by dimension** ("Competitive basis: CL is X, Diff is Y; Next, why controls fail…"), use a **3-column `.bi-table`** (`Dimension | Cost Leadership | Differentiation`) and reveal **one row at a time**.
- Do **not** reveal the entire left column then the entire right column unless the voice also explains the entire left strategy first and the entire right strategy second.

### Timing offsets
- Default `off=-0.25` seconds: block begins its 0.35 s pop just as the anchor phrase starts.
- The title underline (`bs.scene(...)`) draws automatically at scene start (`off=-0.35`).
- Leave enough time for each animated block to appear and be understood. Use clean pop/reveal motion; do not add yellow highlight effects.

### Synchronized Text Emphasis & Pen Annotation Anchoring Law (`bs.hl` / `bs.ul` / `bs.circle`)
Nested annotations carry their own `data-anchor` and are scanned in DOM order by `validate_all()` too:
1. **Parent anchor ≤ first child anchor**: a block's `phrase` must appear in `tts` at or before every nested `bs.hl` text-emphasis, `bs.ul` underline or `bs.circle` annotation anchor. If a block pops late while its inner highlight anchors early, the build fails with `AV ORDER VIOLATION`.
2. **Same-phrase nesting**: if you annotate a term inside the very phrase that opens the block (e.g. `bs.hl(sid, "Interactive Control Systems", ...)` inside a block anchored to `"Interactive Control Systems"`), give the **block** `off=-0.25` and the `bs.hl` emphasis `off=+0.12` so the text block appears first and the term emphasis follows ~0.12 s later.
3. **Inside a table row**: anchor the row to its first spoken words (`"Life-Cycle Cost Gap"`), then anchor the circled number to the exact spoken number later in the sentence (`"成本缺口是六万"` → `60,000`, `off=-0.20`). Left-to-right cell order in the DOM must match the order you speak the numbers. Never speak the rightmost revised column first and then anchor the leftmost initial column afterwards unless you reverse the DOM order.
4. **Bottom `.takeaway` anchor**: must come from a phrase **at or after the LAST card/table anchor** in `tts`. Do NOT anchor a bottom takeaway to an earlier term (e.g. `"Value Engineering"` mentioned mid-table) if later rows/cells are anchored after it — anchor it to the closing clause (e.g. `"close the gap"`).

---

## 4. Mandarin-Led Voice-over + English Exam Terminology

- **Voice-over must be primarily natural Mandarin Chinese.** Teach as a Chinese-speaking university lecturer: explain the meaning, reasoning, process and calculations in Chinese, while naturally inserting important English academic terms exactly as written in the source.
- Do not narrate a full English paragraph and then repeat it in Chinese. Do not alternate between long English and Chinese passages. Chinese is the main spoken language; English is retained for key technical terms, formula names, classifications, abbreviations and examination keywords.
- **Term introduction**: introduce the English term naturally within a Chinese explanation, with a Chinese meaning where useful.
  - Good pattern: `首先，我们来了解 Target Cost（目标成本）。它指的是……` (complete the explanation only with source-supported content).
  - Good pattern: `接下来，我们看 Target Selling Price 和 Target Profit，这两个术语在接下来的计算中非常重要。` (use only terms actually present in the lesson source).
- Keep English technical terms in their original spelling and pronounce them clearly within the Mandarin sentence. Do not translate away or replace important English examination terminology.
- **No source references in narration or subtitles:** never say “according to the PDF”, “based on the provided document”, “in these notes”, “the source says”, or otherwise tell students where the lesson content came from. Speak directly as if teaching the subject in class. The source is for content accuracy only, never part of the spoken lesson.
- **Acronyms**: spell letters with spaces in TTS text so the synthesizer reads letters, not words: `K P I`, `S M A`, `L C C`, `C O Q`, `T C O`, `S P I`, `R O S`. (`generate_speech` reads spaced capitals cleanly.)
- **Percentages in Chinese**: write `百分之六十`, never `趴`.
- **Numbers**: write Chinese numerals or clear units (`一百万令吉`, `二十万`, `RM` → `令吉`) rather than ambiguous digit strings where possible.

---

## 5. TTS Generation Without Quota Burn or Filter False Positives

1. **Audition once**: call `add_voice` (use `language:"zh"` for natural Mandarin prosody on Mandarin-led mixed EN/ZH text) and let the user pick. Reuse that `voice_id` for every clip.
2. **Pre-split `parts` at sentence boundaries into ~400–700 characters** (≤ 730 chars; hard tool limit 1,500 chars). Store in `scenes.json`:
   - `"tts"`: full board string
   - `"parts"`: list of substrings such that **`"".join(parts) == tts` exactly** (do not insert/remove characters when joining, or cue indices drift).
3. **Long combined paragraphs (>850 chars) have a much higher false-positive content-filter rate.** Generating per-part both avoids that and isolates any single flagged sentence.
4. **Neutralize metaphorically violent Chinese verbs while keeping English technical terms exact**:
   - `砍原料 / 砍掉客户` → `削减原料 / 放弃客户` (keep `blindly dropping customers`)
   - `侵蚀价值` → `损耗价值` · `被…抢走` → `流向 / 转向` · `威胁下架` → `考虑将产品下架`
   - `摇篮到坟墓` → `全生命周期` (keep `cradle to grave`) · `把组织拆成` → `将组织划分为`
   - `死卡…扼杀创新` → `严格限制…限制创新` · `吃掉九万五` → `耗用九万五`
5. **Quota discipline**: max **10 `generate_speech` calls per turn** (aborted and filtered calls count). Plan **≤ 8–9 calls per turn**, leaving 1–2 spare calls to re-split and retry a single filtered chunk. If quota runs out, stop cleanly and ask the user to reply "继续" — never substitute a different voice or skip narration.

---

## 6. Original-Voice Audio Pipeline (NO Pitch Shift, NO Chipmunk Effect)

### The bug this skill permanently prevents
TTS WAVs are commonly **24,000 Hz**, while a hardcoded `sr = 44100` treats each sample array as 44.1 kHz. That plays the voice **1.8375× too fast and ~10.5 semitones higher** (chipmunk / 变声) and cuts displayed duration by 45.6%.

### Mandatory rules (enforced by `build_voice.py`, `build_bgm.py`, and the player)
1. **Read real sample rate per WAV** (`sf.read` / `sf.info`). Assert all clips share one native rate. Never assume 44,100 Hz.
2. **Zero resampling on voice**: assemble silence-trimmed float32 chunks, apply **linear RMS gain only** (−18.5 dBFS target, gain capped at 3.0×, peak ≤ 0.94), and encode `audio/voice.mp3` directly at the **native sample rate** (MP3 supports 24,000 Hz). Linear gain changes loudness only — never pitch or formants.
3. **Timeline in true seconds**: `part_durs = len(samples) / native_sr`; `voice_start = start + 0.35`; inter-chunk gap `0.22 s`; post-roll `0.35 s`.
4. **BGM sample-count conversion**: BGM runs at 44,100 Hz, so its total sample count must be `NB = round(voice_frames * 44100 / voice_sr)`, **not** `voice_frames`. Generate in 10 s float32 chunks (<150 MB RAM) with a 20 Hz sidechain envelope from `voice.mp3` (gain `0.95` in pauses → `0.29` under speech) and 0.8 s / 2.5 s fades.
5. **Browser pitch lock**: both `<audio>` elements set `preservesPitch = true`, `mozPreservesPitch = true`, `webkitPreservesPitch = true`, and default `playbackRate = 1`.
6. **Proof in QA**: `qa_player.py` asserts `|voice.duration - TOTAL| < 0.2 s`, `|bgm.duration - voice.duration| < 0.2 s`, `preservesPitch === true`, default rate `1`, seek error `< 0.1 s`, and live voice–BGM drift `< 0.08 s`.


---

## 8. Concept-driven visual authoring (v2)

Do not default to a stack of text cards. Select the visual based on the concept:
- Big-picture topic structure → `visual_mind_map`
- Ordered process / accounting cycle → `visual_flow`
- Conditional test / decision rule → `visual_decision`
- Two-sided distinction → `visual_compare`
- Percentages / composition → `visual_bars`
- Concrete business situation → `visual_scenario`

Every helper returns a single anchored animated block. The anchor must be a verbatim phrase in the scene's `tts`; arrange helper calls in narration order so `validate_all()` continues to enforce the reveal sequence. Keep one dominant visual focus per board. The full API, argument examples, and density rules are in `references/visual-teaching-methodology.md` §13.

**Important:** these helpers create editable HTML diagrams; they do not decide whether the academic content is correct. The author must check the visual against the source. Values supplied to `visual_bars` must be source-grounded or explicitly labeled illustrative.


## 9. Exact spoken subtitle alignment (v2)

For new real-audio lessons, do not hand-estimate cue times from character counts.

1. Assemble the final voice and real timeline with `build_voice.py`.
2. Install optional WhisperX once: `pip install whisperx`.
3. Run forced alignment before packing HTML:
   `python scripts/align_subtitles.py PROJECT_DIR --language zh --device cpu --max-chars 30`
4. Use `--language zh` for Mandarin-led narration with embedded English technical terms, and `--language en` only when the user explicitly requests English-led narration. The script can also read `subtitle_language` from `project.json`.
5. The script aligns each exact `parts[k]` transcript against its corresponding audio slice using the real `timeline.voice_start`, `part_durs`, and `part_gap`. It writes `{start, end, text}` cues to `scenes.json`; times are relative to scene speech start.
6. Add project-specific academic terms to `project.json` → `protected_terms` so multi-word terms remain intact when captions are grouped.
7. If even one word in an aligned part lacks a usable timestamp, the script falls back to one exact full-part caption rather than omitting words or guessing timings. Check the printed `fallback_scenes` report and manually review those scenes.
8. Re-run alignment whenever narration or audio is regenerated. Then run `build_player.py` and the normal browser QA.

WhisperX is optional and is not needed for estimated-layout builds, semantic visual tests, or the HTML player itself.

## 10. Interactive quiz authoring and player flow

- Import `visual_quiz` from `board_helpers` and append it to the relevant `bs.scene(...)` body after the teaching visual.
- Put quiz content in the corresponding scene JSON under `quiz`; this marks the scene as a playback checkpoint. The `anchor` passed to `visual_quiz` must appear verbatim near the end of that scene's TTS.
- Schema: `{"question":"...","options":[{"id":"a","text":"..."},{"id":"b","text":"..."},{"id":"c","text":"..."},{"id":"d","text":"..."}],"correct":"b","explanation":"..."}` plus `anchor` as the final narration phrase to reveal the card.
- Use stable answer IDs, not answer letters. The runtime shuffles the four option elements and reassigns A–D for each fresh attempt; the correct answer is still identified by ID.
- The learner selects one answer, receives immediate correctness feedback and an explanation, then chooses Retry or Continue. The section audio pauses at its boundary until Continue; the last quiz opens the lesson end card.
- `build_player.py` checks every scene marked with `quiz` has a matching rendered quiz card. Browser QA checks four options, feedback, retry and Continue visibility.


## 10. User-required bilingual labels, subtitle centering and worked-question sequence

### Bilingual labels everywhere
Every visible academic label must include both languages: all mind-map nodes and branches, flowchart/process steps, YES/NO decision branches, comparison headings and cells, chart categories, diagram annotations, formula names and calculation labels. English must remain intact for exams. Put short Chinese meanings in parentheses on the same line; for longer meanings, put Chinese on the next line immediately below the English. This is mandatory for every visual, not optional glossing of selected terms.

### Centered subtitles
All subtitle text must be horizontally centered in the safe area for both portrait and landscape. Apply `text-align:center` to the caption text/lines as well as centering the subtitle container. Keep captions synchronized to exact speech and within the dedicated safe zone. Add browser QA assertions for computed text alignment in both orientations.

### Explain before calculating
Use this teaching order:
1. Describe the situation in plain Mandarin and identify the problem being solved.
2. Explain the core concept and what each important English term means.
3. Show a simple source-supported visual/graphic that makes the relationship concrete.
4. Display the complete original question exactly as provided, without shortening, paraphrasing or omitting any wording, figures, assumptions, subparts or requirements.
5. Solve it step by step. Reveal only the current step and its figures; explain where each number comes from, what it represents, why it is used, and what the operation produces.
6. State what the final answer means in the context of the question.

Never jump straight into a formula or unexplained “10%”/other rate. Explain what the rate refers to and how it is applied using only information supported by the supplied material. Do not invent additional facts or examples. If the source does not explain a required detail, flag it for review rather than guessing.

### One-at-a-time reveal
Animate each calculation step/row/figure separately in narration order. Do not expose the complete working table at the start. Reveal the formula, substitution, intermediate result and final result in a deliberate sequence. The learner should be able to follow where every number came from. Keep question-to-working inputs visually traceable with restrained colors and labels.

### No yellow highlighting or source-page UI
Do not use yellow highlighter swipes, marker backgrounds or yellow live-highlight backgrounds. Keep synchronized font-level emphasis via `bs.hl`, and use selective red circles/underlines where useful. Never show PDF page numbers, citations, file names, “PDF content”, source references or source footers in the video or narration.
