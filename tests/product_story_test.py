"""python3 -m unittest tests/product_story_test.py : the daily product Story, with Meta's API replaced."""
import copy, json, os, sys, unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ.setdefault("IG_ACCESS_TOKEN", "x")
import publish

PLAN = json.loads(Path(publish.PRODUCT_STORIES).read_text())
AT = lambda d, h=17, m=33: datetime.fromisoformat(d).replace(hour=h, minute=m, tzinfo=timezone.utc)   # 17:33 UTC = 12:33 ET


class ProductStory(unittest.TestCase):
    def entries(self, now, posts=(), plan=PLAN):
        return publish.product_story_entries(plan, list(posts), now)

    def entry(self, now):
        return self.entries(now)[0]

    def test_times_and_once_a_day(self):
        self.assertEqual(self.entries(AT("2026-12-30", 16, 59)), [])
        self.assertEqual([e["product_story"] for e in self.entries(AT("2026-12-30"))], ["question"])
        both = self.entries(AT("2026-12-30", 20, 33))
        self.assertEqual([e["product_story"] for e in both], ["question", "opening"])
        self.assertEqual(self.entries(AT("2026-12-30", 23), both), [])

    def test_an_opening_every_day_and_never_a_stale_or_closed_one(self):
        posts, seen = [], []
        for i in range(30):                                   # nobody reads the firms' pages again after 31 Dec
            now = AT("2026-12-31", 20, 33) + timedelta(days=i)
            new = self.entries(now, posts); posts += new
            self.assertEqual(len(new), 2)
            seen.append(new[1]["story_set"])
        self.assertEqual(seen[1], "open-gs-day"); self.assertEqual(seen.count("open-gs-day"), 1)
        self.assertEqual(seen[0], "open-pwp-advisory")
        self.assertEqual(len(set(seen[:9])), 9)
        self.assertEqual(set(seen[9:]), {PLAN["opening_fallback"]["id"]})
        plan = copy.deepcopy(PLAN)
        for o in plan["openings"]: o["checked"] = "2027-01-06"
        self.assertNotIn("open-pwp-advisory", [self.entries(AT("2027-01-06", 20, 33), [], plan)[1]["story_set"]])

    def test_every_question_is_used_before_any_repeats(self):
        posts, day, n = [], AT("2026-12-30"), len(PLAN["evergreen"])
        for i in range(2 * n):
            posts += self.entries(day + timedelta(days=i), posts)
        ids = [p["story_set"] for p in posts]
        self.assertEqual(len(set(ids[:n])), n); self.assertEqual(ids[:n], ids[n:])

    def test_old_stories_stay_paused_and_late_ones_never_post(self):
        m = json.loads(Path(publish.MANIFEST).read_text())
        m["posts"] = [p for p in m["posts"] if not p.get("product_story")] + [self.entry(AT("2026-12-30"))]
        story = lambda now: [p["id"] for p in publish.find_due_posts(copy.deepcopy(m), now) if publish.is_story(p)]
        self.assertEqual(story(AT("2026-12-30")), ["story-question-2026-12-30"])
        self.assertEqual(story(AT("2026-12-31")), [])

    def test_retry_continues_after_the_last_frame(self):
        e, sent = self.entry(AT("2026-12-30")), []
        def one(_, post, __):
            if len(sent) == 1 and not e.get("again"):
                e["again"] = True; raise RuntimeError("temporary")
            sent.append(post["images"][0]); return str(len(sent))
        with mock.patch.object(publish, "publish_one_story", one), mock.patch.object(publish, "save_manifest", lambda m: None):
            m = {"image_base": "", "posts": [e]}
            with self.assertRaises(RuntimeError): publish.publish_product_story("1", e, m)
            self.assertEqual(publish.publish_product_story("1", e, m), "1")
        self.assertEqual(sent, e["images"]); self.assertEqual(e["frame_ids"], ["1", "2", "3"])

    def test_images_exist(self):
        for s in PLAN["evergreen"] + PLAN["openings"] + [PLAN["opening_fallback"]]:
            for n in s["images"]:
                self.assertLess(0, (Path(publish.__file__).parent / "images" / n).stat().st_size)


if __name__ == "__main__":
    unittest.main()
