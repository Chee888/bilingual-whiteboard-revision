"""Build a browser-testable demo player with estimated timing and silent audio.

This is a layout / interaction fixture only. It is not a narrated lesson.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from board_helpers import estimate_seconds

with open(os.path.join(HERE, "scenes.json"), encoding="utf-8") as f:
    scenes = json.load(f)

timeline = []
cursor = 0.0
pre, post, gap = 0.35, 0.35, 0.22
for scene in scenes:
    parts = scene.get("parts") or [scene["tts"]]
    part_durs = [round(estimate_seconds(part), 4) for part in parts]
    speech = sum(part_durs) + gap * max(0, len(parts) - 1)
    entry = {
        "id": scene["id"],
        "start": round(cursor, 4),
        "voice_start": round(cursor + pre, 4),
        "dur": round(speech, 4),
        "part_durs": part_durs,
        "part_gap": gap,
        "weight": round(sum(len(part) for part in parts), 1),
        "estimated": True,
        "end": round(cursor + pre + speech + post, 4),
    }
    timeline.append(entry)
    cursor = entry["end"]

with open(os.path.join(HERE, "timeline.json"), "w", encoding="utf-8") as f:
    json.dump(timeline, f, ensure_ascii=False, indent=2)
    f.write("\n")

player = os.path.join(ROOT, "scripts", "build_player.py")
subprocess.run([sys.executable, player, HERE], check=True)
print("Built estimated-timing, silent-audio HTML for browser interaction QA (not a final narrated video).")
