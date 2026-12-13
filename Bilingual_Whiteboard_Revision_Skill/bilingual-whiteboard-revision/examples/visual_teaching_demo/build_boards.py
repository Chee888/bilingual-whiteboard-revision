import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "scripts"))
from board_helpers import (
    BoardScript, visual_mind_map, visual_flow, visual_decision,
    visual_compare, visual_bars, visual_scenario, visual_quiz
)

with open(os.path.join(HERE, "scenes.json"), encoding="utf-8") as f:
    SCENES = {scene["id"]: scene for scene in json.load(f)}
bs = BoardScript(os.path.join(HERE, "scenes.json"), os.path.join(HERE, "timeline.json"))

def quiz_card(sid):
    quiz = SCENES[sid]["quiz"]
    return visual_quiz(
        bs, sid, quiz["anchor"], quiz["question"], quiz["options"],
        quiz["correct"], quiz["explanation"]
    )

boards = [
    bs.scene("s0", visual_mind_map(
        bs, "s0", "Manufacturing costs include three main categories",
        "Manufacturing Costs",
        [
            {"title": "Direct Materials", "detail": "Materials traceable to each product"},
            {"title": "Direct Labour", "detail": "Labour directly making the product"},
            {"title": "Manufacturing Overhead", "detail": "Indirect production costs"}
        ]
    ) + quiz_card("s0")),
    bs.scene("s1", visual_scenario(
        bs, "s1", "A bakery produces bread",
        "Bakery · Production floor",
        [
            {"icon": "🌾", "name": "Flour", "role": "Ingredient used in each loaf"},
            {"icon": "👩‍🍳", "name": "Bakers", "role": "Make the bread"},
            {"icon": "⚡", "name": "Electricity", "role": "Powers the production area"}
        ],
        "Map each visible item to its cost category."
    ) + quiz_card("s1")),
    bs.scene("s2", visual_flow(
        bs, "s2", "First, identify the production costs",
        [
            {"title": "Identify", "detail": "List production costs"},
            {"title": "Trace", "detail": "Can it be linked to one product?"},
            {"title": "Classify", "detail": "Direct or indirect"}
        ]
    ) + quiz_card("s2")),
    bs.scene("s3", visual_decision(
        bs, "s3", "Can the cost be traced directly and economically",
        "Can the cost be traced directly and economically to one product?",
        "Direct Cost · Traceable to one product",
        "Indirect Cost · Shared / not economically traceable"
    ) + quiz_card("s3")),
    bs.scene("s4", visual_compare(
        bs, "s4", "Direct materials can be traced to a product",
        "Direct Materials", "Factory Electricity",
        [
            {"left": "Can be traced to a product", "right": "Supports production generally"},
            {"left": "Example: flour in a loaf", "right": "Example: factory power"},
            {"left": "Direct cost", "right": "Indirect cost"}
        ]
    ) + quiz_card("s4")),
    bs.scene("s5", visual_bars(
        bs, "s5", "Assume these illustrative figures",
        "Illustrative share of total manufacturing cost",
        [
            {"label": "Direct Materials", "value": 40, "color": "blue"},
            {"label": "Direct Labour", "value": 30, "color": "green"},
            {"label": "Manufacturing Overhead", "value": 30, "color": "orange"}
        ]
    ) + quiz_card("s5"))
]

html = "".join(boards)
warnings = bs.validate_all(html)
out = os.path.join(HERE, "boards.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print(f"boards.html written: {len(boards)} visual boards")
for warning in warnings:
    print("WARNING:", warning)
