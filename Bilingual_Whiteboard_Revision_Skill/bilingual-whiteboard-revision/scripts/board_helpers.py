"""Board authoring helpers + Audio-Visual order enforcement.

Usage:
    from board_helpers import BoardScript, bi, ii
    bs = BoardScript("scenes.json", timeline_path="timeline.json")
    html_block = bs.el("div", bi("<b>Target Costing</b>", "目标成本法"), "s1", "Target Costing",
                       cls="rule-cell", track=True)
    scene_html = bs.scene("s1", body_html, underline_color="#D6353B")
    bs.validate_all(all_scenes_html)   # raises if visual DOM order != narration order
"""
import json, html as _html, os, re

# Measured native 1.0x bilingual TTS pace: 4.73 weight-units / second (calibrated on 7,183 units / 1,518s).
# CJK ideograph = 1.0, CJK punctuation = 0.95, Latin alnum = 0.42, whitespace = 0.10, other = 0.15.
NATIVE_WPS = 4.73


def weight(ch: str) -> float:
    if '\u4e00' <= ch <= '\u9fff':
        return 1.0
    if ch in '，。；：！？、':
        return 0.95
    if ch.isspace():
        return 0.10
    if ch.isalnum():
        return 0.42
    return 0.15


def text_weight(s: str) -> float:
    return sum(weight(c) for c in s)


def estimate_seconds(s: str) -> float:
    return text_weight(s) / NATIVE_WPS


def bi(en: str, zh: str) -> str:
    """Stacked bilingual block: English bold-first on top, muted Chinese directly below."""
    return f'<div class="en">{en}</div><div class="zh">{zh}</div>'


def ii(en: str, zh: str) -> str:
    """Inline bilingual label for tight calculation-table left cells: EN then grey ZH in flow."""
    return f'<div class="li-line">{en} <span class="zi">{zh}</span></div>'


def _visual_text(value) -> str:
    """Escape plain text used by semantic visual helpers."""
    return _html.escape(str(value), quote=False)


def _visual_child(bs, sid: str, item: dict, fallback_anchor: str, tag: str, body: str, cls: str, off: float = 0.0) -> str:
    """Build one independently timed child; item['anchor'] is a verbatim narration phrase."""
    phrase = str(item.get("anchor") or fallback_anchor)
    return bs.el(tag, body, sid, phrase, off=off, cls=cls, track=False)


def visual_mind_map(bs, sid: str, anchor: str, center: str, branches: list,
                    off: float = -0.1, cls: str = "") -> str:
    """Create a concept map; each branch may include its own narration 'anchor'."""
    center_html = bs.el("div", _visual_text(center), sid, anchor, off=0, cls="vm-center", track=False)
    nodes = []
    for item in branches:
        detail = f'<div class="vm-detail">{_visual_text(item.get("detail"))}</div>' if item.get("detail") else ""
        body = f'<div class="vm-title">{_visual_text(item.get("title", ""))}</div>{detail}'
        nodes.append(_visual_child(bs, sid, item, anchor, "div", body, "vm-node"))
    body = center_html + f'<div class="vm-branches">{"".join(nodes)}</div>'
    return bs.el("div", body, sid, anchor, off=off, cls=f"visual-map {cls}".strip(), track=True)
def visual_flow(bs, sid: str, anchor: str, steps: list,
                off: float = -0.1, cls: str = "") -> str:
    """Create a process flow; each step and its outgoing arrow reveal at its own narration anchor."""
    cells = []
    for i, item in enumerate(steps):
        detail = f'<div class="vf-detail">{_visual_text(item.get("detail"))}</div>' if item.get("detail") else ""
        arrow = '<span class="vf-arrow" aria-hidden="true">→</span>' if i < len(steps) - 1 else ""
        body = (f'<span class="vf-num">{i + 1}</span>'
                f'<div class="vf-title">{_visual_text(item.get("title", ""))}</div>'
                f'{detail}{arrow}')
        cells.append(_visual_child(bs, sid, item, anchor, "div", body, "vf-step"))
    body = '<div class="vf-track">' + "".join(cells) + '</div>'
    return bs.el("div", body, sid, anchor, off=off,
                 cls=f"visual-flow {cls}".strip(), track=True)
def visual_decision(bs, sid: str, anchor: str, question: str,
                    yes: str, no: str, off: float = -0.1, cls: str = "",
                    yes_anchor: str = None, no_anchor: str = None) -> str:
    """Create a YES/NO split with independently timed outcomes when anchors are supplied."""
    q = bs.el("div", _visual_text(question), sid, anchor, off=0, cls="vd-question", track=False)
    y = bs.el("div", f'<span class="vd-label">YES（是）</span><div>{_visual_text(yes)}</div>',
              sid, yes_anchor or anchor, off=0, cls="vd-branch yes", track=False)
    n = bs.el("div", f'<span class="vd-label">NO（否）</span><div>{_visual_text(no)}</div>',
              sid, no_anchor or anchor, off=0, cls="vd-branch no", track=False)
    body = q + f'<div class="vd-branches">{y}{n}</div>'
    return bs.el("div", body, sid, anchor, off=off, cls=f"visual-decision {cls}".strip(), track=True)
def visual_compare(bs, sid: str, anchor: str, left_title: str, right_title: str,
                   rows: list, off: float = -0.1, cls: str = "") -> str:
    """Create matched row-major pairs so each comparison row reveals together in speech order."""
    cells = [
        bs.el("div", _visual_text(left_title), sid, anchor, off=0,
              cls="vc-head left", track=False),
        bs.el("div", _visual_text(right_title), sid, anchor, off=0,
              cls="vc-head right", track=False),
    ]
    for row in rows:
        phrase = str(row.get("anchor") or anchor)
        cells.append(bs.el("div", _visual_text(row.get("left", "")), sid, phrase,
                           off=0, cls="vc-row left", track=False))
        cells.append(bs.el("div", _visual_text(row.get("right", "")), sid, phrase,
                           off=0, cls="vc-row right", track=False))
    body = f'<div class="vc-grid">{"".join(cells)}</div>'
    return bs.el("div", body, sid, anchor, off=off,
                 cls=f"visual-compare {cls}".strip(), track=True)
def visual_bars(bs, sid: str, anchor: str, title: str, items: list,
                off: float = -0.1, cls: str = "") -> str:
    """Create proportional bars; each item may include its own narration 'anchor'."""
    heading = bs.el("div", _visual_text(title), sid, anchor, off=0, cls="vb-title", track=False)
    rows = []
    for item in items:
        value = float(item["value"])
        if not 0 <= value <= 100:
            raise ValueError(f"visual_bars value must be between 0 and 100: {value}")
        color = item.get("color", "blue")
        if color not in ("blue", "red", "green", "orange", "purple"):
            raise ValueError(f"Unsupported visual_bars color: {color}")
        body = f'<div class="vb-meta"><span>{_visual_text(item.get("label", ""))}</span><b>{value:g}%</b></div><div class="vb-track"><div class="vb-fill {color}" style="width:{value:g}%"></div></div>'
        rows.append(_visual_child(bs, sid, item, anchor, "div", body, "vb-row"))
    body = heading + f'<div class="vb-list">{"".join(rows)}</div>'
    return bs.el("div", body, sid, anchor, off=off, cls=f"visual-bars {cls}".strip(), track=True)
def visual_scenario(bs, sid: str, anchor: str, setting: str, actors: list,
                    outcome: str, off: float = -0.1, cls: str = "",
                    outcome_anchor: str = None) -> str:
    """Create a business situation; actors may include 'anchor'; outcome_anchor is optional."""
    setting_html = bs.el("div", _visual_text(setting), sid, anchor, off=0, cls="vs-setting", track=False)
    actor_html = []
    for actor in actors:
        body = (f'<span class="vs-icon">{_visual_text(actor.get("icon", "•"))}</span>'
                f'<div><b>{_visual_text(actor.get("name", ""))}</b><div class="vs-detail">{_visual_text(actor.get("role", ""))}</div></div>')
        actor_html.append(_visual_child(bs, sid, actor, anchor, "div", body, "vs-actor"))
    result = bs.el("div", f'<b>What happens?（结果）</b> {_visual_text(outcome)}', sid,
                   outcome_anchor or anchor, off=0, cls="vs-outcome", track=False)
    body = setting_html + f'<div class="vs-actors">{"".join(actor_html)}</div>' + result
    return bs.el("div", body, sid, anchor, off=off, cls=f"visual-scenario {cls}".strip(), track=True)
def visual_quiz(bs, sid: str, anchor: str, question: str, options: list,
                correct: str, explanation: str, off: float = -0.8,
                cls: str = "") -> str:
    """Create an accessible four-option active-recall checkpoint.

    options: [{id: stable-option-id, text: English-first answer}]
    correct: the stable id, never the displayed A/B/C/D letter.
    The player shuffles option nodes and assigns fresh A-D labels per attempt.
    """
    if len(options) != 4:
        raise ValueError("visual_quiz requires exactly four options.")
    ids = [str(x.get("id", "")).strip() for x in options]
    if any(not x for x in ids) or len(set(ids)) != 4:
        raise ValueError("visual_quiz option ids must be non-empty and unique.")
    if correct not in ids:
        raise ValueError("visual_quiz correct must match one option id.")
    option_html = []
    for item in options:
        oid = _html.escape(str(item["id"]), quote=True)
        label = _visual_text(item.get("text", ""))
        option_html.append(
            f'<button type="button" class="quiz-option" data-answer="{oid}" '
            f'aria-pressed="false"><span class="quiz-letter">?</span>'
            f'<span>{label}</span></button>'
        )
    extra = (
        f' data-quiz-id="quiz-{_html.escape(sid, quote=True)}"'
        f' data-scene-id="{_html.escape(sid, quote=True)}"'
        f' data-correct="{_html.escape(correct, quote=True)}"'
        f' data-explanation="{_html.escape(str(explanation), quote=True)}"'
        f' role="group" aria-label="Section knowledge check"'
    )
    body = (
        f'<div class="quiz-kicker">QUICK CHECK（快速测验） · TEST YOUR UNDERSTANDING（检查理解）</div>'
        f'<div class="quiz-question">{_visual_text(question)}</div>'
        f'<div class="quiz-options">{"".join(option_html)}</div>'
        f'<div class="quiz-feedback" aria-live="polite"></div>'
        f'<div class="quiz-actions">'
        f'<button type="button" class="quiz-retry">Try again（再试一次） ↻</button>'
        f'<button type="button" class="quiz-continue">Continue（继续） →</button>'
        f'</div>'
    )
    return bs.el("div", body, sid, anchor, off=off, dur=0.22,
                 cls=f"quiz-card {cls}".strip(), track=True, extra=extra)


class BoardScript:
    def __init__(self, scenes_path: str, timeline_path: str = None, orientation: str = None):
        if orientation is None:
            pj = os.path.join(os.path.dirname(os.path.abspath(scenes_path)), "project.json")
            if os.path.exists(pj):
                orientation = json.load(open(pj, encoding="utf-8")).get("orientation")
        self.orientation = orientation or "portrait"
        if self.orientation not in ("portrait", "landscape"):
            raise ValueError(f"Invalid orientation {self.orientation!r}: use 'portrait' or 'landscape'.")
        self.stage_w = 1280 if self.orientation == "landscape" else 540
        self.head_w = self.stage_w - (80 if self.orientation == "landscape" else 40)
        with open(scenes_path, encoding="utf-8") as f:
            self.scenes = json.load(f)
        self.S = {sc["id"]: sc for sc in self.scenes}
        self.TL = {}
        if timeline_path and os.path.exists(timeline_path):
            with open(timeline_path, encoding="utf-8") as f:
                self.TL = {x["id"]: x for x in json.load(f)}
        self._warnings = []

    def _locate(self, sid: str, phrase: str):
        """Return (seconds_from_voice_start, char_idx) using real part_durs when available."""
        sc = self.S[sid]
        tts = sc["tts"]
        idx = tts.find(phrase)
        if idx < 0:
            raise ValueError(f"[{sid}] anchor phrase not found verbatim in tts: {phrase!r}")
        parts = sc.get("parts") or [tts]
        tl = self.TL.get(sid)
        if tl:
            pd = tl.get("part_durs")
            gap = float(tl.get("part_gap", 0.22))
            if pd and len(pd) == len(parts) and len(parts) > 1:
                pos, t_cur = 0, 0.0
                for k, part in enumerate(parts):
                    end = pos + len(part)
                    if idx < end:
                        tot_p = max(1e-6, text_weight(part))
                        bef_p = text_weight(part[:max(0, idx - pos)])
                        return t_cur + (bef_p / tot_p) * pd[k], idx
                    pos = end
                    t_cur += pd[k] + gap
            tot = max(1e-6, text_weight(tts))
            return (text_weight(tts[:idx]) / tot) * tl["dur"], idx
        # Pre-TTS layout estimate at native 1.0x rate
        pos, t_cur = 0, 0.0
        for part in parts:
            end = pos + len(part)
            if idx < end:
                return t_cur + estimate_seconds(part[:max(0, idx - pos)]), idx
            pos = end
            t_cur += estimate_seconds(part) + 0.22
        return estimate_seconds(tts[:idx]), idx

    def frac(self, sid: str, phrase: str) -> float:
        sec, _ = self._locate(sid, phrase)
        dur = self.TL[sid]["dur"] if sid in self.TL else estimate_seconds(self.S[sid]["tts"])
        return round(sec / max(0.01, dur), 5)

    def at(self, sid: str, phrase: str, off: float = -0.25) -> float:
        sec, _ = self._locate(sid, phrase)
        dur = self.TL[sid]["dur"] if sid in self.TL else estimate_seconds(self.S[sid]["tts"])
        return round(max(-0.25, min(dur - 0.35, sec + off)), 3)

    def el(self, tag: str, content: str, sid: str, phrase: str, off: float = -0.25,
           kind: str = "pop", dur: float = 0.35, cls: str = "", track: bool = False,
           ink: str = "black", style: str = "", timing: str = "frac", extra: str = "") -> str:
        if kind == "draw" or tag == "path":
            raise ValueError("Use bs.svg_path() / bs.path() for SVG strokes; never emit raw <path> outside <svg>.")
        attr = f'data-at="{self.at(sid, phrase, off)}"' if timing == "abs" else f'data-frac="{self.frac(sid, phrase)}" data-off="{off}"'
        tr = ' data-track="1"' if track else ""
        st = f' style="{style}"' if style else ""
        cl = f"anim {cls}".strip()
        anc = _html.escape(phrase, quote=True)
        return (f'<{tag} class="{cl}" {attr} data-anchor="{anc}" data-kind="{kind}" '
                f'data-dur="{dur}" data-ink="{ink}"{tr}{st}{extra}>{content}</{tag}>')

    def path(self, d: str, sid: str, phrase: str, off: float = -0.2, dur: float = 0.5,
             color: str = "#D6353B", w: float = 3.0, timing: str = "frac") -> str:
        """Inner <path> with pathLength=1. ALWAYS embed inside an <svg> via svg_path()."""
        attr = f'data-at="{self.at(sid, phrase, off)}"' if timing == "abs" else f'data-frac="{self.frac(sid, phrase)}" data-off="{off}"'
        ink = "blue" if color.upper() == "#1D5BD6" else ("black" if color.upper() == "#1E2430" else "red")
        anc = _html.escape(phrase, quote=True)
        return (f'<path class="anim drawpath" d="{d}" pathLength="1" {attr} data-anchor="{anc}" '
                f'data-kind="draw" data-dur="{dur}" data-ink="{ink}" stroke="{color}" stroke-width="{w}" '
                f'fill="none" stroke-linecap="round" stroke-linejoin="round"/>')

    def hl(self, sid: str, phrase: str, text: str, off: float = -0.15, dur: float = 0.45,
           color: str = "red", timing: str = "frac") -> str:
        """Reveal a key term with font-level emphasis only; never paints a background.
        color: 'red' (default) | 'pink' | 'sky'. Anchor must occur in narration order."""
        attr = f'data-at="{self.at(sid, phrase, off)}"' if timing == "abs" else f'data-frac="{self.frac(sid, phrase)}" data-off="{off}"'
        anc = _html.escape(phrase, quote=True)
        ccls = f" {color}" if color in ("pink", "sky") else ""
        return (f'<span class="hl-pen anim{ccls}" {attr} data-anchor="{anc}" data-kind="hl" '
                f'data-dur="{dur}" data-ink="red">{text}</span>')

    def ul(self, sid: str, phrase: str, text: str, off: float = -0.15, dur: float = 0.40,
           color: str = "#D6353B", w: float = 2.5, timing: str = "frac") -> str:
        """Hand-drawn wavy marker UNDERLINE under an inline key term or trap condition."""
        attr = f'data-at="{self.at(sid, phrase, off)}"' if timing == "abs" else f'data-frac="{self.frac(sid, phrase)}" data-off="{off}"'
        ink = "blue" if color.upper() == "#1D5BD6" else ("black" if color.upper() == "#1E2430" else "red")
        anc = _html.escape(phrase, quote=True)
        d = "M2,5 C18,1 36,7 52,3.5 C68,1 84,6 98,3"
        return (f'<span class="ul-wrap">{text}'
                f'<svg class="ul-svg" viewBox="0 0 100 8" preserveAspectRatio="none">'
                f'<path class="anim drawpath" d="{d}" pathLength="1" {attr} data-anchor="{anc}" '
                f'data-kind="draw" data-dur="{dur}" data-ink="{ink}" stroke="{color}" stroke-width="{w}" '
                f'vector-effect="non-scaling-stroke" fill="none" stroke-linecap="round"/></svg></span>')

    def circle(self, sid: str, phrase: str, text: str, off: float = -0.10, dur: float = 0.60,
               color: str = "#D6353B", w: float = 2.6, timing: str = "frac") -> str:
        """Hand-drawn continuous closed RED-PEN CIRCLE around a decisive number or key conclusion.
        Use for key figures (800,000 · Gap = 0 · SPI 0.08 · 80–90%) and final recommendations."""
        attr = f'data-at="{self.at(sid, phrase, off)}"' if timing == "abs" else f'data-frac="{self.frac(sid, phrase)}" data-off="{off}"'
        ink = "blue" if color.upper() == "#1D5BD6" else "red"
        anc = _html.escape(phrase, quote=True)
        d = ("M50,3 C22,2 4,8 4,20 C4,31 24,37 50,37 "
             "C76,37 96,31 96,20 C96,8 78,2 50,3 Z")
        return (f'<span class="circ-wrap"><span class="circ-txt">{text}</span>'
                f'<svg class="circ-svg" viewBox="0 0 100 40" preserveAspectRatio="none">'
                f'<path class="anim drawpath" d="{d}" pathLength="1" {attr} data-anchor="{anc}" '
                f'data-kind="draw" data-dur="{dur}" data-ink="{ink}" stroke="{color}" stroke-width="{w}" '
                f'vector-effect="non-scaling-stroke" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></span>')

    def svg_path(self, d: str, viewbox: str, cls: str, sid: str, phrase: str, off: float = -0.2,
                 dur: float = 0.5, color: str = "#D6353B", w: float = 3.0, style: str = "") -> str:
        st = f' style="{style}"' if style else ""
        return f'<svg class="{cls}" viewBox="{viewbox}"{st}>{self.path(d, sid, phrase, off, dur, color, w)}</svg>'

    def scene(self, sid: str, body_html: str, underline_color: str = None, fill: bool = True) -> str:
        """Emit one board. With fill=True (default), wraps blocks in .fill-col so cards/grids/tables
        stretch evenly from the top banner all the way down to the bottom takeaway (no dead space)."""
        sc = self.S[sid]
        col = underline_color or ("#D6353B" if sc.get("hot") else "#1D5BD6")
        head_en = _html.escape(sc["head_en"])
        head_zh = _html.escape(sc.get("head_zh", ""))
        first_anchor = sc.get("head_anchor") or sc["tts"][:8]
        if first_anchor not in sc["tts"]:
            first_anchor = sc["tts"][:4]
        W = self.head_w
        ul_d = f"M2,3 C{W*0.26:.0f},1 {W*0.67:.0f},5 {W-2:.0f},2"
        ul = self.svg_path(
            ul_d, f"0 0 {W} 7", "head-ul", sid, first_anchor,
            off=-0.35, dur=0.45, color=col, w=3.0 if self.orientation == "landscape" else 2.6
        )
        if fill and 'class="fill-col"' not in body_html[:80]:
            body_html = f'<div class="fill-col">{body_html}</div>'
        return (f'<section class="scene" id="scene-{_html.escape(sid)}">'
                f'<div class="scene-head"><div class="head-en">{head_en}</div>{ul}'
                f'<div class="head-zh">{head_zh}</div></div>'
                f'<div class="canvas">{body_html}</div></section>')

    def validate_all(self, scenes_html: str, min_gap_sec: float = 0.9) -> list:
        """Enforce: every animated anchor exists in script AND DOM order == spoken order."""
        chunks = re.split(r'<section class="scene" id="scene-([^"]+)">', scenes_html)
        # chunks = ['', sid1, html1, sid2, html2, ...]
        for i in range(1, len(chunks), 2):
            sid, frag = chunks[i], chunks[i + 1]
            frag = frag.split('</section>', 1)[0]
            # Collect (anchor, is_header_underline) so underline + first block may co-animate
            tagged = re.findall(r'<(?:path|div|span|tr|section)[^>]*data-anchor="([^"]*)"[^>]*>', frag)
            anchors = []
            for m in re.finditer(r'(<svg class="head-ul"[^>]*>.*?</svg>)|(<(?:path|div|span|tr)[^>]*data-anchor="([^"]*)"[^>]*>)', frag, re.S):
                if m.group(1):
                    hm = re.search(r'data-anchor="([^"]*)"', m.group(1))
                    if hm:
                        anchors.append((_html.unescape(hm.group(1)), True))
                else:
                    anchors.append((_html.unescape(m.group(3)), False))
            prev_idx, prev_sec = -1, -1e9
            for a, is_ul in anchors:
                sec, idx = self._locate(sid, a)
                if idx < prev_idx:
                    raise ValueError(
                        f"[{sid}] AV ORDER VIOLATION: anchor {a!r} (char {idx}) appears in DOM after an anchor at char {prev_idx}. "
                        f"Reorder the board HTML or the narration so visual reveal order matches speech."
                    )
                if (not is_ul) and idx > prev_idx and prev_sec > -1e8 and (sec - prev_sec) < min_gap_sec:
                    self._warnings.append(
                        f"[{sid}] tight reveal spacing ({sec - prev_sec:.2f}s < {min_gap_sec}s) before {a!r}; "
                        f"add a short phrase or merge the two visual blocks."
                    )
                prev_idx = max(prev_idx, idx)
                if not is_ul:
                    prev_sec = sec
        return self._warnings
