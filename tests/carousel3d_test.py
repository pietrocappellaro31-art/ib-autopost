"""3D carousels in publish.py: one a day, on its own day only, beside the Reels. python3 -m unittest tests/carousel3d_test.py"""
import json
import pathlib
import sys
import unittest
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import publish as P  # noqa: E402


def c(i, at, **k):
    return dict(id=i, kind3d="regular", scheduled_utc=at, images=["a.jpg", "b.jpg"], published_id=None, **k)


def go(posts, *now):
    m, t = {"posts": posts}, datetime(*now, tzinfo=timezone.utc)
    return [p["id"] for p in P.apply_daily_cap(m, P.find_due_posts(m, t), t)]


class Carousel3D(unittest.TestCase):
    def test_posts_at_eight_eastern_not_before(self):
        self.assertEqual(go([c("a", "2027-01-01T13:00:00")], 2027, 1, 1, 12, 59), [])
        self.assertEqual(go([c("a", "2027-01-01T13:00:00")], 2027, 1, 1, 13, 1), ["a"])

    def test_never_on_another_day(self):
        self.assertEqual(go([c("a", "2027-01-01T13:00:00"), c("b", "2027-01-02T13:00:00")], 2027, 1, 2, 13, 5), ["b"])

    def test_one_a_day_and_reels_keep_their_place(self):
        done = c("a", "2027-01-01T13:00:00")
        done.update(published_id="1", published_at_utc="2027-01-01T13:02:00+00:00")
        reel = dict(id="r", type="reel", scheduled_utc="2027-01-01T17:30:00", slot="A", published_id=None)
        self.assertEqual(go([done, c("b", "2027-01-01T13:00:00"), reel], 2027, 1, 1, 18, 0), ["r"])

    def test_live_manifest_has_no_backlog(self):
        m = json.loads((ROOT / "posts.json").read_text())
        self.assertFalse(m["carousels_paused"])
        old = [p["id"] for p in m["posts"] if not p.get("published_id") and not P.is_reel(p) and not P.is_story(p) and not p.get("kind3d")]
        self.assertEqual(old, [])


if __name__ == "__main__":
    unittest.main()
