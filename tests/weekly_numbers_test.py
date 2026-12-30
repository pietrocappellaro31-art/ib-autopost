import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import weekly_numbers as w


class Weekly(unittest.TestCase):
    def test_week(self):
        self.assertEqual(w.last_full_week(date(2027, 1, 3)), date(2026, 12, 27))   # Sunday: the week that ended yesterday
        self.assertEqual(w.last_full_week(date(2027, 1, 2)), date(2026, 12, 20))   # Saturday: its week is not over

    def test_nearest(self):
        h = {"2026-12-24": 520}
        self.assertEqual(w.nearest(h, date(2026, 12, 26)), ("2026-12-24", 520))
        self.assertEqual(w.nearest(h, date(2026, 12, 27)), (None, None))

    def test_follows(self):
        self.assertEqual(w.follows(None), (None, None))
        self.assertEqual(w.follows({"breakdowns": [{"results": [{"dimension_values": ["FOLLOWER"], "value": 9},
                                                                {"dimension_values": ["NON_FOLLOWER"], "value": 2}]}]}), (9, 2))


if __name__ == "__main__":
    unittest.main()
