"""Unit tests for concept-driven visual HTML helpers.

Run: python -m unittest discover -s scripts -p 'test_*.py'
"""
import json
import os
import tempfile
import unittest

from board_helpers import (
    BoardScript, visual_mind_map, visual_flow, visual_decision,
    visual_compare, visual_bars, visual_scenario,
)


class VisualHelperTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.scenes_path = os.path.join(self.tmp.name, "scenes.json")
        tts = (
            "Manufacturing costs include three categories. "
            "A bakery produces bread. "
            "First, identify the costs. "
            "Can the cost be traced directly? "
            "Direct materials can be traced. "
            "Assume these illustrative figures."
        )
        with open(self.scenes_path, "w", encoding="utf-8") as f:
            json.dump([{
                "id": "s1", "head_en": "Manufacturing Costs",
                "head_zh": "制造成本", "head_anchor": "Manufacturing costs",
                "tts": tts, "parts": [tts]
            }], f)
        self.bs = BoardScript(self.scenes_path, orientation="landscape")

    def tearDown(self):
        self.tmp.cleanup()

    def test_all_visual_types_are_anchored_and_validate(self):
        blocks = [
            visual_mind_map(self.bs, "s1", "Manufacturing costs include three categories",
                            "Manufacturing Costs", [{"title": "Direct Materials"}]),
            visual_scenario(self.bs, "s1", "A bakery produces bread", "Bakery",
                            [{"name": "Flour", "role": "Ingredient"}], "Map it to a cost."),
            visual_flow(self.bs, "s1", "First, identify the costs",
                        [{"title": "Identify"}, {"title": "Classify"}]),
            visual_decision(self.bs, "s1", "Can the cost be traced directly",
                            "Can it be traced directly to one product?",
                            "Direct", "Indirect"),
            visual_compare(self.bs, "s1", "Direct materials can be traced",
                            "Direct", "Indirect", [{"left": "Traceable", "right": "Shared"}]),
            visual_bars(self.bs, "s1", "Assume these illustrative figures",
                        "Illustrative mix", [{"label": "Materials", "value": 40}]),
        ]
        html = self.bs.scene("s1", "".join(blocks))
        self.bs.validate_all(html)
        for cls in ("visual-map", "visual-scenario", "visual-flow",
                    "visual-decision", "visual-compare", "visual-bars"):
            self.assertIn(cls, html)

    def test_plain_text_is_escaped(self):
        html = visual_mind_map(
            self.bs, "s1", "Manufacturing costs include three categories",
            "<script>alert(1)</script>", [{"title": "A & B"}]
        )
        self.assertNotIn("<script>", html)
        self.assertIn("&lt;script&gt;", html)
        self.assertIn("A &amp; B", html)

    def test_percentage_values_are_validated(self):
        with self.assertRaises(ValueError):
            visual_bars(self.bs, "s1", "Assume these illustrative figures",
                        "Bad data", [{"label": "Invalid", "value": 120}])

    def test_unknown_bar_color_is_rejected(self):
        with self.assertRaises(ValueError):
            visual_bars(self.bs, "s1", "Assume these illustrative figures",
                        "Bad color", [{"label": "Materials", "value": 40, "color": "pink"}])


if __name__ == "__main__":
    unittest.main()
