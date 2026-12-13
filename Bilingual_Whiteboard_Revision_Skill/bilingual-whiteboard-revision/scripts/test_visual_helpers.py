"""Unit tests for concept-driven visual HTML helpers.

Run: python -m unittest discover -s scripts -p 'test_*.py'
"""
import json
import os
import tempfile
import unittest

from board_helpers import (
    BoardScript, visual_mind_map, visual_flow, visual_decision,
    visual_compare, visual_bars, visual_scenario, visual_quiz,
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



    def test_semantic_children_have_independent_narration_anchors(self):
        blocks = [
            visual_mind_map(
                self.bs, "s1", "Manufacturing costs include three categories",
                "Manufacturing Costs",
                [
                    {"title": "Direct Materials", "anchor": "A bakery produces bread"},
                    {"title": "Direct Labour", "anchor": "First, identify the costs"},
                ],
            ),
            visual_flow(
                self.bs, "s1", "Can the cost be traced directly",
                [
                    {"title": "Trace", "anchor": "Direct materials can be traced"},
                    {"title": "Classify", "anchor": "Assume these illustrative figures"},
                ],
            ),
        ]
        html = self.bs.scene("s1", "".join(blocks))
        self.bs.validate_all(html)
        self.assertIn('data-anchor="A bakery produces bread"', html)
        self.assertIn('data-anchor="First, identify the costs"', html)
        self.assertIn('data-anchor="Direct materials can be traced"', html)
        self.assertIn('data-anchor="Assume these illustrative figures"', html)


    def test_flow_arrows_reveal_with_their_step(self):
        block = visual_flow(
            self.bs, "s1", "First, identify the costs",
            [
                {"title": "Identify", "anchor": "First, identify the costs"},
                {"title": "Classify", "anchor": "Can the cost be traced directly?"},
            ],
        )
        self.assertIn('class="anim vf-step"', block)
        self.assertIn('<span class="vf-arrow"', block)
        self.assertLess(block.index('data-anchor="First, identify the costs"'),
                        block.index('data-anchor="Can the cost be traced directly?"'))

    def test_highlight_is_font_emphasis_not_yellow_marker(self):
        markup = self.bs.hl("s1", "A bakery produces bread", "Direct Materials")
        self.assertIn('data-kind="hl"', markup)
        self.assertIn('data-ink="red"', markup)
        self.assertNotIn('yellow', markup)


    def test_interactive_quiz_has_four_stable_answers_and_safe_text(self):
        quiz = visual_quiz(
            self.bs, "s1", "A bakery produces bread",
            "Which item is an indirect production cost?",
            [
                {"id": "a", "text": "Flour used in one loaf"},
                {"id": "b", "text": "Factory electricity"},
                {"id": "c", "text": "Baker wages for one product"},
                {"id": "d", "text": "Packaging traced to one order"},
            ],
            "b", "Factory electricity supports production generally.",
        )
        self.assertEqual(quiz.count('class="quiz-option"'), 4)
        self.assertIn('data-correct="b"', quiz)
        self.assertIn("quiz-continue", quiz)
        self.assertIn("Factory electricity", quiz)


    def test_quiz_controls_are_bilingual(self):
        quiz = visual_quiz(
            self.bs, "s1", "A bakery produces bread", "Question（问题）",
            [{"id": x, "text": "Option（选项）"} for x in ("a", "b", "c", "d")],
            "a", "Explanation（解释）",
        )
        self.assertIn("Try again（再试一次）", quiz)
        self.assertIn("Continue（继续）", quiz)


    def test_quiz_rejects_invalid_option_sets(self):
        with self.assertRaises(ValueError):
            visual_quiz(self.bs, "s1", "A bakery produces bread", "Q?",
                        [{"id": "a", "text": "A"}], "a", "Why")
        with self.assertRaises(ValueError):
            visual_quiz(self.bs, "s1", "A bakery produces bread", "Q?",
                        [{"id": "a", "text": "A"}, {"id": "a", "text": "B"},
                         {"id": "c", "text": "C"}, {"id": "d", "text": "D"}],
                        "a", "Why")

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
