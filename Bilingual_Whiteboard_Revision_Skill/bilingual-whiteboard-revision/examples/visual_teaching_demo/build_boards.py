import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "scripts"))
from board_helpers import (
    BoardScript, visual_mind_map, visual_flow, visual_decision,
    visual_compare, visual_bars, visual_scenario, visual_quiz
)

bs = BoardScript(os.path.join(HERE, "scenes.json"), os.path.join(HERE, "timeline.json"))

boards = [
    bs.scene("s0", visual_mind_map(
        bs, "s0", "Manufacturing costs include three main categories",
        "Manufacturing Costs",
        [
            {"title": "Direct Materials", "detail": "Materials traceable to each product"},
            {"title": "Direct Labour", "detail": "Labour directly making the product"},
            {"title": "Manufacturing Overhead", "detail": "Indirect production costs"}
        ]
    ) + visual_quiz(bs, "s0", "Manufacturing Overhead.", "Which three categories make up manufacturing costs?", [{"id":"a","text":"Materials, labour and selling costs"},{"id":"b","text":"Direct Materials, Direct Labour and Manufacturing Overhead"},{"id":"c","text":"Factory rent, advertising and tax"},{"id":"d","text":"Assets, liabilities and equity"}], "b", "Manufacturing costs comprise Direct Materials, Direct Labour and Manufacturing Overhead.")),
    bs.scene("s1", visual_scenario(
        bs, "s1", "A bakery produces bread",
        "Bakery · Production floor",
        [
            {"icon": "🌾", "name": "Flour", "role": "Ingredient used in each loaf"},
            {"icon": "👩‍🍳", "name": "Bakers", "role": "Make the bread"},
            {"icon": "⚡", "name": "Electricity", "role": "Powers the production area"}
        ],
        "Map each visible item to its cost category."
    ) + visual_quiz(bs, "s1", "production area.", "The bakery uses electricity to power the whole production area. How should it be classified?", [{"id":"a","text":"Direct Materials"},{"id":"b","text":"Direct Labour"},{"id":"c","text":"Manufacturing Overhead"},{"id":"d","text":"Selling and Distribution Expense"}], "c", "Factory electricity is an indirect production cost shared across products.")),
    bs.scene("s2", visual_flow(
        bs, "s2", "First, identify the production costs",
        [
            {"title": "Identify", "detail": "List production costs"},
            {"title": "Trace", "detail": "Can it be linked to one product?"},
            {"title": "Classify", "detail": "Direct or indirect"}
        ]
    ) + visual_quiz(bs, "s2", "direct and indirect costs.", "What should you do first when classifying production costs?", [{"id":"a","text":"Identify the production costs"},{"id":"b","text":"Calculate selling price"},{"id":"c","text":"Prepare the income statement"},{"id":"d","text":"Allocate all costs equally"}], "a", "Identify production costs before deciding whether each is direct or indirect.")),
    bs.scene("s3", visual_decision(
        bs, "s3", "Can the cost be traced directly and economically",
        "Can the cost be traced directly and economically to one product?",
        "Direct Cost · Traceable to one product",
        "Indirect Cost · Shared / not economically traceable"
    ) + visual_quiz(bs, "s3", "indirect cost.", "A cost can be traced directly and economically to one product. What is it?", [{"id":"a","text":"An indirect cost"},{"id":"b","text":"A period cost"},{"id":"c","text":"A fixed cost in every case"},{"id":"d","text":"A direct cost"}], "d", "A cost traced directly and economically to one product is a direct cost.")),
    bs.scene("s4", visual_compare(
        bs, "s4", "Direct materials can be traced to a product",
        "Direct Materials", "Factory Electricity",
        [
            {"left": "Can be traced to a product", "right": "Supports production generally"},
            {"left": "Example: flour in a loaf", "right": "Example: factory power"},
            {"left": "Direct cost", "right": "Indirect cost"}
        ]
    ) + visual_quiz(bs, "s4", "shared across products.", "Which example is normally an indirect production cost?", [{"id":"a","text":"Flour used in a specific loaf"},{"id":"b","text":"Factory electricity shared across products"},{"id":"c","text":"A material uniquely traceable to one unit"},{"id":"d","text":"Direct labour on one product"}], "b", "Factory electricity supports production generally and is not economically traced to one product.")),
    bs.scene("s5", visual_bars(
        bs, "s5", "Assume these illustrative figures",
        "Illustrative share of total manufacturing cost",
        [
            {"label": "Direct Materials", "value": 40, "color": "blue"},
            {"label": "Direct Labour", "value": 30, "color": "green"},
            {"label": "Manufacturing Overhead", "value": 30, "color": "orange"}
        ]
    ) + visual_quiz(bs, "s5", "total manufacturing cost.", "Using the illustrative figures, what percentage is Manufacturing Overhead?", [{"id":"a","text":"40%"},{"id":"b","text":"20%"},{"id":"c","text":"30%"},{"id":"d","text":"50%"}], "c", "The example assigns 30% to Manufacturing Overhead; these figures are illustrative."))
]

html = "".join(boards)
warnings = bs.validate_all(html)
out = os.path.join(HERE, "boards.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print(f"boards.html written: {len(boards)} visual boards")
for warning in warnings:
    print("WARNING:", warning)
