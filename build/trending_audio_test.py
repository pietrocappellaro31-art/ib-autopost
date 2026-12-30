"""
Offline checks for the Trending Audio Engine (30 Dec 2026). No network: Meta's answers are made up here.

    python3 build/trending_audio_test.py
"""
import json
import os
import pathlib
import shutil
import sys
import tempfile
from datetime import datetime, timedelta, timezone

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ["IG_ACCESS_TOKEN"] = "test-token"
os.environ.pop("MUSIC_ENABLED", None)
import trending_audio as T  # noqa: E402

failed = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        failed.append(name)


NOW = datetime(2026, 12, 30, 17, 33, tzinfo=timezone.utc)
SOUND = dict(lufs=-9.0, tempo=100, energy=.55, brightness=.4, grow_db=1., seconds=50)


def track(i, title, artist="Artist", ms=200000, **kw):
    return dict(audio_id=str(i), title=title, display_artist=artist, duration_in_ms=ms, download_url=f"https://cdn/{i}", is_ads_eligible=False, **kw)


TREND = [track(1, "Money Power", "Big Star"), track(2, "Last Christmas", "Wham"), track(3, "Burn This Shit Down"),
         track(4, "Por Si Acaso No Regreso"), track(5, "Short One", ms=20000), track(6, "Close Up", "Olivia"),
         track(7, "wassup (vocals only)"), track(8, "Mirrors", "Justin")]
SEARCH = [track(20, "Luxury Tension"), track(21, "Dark Piano Theme", is_ads=1)]
ORIG = [dict(audio_id="30", title="Original audio", ig_username="someone", duration_in_ms=60000),
        dict(audio_id="31", title="dark piano beat", ig_username="maker", duration_in_ms=60000)]


def api(refuse=()):
    calls = []

    def call(path, params):
        calls.append((path, dict(params)))
        if path == "ig_audio":
            kind = params["audio_type"] if "search_query" not in params else "search"
            if kind in refuse:
                raise RuntimeError(f"Graph API 400: {kind}")
            return {"data": {"music": TREND, "original_sound": ORIG, "search": SEARCH}[kind]}
        return {"audio_id": path, "download_url": "https://cdn/x"}
    call.calls = calls
    return call


def engine(call=None, root=None, now=NOW, sound=SOUND, **cfg):
    root = root or tempfile.mkdtemp()
    c = T.load_config("/nonexistent")
    c.update({**T.PRESETS["finance"], "category": "finance", **cfg})
    return T.Engine(call or api(), "u", cfg=c, listener=lambda link: dict(sound), root=root, now=now, log=lambda *a: None,
                    fatal=lambda e: "access blocked" in str(e))


POST = dict(id="p", text="Who owes the debt in a buyout? Money and power.", seconds=40, profile="voiceover", voice_lufs=-14.5)

# 1. eligibility
e = engine()
got = e.choose(POST)
ids = [t["audio_id"] for t in got]
check("an eligible trending track leads", got[0]["trending"] and ids[0] == "1")
check("season, explicit, too short, vocals-only never offered", not {"2", "3", "5", "7"} & set(ids))
check("original speech-like sound refused under narration, musical one allowed", "30" not in ids and "31" in ids)
check("fallback order: trending, trending, original sound, other licensed",
      [t["trending"] for t in got[:2]] == [True, True] and got[2]["type"] == "original_sound" and got[3]["query"])
check("at most 4 candidates", len(got) == 4)
check("foreign-language title scores lower", e.metrics(dict(e.fetch("music")[3], trending=True, trend_rank=1, trend_of=8), "")["relevance"] < .1)
check("in season, a Christmas song is allowed", engine(now=datetime(2026, 12, 20, tzinfo=timezone.utc)).refusal(
    dict(audio_id="2", title="Last Christmas", artist="Wham", type="music", duration_ms=200000), {}, "voiceover", 40) is None)
check("commercial content takes only ad-cleared tracks", e.choose(dict(POST, commercial=True)) == [])

check("an unnamed original sound is never used", e.refusal(dict(audio_id="9", title="Audio originale", artist="nasa", type="original_sound", duration_ms=9e5), {}, "text", 40) == "unnamed original sound")
check("a known artist gives a mood when the song cannot be heard", e.kind("Justice, The Weeknd") == "dark" and e.kind("Nobody") is None)
known = lambda artist: e.score(e.metrics(dict(audio_id="77", title="Song", artist=artist, trending=True, trend_rank=5, trend_of=25, rank=5, of=25), ""))
check("finance prefers The Weeknd to a ballad singer", known("The Weeknd") > known("Adele"))

# 2. weights: a metric without data gives its share away, nothing is invented
m = e.metrics(dict(e.fetch("music")[0], trending=True, trend_rank=1, trend_of=8), "")
check("no history: performance is unknown, not zero", m["performance"] is None)
check("score is over the known metrics only", e.score(dict(trend=1., relevance=1., emotion=None, performance=None, variety=1.)) == 100)
check("weights add up to 100", abs(sum(e.weights().values()) - 100) < 1e-6)

# 3. volume
check("a loud master is kept inside 8 to 15", 8 <= e.volume("voiceover", SOUND, -14.5) <= 15)
check("a very loud master goes to the floor", e.volume("voiceover", dict(SOUND, lufs=-4), -14.5) == 8)
check("a quiet track goes to the ceiling", e.volume("voiceover", dict(SOUND, lufs=-22), -14.5) == 15)
check("text-only Reels play it louder", 30 <= e.volume("text", SOUND, None) <= 60)
check("an unmeasured film score is played louder than an unmeasured pop song",
      e.volume("voiceover", None, -14.5, "cinematic") > e.volume("voiceover", None, -14.5, "pop"))
check("nobody listened: the middle of the range", e.volume("voiceover", None, None) in (11, 12))

# 4. variety and performance
root = tempfile.mkdtemp()
e = engine(root=root)
first = e.choose(POST)[0]
e.record("p1", "m1", "acc", first)
e.record("p1", "m1", "acc", first)
check("one line per Reel", len(e.log["reels"]) == 1)
check("the same song does not come back within a week",
      first["audio_id"] not in [t["audio_id"] for t in engine(root=root, now=T.now_utc() + timedelta(days=2)).choose(POST)])
check("metrics land on the right Reel, missing ones stay missing", e.update_metrics(
    [dict(id="m1", reach=900, views=1000, saved=3, ig_reels_avg_watch_time=7000, hours_live=80), dict(id="zz", reach=1)]) == 1
    and e.log["reels"][0]["metrics"]["saves"] == 3 and "shares" not in e.log["reels"][0]["metrics"])
for i in range(30):
    e.log["reels"].append(dict(media_id=f"x{i}", audio_id="1" if i < 3 else f"o{i}", artist="Big Star" if i < 3 else "B", published_utc="2026-10-01T00:00:00+00:00",
                               metrics=dict(reach=2000 if i < 3 else 1000, hours_live=99)))
check("a track that did better scores above the middle", e.metrics(dict(audio_id="1", artist="Big Star", title="x", trending=False, rank=1, of=1), "")["performance"] > .9)
check("performance weighs more with evidence", e.weights()["performance"] > 10 and abs(sum(e.weights().values()) - 100) < 1e-6)

# 5. trouble never escapes
check("trending list down: searches still give music", engine(api(refuse=("music",))).choose(POST) != [])
check("everything down: empty list, no exception", engine(api(refuse=("music", "search", "original_sound"))).choose(POST) == [])
os.environ["MUSIC_ENABLED"] = "false"
check("the repository variable switches it off", engine().choose(POST) == [])
del os.environ["MUSIC_ENABLED"]
check("music.json switches it off", engine(enabled=False).choose(POST) == [])


def blocked(path, params):
    raise RuntimeError("API access blocked")


try:
    engine(blocked).choose(POST)
    check("a block is passed on", False)
except RuntimeError:
    check("a block is passed on, after one call", True)
c = api()
e = engine(c)
e.choose(POST)
n = len(c.calls)
e.choose(POST)
check("lists are cached between Reels", sum(p == "ig_audio" for p, _ in c.calls) == sum(p == "ig_audio" for p, _ in c.calls[:n]))
check("no signed link is ever written", "cdn" not in json.dumps(json.load(open(e.cache_path))))

# 6. the publisher: music copy first, library file as the safety net, trial settings always on
sys.path.insert(0, str(ROOT / "build"))
if (ROOT / "build" / "reel_queue.py").exists():
    import publish as P
    tmp = tempfile.mkdtemp()
    P.time.sleep = lambda s: None
    P.voice_loudness = lambda url: -14.5
    P.delete_branch = lambda branch: None          # never touch GitHub from a test
    state = {}

    def run(post, refuse=lambda params: False, live=None, status="FINISHED", match=False, publish_error=None):
        made, state["made"] = [], None

        def graph(path, params, method="GET", root=None):
            if path == "ig_audio" or path.isdigit():
                return api()(path, params)
            if path == "u/media" and method == "POST":
                if refuse(params):
                    raise RuntimeError("Graph API 400: refused")
                made.append(params)
                return {"id": f"c{len(made)}"}
            if path == "u/media":
                return {"data": [dict(id="live1", caption=post["caption"], timestamp=T.now_utc().strftime("%Y-%m-%dT%H:%M:%S+0000"))] if live else []}
            if path == "u/media_publish":
                if publish_error:
                    raise publish_error
                return {"id": "m9"}
            return {"status_code": status, "copyright_check_status": dict(status="completed", matches_found=match and "audio_configuration" in made[-1])}
        P.call_graph = graph
        P.music_engine = lambda u: T.Engine(graph, u, cfg=engine().cfg, listener=lambda link: dict(SOUND), root=tmp, now=NOW, log=lambda *a: None, fatal=P.is_block_error)
        state["made"] = made
        return P.publish_one_reel("u", post, "")

    def reel(**kw):
        return dict(dict(id="reel-x", type="reel", media_branch="reel/x", video="x.mp4", video_clean="x-clean.mp4", cover="x.jpg",
                         caption="Hook?\n\nBody.\n\nMusic: Finance by Paul Yudin (Pixabay)\nNarration: AI-generated voice.", seconds=40, scheduled_utc="2026-12-30T17:30:00"), **kw)
    p = reel()
    check("published", run(p) == "m9")
    q = state["made"][0]
    check("the music-free copy carries the Instagram track", q["video_url"].endswith("x-clean.mp4") and "audio_configuration" in q)
    check("the library credit leaves that caption, the rest stays", "Pixabay" not in q["caption"] and "Narration" in q["caption"] and "Body." in q["caption"])
    p = reel(trial=True)
    run(p)
    check("a trial keeps its trial settings with music", "trial_params" in state["made"][0])
    p = reel()
    run(p, refuse=lambda q: "audio_configuration" in q)
    check("all tracks refused: the library file goes out, on time", len(state["made"]) == 1 and state["made"][0]["video_url"].endswith("/x.mp4") and "Pixabay" in state["made"][0]["caption"])
    check("and the reason is kept", "refused" in p["ig_music_skipped"])
    try:
        run(reel(trial=True), refuse=lambda q: "trial_params" in q)
        check("a refused trial is not published", False)
    except RuntimeError:
        check("a refused trial is not published as a normal Reel", state["made"] == [])
    p = reel()
    run(p, match=True)
    check("a copyright match drops the track, then the library file", state["made"][-1]["video_url"].endswith("/x.mp4") and len(state["made"]) == 3)
    p = reel(video_clean=None)
    run(p)
    check("no music-free copy: never two tracks at once", "audio_configuration" not in state["made"][0])
    check("already live: not posted again", run(reel(), live=True) == "live1" and state["made"] == [])
    p = reel()
    try:
        run(p, status="PUBLISHED", publish_error=TimeoutError("lost"))
    except Exception:
        pass
    P.wait_until_ready = lambda *a, **k: None
    p = reel()
    try:
        run(p, status="PUBLISHED", publish_error=TimeoutError("lost"))
        check("lost answer", False)
    except TimeoutError:
        check("lost answer, container published: held, never sent twice", p.get("hold") is True)
    P.record_music("u", {"account": "acc"}, dict(p, published_id="m9", ig_music=None, ig_music_skipped="x"))
    os.environ["MUSIC_ENABLED"] = "false"
    run(reel())
    check("switched off: exactly the old behaviour", len(state["made"]) == 1 and state["made"][0]["video_url"].endswith("/x.mp4"))
    del os.environ["MUSIC_ENABLED"]
    shutil.rmtree(tmp)

print("FAILED: " + ", ".join(failed) if failed else "all music checks passed")
sys.exit(bool(failed))
