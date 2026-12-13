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
        "Manufacturing Costs（制造成本）",
        [
            {"title": "Direct Materials（直接材料）", "detail": "Materials traceable to each product（可追溯至单个产品的材料）", "anchor": "Direct Materials"},
            {"title": "Direct Labour（直接人工）", "detail": "Labour directly making the product（直接参与产品制造的人工）", "anchor": "Direct Labour"},
            {"title": "Manufacturing Overhead（制造费用）", "detail": "Indirect production costs（间接生产成本）", "anchor": "Manufacturing Overhead"}
        ]
    ) + quiz_card("s0")),
    bs.scene("s1", visual_scenario(
        bs, "s1", "A bakery produces bread",
        "Bakery · Production floor（面包店 · 生产区）",
        [
            {"icon": "🌾", "name": "Flour（面粉）", "role": "Ingredient used in each loaf（每条面包使用的原料）", "anchor": "Flour is used in each loaf"},
            {"icon": "👩‍🍳", "name": "Bakers（面包师）", "role": "Make the bread（负责制作面包）", "anchor": "bakers make the bread"},
            {"icon": "⚡", "name": "Electricity（电力）", "role": "Powers the production area（为生产区供电）", "anchor": "factory electricity powers the production area"}
        ],
        "Map each visible item to its cost category（将每项投入归类至相应成本类别）",
        outcome_anchor="production area."
    ) + quiz_card("s1")),
    bs.scene("s2", visual_flow(
        bs, "s2", "First, identify the production costs",
        [
            {"title": "Identify（识别）", "detail": "List production costs（列出生产成本）", "anchor": "First, identify"},
            {"title": "Trace（追踪）", "detail": "Can it be linked to one product?（能否追溯至单一产品？）", "anchor": "Next, decide"},
            {"title": "Classify（分类）", "detail": "Direct or indirect（直接或间接）", "anchor": "Finally, classify"}
        ]
    ) + quiz_card("s2")),
    bs.scene("s3", visual_decision(
        bs, "s3", "Can the cost be traced directly and economically",
        "Can the cost be traced directly and economically to one product?（成本能否直接且经济地追溯至单一产品？）",
        "Direct Cost（直接成本） · Traceable to one product（可追溯至单一产品）",
        "Indirect Cost（间接成本） · Shared / not economically traceable（共同承担／无法经济地追溯）",
        yes_anchor="If yes", no_anchor="If no"
    ) + quiz_card("s3")),
    bs.scene("s4", visual_compare(
        bs, "s4", "Direct materials can be traced to a product",
        "Direct Materials（直接材料）", "Factory Electricity（工厂电力）",
        [
            {"left": "Traceable to one product（可追溯至单一产品）", "right": "Shared across production（由整个生产过程共同承担）", "anchor": "Direct materials can be traced to a product"},
            {"left": "Example: flour in a loaf（例：面包中的面粉）", "right": "Example: factory power（例：工厂电力）", "anchor": "factory electricity supports production but is shared across products"}
        ]
    ) + quiz_card("s4")),
    bs.scene("s5", visual_bars(
        bs, "s5", "Assume these illustrative figures",
        "Illustrative share of total manufacturing cost（制造总成本的示例比例）",
        [
            {"label": "Direct Materials（直接材料）", "value": 40, "color": "blue", "anchor": "Direct Materials are 40 percent"},
            {"label": "Direct Labour（直接人工）", "value": 30, "color": "green", "anchor": "Direct Labour is 30 percent"},
            {"label": "Manufacturing Overhead（制造费用）", "value": 30, "color": "orange", "anchor": "Manufacturing Overhead is 30 percent"}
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
