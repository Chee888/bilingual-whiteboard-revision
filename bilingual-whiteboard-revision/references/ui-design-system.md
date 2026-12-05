# UI Design System — 9:16 Bilingual Teacher Whiteboard

This specification is the **single source of truth** for how the board and player look. Do not improvise random colors, font sizes, or generic web dashboards. All values below are implemented in `assets/player_template.html` and verified by `scripts/qa_player.py`.

---

## 1. Stage Geometry & Fixed Zones (540 × 960 px, 9:16)

The stage is always designed at a fixed **540 × 960 px** coordinate space (`#viewport` / `#stage`) and scaled uniformly to fit any phone or desktop screen via `transform: scale(min(innerWidth/540, innerHeight/960))`. Never use responsive reflow inside the board — fixed coordinates guarantee that animation timing, pen tracking, and QA screenshots match 1:1.

```
┌──────────────────────────────────────────┐ y = 0
│ #segbar (h=6px, pad 0 8px, gap 3px)      │ Top group progress (blue fill; red for .hot groups)
├──────────────────────────────────────────┤ y = 6
│  .topbar (top:14, left/right:20, h=32)   │ Left: .course-badge (dark pill) · Right: #chapterPill
├──────────────────────────────────────────┤ y = 46
│  .scene-head (top:56, left/right:22)     │ .head-en (23px/850, nowrap) + hand-drawn SVG underline
│                                          │ .head-zh (13.5px/600, #4B5563, margin-top:9px)
├──────────────────────────────────────────┤ y = 132
│                                          │
│  .canvas  (top:132, left:18, right:18)   │ WIDTH = 504px · HEIGHT = 650px
│  Sequential animated board content       │ All cards, formulas, tables, flows live here.
│                                          │ HARD RULE: lowest content bottom <= y 786px.
│                                          │
├──────────────────────────────────────────┤ y ≈ 788 (bottom:108)
│  #subbox (left/right:14, min-h:64)       │ Live bilingual caption card (z-index 12)
│    #sub-en (13px/800 blue)               │ Line 1: current English anchor summary
│    #sub-zh (13.8px/650 ink)              │ Line 2: current Chinese explanation
├──────────────────────────────────────────┤ bottom:70, h:30
│  #chapters (left/right:14, gap:4)        │ Pill buttons, one per board (auto-compact if >9 boards)
├──────────────────────────────────────────┤ bottom:16, h:44
│  #controls (left/right:16, gap:8)        │ [▶] [0:00 / 4:12] [━━━●━━━━] [1x] [♫] [CC]
├──────────────────────────────────────────┤ bottom:0, h:7
│  .tray (aluminium marker tray)           │ Linear gradient #E5E7EB → #BFC6D0
└──────────────────────────────────────────┘ y = 960
```

- **Background**: `#FCFCF9` warm whiteboard with subtle dot grid `radial-gradient(rgba(30,36,48,.075) 1px, transparent 1.1px)` at `18px 18px`.
- **Outer page**: `#14181F` dark surround so the vertical board pops on desktop.
- **Horizontal margins**: `.canvas` has `left:18px; right:18px` → **504px usable width**. Never let any child exceed `right = 534px` in stage coordinates.

---

## 2. Typography & Bold Hierarchy (English First, Chinese Second)

### Font family (system-only; NO external font downloads)
```css
font-family: "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", "Noto Sans CJK SC", system-ui, -apple-system, sans-serif;
```
Numbers in tables and timers must add `font-variant-numeric: tabular-nums;` so digits align vertically.

### Hierarchy rule
**English always carries the primary visual weight (bold 700–850, ink `#1E2430`); Chinese is the immediate support gloss (regular/medium 500, muted `#556274`).** Never bold Chinese louder than the English term above it, and never put Chinese before English.

| Role | Selector | Size | Weight | Color | Line-height / notes |
|---|---|---:|---:|---|---|
| Board English title | `.head-en` | **23px** | **850** | `--ink` `#1E2430` | `1.18`, `letter-spacing:-.3px`, `nowrap` (keep ≤ ~34 Latin chars; shorten rather than clip) |
| Board Chinese subtitle | `.head-zh` | **13.5px** | **600** | `#4B5563` | `margin-top:9px`, `nowrap` |
| Stacked English line | `.en` | 10.6–14.2px *(component)* | **600** (key term `<b>` → **800**) | `--ink` | `1.26` |
| Stacked Chinese gloss | `.zh` | 10.2–12.4px *(≈ EN − 0.3~1px)* | **500** | `--zh` `#556274` | `1.26`, `margin-top:2px` |
| Inline table label (EN+ZH) | `.li-line` + `.zi` | EN **10.8px** / ZH **10.3px** | EN **600** (`<b>` **800**) / ZH **500** | EN `--ink` / ZH `#5B6878` | Use inside narrow calculation-table left cells to save vertical height |
| Section label | `.sec-label .en` | **12.6px** | **800** | `--ink` | ZH below at `11.4px/500` |
| Formula bar | `.formula-bar` | **12.6px** | **700** | `#123B8F` (blue) or `#991B1B` (red) | `tabular-nums` |
| Table header (dark) | `.bi-th .en` / `.tr.th .en` | **10.8px** | **800** | **`#FFFFFF`** | ZH below: **`#CBD5E1`**, `10px/500` |
| Comparison cell | `.bi-tr .en` / `.zh` | EN **10.6px** / ZH **10.3px** | EN **600** (col 1 **800**) / ZH **500** | `--ink` / `--zh` | Col 1 (`.c1 .en`) `11.1px/800` |
| Numeric cells (3 numeric cols) | `.td.n3` | **11px** | **700** | `--ink` (or blue/red result) | Width **68px**, right-aligned, `tabular-nums` |
| Numeric cells (2 numeric cols) | `.td.n2r` | **11.1px** | **700** | `--ink` | Width **76px**, right-aligned |
| Subtitle EN / ZH | `#sub-en` / `#sub-zh` | **13px** / **13.8px** | **800** / **650** | `--blue` / `--ink` | Single-line ellipsis; keep each ≤ ~46 Latin chars / ≤ ~24 CJK chars |
| Chapter chip | `.chip` | **11px** (**10.5px** if >9 chips) | **800** | `#475569` → `#fff` when active | Short labels: `总览`, `Q1a`, `Q4A`, `SOP` |

### Exactly what to bold
1. **Board title**: whole English title `850`.
2. **Key exam term at the start of a block**: wrap in `<b>` (`800` inside `.en`), e.g. `<b>Target Costing</b> = Selling Price − Target Profit`. Leave routine connecting words at `600`.
3. **Numbers that decide the answer** (final Gap `0 ✓`, chosen TCO `108,000 ✓`, loss `(15,000)`): `700–800` plus semantic color.
4. **Static highlighted phrase** `.hl-static`: `800`.
5. **Never bold entire paragraphs**: bold is reserved for the term, formula left-hand side, and decisive result so the eye lands on the exam answer within 1 second.

---

## 3. Color Tokens & Semantic Usage

```css
:root {
  --ink:    #1E2430;  /* primary marker black: titles, definitions, hand-drawn borders */
  --red:    #D6353B;  /* exam alerts, high-mark questions, errors/gaps/losses, hot chapter, play/seek */
  --blue:   #1D5BD6;  /* correct approach, strategy A, formulas, matched KPIs, subtitle EN */
  --green:  #16835A;  /* sustainable/natural capital, pass/positive check */
  --purple: #9333EA;  /* differentiation / strategy B contrast against blue Cost Leadership */
  --muted:  #64748B;  /* secondary labels */
  --zh:     #556274;  /* Chinese gloss text */
  --hl:     rgba(255, 221, 64, .48); /* static yellow marker swipe */
}
```

**Contrast law for dark table headers (`.bi-th`, `.tr.th`, background `#1E2430`)**:
- Never put `--blue` or `--purple` text on a dark header — it is unreadable and fails QA.
- Use `color:#FFFFFF !important` for `.en`, `#CBD5E1 !important` for `.zh`.
- If a column header needs a blue/purple tint, use light pastels: `.bi-th .en .blue { color:#93C5FD !important; }` and `.bi-th .en .purple { color:#E9D5FF !important; }`.

---

## 4. Highlighting System (Two Distinct Mechanisms)

### A. Static in-sentence highlighter — `.hl-static`
Use sparingly (1–2 phrases per board) for permanent exam mnemonics inside a sentence, e.g. `Concept → Evidence → Impact → KPI`.
```css
.hl-static {
  background: linear-gradient(transparent 52%, rgba(255,221,64,.48) 52%, rgba(255,221,64,.48) 94%, transparent 94%);
  font-weight: 800;
  padding: 0 2px;
}
```
This paints only the **bottom half** of the text like a real chisel-tip yellow highlighter, keeping black text crisp.

### B. Live narration tracking — `.live-hl` + `data-track="1"`
Add `track=True` (which emits `data-track="1"`) to **content blocks** (cards, table rows, formula bars, takeaways). As narration advances, the player removes `.live-hl` from the previous block and applies it to the **single latest revealed tracked block**:
```css
.anim { transition: background-color .18s, box-shadow .18s; }
.live-hl {
  background-color: #FFF8D6 !important;
  box-shadow: inset 3.5px 0 0 #EAB308 !important;
}
```
- Soft warm-yellow card fill + 3.5px amber left indicator bar.
- Only ONE block glows at a time — this tells the student exactly which card the voice is explaining.
- Do **not** put `data-track="1"` on the header underline SVG or decorative arrows.

### C. Hand-drawn SVG circles & underlines
- Board title underline: two slightly wavy strokes inside `<svg class="head-ul" viewBox="0 0 496 7">`, `stroke-width:2.6`, blue `#1D5BD6` (red `#D6353B` on `.hot` calculation boards), drawn over `0.45s` at scene start.
- High-mark badge circle: `<svg class="ov" viewBox="0 0 80 52">` wrapping a red elliptical path around `.hot-badge`, `stroke-width:3.2`, drawn over `0.65s`.
- Always give stroke paths `pathLength="1"` so `stroke-dasharray:1; stroke-dashoffset:1→0` animates any path length uniformly. **Always wrap `<path>` in an `<svg>`** — raw `<path>` in HTML breaks `getTotalLength()`.

---

## 5. Board Component Recipes (Copy These Patterns)

### Hand-drawn container border (signature whiteboard look)
```css
.hdbox, .qcard, .vs-box, .cap-card, .model-card, .panel, .sop-card {
  background: rgba(255,255,255,.90);
  border: 1.8px solid var(--ink);
  border-radius: 14px 5px 16px 6px / 6px 16px 5px 14px; /* deliberate slight asymmetry = hand-drawn */
}
```

### Bilingual helpers (always use these)
- `bi(en, zh)` → stacked:
  `<div class="en">EN bold term &amp; definition</div><div class="zh">中文解释</div>`
  Use in: cards, comparison cells, banners, formula notes, SOP steps.
- `ii(en, zh)` → inline:
  `<div class="li-line">EN label <span class="zi">中文短注</span></div>`
  Use in: **calculation-table left cells** and **step banner rows**, where stacking EN+ZH on 10 rows would push the table past `y=786px`. Keep the Chinese gloss to 4–8 characters here (e.g. `产前成本`, `目标利润`) to avoid orphan single-character wraps.

### Callouts & banners
| Component | Class | Visual recipe | When to use |
|---|---|---|---|
| Concept / definition bar | `.def-bar` (+ `.blue-bar`) | `#F1F5F9` fill, `3.5px` solid left border (`--ink` or `--blue`), `padding:6px 9px` | Formal English definition + ZH gloss at top of board |
| Exam trap / wrong approach | `.warn-bar` | `1.8px solid var(--red)`, `#FFF3F3` fill, EN `#7F1D1D/700` | "Stuck in the Middle", why standard variance fails |
| Formula bar | `.formula-bar.blue-f` / `.red-f` | `.blue-f`: `#EDF3FE` + `#B8CFFA` border + `#123B8F` text; `.red-f`: `#FDECEC` + `#F5B5B8` + `#991B1B` | Blue = general formula; Red = core exam formula / gap rule |
| Rule grid (2-col) | `.rule-grid` > `.rule-cell` (+ `.wide`, `.red-rule`) | `#F8FAFC`, `1.3px solid #CBD5E1`, `padding:5px 8px`, gap `6px`; `.wide` spans both cols | 2–4 short rules above a calculation table |
| Golden takeaway box | `.takeaway` / `.takeaway.compact` | `#FFFDF2` fill, `1.8px dashed #C9A227`, `border-radius:10px` | Bottom conclusion / recommendation / exam answer flow |
| SMA tool chip | `.tool-chip.blue-chip` / `.red-chip` | `3.5px` left accent + pastel fill, EN `800` + `<small>` ZH block | Listing matched SMA techniques under a strategy |
| Final stamp | `.final-stamp` | `2.4px solid var(--red)`, `transform:rotate(-1deg)`, centered | Motivational / mnemonic stamp on the last board |

### Comparison table (`.bi-table`) — column width math
Canvas width is **504px**. Inside `.bi-table`, horizontal padding is `7px × 2 = 14px`, `gap:6px` between 3 columns (`12px`), borders `~3.4px` → **column widths must sum to ≤ 470px**.
- 3-column capital table: `grid-template-columns: 112px 172px 184px;` (sum = 468px ✅)
- 3-column strategy table: `grid-template-columns: 90px 192px 186px;` (sum = 468px ✅)
- Row markup: `<div class="bi-tr">` with 3 cells, each cell containing `bi(en, zh)`. Animate **row by row** (left→right within a row is read together), never animate the whole left column and then the whole right column if the voice compares row by row.

### Calculation table (`.calc-table`) — exam method marks layout
Order of rows (top → bottom):
1. **Header** `.tr.th`: left item label + right-aligned column headers (`Initial / Proposal / Revised`, `Cust 1 / Cust 2 / Total`). 3 numeric columns use `.td.n3` (`68px` each = 204px, leaving ~280px for `.td.l`).
2. **Step banners** `.fa-step` (full-width): `ii("<b>Step 1: Allowable Target Cost</b>", "第一步：可接受目标成本")`.
3. **Line items** `.tr`: `.td.l` uses `ii(en, zh)`; numeric cells use `.td.n3` or `.td.n2r`. Negatives in accounting parentheses: `(200,000)`; no change uses an em-dash `—`.
4. **Subtotal / total** `.tr.total`: `#F8FAFC` fill + `1.6px solid var(--ink)` top border, `800`.
5. **Decisive result rows**: `.blue-row` (allowable target / chosen supplier) or `.red-row` (cost gap / loss) — force child `.td` color to match with `!important` and weight `800`.
6. Optional ✓ / ✗ markers directly after chosen numbers (`108,000 ✓` in blue, `120,000 ✗` in red).

---

## 6. Player Chrome Styling (Do Not Redesign)

- **Course badge** (`.course-badge`): `#1E2430` dark rounded rect (`6px`), white `12px/800`; course sub in `#FFD84D` yellow; `#voiceTag` in `#94A3B8` `10.5px/800`.
- **Chapter pill** (`#chapterPill`): white pill, `1.8px solid var(--ink)`, `12.5px/800`; switches to red border/text on `#FFF5F5` when `.hot`.
- **Subtitle card** (`#subbox`): `rgba(255,255,255,.96)`, `1.5px solid #D6DCE4`, `border-radius:11px`, subtle shadow; EN blue `800` on top, ZH ink `650` below. Hiding via `CC` toggles opacity only (layout never jumps).
- **Chapter chips** (`#chapters`): equal-flex white pills; active = solid `--ink` with white text (solid `--red` when `.hot`). With >9 scenes `#chapters.many` reduces gap to `3px` and font to `10.5px`.
- **Transport** (`#controls`):
  - `#playBtn`: `34×34px` solid `--ink` circle, white `▶` / `❚❚`.
  - `#timeLbl`: `80px` wide, `11px/700 #475569`, `tabular-nums`, displays `current/rate / total/rate`.
  - `#seek`: `accent-color: var(--red)`, `height:5px`, flexible width.
  - `.text-btn` (`1x`, `♫`, `CC`): `30px` tall, `1.4px solid #CBD5E1`, `11.8px/800`; `.on` state = blue border/text on `#EFF5FF`; `.off` state = grey `#94A3B8` with strikethrough.
- **Start / end overlay** (`#overlay`): `rgba(252,252,249,.90)` + `backdrop-filter:blur(3px)`, centered column:
  - `.ov-tag`: red-tinted uppercase pill (`12px/900`, `letter-spacing:1.2px`).
  - `.ov-title`: `30px/900`.
  - `.ov-sub`: `14px/600 #475569`, shows default **1.0x original voice** duration + 1.1x equivalent.
  - `.ov-features`: white checklist card (`1.6px solid #E2E8F0`, `13px/700`, left-aligned).
  - `.big-play`: `82×82px` red circle (`30px` icon, soft red glow shadow).
  - `.ov-hint`: `12.5px/700 #64748B`.

---

## 7. Animation Choreography & Marker Pen

Every animated element has class `.anim` and one of three `data-kind` modes:

| `data-kind` | Default `data-dur` | Visual motion | Marker pen behavior |
|---|---:|---|---|
| `pop` | `0.35s` | Fade in (`p*2.2` → 1) + `translateY(9px→0)` + `scale(0.96→1)` with subtle 3.5% sine bounce, cubic ease-out `1-(1-p)^3` | Sweeps left→right along the bottom 86% of the card while `p < 0.85` |
| `write` | `0.40–0.50s` | Clip-path wipe `inset(-15% (1-e)*100% -15% -2%)` left→right (handwriting reveal) | Rides the leading edge at 78% of line height |
| `draw` | `0.45–0.65s` | SVG stroke `stroke-dashoffset: 1 → 0` | Follows exact `getPointAtLength()` point; body color matches stroke |

- **Lead offset `data-off="-0.25"`**: block starts appearing **0.25s before** its anchor phrase finishes starting, so the eye arrives just as the ear hears the term. Clamp start to `>= -0.32s` and end to `<= dur - 0.35s` so the final takeaway fully settles before the eraser.
- **Pen color** (`data-ink` or `.red`/`.hot`): marker barrel `#markerBody` changes to `#1E2430` (black), `#D6353B` (red), or `#1D5BD6` (blue). Pen fades out (`opacity:0`, 0.18s) whenever no element is actively animating — never leave a static pen floating over finished text.
- **Eraser transition**: on entering scene `idx > 0`, for `0 <= sinceStart < 0.30s`, `#eraser` sweeps `left: -80px → 560px` with `opacity = sin(p·π)·0.95`.
- **Deterministic QA / MP4 export hook**: `window.__seek(t)` pauses audio, adds `.no-anim` (disables CSS transitions), and renders exact frame state at time `t`.

---

## 8. UI Do / Don't Checklist

**DO**
- ✅ Keep **4–6 animated blocks** on Quick boards and **≤ 650px** total canvas height on all boards.
- ✅ Shorten English titles (`Q4 · Format A: Target Costing + LCC`) instead of letting `nowrap` clip.
- ✅ Put long LCC stage lists in a full-width `.rule-cell.wide` rather than squeezing beside another card.
- ✅ Put step banners (`.fa-step`) **full width across the table**, not inside the narrow left column.
- ✅ If a board overflows `y > 786px`, first switch stacked `bi()` to inline `ii()` in table rows and tighten cell padding (`4px 7px`); if still overflowing, **split into two boards**.

**DON'T**
- ❌ Don't put Chinese above English or make Chinese darker/bolder than English.
- ❌ Don't use dark blue/purple text on `#1E2430` table headers.
- ❌ Don't hardcode 3-column grid widths that sum above 470px (causes right-column clipping).
- ❌ Don't animate child lines inside a card separately from the card itself unless the voice genuinely pauses between them — animate the whole card as one `.anim` block so DOM order and speech order stay 1:1.
- ❌ Don't load Google Fonts, Tailwind CDN, or external images — the in-app preview sandbox has no network access.
