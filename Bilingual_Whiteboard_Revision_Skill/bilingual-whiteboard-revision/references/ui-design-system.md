# UI Design System — Portrait 9:16 & Landscape 16:9 Teacher Whiteboard (v2.0)

Single source of truth for BOTH orientations. Keep the **exact same whiteboard design language** in portrait and landscape — only geometry, font scale, and spacing scale change. All values ship in `assets/player_template.html` and are enforced by `scripts/qa_player.py`.

---

## 1. Two Orientations, One Design Language

| | **Portrait (直版 9:16)** | **Landscape (横版 16:9 PPT)** |
|---|---|---|
| Stage (`#stage.portrait` / `#stage.landscape`) | **540 × 960 px** (phone / short-video) | **1280 × 720 px** (standard PPT 16:9, fullscreen projection) |
| `project.json` | `"orientation": "portrait"` | `"orientation": "landscape"` |
| Default output | `whiteboard_portrait.html` | `whiteboard_landscape.html` |
| MP4 export size (only after approval) | `1080 × 1920` | `1920 × 1080` |
| Fullscreen | `⛶` button or **`F`** key | `⛶` button or **`F`** key → true browser fullscreen PPT |
| Outer page surround | `#14181F` (stage scaled with `min(vw/W, vh/H)`) | Same — fills 16:9 monitor edge-to-edge in fullscreen |

### Fixed Zone Map (stage coordinates, px)

| Zone | Portrait 540×960 | Landscape 1280×720 |
|---|---|---|
| `#segbar` top group progress | `y: 0–6`, pad `0 10px`, gap `4px` | Same (`0–6`) |
| `.topbar` (course badge + chapter pill) | `top:12`, `x:20..520`, `h:34` | `top:12`, `x:40..1240`, `h:34` |
| `.scene-head` (`.head-en` + `.head-ul` + `.head-zh`) | `top:52`, `x:20..520` (w **500**) | `top:54`, `x:40..1240` (w **1200**) |
| **`.canvas` (all board content)** | **`y: 118 → 792` (h = 674px)**, `x: 20..520` (**w = 500px**) | **`y: 126 → 596` (h = 470px)**, `x: 40..1240` (**w = 1200px**) |
| `#subbox` live bilingual caption | `bottom:94`, `min-h:56`, `x:20..520` → top ≈ `808` | `bottom:74`, `h:44`, `x:40..1240` → top `602` |
| `#chapters` pill row | `bottom:58`, `h:30`, `x:20..520` | `bottom:44`, `h:28`, `x:40..1240`, gap `8px` |
| `#controls` (`▶` time seek `1x` `♫` `CC` `⛶`) | `bottom:12`, `h:40`, `x:20..520`, gap `6px` | `bottom:6`, `h:36`, `x:40..1240`, gap `12px` |
| `.tray` marker tray | `bottom:0`, `h:6` | `bottom:0`, `h:4` |

**Background & border**: `#FCFCF9` warm whiteboard + `18px 18px` dot grid `radial-gradient(rgba(30,36,48,.075) 1px, transparent 1.1px)`. System fonts only (no network fonts/CDNs).

---

## 2. One Topic per Board + Top-to-Bottom Full Fill (No Dead Lower Space)

### Rule A — ONE topic / ONE section per board
- **1 board = 1 concept, 1 framework, or 1 calculation section.** If your notes have 6 topics, use 6 boards (or more) — **never squeeze 2 independent sections onto one board** just to reduce board count.
- Dense multi-step calculations in **landscape**: split by section (`Step 1: Allowable Target Cost` on slide 1, `Step 2: Estimated LCC & Close the Gap` on slide 2). In **portrait**, one ~11–12-row table can fit if top/bottom bars are compact.
- More boards is always better than cramped text, overlapping rows, or tiny fonts.

### Rule B — `.fill-col` grow-only vertical distribution (automatic)
`bs.scene(sid, body)` wraps blocks in `<div class="fill-col">` automatically (unless `fill=False`). `.fill-col` is a full-height flex column (`height:100%; gap:var(--gap)`):
- **Grow-only (`flex: 1 0 auto`)**: cards, panels, and 2-col grids expand to absorb spare height so content spans **from the top bar all the way to the bottom takeaway** (~100% fill).
- **Multi-row structures get 2× growth (`flex: 2 0 auto`)**: `.calc-table`, `.bi-table`, `.qlist`, `.model-list`, `.kpi-list` absorb twice the spare height of small rule boxes, and their rows stretch evenly (`flex: 1 0 auto`).
- **NEVER shrink below natural content height (`flex-shrink: 0`)**: rows/cards never squish or overlap. If natural height exceeds the canvas, QA fails with `OVERFLOW` → **split the board or shorten labels**, never shrink fonts below the floor.
- Fixed-height anchors: top `.def-bar` / `.warn-bar` / `.formula-bar` and bottom `.takeaway` keep natural height (`flex: 0 0 auto`) while middle blocks stretch between them.

### Rule C — Larger fonts & wider gaps (enforced by QA)
| Token / metric | Portrait | Landscape |
|---|---:|---:|
| `--gap` between cards / grid cells | **12px** (QA min **10px**) | **16px** (QA min **13px**) |
| `--pad-card` | `11px 13px` | `12px 18px` |
| Minimum board fill (`(maxB − canvasTop) / canvasH`) | **≥ 82%** (target **95–100%**) | **≥ 82%** (target **95–100%**) |
| `.en` / `.li-line` font floor | **14px** | **18px** |
| `.zh` / `.zi` font floor | **13px** | **16.5px** |

**How to fix an underfilled board (< 82%)**: do NOT add a second topic. Instead: (1) ensure `.fill-col` wraps blocks, (2) use **3-layer cards** (see §5), (3) add an English example/case line (`.en-sub`) or KPI tag row (`.tag-row`) for the SAME topic, (4) increase row padding/gap within token limits.

---

## 3. Typography & Bold Hierarchy (English + Chinese on every academic visual)

```css
font-family: "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans CJK SC", system-ui, -apple-system, sans-serif;
```

| Role | Portrait size / weight | Landscape size / weight | Color & rules |
|---|---|---|---|
| `.head-en` board title | **25px / 850** | **32px / 850** | `--ink`, `nowrap`, `letter-spacing:-.3px` — shorten titles, never clip |
| `.head-zh` board subtitle | **14.5px / 600** | **16px / 600** | `#4B5563`, `margin-top:8px`, allow wrapping when Chinese translation is long |
| `.en` primary English | **15px / 600** (key `<b>` → **800**) | **20px / 600** (`<b>` → **800**) | `--ink` `#1E2430`, `line-height:1.3` |
| `.zh` Chinese meaning | **14px / 500** | **18px / 500** | `--zh` `#556274`, `margin-top:3px`; every academic visual label requires Chinese, short gloss beside English or long meaning on next line |
| `.en-sub` English case/detail line | **14px / 500** (`<b>` 700) | **18px / 500** | `#334155`, `margin-top:5px` |
| `.li-line` + `.zi` inline table label | EN **14px/600** · ZH **13px/500** | EN **18px/600** · ZH **16.5px/500** | EN `--ink` (`<b>` 800) + ZH `#5B6878` inline |
| Table header `.bi-th .en` / `.tr.th` | EN **14px/800** · ZH **13px/500** | EN **18px/800** · ZH **16.5px/500** | **`#FFFFFF`** EN / **`#CBD5E1`** ZH on `#1E2430` |
| Numeric `.td.n3` (3 num cols) | **14px / 700**, width **74px** | **19px / 700**, width **118px** | Right-aligned, `tabular-nums` |
| Numeric `.td.n2r` / `.td.r` (2 num cols) | **14px / 700**, width **88px** | **19px / 700**, width **142px** | Right-aligned, `tabular-nums` |
| `.tag` pill inside card | **13px / 800** | **16.5px / 800** | Blue `#1D5BD6` on `#EEF3FD`; `.red` / `.green` variants |
| `#sub-en` / `#sub-zh` | **13.5px/800** blue / **14px/650** ink | **13.5px/800** blue / **14px/650** ink | Single-line ellipsis; keep concise |
| `.chip` chapter pill | **11.5px/800** (`11px` if >9) | **12.5px/800** | Active = `--ink` (or `--red` if `.hot`) |

### Bold rules
1. Bold (`700–800`) **English exam terms**, **formula left-hand sides**, and **decisive numbers/results**.
2. Board titles `850`; `.qnum` / `.st-en` / final conclusions `900`.
3. Keep English first and Chinese directly beside/below it. Long Chinese meanings must wrap naturally onto the next line. Avoid clutter and preserve legibility.
4. Never bold whole paragraphs — white space + bold terms let a student scan the answer in 1 second.

---

## 4. Color Tokens & Dark-Header Contrast Law

```css
--ink:#1E2430; --red:#D6353B; --blue:#1D5BD6; --green:#16835A; --purple:#9333EA; --muted:#64748B; --zh:#556274;
```
- **Ink black**: titles, definitions, hand-drawn borders.
- **Blue**: formulas, correct approach, matched KPIs, subtitle EN, Strategy A.
- **Red**: high-mark questions (`.hot`), exam traps, cost gaps/losses, decisive circles, big play & seek bar.
- **Purple**: Strategy B / differentiation contrast; **Green**: sustainability / pass.
- **Dark table headers (`#1E2430`)**: NEVER use dark blue/purple text. Force `#FFFFFF` EN, `#CBD5E1` ZH; pastel accents only (`#93C5FD` blue, `#E9D5FF` purple). QA measures luminance ≥ 140.

---

### Consistent data-identity colors (question → working → answer)
Assign each independent given/scenario a different `.datum-blue`, `.datum-purple`, `.datum-green`, `.datum-red` or `.datum-orange`. Apply the same class to every recurrence across all related pages, including formula terms and relevant answer components. Keep a labeled legend or repeat labels; color alone must not convey meaning. Example: `<span class="datum-blue">Price 100</span> − <span class="datum-purple">Cost 60</span> = <b>Profit 40</b>`. Combined derived results should be neutral bold or have a new, labeled identity rather than inherit just one input’s color. Use `bs.hl` for selective font-level emphasis (bold, restrained text colour and underline); never paint a background. Identity colour and font emphasis can coexist. On dark headers use white/underline and readable labels. Manually audit each card and each repeated input, since semantic completeness is not automatically detectable.

### Continuous pen-stroke quality gate
Circle and underline must each use one continuous SVG subpath (one `M`); circle closes with `Z`. Use round caps and joins, sufficient unclipped SVG space, a single moving dash while drawing and `stroke-dasharray: none` when complete. No broken segments or discontinuous multi-subpath title marks. Visually inspect animation start, middle, completion, seek and replay at both orientations; verify neither SVG nor parent clips the ink. Do not claim frame-perfect motion on slow devices.

## 5. Teacher Pen Annotation System — Red Circles, Underlines & Font Emphasis

These reproduce the live teacher emphasis from the v1/v2 boards. Every annotation is an **inline `.anim` element anchored to a verbatim phrase in `tts`**. Circles and underlines are drawn with the red pen; `bs.hl` reveals emphasized text at the exact moment the narrator says the term, without a marker or background fill.

### A. `bs.circle(sid, phrase, text, off=-0.10, dur=0.60, color="#D6353B", w=2.6)` — Red-pen freehand circle
- Draws a **continuous closed slightly irregular hand loop** (overlapping start stroke) around inline content; the **red marker pen follows the loop in real time** (`getPointAtLength`). `vector-effect="non-scaling-stroke"` keeps stroke width uniform on short numbers and long terms.
- **Use for decisive numbers & conclusions (1–2 per board)**:
  - Target/allowable cost `800,000` (use `color="#1D5BD6"` blue for target/pass values if desired)
  - Cost gap `60,000` → revised `0 ✓`
  - Supplier choice `108,000 ✓` / `SPI 0.08` · Customer loss `(15,000)`
  - Thresholds & weights: `80–90%`, `20% ROS`, `25m` mark badge, `12 Questions`
- Keep `text` **short (`white-space:nowrap`)** — circle ONE number or a 2–4-word phrase, never a full sentence.
- Works inside `.en`, `.formula-bar`, `.takeaway`, and numeric `.td.n3` / `.td.n2r` cells.

### B. Synchronized font-level emphasis — ENABLED
- Use `bs.hl` for important terms and short phrases. It reveals through bold text, restrained colour and selective underline; it never paints a yellow, pink, sky or other background band.
- Do not create marker swipes, yellow/amber highlight animations or yellow live-block backgrounds.
- **Use selectively** for core model/term names (`Interactive Control Systems`, `micro-profit centers`), formula numerators, decisive row labels and final recommendations.
- Keep English exam terminology and its Chinese gloss together inside the emphasized phrase. Prefer `bs.hl` when the emphasis should appear in sync with narration; use `.hl-static` only for non-timed static emphasis.

### C. `bs.ul(sid, phrase, text, off=-0.15, dur=0.40, color="#D6353B", w=2.5)` — Hand-drawn wavy underline
- Red (or `#1D5BD6` blue) double-bend marker stroke just below the baseline; marker pen sweeps across as it draws.
- **Use for (1–2 per board)**: trap conditions & qualifiers — `Lower = Better`, `before delivery` vs `after delivery`, `design stage`, `NOT blindly drop`, `Strategic uncertainties`, `rapid adaptation`.

### Annotation placement & sync laws
1. **Parent-first anchor rule**: a block's own `phrase` anchor must appear in `tts` **at or before** any `bs.hl` / `bs.ul` / `bs.circle` anchors nested inside that block. Nested annotations inside a card must follow spoken order left→right, top→bottom. `validate_all()` enforces this across all nested `data-anchor`s.
2. **Stagger offsets**: block pops at `off=-0.25`; selective red circle/underline annotations may follow after the text lands. Do not schedule a marker swipe; `bs.hl` is a timed text-only reveal.
3. **No blanket per-card emphasis.** Use `bs.hl` only on meaningful terms, never whole cards or paragraphs. Use clear bilingual labels, spacing and selective red circles/underlines for important figures or conditions.
4. Keep existing board title hand-drawn underline (auto-generated by `bs.scene`) and `.hot-badge` red ellipse on overview cards.

---

## 6. Board Component & Layout Recipes

### Hand-drawn cards (same in both orientations)
```css
border: var(--border-w) solid var(--ink); /* 1.8px portrait / 2.2px landscape */
border-radius: 14px 5px 16px 6px / 6px 16px 5px 14px;
background: rgba(255,255,255,.92);
```
- **3-layer rich card** (prevents hollow stretched boxes):
  `.en` (bold term + `bs.hl`/`bs.ul`) → `.zh` (Chinese gloss) → `.en-sub` (1-line English case/mechanism) → `.tag-row` (1–2 `.tag` pills: matched KPI / exam question range).
- **Banners**: `.def-bar` (+ `.blue-bar`) for definitions; `.warn-bar` for traps; `.formula-bar.blue-f` / `.red-f` for formulas; `.takeaway` (`#FFFDF2`, dashed `#C9A227`) for the bottom conclusion.

### Recipe 1 — Concept board (both orientations)
```python
body = (
    bs.el("div", '<div class="en">' + bs.hl(sid, "Key Term", "<b>Key Term</b>", off=0.12) + '</div><div class="zh">中文术语与一句话定义</div>',
          sid, "Key Term", cls="def-bar blue-bar", kind="write", dur=0.4, track=True)
  + bs.el("div", '<div class="en"><b>1. Driver:</b> ' + bs.ul(sid, "driver phrase", "Driver phrase", off=0.15) + '</div>'
          '<div class="zh">中文解释</div><div class="en-sub">Case evidence: figure ±X% → impact</div>'
          '<div class="tag-row"><span class="tag">KPI: Retention %</span></div>',
          sid, "driver phrase", cls="panel", track=True)
  + bs.el("div", bi("<b>2. Action:</b> Matched SMA response", "中文做法") + '<div class="en-sub">How management responds</div>',
          sid, "action phrase", cls="panel red-panel", track=True)
  + bs.el("div", bi("<b>Exam link:</b> Concept → Evidence → Impact → KPI", "答题四步串联"), sid, "last phrase", cls="takeaway", track=True)
)
html = bs.scene(sid, body)   # auto .fill-col → 100% top-to-bottom
```

### Recipe 2 — Landscape 16:9 calculation slide (split by section!)
Use **single-line `ii()` top rule bar + full-height `.calc-table` + single-line `ii()` bottom takeaway** so the table gets maximum row height (≤ 7–8 rows per landscape slide; split Step 1 / Step 2 across 2 slides when longer):
```python
top = bs.el("div", ii("<b>Cost Gap</b> = Estimated LCC − Target Cost", "成本缺口 = 估计 − 目标"), sid, "Step Two", cls="def-bar", track=True)
gap_lbl = bs.hl(sid, "Life-Cycle Cost Gap", ii("<b>Life-Cycle Cost Gap</b>", "成本缺口"), off=-0.1, color="pink")
gap_row = bs.el("div",
    f'<div class="td l">{gap_lbl}</div>'
    f'<div class="td n3">{bs.circle(sid, "成本缺口是六万", "60,000", off=-0.2)}</div>'
    f'<div class="td n3">(60,000)</div>'
    f'<div class="td n3">{bs.circle(sid, "Cost Gap 降为零", "0 ✓", off=-0.2)}</div>',
    sid, "Life-Cycle Cost Gap", cls="tr red-row", track=True)
table = '<div class="calc-table">' + header_row + step_banner + item_rows + gap_row + '</div>'
bottom = bs.el("div", ii("<b>Value Engineering:</b> +RM10k design saves RM70k → Gap = 0 ✓", "净减 6 万，缺口归零"),
               sid, "close the gap", cls="takeaway", track=True)
html = bs.scene(sid, top + table + bottom)
```
- Column width math:
  - **Portrait** (500px canvas): 3 × `.td.n3` (`74px`) = `222px` → left `.td.l` ≈ `254px`. Keep `ii()` ZH gloss ≤ 6 chars to avoid orphan wraps; for tight tables use 2 numeric cols (`.td.n2r` 88px).
  - **Landscape** (1200px canvas): 3 × `.td.n3` (`118px`) = `354px` → left `.td.l` ≈ `810px` (full English labels fit on one line).
  - `.bi-table` 3-col grids: portrait `grid-template-columns: 104px 190px 182px` (sum ≤ 476px with 12px gaps); landscape `grid-template-columns: 220px 480px 476px` (sum ≤ 1176px with 16px gaps).

---

## 7. Player Chrome & Motion (Identical Behavior in Both Orientations)
- **Top progress `#segbar`**: flex width proportional to each group's real duration; blue fill (red for `.hot` groups).
- **Live block tracking `.live-hl`**: no background fill or coloured side bar. Keep emphasis at text level only; the active term may use bold, restrained font colour and underline. Red pen circles/underlines remain separate annotations.
- **Animations**: `pop` (`0.35s`, fade + `translateY(9→0)` + 3.5% bounce), `write` (`0.40s`, clip-path L→R), `draw` (`0.40–0.60s`, SVG stroke dash), font-level emphasis reveals text without marker or background animation.
- **Marker pen**: SVG pen recolors to black `#1E2430`, red `#D6353B`, blue `#1D5BD6`, with no highlighter/amber mode; `1.25×` pen scale on landscape; auto-hides when idle.
- **Eraser**: `0.30s` sweep across full `STAGE_W` on scene entry.
- **Audio**: default **1.0x original voice**, `preservesPitch = true` (`moz`/`webkit` too), speeds `1x → 1.1x → 1.25x → 1.5x`, BGM auto-ducked & resynced if drift > 0.08s.

## 8. Pre-Delivery Visual Checklist (enforced by `qa_player.py`)
- [ ] Every content board fills **≥ 82%** (target ~100%) of `.canvas` from top to bottom.
- [ ] Zero `OVERFLOW` past `.canvas` bottom/right or into `#subbox`; zero `OVERLAP` between rows/cards.
- [ ] Zero `TEXT_SPILL` outside cards/rows; zero `SMALL_FONT` below orientation floor; zero `TIGHT_GAP`.
- [ ] Dark headers use light text; titles don't clip.
- [ ] Every academic visual label includes English and Chinese; no marker-background effects; timed font emphasis remains enabled; source data colours match in formulas and answers, with labeled derived results.
- [ ] Only useful key numbers/conditions receive selective red circles or underlines in spoken order (`validate_all` passes).
- [ ] Open `qa_shots/*.png` (exact stage-size PNGs) and visually confirm both the final frame and at least one mid-annotation frame.


## Optional graphic picture integration
Use image generation or a user-supplied illustration only when it clarifies the topic. Keep it compatible with the whiteboard palette and cite no invented facts. Diagrams, charts, numbers and exact labels must be constructed in editable HTML/SVG, not entrusted to generated-image text. Embed pictures as data URIs for offline use, add meaningful alt text, show in narration order, preserve the readability and data-color rules, and split overcrowded boards rather than shrink fonts. Confirm image placement and layout visually in both requested orientation and device preview.


## 7. Live Subtitle Readability, Center Alignment & Safe Area (v2)

- Subtitles are synchronized learning content. Prefer **timestamped phrase cues** from TTS alignment / forced alignment over character-weight interpolation.
- Preferred scene cue format:
  `{"start": 12.34, "end": 14.10, "en": "Manufacturing overhead is an indirect production cost.", "zh": "制造间接费用属于间接生产成本。"}`
  Times are seconds relative to the scene timeline. Legacy `[anchor_phrase, en, zh]` cues remain supported as a fallback, but are not word-accurate.
- Keep one short spoken phrase per cue. Break at natural pauses and do not split technical terms. Use a configurable line-length target (default about **34–42 characters for portrait** and **55–65 for landscape**, adjusted for actual glyph width); allow at most two lines per language.
- Suggested minimum type: **portrait EN 19px / ZH 17px; landscape EN 22px / ZH 19px**. Use responsive scaling only when needed to fit the device, never shrink to the old 13–14px caption size on desktop.
- The subtitle safe zone must be separate from the teaching canvas and transport controls. If captions need more height, reduce decorative whitespace or split the scene; never overlay a key formula, diagram, or active annotation.
- Subtitle text must match the narration exactly in the displayed language. If the audio is Mandarin with English terms, use the Mandarin transcript plus exact English technical terms; do not silently paraphrase.
- **All subtitle lines must be horizontally centered** (`text-align:center`) in both orientations. Center-align the caption text itself, not only the outer box. Browser QA must verify computed `text-align: center` on the visible subtitle text.
- A cue may include `end` as well as `start`; preserve the supplied interval. When only `start` is supplied, the next cue start determines the transition.
- Verify long English terms, mixed CJK/Latin text, punctuation, two-line wrapping, seek/replay, portrait and landscape layouts at actual playback size.


### English-first screen content rule (v2)
The visible teaching board is optimized for English-medium examinations while remaining understandable to Chinese-speaking learners. Write academic content in English first, and provide a Chinese meaning for every academic label, definition, rule, formula name, example label and answer option. Short meanings may appear in parentheses on the same line; longer meanings must appear on the next line directly below the English. Do not leave mind maps, diagrams or flowcharts English-only. Chinese narration may provide the conceptual explanation, but the board should remain visually English-dominant.


## 8. Semantic Visual Components (v2)

The player includes a small set of concept-led HTML components. Use them as teaching structures, not as decoration.

- `.visual-map`: central concept with grouped branch nodes.
- `.visual-scenario`: setting, actors/objects, and outcome.
- `.visual-flow`: ordered stages with directional arrows.
- `.visual-decision`: one condition and clearly separated YES / NO outcomes.
- `.visual-compare`: matched two-column comparison with consistent row alignment.
- `.visual-bars`: labeled percentage bars with values and source/illustrative provenance stated in the board text.

**Layout rules**
- Default to one dominant semantic visual per board. A small definition or takeaway may accompany it, but avoid stacking multiple complex diagrams.
- Keep labels concise and bilingual throughout: English first, with short Chinese meanings in parentheses or longer meanings directly below.
- Use no more than 3–5 branches, 3–4 process steps, or 3 comparison rows in a typical portrait board. Split dense material rather than shrinking text.
- Decision branches must be mutually exclusive and labeled YES / NO. Do not use color as the only distinction.
- Percentage bars must show exact values as text as well as bar length. Clearly mark invented values as **Illustrative**.
- Business scenarios should show only the actors and objects needed to explain the concept. Use meaningful icons sparingly; use a relevant illustration when the physical setting materially improves understanding.
- Diagrams remain editable HTML. Do not rasterize precise labels, formulas, arrows, or numeric values into generated images.


### Verbatim spoken caption format (v2)
For new lessons, use one timestamped caption field:
`{"start": 8.25, "end": 10.60, "text": "The factory electricity supports production."}`
The `text` value is the exact spoken phrase, including any English technical terms embedded in Mandarin narration. It is displayed as one large primary subtitle line (wrapping to at most two lines). Do not add a translated duplicate beneath it. Existing `en`/`zh` projects remain backward-compatible.


## 9. Fullscreen behaviour and embedded viewers

- The player requests fullscreen on the document root and supports standard and WebKit-prefixed Fullscreen APIs.
- After every fullscreen / viewport / orientation change, re-run `fit()` so the fixed-ratio slide scales to the available screen without cropping.
- If the HTML is embedded in an iframe, the **host page** must grant fullscreen permission. Use:
  `<iframe src="whiteboard_landscape.html" allow="fullscreen" allowfullscreen></iframe>`
- A child HTML file cannot override a parent iframe's sandbox or permission policy. If the host preview does not grant fullscreen, show the built-in notice explaining that the learner should open the standalone HTML in a browser tab or use the browser's F11 fullscreen command.
- Do not claim true device/browser fullscreen when the host viewer only allows the player to fill its own embedded box.


## 9. Latest mandatory UI overrides

- **Subtitle text alignment:** center every displayed caption line horizontally in portrait and landscape. The CSS must center the text inside the caption element; a centered container with left-aligned text does not satisfy this rule.
- **Bilingual diagrams:** every mind-map node, branch, process/flowchart step, decision option, comparison heading/cell, chart category, formula label and other academic label must include Chinese meaning. English first; short Chinese in parentheses; long Chinese on the next line.
- **No marker backgrounds:** disable all yellow/amber marker swipes, yellow term backgrounds and yellow active-block backgrounds. Keep selective `bs.hl` font-level emphasis; avoid blanket per-card treatment. Retain red pen circles/underlines only when they clarify something.
- **Full original question:** display the complete question text exactly as provided before working it. Preserve every requirement and every number.
- **Animated working:** reveal one calculation step and its figures at a time. Explain the origin and meaning of each number before using it. Never display an unexplained final formula/table all at once.
- **No source UI:** no PDF page numbers, source labels, citations, filenames or source footers anywhere in the student-facing player.


## 9. Progressive reveal inside semantic visuals (required)

Semantic visuals must not reveal all internal content at the parent timestamp. The parent establishes the visual container; each child is independently animated at its narration anchor.

- `visual_mind_map`: each branch object accepts `anchor`.
- `visual_flow`: each step object accepts `anchor`.
- `visual_compare`: each row object accepts `anchor`; both cells in that matched row appear together.
- `visual_bars`: each item accepts `anchor`.
- `visual_scenario`: each actor accepts `anchor`; optional `outcome_anchor`.
- `visual_decision`: optional `yes_anchor` and `no_anchor`.

Every anchor must be a verbatim phrase in narration and follow the parent and previous child in spoken order. If omitted, child timing remains backwards-compatible with the parent. Every academic label must remain bilingual.
