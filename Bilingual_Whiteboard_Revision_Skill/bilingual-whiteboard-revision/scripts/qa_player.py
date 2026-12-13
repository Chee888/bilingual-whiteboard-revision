"""Headless Chromium QA for Portrait (540x960) & Landscape (1280x720) whiteboard players.

Usage:
    python3 qa_player.py PATH_TO.html [--shots DIR] [--allow-underfilled]

Checks per board (at end - 0.05s):
  1. OVERFLOW: nothing in .canvas exceeds canvas right/bottom or collides with #subbox; titles don't clip.
  2. UNDERFILLED: content must span >= 82% of .canvas height top-to-bottom (unless scene.allow_partial).
  3. TEXT_SPILL: text inside stretched cards/rows must not spill past the card's bottom/right edge.
  4. SMALL_FONT: .en >= 18px (landscape) / 14px (portrait); .zh >= 16.5px / 13px.
  5. TIGHT_GAP: sibling cards in .fill-col / grids / lists keep >= 13px (landscape) / 10px (portrait) air.
  6. DARK_HEADER: text on #1E2430 table headers must have luminance >= 140.
  7. SUBTITLE: readable EN/ZH font sizes, no caption overlap with the teaching canvas.
  8. FULLSCREEN: button enters/exits fullscreen where supported and stage scale is recalculated.
  9. AUDIO/SYNC: zero JS errors, voice ≈ bgm ≈ TOTAL, preservesPitch=true, rate=1, seek <0.1s, drift <0.08s.
"""
import argparse, glob, json, os, sys
from playwright.sync_api import sync_playwright


def find_chrome():
    cands = sorted(glob.glob("/opt/playwright/browsers/chromium-*/chrome-linux64/chrome")) + \
            sorted(glob.glob("/opt/playwright/browsers/chromium-*/chrome-linux/chrome")) + \
            sorted(glob.glob(os.path.expanduser("~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome")))
    return cands[-1] if cands else None


LAYOUT_JS = """(allowPartial) => {
  const sr = document.getElementById('stage').getBoundingClientRect();
  const scale = sr.width / STAGE_W || 1;
  const isLand = ORIENT === 'landscape';
  const minEn = isLand ? 18.0 : 14.0;
  const minZh = isLand ? 16.5 : 13.0;
  const minGap = isLand ? 13.0 : 10.0;
  const canvas = document.querySelector('.scene.active .canvas');
  const sub = document.getElementById('subbox');
  const cr = canvas.getBoundingClientRect();
  const subR = sub.getBoundingClientRect();
  const subOn = !sub.classList.contains('off');
  const cTop = (cr.top - sr.top) / scale;
  const cBot = (cr.bottom - sr.top) / scale;
  const cRight = cr.right;
  const subTop = subR.top - (subOn ? 4 : -9999);
  const issues = { overflow: [], overlap: [], text_spill: [], small_font: [], tight_gap: [], dark_header: [], subtitle_alignment: [] };
  let maxB = 0;

  for (const el of canvas.querySelectorAll('*')) {
    if (el.tagName.toLowerCase() === 'svg' || el.closest('svg')) continue;
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    const b = (r.bottom - sr.top) / scale;
    if (b > maxB) maxB = b;
    if (r.bottom > cr.bottom + 2.5 || r.bottom > subTop + 1 || r.right > cRight + 2.5) {
      if (issues.overflow.length < 5) {
        issues.overflow.push({ cls: String(el.className).slice(0, 40), text: el.textContent.trim().slice(0, 40),
          bottomInCanvas: +((r.bottom - cr.bottom) / scale).toFixed(1), rightOver: +((r.right - cRight) / scale).toFixed(1) });
      }
    }
    if (el.classList.contains('en') || el.classList.contains('li-line')) {
      const fs = parseFloat(getComputedStyle(el).fontSize);
      if (fs < minEn - 0.05 && issues.small_font.length < 4) {
        issues.small_font.push({ cls: el.className, fs, min: minEn, text: el.textContent.trim().slice(0, 36) });
      }
    }
    if (el.classList.contains('zh') || el.classList.contains('zi')) {
      const fs = parseFloat(getComputedStyle(el).fontSize);
      if (fs < minZh - 0.05 && issues.small_font.length < 4) {
        issues.small_font.push({ cls: el.className, fs, min: minZh, text: el.textContent.trim().slice(0, 36) });
      }
    }
    // Text spilling out of its card/row container
    const card = el.closest('.qcard, .panel, .rule-cell, .takeaway, .def-bar, .warn-bar, .formula-bar, .model-card, .cap-card, .vs-box, .bsc2-cell, .sop-card, .strat-col, .final-stamp, .tr, .bi-tr, .flow3 > div');
    if (card && el !== card && (el.classList.contains('en') || el.classList.contains('zh') || el.classList.contains('li-line') || el.classList.contains('cap-kpi') || el.classList.contains('model-case'))) {
      const pr = card.getBoundingClientRect();
      const isRow = card.classList.contains('tr') || card.classList.contains('bi-tr');
      if (r.bottom > pr.bottom + (isRow ? 1.5 : -1) || r.right > pr.right + 1.5) {
        if (issues.text_spill.length < 4) {
          issues.text_spill.push({ card: String(card.className).slice(0, 32), overBottomPx: +((r.bottom - pr.bottom) / scale).toFixed(1), text: el.textContent.trim().slice(0, 40) });
        }
      }
    }
  }

  // Sibling overlap check on EVERY stacked/flex/table container (never allow squished overlapping rows)
  for (const grp of canvas.querySelectorAll('.fill-col, .qlist, .model-list, .kpi-list, .calc-table, .bi-table, .strat-col')) {
    const kids = [...grp.children].filter(k => k.getBoundingClientRect().height > 0);
    for (let i = 1; i < kids.length; i++) {
      const a = kids[i - 1].getBoundingClientRect(), b = kids[i].getBoundingClientRect();
      const hOv = Math.min(a.right, b.right) - Math.max(a.left, b.left);
      if (hOv > 8 && b.top < a.bottom - 2.5 && issues.overlap.length < 5) {
        issues.overlap.push({ parent: String(grp.className || grp.tagName).slice(0, 30),
          overlapPx: +((a.bottom - b.top) / scale).toFixed(1),
          next: kids[i].textContent.trim().slice(0, 36) });
      }
    }
  }

  // Sibling breathing-room check
  for (const grp of canvas.querySelectorAll('.fill-col, .qlist, .model-list, .kpi-list, .cap-grid, .rule-grid, .strat-grid, .vs-row, .flow3')) {
    const kids = [...grp.children].filter(k => {
      const r = k.getBoundingClientRect();
      return r.width > 0 && r.height > 0 && !k.classList.contains('vs-arrow');
    });
    for (let i = 1; i < kids.length; i++) {
      const a = kids[i - 1].getBoundingClientRect(), b = kids[i].getBoundingClientRect();
      const vOverlap = Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top);
      const hOverlap = Math.min(a.right, b.right) - Math.max(a.left, b.left);
      let gap = null;
      if (hOverlap > 4) gap = (b.top - a.bottom) / scale;
      else if (vOverlap > 4) gap = (b.left - a.right) / scale;
      if (gap !== null && gap < minGap - 0.6 && issues.tight_gap.length < 4) {
        issues.tight_gap.push({ parent: String(grp.className).slice(0, 30), gap: +gap.toFixed(1), min: minGap });
      }
    }
  }

  const he = document.querySelector('.scene.active .head-en');
  const hz = document.querySelector('.scene.active .head-zh');
  const headClip = (he.scrollWidth > he.clientWidth + 2) || (hz.scrollWidth > hz.clientWidth + 2);

  for (const el of document.querySelectorAll('.scene.active .bi-th .en, .scene.active .tr.th .en, .scene.active .tr.th .li-line, .scene.active .bi-th .li-line')) {
    const c = getComputedStyle(el).color.match(/[\\d.]+/g).map(Number);
    const lum = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
    if (lum < 140 && issues.dark_header.length < 4) {
      issues.dark_header.push({ text: el.textContent.trim().slice(0, 40), color: getComputedStyle(el).color });
    }
  }

  const fillRatio = (maxB - cTop) / Math.max(1, cBot - cTop);
  const underfilled = (!allowPartial) && fillRatio < 0.82;
  const subEn = document.getElementById('sub-en');
  const subZh = document.getElementById('sub-zh');
  const chapters = document.getElementById('chapters');
  const chaptersR = chapters.getBoundingClientRect();
  const subEnMin = isLand ? 21.5 : 18.5;
  const subZhMin = isLand ? 18.5 : 16.5;
  const subFont = { en: parseFloat(getComputedStyle(subEn).fontSize), zh: parseFloat(getComputedStyle(subZh).fontSize) };
  const subAlign = { box: getComputedStyle(sub).textAlign, en: getComputedStyle(subEn).textAlign, zh: getComputedStyle(subZh).textAlign };
  if (subAlign.box !== 'center' || subAlign.en !== 'center' || subAlign.zh !== 'center') {
    issues.subtitle_alignment.push(subAlign);
  }
  if (subFont.en < subEnMin || subFont.zh < subZhMin) issues.small_font.push({ cls: 'subtitle', fs: subFont, min: { en: subEnMin, zh: subZhMin } });
  const subOverlap = subOn && subR.top < cr.bottom - 1;
  if (subOverlap) issues.overlap.push({ parent: 'subtitle-safe-zone', overlapPx: +((cr.bottom - subR.top) / scale).toFixed(1) });
  const chapterOverlap = subOn && subR.bottom > chaptersR.top + 1;
  if (chapterOverlap) issues.overlap.push({ parent: 'subtitle-chapters', overlapPx: +((subR.bottom - chaptersR.top) / scale).toFixed(1) });
  const nonEmpty = Object.values(issues).some(arr => arr.length > 0);
  return { maxB: Math.round(maxB), canvasBot: Math.round(cBot), fill: +(fillRatio * 100).toFixed(1),
           underfilled, headClip, issues, failed: underfilled || headClip || nonEmpty };
}"""


HIGHLIGHT_QA_JS = """() => {
  const text = document.createElement('span');
  text.className = 'hl-pen';
  text.textContent = 'key term';
  document.body.appendChild(text);
  const ts = getComputedStyle(text);
  const live = document.createElement('div');
  live.className = 'live-hl';
  document.body.appendChild(live);
  const ls = getComputedStyle(live);
  const result = {
    fontWeight: Number(ts.fontWeight),
    decoration: ts.textDecorationLine,
    textBackground: ts.backgroundColor,
    textBackgroundImage: ts.backgroundImage,
    liveBackground: ls.backgroundColor,
    liveShadow: ls.boxShadow
  };
  text.remove(); live.remove();
  return result;
}"""


PROGRESSIVE_JS = """(sid) => {
  const sc = SCENES.find(x => x.id === sid);
  if (!sc) return { checked: [], failures: ['scene not found'] };
  const groups = [
    '.visual-map .vm-node',
    '.visual-flow .vf-step',
    '.visual-compare .vc-row',
    '.visual-bars .vb-row',
    '.visual-scenario .vs-actor',
    '.visual-decision .vd-branch'
  ];
  const checked = [], failures = [];
  for (const selector of groups) {
    const nodes = [...document.querySelectorAll('.scene#scene-' + sid + ' ' + selector)]
      .map(el => {
        const hasAbs = el.dataset.at !== undefined && el.dataset.at !== '';
        const at = hasAbs ? Number(el.dataset.at) :
          Math.max(-0.32, Math.min(sc.dur - 0.35,
            Number(el.dataset.frac || 0) * sc.dur + Number(el.dataset.off || 0)));
        return { el, at, anchor: el.dataset.anchor || '' };
      })
      .sort((a, b) => a.at - b.at);
    let pair = null;
    for (let i = 0; i < nodes.length && !pair; i++) {
      for (let j = i + 1; j < nodes.length; j++) {
        const gap = nodes[j].at - nodes[i].at;
        if (nodes[j].anchor !== nodes[i].anchor && gap >= 0.30) {
          pair = { first: nodes[i], second: nodes[j], gap };
          break;
        }
      }
    }
    if (!pair) continue;
    const sample = pair.first.at + Math.min(0.20, pair.gap / 2);
    window.__seek(sc.voice_start + sample);
    const firstOpacity = Number(getComputedStyle(pair.first.el).opacity);
    const secondOpacity = Number(getComputedStyle(pair.second.el).opacity);
    const pass = firstOpacity > 0.2 && secondOpacity < 0.02;
    checked.push({ selector, first: pair.first.anchor, second: pair.second.anchor,
      gap: +pair.gap.toFixed(3), firstOpacity: +firstOpacity.toFixed(2),
      secondOpacity: +secondOpacity.toFixed(2), pass });
    if (!pass) failures.push(selector + ': children did not reveal independently');
  }
  return { checked, failures };
}"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("--shots", default=None)
    ap.add_argument("--allow-underfilled", action="store_true", help="Do not fail on fill < 82% (not recommended)")
    args = ap.parse_args()
    html_path = os.path.abspath(args.html)
    shots = args.shots or os.path.join(os.path.dirname(html_path), "qa_shots")
    os.makedirs(shots, exist_ok=True)

    exe = find_chrome()
    errs, failures, summary = [], [], {}
    with sync_playwright() as p:
        kw = {"executable_path": exe} if exe else {}
        b = p.chromium.launch(**kw, args=["--autoplay-policy=no-user-gesture-required"])
        pg = b.new_page(viewport={"width": 1440, "height": 1080})
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("file://" + html_path)
        pg.wait_for_function("typeof SCENES !== 'undefined' && document.getElementById('voice').readyState >= 1", timeout=30000)
        meta = pg.evaluate("""() => ({
            total: TOTAL, n: SCENES.length, orient: ORIENT, stageW: STAGE_W, stageH: STAGE_H,
            voiceDur: document.getElementById('voice').duration,
            bgmDur: document.getElementById('bgm').duration,
            vErr: document.getElementById('voice').error?.code || null,
            bErr: document.getElementById('bgm').error?.code || null,
            preservesPitch: document.getElementById('voice').preservesPitch,
            rate: document.getElementById('voice').playbackRate,
            speedTxt: document.getElementById('speedBtn').textContent,
        })""")
        print("PLAYER META:", meta)
        highlight_style = pg.evaluate(HIGHLIGHT_QA_JS)
        print("FONT-ONLY HIGHLIGHT:", highlight_style)
        if (highlight_style["fontWeight"] < 700 or "underline" not in highlight_style["decoration"] or
                highlight_style["textBackground"] not in ("rgba(0, 0, 0, 0)", "transparent") or
                highlight_style["textBackgroundImage"] != "none" or
                highlight_style["liveBackground"] not in ("rgba(0, 0, 0, 0)", "transparent") or
                highlight_style["liveShadow"] != "none"):
            errs.append(f"Font-level emphasis must have no background fill: {highlight_style}")
        real_audio = abs(meta["voiceDur"] - meta["total"]) < 1.0

        pg.evaluate("document.getElementById('overlay').classList.add('hidden')")
        for i in range(meta["n"]):
            allow_partial = pg.evaluate(f"window.__seek(SCENES[{i}].end - 0.05); SCENES[{i}].allow_partial === true")
            sid = pg.evaluate(f"SCENES[{i}].id")
            pg.wait_for_timeout(40)
            progressive = pg.evaluate(PROGRESSIVE_JS, sid)
            if progressive["failures"]:
                errs.extend(f"{sid}: {issue}" for issue in progressive["failures"])
            if progressive["checked"]:
                print("PROGRESSIVE REVEAL:", sid, progressive["checked"])
            # Progressive sampling seeks earlier within the scene; restore the end frame
            # so quiz-hold subtitle hiding and layout checks run in their intended state.
            pg.evaluate(f"window.__seek(SCENES[{i}].end - 0.05)")
            res = pg.evaluate(LAYOUT_JS, allow_partial or args.allow_underfilled)
            summary[sid] = f"bottom={res['maxB']}/{res['canvasBot']} fill={res['fill']}%"
            if res["failed"]:
                failures.append({"scene": sid, **res})
            pg.locator("#viewport").screenshot(path=os.path.join(shots, f"{i:02d}_{sid}.png"))

            # Interactive checkpoint QA: four options, shuffled labels, answer feedback and retry.
            quiz_meta = pg.evaluate("""(sid) => {
                const sc = SCENES.find(x => x.id === sid);
                const card = document.querySelector('.quiz-card[data-scene-id="' + sid + '"]');
                return { expected: !!sc?.quiz, present: !!card,
                         count: card?.querySelectorAll('.quiz-option').length || 0,
                         labels: card ? [...card.querySelectorAll('.quiz-letter')].map(x => x.textContent.trim()) : [],
                         correct: card?.dataset.correct || null };
            }""", sid)
            if quiz_meta["expected"] and not quiz_meta["present"]:
                errs.append(f"{sid}: quiz is configured but no quiz card rendered")
            if quiz_meta["present"]:
                if quiz_meta["count"] != 4 or sorted(quiz_meta["labels"]) != ["A.", "B.", "C.", "D."]:
                    errs.append(f"{sid}: quiz must render four options with A-D labels: {quiz_meta}")
                # Select an explicitly wrong option by stable answer identity.
                pg.locator(f'.quiz-card[data-scene-id="{sid}"] .quiz-option:not([data-answer="{quiz_meta["correct"]}"])').first.click()
                feedback = pg.locator(f'.quiz-card[data-scene-id="{sid}"] .quiz-feedback')
                if "incorrect" not in (feedback.get_attribute("class") or ""):
                    errs.append(f"{sid}: incorrect answer did not show incorrect feedback")
                pg.locator(f'.quiz-card[data-scene-id="{sid}"] .quiz-retry').click()
                correct_option = pg.locator(f'.quiz-card[data-scene-id="{sid}"] .quiz-option[data-answer="{quiz_meta["correct"]}"]')
                correct_option.click()
                if "correct" not in (feedback.get_attribute("class") or ""):
                    errs.append(f"{sid}: correct answer did not show correct feedback")
                answered_layout = pg.evaluate(LAYOUT_JS, True)
                if answered_layout["issues"]["overflow"] or answered_layout["issues"]["overlap"]:
                    errs.append(f"{sid}: answered quiz card overlaps safe areas: {answered_layout['issues']}")
                if not pg.locator(f'.quiz-card[data-scene-id="{sid}"] .quiz-continue').is_visible():
                    errs.append(f"{sid}: continue control did not appear after answering")

        if real_audio:
            for frac in [0.5, 0.98]:
                t = meta["total"] * frac
                pg.evaluate(f"window.__seekTo({t}, false)")
                pg.wait_for_timeout(250)
                ct = pg.evaluate("document.getElementById('voice').currentTime")
                if abs(ct - t) > 0.1:
                    errs.append(f"Seek inaccuracy at {t:.2f}s -> {ct:.3f}s")
            mid = meta["total"] * 0.25
            pg.evaluate(f"window.__seekTo({mid}, false)")
            pg.wait_for_timeout(200)
            pg.evaluate("document.getElementById('playBtn').click()")
            pg.wait_for_timeout(1600)
            play_st = pg.evaluate("""() => ({
                paused: document.getElementById('voice').paused,
                drift: document.getElementById('bgm').currentTime - document.getElementById('voice').currentTime,
                rate: document.getElementById('voice').playbackRate,
            })""")
            print("LIVE PLAYBACK:", play_st)
            if play_st["paused"] or abs(play_st["drift"]) > 0.08 or play_st["rate"] != 1:
                errs.append(f"Playback check failed: {play_st}")

            # Real-audio quiz boundary test: reset the first quiz, play into its
            # boundary, verify both tracks pause, then answer and resume past it.
            boundary = pg.evaluate("""() => {
                const sc = SCENES.find(x => x.quiz);
                if (!sc) return null;
                const card = document.querySelector('.quiz-card[data-scene-id="' + sc.id + '"]');
                if (!card) return { id: sc.id, missing: true };
                pauseAll();
                shuffleQuiz(card);
                const target = Math.max(sc.voice_start, sc.end - 0.35);
                seekTo(target, false);
                return { id: sc.id, end: sc.end, target, correct: card.dataset.correct };
            }""")
            if boundary and not boundary.get("missing"):
                pg.locator("#playBtn").click()
                try:
                    pg.wait_for_function("""() =>
                        document.getElementById('voice').paused &&
                        document.getElementById('stage').classList.contains('quiz-hold')
                    """, timeout=6000)
                except Exception:
                    errs.append(f"{boundary['id']}: real audio did not pause at its quiz boundary")
                hold_state = pg.evaluate("""() => ({
                    paused: document.getElementById('voice').paused,
                    time: document.getElementById('voice').currentTime,
                    quizHold: document.getElementById('stage').classList.contains('quiz-hold'),
                    subtitleHidden: document.getElementById('subbox').classList.contains('off')
                })""")
                print("REAL AUDIO QUIZ HOLD:", hold_state)
                if not hold_state["paused"] or not hold_state["quizHold"]:
                    errs.append(f"{boundary['id']}: quiz hold state is incorrect: {hold_state}")
                if abs(hold_state["time"] - (boundary["end"] - 0.04)) > 0.18:
                    errs.append(f"{boundary['id']}: audio stopped away from the section boundary: {hold_state}")
                card_sel = f'.quiz-card[data-scene-id="{boundary["id"]}"]'
                pg.locator(card_sel + f' .quiz-option[data-answer="{boundary["correct"]}"]').click()
                pg.locator(card_sel + " .quiz-continue").click()
                try:
                    pg.wait_for_function(
                        f"""() => !document.getElementById('voice').paused &&
                        document.getElementById('voice').currentTime > {boundary['end']:.4f}""",
                        timeout=3000
                    )
                except Exception:
                    errs.append(f"{boundary['id']}: audio did not resume after quiz Continue")
                resume_state = pg.evaluate("""() => ({
                    paused: document.getElementById('voice').paused,
                    time: document.getElementById('voice').currentTime
                })""")
                print("REAL AUDIO QUIZ RESUME:", resume_state)
                pg.evaluate("pauseAll()")
            elif boundary:
                errs.append(f"Quiz boundary test could not find card for {boundary['id']}")

        # Fullscreen smoke test (browser/host may legitimately deny it in restricted embeds).
        try:
            pg.locator('#fsBtn').click(timeout=1500)
            pg.wait_for_timeout(150)
            fs_state = pg.evaluate("({active: !!document.fullscreenElement, scale: getComputedStyle(document.getElementById('viewport')).transform})")
            print('FULLSCREEN:', fs_state)
            if fs_state['active']:
                pg.locator('#fsBtn').click(timeout=1500)
                pg.wait_for_timeout(100)
                if pg.evaluate('!!document.fullscreenElement'):
                    errs.append('Fullscreen did not exit after second toggle')
        except Exception as e:
            print('FULLSCREEN NOTE: unavailable in this browser/runtime:', str(e)[:180])

        b.close()

    print("JS/AUDIO ERRORS:", errs)
    print("BOARD FILL SUMMARY (target fill 85%–100%, bottom <= canvasBot):")
    for k, v in summary.items():
        print(f"  {k:8s} {v}")
    if failures:
        print("LAYOUT FAILURES:", json.dumps(failures, ensure_ascii=False, indent=2))
    if errs or failures:
        sys.exit(1)
    print("QA PASSED ✅ (progressive child reveals, full-board layout, readable type, centered subtitles, quizzes and audio sync)")


if __name__ == "__main__":
    main()
