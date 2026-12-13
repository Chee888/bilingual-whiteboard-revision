"""Unit tests for subtitle phrase grouping and protected terminology."""
import unittest

from align_subtitles import group_aligned_words, _join_words


class SubtitleAlignmentTests(unittest.TestCase):
    def test_english_words_are_spaced(self):
        self.assertEqual(_join_words(["Manufacturing", "Overhead", "is", "indirect."]),
                         "Manufacturing Overhead is indirect.")

    def test_chinese_words_are_joined_without_spaces(self):
        self.assertEqual(_join_words(["制造", "间接", "费用", "属于", "间接成本。"]),
                         "制造间接费用属于间接成本。")

    def test_captions_are_timed_and_short(self):
        words = [
            {"word": "Direct", "start": 0.1, "end": 0.4},
            {"word": "materials", "start": 0.4, "end": 0.9},
            {"word": "are", "start": 1.0, "end": 1.2},
            {"word": "traceable.", "start": 1.2, "end": 1.8},
        ]
        cues = group_aligned_words(words, offset=2.0, max_chars=15)
        self.assertTrue(cues)
        self.assertEqual(cues[0]["start"], 2.1)
        self.assertEqual(cues[-1]["end"], 3.8)
        self.assertTrue(all(c["end"] > c["start"] for c in cues))

    def test_protected_academic_term_is_not_split(self):
        words = [
            {"word": "Remember", "start": 0.0, "end": 0.3},
            {"word": "Manufacturing", "start": 0.4, "end": 0.9},
            {"word": "Overhead", "start": 1.0, "end": 1.4},
            {"word": "is", "start": 1.5, "end": 1.6},
            {"word": "indirect.", "start": 1.7, "end": 2.1},
        ]
        cues = group_aligned_words(
            words, max_chars=15, protected_terms=["Manufacturing Overhead"]
        )
        texts = [c["text"] for c in cues]
        self.assertIn("Manufacturing Overhead", texts)
        self.assertFalse(any(x == "Manufacturing" or x == "Overhead" for x in texts))

    def test_sentence_punctuation_closes_caption(self):
        words = [
            {"word": "First,", "start": 0.0, "end": 0.4},
            {"word": "identify", "start": 0.5, "end": 0.8},
            {"word": "the", "start": 0.9, "end": 1.0},
            {"word": "costs.", "start": 1.1, "end": 1.5},
            {"word": "Next,", "start": 1.7, "end": 2.0},
            {"word": "classify.", "start": 2.1, "end": 2.5},
        ]
        cues = group_aligned_words(words)
        self.assertEqual(len(cues), 2)
        self.assertTrue(cues[0]["text"].endswith("."))
        self.assertTrue(cues[1]["text"].endswith("."))


if __name__ == "__main__":
    unittest.main()
