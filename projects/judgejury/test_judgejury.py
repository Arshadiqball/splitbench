import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import judgejury

class JudgeJuryTests(unittest.TestCase):
    def test_dissent_is_kept(self):
        result = judgejury.vote([
            {"judge": "a", "verdict": "pass", "reason": "tests passed"},
            {"judge": "b", "verdict": "pass", "reason": "diff is small"},
            {"judge": "c", "verdict": "fail", "reason": "spec missed"},
        ])
        self.assertEqual(result["majority"], "pass")
        self.assertEqual(result["dissent"][0]["judge"], "c")

    def test_unanimous_has_empty_dissent(self):
        result = judgejury.vote([
            {"judge": "a", "verdict": "fail", "reason": "1"},
            {"judge": "b", "verdict": "fail", "reason": "2"},
            {"judge": "c", "verdict": "fail", "reason": "3"},
        ])
        self.assertEqual(result["dissent"], [])
        self.assertEqual(result["votes"], 3)

    def test_wrong_panel_size_rejected(self):
        with self.assertRaises(ValueError):
            judgejury.vote([{"judge": "a", "verdict": "pass", "reason": "ok"}])

    def test_duplicate_judge_rejected(self):
        with self.assertRaises(ValueError):
            judgejury.vote([
                {"judge": "a", "verdict": "pass", "reason": "1"},
                {"judge": "a", "verdict": "pass", "reason": "2"},
                {"judge": "b", "verdict": "fail", "reason": "3"},
            ])

if __name__ == "__main__":
    unittest.main()
