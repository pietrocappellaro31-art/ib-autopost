"""
Offline checks for the Reel publishing changes of 26 Nov (Pietro): one Reel a day, trending music attached through
Instagram's Audio API, Trial Reels, and the fallback that posts without an extra Meta refuses. No network: call_graph
is replaced by a recorder.

    python3 build/publish_reel_test.py
"""

import json
import os
import pathlib
import sys
from datetime import datetime, timezone

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
os.environ.setdefault("IG_ACCESS_TOKEN", "test-token")
import publish as P  # noqa: E402

calls = []


def fake(refuse=()):
    def call(path, params, method="GET", root=None):
        calls.append((path, dict(params)))
        for key in refuse:
            if key in params:
                raise RuntimeError(f"Graph API 400 on {path}: invalid {key}")
        return {"id": "c1"}
    return call


def post(**kw):
    base = dict(id="reel-x", type="reel", media_branch="reel/x", video="x.mp4", cover="x.jpg", caption="c",
                ai_label=True)
    base.update(kw)
    return base


def check(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        check.failed = True


check.failed = False
P.wait_until_ready = lambda *a, **k: None

# 1. two Reels a day (27 Nov, Pietro)
check("cap is two Reels plus two trials a day (10 Dec)", P.MAX_REELS_PER_EASTERN_DAY == 4)
mc = {"carousels_paused": True, "posts": [dict(id="deck-1", scheduled_utc="2026-12-02T13:00:00"), dict(id="story-2026-12-02", scheduled_utc="2026-12-02T23:00:00")]}
check("a held post never goes", P.find_due_posts({"posts": [dict(id="r", hold=True, scheduled_utc="2026-12-02T23:00:00")]}, datetime(2026, 12, 3, tzinfo=timezone.utc)) == [])
check("carousels held while paused, Stories go", [x["id"] for x in P.find_due_posts(mc, datetime(2026, 12, 3, tzinfo=timezone.utc))] == ["story-2026-12-02"])

# 2. music and trial are set on the container
calls.clear()
P.call_graph = fake()
p = post(audio={"audio_id": "123", "title": "Song"}, trial=True)
P.publish_one_reel("u", p, "", publish=False)
params = calls[0][1]
check("music on the container", json.loads(params["audio_configuration"]) == {"audio_id": "123", "audio_volume": 15, "video_volume": 100})
check("trial on the container", json.loads(params["trial_params"]) == {"graduation_strategy": "SS_PERFORMANCE"})
check("AI label kept", params.get("is_ai_generated") == "true")

# 3. a plain Reel carries neither
calls.clear()
P.publish_one_reel("u", post(), "", publish=False)
check("plain Reel has no extras", "audio_configuration" not in calls[0][1] and "trial_params" not in calls[0][1])

# 4. refused music: retried without it, trial kept, the drop recorded
calls.clear()
P.call_graph = fake(refuse=("audio_configuration",))
p = post(audio={"audio_id": "9"}, trial=True)
P.publish_one_reel("u", p, "", publish=False)
check("retried without music", len(calls) == 2 and "audio_configuration" not in calls[1][1] and "trial_params" in calls[1][1])
check("drop recorded", "audio_configuration" in p.get("dropped", {}))

# 4b. a refused track is replaced by a backup before going without music
calls.clear()
def refuse_first(path, params, method="GET", root=None):
    calls.append((path, dict(params)))
    if '"audio_id": "9"' in params.get("audio_configuration", ""):
        raise RuntimeError("Graph API 400: audio not available")
    return {"id": "c2"}
P.call_graph = refuse_first
p = post(audio={"audio_id": "9", "title": "A"}, audio_backups=[{"audio_id": "10", "title": "B"}])
P.publish_one_reel("u", p, "", publish=False)
check("backup track used", len(calls) == 2 and '"audio_id": "10"' in calls[1][1]["audio_configuration"] and p["audio"]["audio_id"] == "10")

# 5. a block error is never retried
calls.clear()
P.call_graph = lambda *a, **k: (calls.append(1), (_ for _ in ()).throw(RuntimeError("API access blocked 5258005")))[1]
try:
    P.publish_one_reel("u", post(audio={"audio_id": "9"}), "", publish=False)
    check("block error raised", False)
except RuntimeError:
    check("block error raised, not retried", len(calls) == 1)

# 6. the daily cap releases three Reels (two main and the trial) and holds a fourth (3 Dec)
now = datetime(2026, 11, 28, 23, 30, tzinfo=timezone.utc)
m = {"posts": [post(id="a", scheduled_utc="2026-11-28T17:30:00"), post(id="b", scheduled_utc="2026-11-28T23:00:00"),
               post(id="c", scheduled_utc="2026-11-28T23:10:00"), post(id="d", scheduled_utc="2026-11-28T23:20:00"),
               post(id="e", scheduled_utc="2026-11-28T23:25:00")]}
due = P.apply_daily_cap(m, list(m["posts"]), now)
check("four Reels released, the fifth held (10 Dec)", [x["id"] for x in due] == ["a", "b", "c", "d"])
m26 = {"posts": [post(id="c", scheduled_utc="2026-11-27T02:00:00"),
                 post(id="p1", published_id="1", published_at_utc="2026-11-26T17:30:00"),
                 post(id="p2", published_id="2", published_at_utc="2026-11-26T23:00:00")]}
due = P.apply_daily_cap(m26, [m26["posts"][0]], datetime(2026, 11, 27, 2, 5, tzinfo=timezone.utc))
check("26 Nov slot C still posts (old cap that day)", [x["id"] for x in due] == ["c"])

# 7. refused trial settings: the Reel is NOT published as a normal one (29 Dec)
calls.clear()
P.call_graph = fake(refuse=("trial_params",))
p = post(trial=True)
try:
    P.publish_one_reel("u", p, "", publish=False)
    check("refused trial raises", False)
except RuntimeError:
    check("refused trial never retried without the trial settings", all("trial_params" in c[1] for c in calls) and "dropped" not in p)

# 8. from 29 Dec: two main Reels plus one trial, each with its own allowance
def ids(posts, hh):
    m = {"posts": posts}
    return [x["id"] for x in P.apply_daily_cap(m, [x for x in posts if not x.get("published_id")], datetime(2026, 12, 30, hh, 40, tzinfo=timezone.utc))]
A = post(id="A", published_id="1", published_at_utc="2026-12-30T17:33:00")
T1 = post(id="T1", published_id="2", published_at_utc="2026-12-30T20:33:00", trial=True)
check("trial after A", ids([A, post(id="T", scheduled_utc="2026-12-30T20:30:00", trial=True)], 20) == ["T"])
check("B still posts after A and a trial", ids([A, T1, post(id="B", scheduled_utc="2026-12-30T23:00:00")], 23) == ["B"])
check("a second trial and a third main Reel are held",
      ids([A, T1, post(id="B", scheduled_utc="2026-12-30T23:00:00"), post(id="C", scheduled_utc="2026-12-30T23:01:00"),
           post(id="T2", scheduled_utc="2026-12-30T23:02:00", trial=True)], 23) == ["B"])

if check.failed:
    sys.exit(1)
print("all Reel publishing checks passed")
