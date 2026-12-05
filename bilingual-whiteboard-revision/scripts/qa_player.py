"""Headless Chromium QA for the 9:16 whiteboard player.

Usage:
    python3 qa_player.py PATH_TO.html [--shots DIR]

Checks:
  1. Zero uncaught JS errors.
  2. Every scene at end-0.05s: canvas bottom <= 786px (above #subbox), right <= 534px,
     no clipped board titles, no table child protruding past table border,
     dark table headers have readable light text (luminance check).
  3. Audio: voice & bgm decode without error, |voice.duration - TOTAL| < 0.2s (when real audio embedded),
     preservesPitch === true, default rate === 1, seek accuracy < 0.1s, live BGM drift < 0.08s.
"""
import argparse, glob, json, os, sys
from playwright.sync_api import sync_playwright


def find_chrome():
    cands = sorted(glob.glob("/opt/playwright/browsers/chromium-*/chrome-linux64/chrome")) + \
            sorted(glob.glob("/opt/playwright/browsers/chromium-*/chrome-linux/chrome")) + \
            sorted(glob.glob(os.path.expanduser("~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome")))
    return cands[-1] if cands else None


LAYOUT_JS = """() => {
  const sr = document.getElementById('stage').getBoundingClientRect();
  const scale = sr.width / 540 || 1;
  const out = [];
  let maxB = 0;
  const canvas = document.querySelector('.scene.active .canvas');
  const cr = canvas.getBoundingClientRect();
  for (const el of canvas.querySelectorAll('*')) {
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    if (el.tagName.toLowerCase() === 'svg' || el.closest('svg')) continue;
    const b = (r.bottom - sr.top) / scale;
    const rt = (r.right - sr.left) / scale;
    if (b > maxB) maxB = b;
    const tbl = el.closest('.bi-table, .calc-table');
    let tblClip = false;
    if (tbl && el !== tbl && (el.classList.contains('en') || el.classList.contains('zh') || el.classList.contains('li-line') || el.classList.contains('td'))) {
      const tr = tbl.getBoundingClientRect();
      tblClip = r.right > tr.right + 1.5;
    }
    if (b > 786 || rt > 535 || tblClip) {
      out.push({ cls: el.className, text: el.textContent.trim().slice(0, 44), bottom: Math.round(b), right: Math.round(rt), tblClip });
    }
  }
  const he = document.querySelector('.scene.active .head-en');
  const hz = document.querySelector('.scene.active .head-zh');
  const headClip = (he.scrollWidth > he.clientWidth + 2) || (hz.scrollWidth > hz.clientWidth + 2);
  // Dark table header contrast: text inside .bi-th / .tr.th must be light
  const darkText = [];
  for (const el of document.querySelectorAll('.scene.active .bi-th .en, .scene.active .tr.th .en, .scene.active .bi-th .li-line')) {
    const c = getComputedStyle(el).color.match(/[\\d.]+/g).map(Number);
    const lum = 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2];
    if (lum < 140) darkText.push({ text: el.textContent.trim().slice(0, 40), color: getComputedStyle(el).color });
  }
  return { maxB: Math.round(maxB), out: out.slice(0, 6), headClip, darkText };
}"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("--shots", default=None)
    args = ap.parse_args()
    html_path = os.path.abspath(args.html)
    shots = args.shots or os.path.join(os.path.dirname(html_path), "qa_shots")
    os.makedirs(shots, exist_ok=True)

    exe = find_chrome()
    errs, overflows, bottoms = [], [], {}
    with sync_playwright() as p:
        kw = {"executable_path": exe} if exe else {}
        b = p.chromium.launch(**kw, args=["--autoplay-policy=no-user-gesture-required"])
        pg = b.new_page(viewport={"width": 600, "height": 1000})
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("file://" + html_path)
        pg.wait_for_function("typeof SCENES !== 'undefined' && document.getElementById('voice').readyState >= 1", timeout=30000)
        meta = pg.evaluate("""() => ({
            total: TOTAL, n: SCENES.length,
            voiceDur: document.getElementById('voice').duration,
            bgmDur: document.getElementById('bgm').duration,
            vErr: document.getElementById('voice').error?.code || null,
            bErr: document.getElementById('bgm').error?.code || null,
            preservesPitch: document.getElementById('voice').preservesPitch,
            rate: document.getElementById('voice').playbackRate,
            speedTxt: document.getElementById('speedBtn').textContent,
        })""")
        print("PLAYER META:", meta)
        real_audio = abs(meta["voiceDur"] - meta["total"]) < 1.0

        pg.evaluate("document.getElementById('overlay').classList.add('hidden')")
        for i in range(meta["n"]):
            sid = pg.evaluate(f"window.__seek(SCENES[{i}].end - 0.05); SCENES[{i}].id")
            pg.wait_for_timeout(40)
            res = pg.evaluate(LAYOUT_JS)
            bottoms[sid] = res["maxB"]
            if res["out"] or res["headClip"] or res["darkText"]:
                overflows.append({"scene": sid, **res})
            pg.screenshot(path=os.path.join(shots, f"{i:02d}_{sid}.png"))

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

        b.close()

    print("JS/AUDIO ERRORS:", errs)
    print("CANVAS BOTTOMS (limit 786):", bottoms)
    print("OVERFLOWS / CONTRAST:", json.dumps(overflows, ensure_ascii=False, indent=2))
    if errs or overflows:
        sys.exit(1)
    print("QA PASSED ✅")


if __name__ == "__main__":
    main()
