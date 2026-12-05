"""Assemble scenes.json for the SFMC 2053 Week 2 full-mode whiteboard lesson.

Invariants enforced here (they are hard gates downstream):
  * tts == "".join(parts)   -- built, never typed twice
  * every _anchor / cue phrase is verbatim inside tts
  * anchors appear in tts in the declared DOM order
  * each TTS part is <= 730 chars (tool-safe chunking)
Short boards are auto-merged into a single TTS part to conserve quota.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "bilingual-whiteboard-revision", "scripts"))

from scenes_inc import SCENES as INC
from scenes_eff import SCENES as EFF
from scenes_veil import SCENES as VEIL
from board_helpers import text_weight, estimate_seconds

MERGE_LIMIT = 700   # chars: below this a board becomes ONE TTS call
PART_LIMIT = 700    # chars: ceiling per TTS call (skill guidance 400-700)
SENT_ENDS = "。！？；.!?;"


def repack(text, limit=PART_LIMIT):
    """Re-pack a board's narration into the FEWEST chunks of <= `limit` chars,
    breaking only at sentence boundaries (。！？；) and falling back to commas.
    Pure string surgery: "".join(result) == text, so cue/anchor indices never drift.
    Fewer, fuller chunks = fewer TTS calls = fewer turns, while staying under the
    ~850-char threshold where content-filter false positives climb.
    """
    if len(text) <= limit:
        return [text]

    # Tokenise into sentence-ending units, keeping the delimiter attached.
    units, buf = [], ""
    for ch in text:
        buf += ch
        if ch in SENT_ENDS:
            units.append(buf)
            buf = ""
    if buf:
        units.append(buf)

    # Any single unit still over the limit gets comma-split.
    fine = []
    for u in units:
        while len(u) > limit:
            cut = u.rfind("，", 0, limit + 1) + 1
            if cut <= 0:
                cut = limit
            fine.append(u[:cut])
            u = u[cut:]
        if u:
            fine.append(u)

    chunks, cur = [], ""
    for u in fine:
        if cur and len(cur) + len(u) > limit:
            chunks.append(cur)
            cur = u
        else:
            cur += u
    if cur:
        chunks.append(cur)
    return chunks


ALL = INC + EFF + VEIL
out = []
for sc in ALL:
    tts = "".join(sc["parts"])

    # Ignore the hand-split parts and re-pack from the joined narration: this both
    # merges short boards into one call and fills long boards to the chunk ceiling.
    parts = repack(tts)
    for k, p in enumerate(parts):
        assert len(p) <= PART_LIMIT, f"[{sc['id']}] part {k+1} still too long: {len(p)} chars"
    assert "".join(parts) == tts

    for cue in sc.get("cues", []):
        assert cue[0] in tts, f"[{sc['id']}] cue phrase not verbatim in tts: {cue[0]!r}"
    prev = -1
    for a in sc.get("_anchors", []):
        i = tts.find(a)
        assert i >= 0, f"[{sc['id']}] anchor not verbatim in tts: {a!r}"
        assert i >= prev, f"[{sc['id']}] anchor order violation: {a!r} @ {i} after {prev}"
        prev = max(prev, i)

    rec = {"id": sc["id"], "chip": str(len(out) + 1), "pill": sc["pill"], "group": sc["group"],
           "head_en": sc["head_en"], "head_zh": sc["head_zh"],
           "tts": tts, "parts": parts, "cues": sc.get("cues", [])}
    if sc.get("hot"):
        rec["hot"] = True
    rec["_anchors"] = sc.get("_anchors", [])
    out.append(rec)

json.dump(out, open(os.path.join(HERE, "scenes.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

tot = 0.0
calls = 0
for r in out:
    w = text_weight(r["tts"])
    s = estimate_seconds(r["tts"])
    tot += w
    calls += len(r["parts"])
    tag = "  <-- LONG" if s > 150 else ""
    print(f"{r['id']:5s} {r['group']:5s} w={w:7.1f} est={s:6.1f}s parts={len(r['parts'])} "
          f"chars={len(r['tts']):5d} blocks={len(r['_anchors'])}{tag}")
run = tot / 4.73 + 0.7 * len(out)
print(f"\nBOARDS = {len(out)}   weight = {tot:.0f}   est speech = {tot/4.73:.0f}s")
print(f"est runtime = {run:.0f}s = {int(run//60)}:{run%60:04.1f}")
print(f"TTS calls = {calls}  (~{-(-calls//9)} turns at 9/turn)")
print("scenes.json written")
