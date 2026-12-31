"""
Publish scheduled Instagram carousels through Meta's Content Publishing API.

Run by GitHub Actions on a cron. Reads posts.json, finds anything whose
scheduled time has passed and that has not been published, publishes it,
and writes the post id back into the manifest.

Needs one environment variable, supplied as a repository secret:
    IG_ACCESS_TOKEN   a system user token with instagram_content_publish

The Instagram account id is discovered from that token. Set IG_USER_ID only
to override the discovery, for instance when the token reaches more than one
Instagram account.

Nothing here ever prints the token.
"""

import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, time as clock, timedelta, timezone
from zoneinfo import ZoneInfo

import trending_audio as audio_engine   # trending_audio() below is the older one-off list

EASTERN = ZoneInfo("America/New_York")

# The manifest holds carousels and Stories. Since 10 Nov 2026 the page runs
# 3 carousels per Eastern day (Pietro's call), plus the Reel he uploads by hand,
# so the manifest may publish at most 3 carousels per Eastern day. Backlog never
# goes out in a burst.
MAX_PER_EASTERN_DAY = 3
ONE_CAROUSEL_FROM = "2026-12-31"   # 31 Dec (Pietro): 4 regular + 3 extra 3D carousels a week = one a day, 08:00 ET (docs/production/carousel-3d.md)
# Slot times used to release backlog on a day that has no scheduled entry.
DEFAULT_SLOTS_ET = (clock(8, 0), clock(12, 30), clock(17, 30))

# 16 Nov 2026 (Pietro): two Reels a day, posted automatically with no approval step. Reels have their own
# daily cap and never take a carousel's place. Their video files are not in main's history: each Reel waits on
# a temporary branch reel/<slug> (the session cannot create releases) and the branch is deleted once posted.
# 22 Nov 2026 (Pietro): three Reels a day for the week of 22 to 29 Nov (slots A, B, C in posts.json reel_slots_et).
# Per-day Reel cap overrides (Eastern date: cap). 6 Dec: Pietro asked for one Reel "today and two tonight" after the run
# hit the usage limit; all three landed before midnight ET, inside 6 Dec's normal cap, so 7 Dec needs no override.
REEL_CAP_OVERRIDE = {"2026-12-23": 3}   # 23 Dec (Pietro, 21:08 Rome): "Post one video now" (LBO V6, an extra Reel today; 3 because Pietro deleted that post and asked for a zoomed-out repost)
ONE_KINETIC_FROM = "2026-12-15"  # 14 Dec (Pietro): from this Eastern day ONE Reel a day (slot A, 12:30 ET)
TWO_REELS_FROM = "2026-12-24"    # 23 Dec (Pietro, constitution v1.0): from this Eastern day TWO Reels a day (A 12:30, B 18:00 ET)
TRIALS_FROM = "2026-12-29"       # 29 Dec (Pietro: "Add one trial a day"): one Trial Reel a day (slot D, 15:30 ET) beside the two main Reels
MAX_TRIALS_PER_EASTERN_DAY = 1   # counted apart from the main Reels, so neither can take the other's place
MAX_REELS_PER_EASTERN_DAY = 4   # 10 Dec (Pietro): two main Reels (12:30, 18:00 ET), the format trial (15:30 ET, slot D) and the hook trial (21:00 ET); reel_queue enforces it
ONE_REEL_FROM = "2026-11-27"     # before this Eastern day the earlier cap of 3 applies (26 Nov's slot C posts)
# (26 Nov to 27 Nov the cap was 1; from 28 Nov it is 2. A day never posts more than 2.)
PROBE_HOURS = 6                      # while Meta blocks the app, try once every 6 hours, never more
REPO = os.environ.get("GITHUB_REPOSITORY", "pietrocappellaro31-art/ib-autopost")
# Errors that mean Meta is unhappy with the app or the account: stop the whole run, retry nothing.
BLOCK_MARKERS = ("API access blocked", "2207042", "temporarily blocked", "unusual activity", "\"code\":368", "\"code\":4,",
                 "\"code\":17,", "\"code\":32,", "\"code\":613")

GRAPH_VERSION = "v21.0"
GRAPH_ROOT = f"https://graph.facebook.com/{GRAPH_VERSION}"

MANIFEST = os.path.join(os.path.dirname(__file__), "posts.json")

# A container that is still PROCESSING is polled this often, for this long.
POLL_SECONDS = 10
POLL_ATTEMPTS = 30
REEL_POLL_ATTEMPTS = 60   # video transcoding is slow; 10 minutes at 10s


def call_graph(path, params, method="GET", root=None):
    """Send one request to the Graph API and return the decoded JSON."""
    params = dict(params)
    params["access_token"] = os.environ["IG_ACCESS_TOKEN"]
    url = f"{root or GRAPH_ROOT}/{path}"
    data = urllib.parse.urlencode(params).encode()

    if method == "GET":
        request = urllib.request.Request(f"{url}?{data.decode()}")
    else:
        request = urllib.request.Request(url, data=data, method="POST")

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return json.loads(response.read())
    except urllib.error.HTTPError as error:
        body = error.read().decode(errors="replace")
        # Strip the token in case Meta echoes the request back in the error.
        body = body.replace(os.environ["IG_ACCESS_TOKEN"], "<token>")
        raise RuntimeError(f"Graph API {error.code} on {path}: {body}") from None


def create_item_container(ig_user_id, image_url):
    """Create one carousel child container and return its id."""
    result = call_graph(
        f"{ig_user_id}/media",
        {"image_url": image_url, "is_carousel_item": "true"},
        method="POST",
    )
    return result["id"]


def create_carousel_container(ig_user_id, child_ids, caption):
    """Create the parent carousel container and return its id."""
    result = call_graph(
        f"{ig_user_id}/media",
        {
            "media_type": "CAROUSEL",
            "children": ",".join(child_ids),
            "caption": caption,
        },
        method="POST",
    )
    return result["id"]


def wait_until_ready(container_id, attempts=POLL_ATTEMPTS):
    """Block until a container reports FINISHED, or raise."""
    for _ in range(attempts):
        status = call_graph(container_id, {"fields": "status_code,status"})
        code = status.get("status_code")
        if code == "FINISHED":
            return
        if code in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"Container {container_id} ended as {code}: {status}")
        time.sleep(POLL_SECONDS)
    raise RuntimeError(f"Container {container_id} never finished processing")


def publish_container(ig_user_id, container_id):
    """Publish a finished carousel container and return the new media id."""
    result = call_graph(
        f"{ig_user_id}/media_publish",
        {"creation_id": container_id},
        method="POST",
    )
    return result["id"]


def remaining_quota(ig_user_id):
    """Return how many more posts the account may publish in this window."""
    result = call_graph(f"{ig_user_id}/content_publishing_limit", {"fields": "quota_usage,config"})
    entry = result.get("data", [{}])[0]
    used = entry.get("quota_usage", 0)
    cap = entry.get("config", {}).get("quota_total", 50)
    return cap - used


def is_story(post):
    return post.get("type") == "story"


def is_reel(post):
    return post.get("type") == "reel" or bool(post.get("video"))


def is_block_error(error):
    text = str(error)
    return any(marker in text for marker in BLOCK_MARKERS)


def publish_one_story(ig_user_id, post, image_base):
    """Publish one image Story. Stories take no caption and no stickers via the API."""
    name = post["images"][0]
    image_url = name if name.startswith("http") else image_base + name
    result = call_graph(f"{ig_user_id}/media", {"media_type": "STORIES", "image_url": image_url}, method="POST")
    wait_until_ready(result["id"])
    media_id = publish_container(ig_user_id, result["id"])
    print(f"  story published as {media_id}")
    return media_id


# 30 Dec 2026 (Pietro): TWO product Stories a day, three frames each, from product_stories.json: a question
# (question, answer, product) and an internship opening (firm and date, what to have ready, product).
# Guide: docs/production/product-stories.md. The older "Question of the day" Stories stay paused (stories_paused).
PRODUCT_STORIES = os.path.join(os.path.dirname(__file__), "product_stories.json")
OPENING_FRESH_DAYS = 8       # an internship date is only shown if the firm's own page was read this recently
STORY_METRICS = ("reach", "views", "replies", "shares", "navigation", "profile_visits", "follows")


def product_story_entries(plan, posts, now):
    """Today's product Stories that are due and not in the manifest yet."""
    today = now.astimezone(EASTERN).date()
    day, out = today.isoformat(), []
    if not plan.get("enabled") or day < plan["start"]:
        return out
    last = {p["story_set"]: i for i, p in enumerate(posts) if p.get("product_story")}
    longest_wait = lambda sets: min(sets, key=lambda s: last.get(s["id"], -1))   # ties: the order of the file

    def opening():
        valid = [o for o in plan["openings"] if (not o["on"] or o["on"] == day) and (not o["last_day"] or o["last_day"] >= day)
                 and 0 <= (today - datetime.fromisoformat(o["checked"]).date()).days <= OPENING_FRESH_DAYS]
        pinned = [o for o in valid if o["on"]]
        if not valid:
            print("  No internship opening read from its firm's page in the last "
                  f"{OPENING_FRESH_DAYS} days; posting the calendar Story instead.", file=sys.stderr)
        return pinned[0] if pinned else longest_wait(valid) if valid else plan["opening_fallback"]

    for kind, at, choose in (("question", plan["question_et"], lambda: longest_wait(plan["evergreen"])), ("opening", plan["opening_et"], opening)):
        slot = datetime.combine(today, clock(*map(int, at.split(":"))), EASTERN)
        post_id = f"story-{kind}-{day}"
        if now < slot or any(p["id"] == post_id for p in posts):
            continue
        pick = choose()
        out.append({"id": post_id, "type": "story", "product_story": kind, "story_set": pick["id"], "product": pick["product"],
                    "scheduled_utc": slot.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S"),
                    "images": list(pick["images"]), "caption": "", "published_id": None, "published_at_utc": None})
    return out


def queue_product_stories(manifest, now):
    """Add today's product Stories to the manifest. A problem here must never stop a Reel."""
    try:
        with open(PRODUCT_STORIES, encoding="utf-8") as handle:
            for entry in product_story_entries(json.load(handle), manifest["posts"], now):
                manifest["posts"].append(entry)
                print(f"Today's {entry['product_story']} Story: {entry['story_set']}")
    except Exception as error:
        print(f"  product Stories not queued: {error}", file=sys.stderr)


def publish_product_story(ig_user_id, post, manifest):
    """Publish the frames in order, saving after each, so a retry goes on where it stopped and never repeats a frame."""
    done = post.setdefault("frame_ids", [])
    for name in post["images"][len(done):]:
        done.append(publish_one_story(ig_user_id, {"images": [name]}, manifest["image_base"]))
        save_manifest(manifest)
    return done[0]


def record_story_insights(manifest, now):
    """Meta keeps Story numbers for 24 hours only, so read them on every publishing run while a Story is up."""
    for post in manifest["posts"]:
        if not post.get("product_story") or not post.get("published_id") or not post.get("published_at_utc"):
            continue
        if (now - _utc(post["published_at_utc"])).total_seconds() < 24 * 3600:
            frames = [media_metrics(media_id, STORY_METRICS)[0] for media_id in post["frame_ids"]]
            if any(frames):
                post["insights"] = dict(read_utc=now.isoformat(timespec="seconds"), frames=frames)
                save_manifest(manifest)


def publish_one_post(ig_user_id, post, image_base):
    """Run the three-stage carousel flow for a single manifest entry."""
    print(f"  {len(post['images'])} slides")

    child_ids = []
    for name in post["images"]:
        image_url = name if name.startswith("http") else image_base + name
        child_ids.append(create_item_container(ig_user_id, image_url))
    print(f"  item containers created: {len(child_ids)}")

    carousel_id = create_carousel_container(ig_user_id, child_ids, post["caption"])
    print(f"  carousel container: {carousel_id}")

    wait_until_ready(carousel_id)
    media_id = publish_container(ig_user_id, carousel_id)
    print(f"  published as {media_id}")
    return media_id


def post_first_comment(media_id, post):
    """Post the page's own engagement question under a just-published post.

    Never fails the run: the post is already live, so a comment error is
    logged and recorded in the manifest, not raised. Needs the
    instagram_manage_comments permission on the token.
    """
    question = (post.get("first_comment") or "").strip()
    if not question or post.get("first_comment_id"):
        return
    try:
        result = call_graph(f"{media_id}/comments", {"message": question}, method="POST")
        post["first_comment_id"] = result.get("id")
        print(f"  first comment posted: {post['first_comment_id']}")
    except Exception as error:
        post["first_comment_error"] = str(error)[:300]
        print(f"  first comment NOT posted: {error}", file=sys.stderr)



def create_reel_container(ig_user_id, video_url, caption, cover_url=None):
    """Create a Reel container from a public video URL and return its id (the older path, kept for entries that
    carry a full video URL). Audio must already be inside the file."""
    params = {
        "media_type": "REELS",
        "video_url": video_url,
        "caption": caption,
        "share_to_feed": "true",
        "is_ai_generated": "true",
    }
    if cover_url:
        params["cover_url"] = cover_url
    return call_graph(f"{ig_user_id}/media", params, method="POST")["id"]


def branch_url(branch, name):
    return f"https://raw.githubusercontent.com/{REPO}/refs/heads/{urllib.parse.quote(branch)}/{urllib.parse.quote(name)}"


def fetch_bytes(url):
    with urllib.request.urlopen(url, timeout=120) as response:
        return response.read()


def reel_container_resumable(ig_user_id, post, cover_url=None):
    """16 Nov: a Reel container for a binary upload (no public video URL needed by Meta). The AI info label is set
    here, at creation, which is the only time the API accepts it (is_ai_generated, Meta changelog 22 Jun 2026)."""
    params = {"media_type": "REELS", "upload_type": "resumable", "caption": post["caption"]}
    if post.get("ai_label", True):
        params["is_ai_generated"] = "true"
    if cover_url:
        params["cover_url"] = cover_url
    elif post.get("thumb_offset_ms") is not None:
        params["thumb_offset"] = str(int(post["thumb_offset_ms"]))
    if post.get("audio_name"):
        params["audio_name"] = post["audio_name"]
    params.update(reel_extras(post))
    return {"id": create_with_fallback(ig_user_id, params, post)}


# 26 Nov (Pietro): trending music and Trial Reels, both set on the container at creation.
# Music comes from Instagram's Audio API (GET /ig_audio): tracks Meta has authorised for third-party use, attached by
# id, so Instagram plays the licensed track itself and our MP4 carries only voice and effects. There is no ducking:
# audio_volume is one level for the whole Reel, so it stays low under the narration (default 15 of 100).
# A Trial Reel is shown to non-followers first; SS_PERFORMANCE lets Instagram share it with followers if it does well.
REEL_MUSIC_VOLUME = 15


def reel_extras(post):
    extras = {}
    audio = post.get("audio")
    if audio and audio.get("audio_id"):
        extras["audio_configuration"] = json.dumps({
            "audio_id": str(audio["audio_id"]),
            "audio_volume": int(audio.get("audio_volume", REEL_MUSIC_VOLUME)),
            "video_volume": int(audio.get("video_volume", 100))})
    if post.get("trial"):
        extras["trial_params"] = json.dumps({"graduation_strategy": post.get("trial_graduation", "SS_PERFORMANCE")})
    return extras


def create_with_fallback(ig_user_id, params, post):
    """Create the Reel container. If Meta refuses the music (a track can stop being available between queueing and
    posting), post without it rather than miss the slot, and record what was dropped. The trial settings are never
    dropped (29 Dec, Pietro): a trial Meta refuses stays unpublished, because without them it would go out to every
    follower as a normal Reel. It is tried 3 times, then waits for a person (find_due_posts)."""
    try:
        return call_graph(f"{ig_user_id}/media", params, method="POST")["id"]
    except RuntimeError as error:
        text = str(error)
        if is_block_error(text):
            raise
        # 26 Nov (Pietro: "make sure to add the music"): a refused track is replaced by a backup track first
        if "audio_configuration" in params:
            for backup in post.get("audio_backups", []):
                params = dict(params, audio_configuration=json.dumps({
                    "audio_id": str(backup["audio_id"]), "audio_volume": int(backup.get("audio_volume", REEL_MUSIC_VOLUME)),
                    "video_volume": int(backup.get("video_volume", 100))}))
                print(f"  track refused ({text[:100]}); trying backup {backup.get('title') or backup['audio_id']}")
                try:
                    cid = call_graph(f"{ig_user_id}/media", params, method="POST")["id"]
                    post.setdefault("dropped", {})["audio_replaced"] = f"{post['audio'].get('title')} -> {backup.get('title')}"
                    post["audio"] = backup
                    return cid
                except RuntimeError as again:
                    text = str(again)
                    if is_block_error(text):
                        raise
        dropped = [k for k in ("audio_configuration",) if k in params]
        if not dropped:
            raise
        for key in dropped:
            params = {k: v for k, v in params.items() if k != key}
            post.setdefault("dropped", {})[key] = text[:300]
            print(f"  container refused with {key} ({text[:120]}); retrying without it")
            try:
                return call_graph(f"{ig_user_id}/media", params, method="POST")["id"]
            except RuntimeError as again:
                text = str(again)
                if is_block_error(text):
                    raise
        raise RuntimeError(text)


def trending_audio(ig_user_id, query=None, limit=30):
    """Trending music authorised for third-party use (no query) or a keyword search, as plain dicts."""
    params = {"audio_type": "music", "user_id": ig_user_id}
    if query:
        params["search_query"] = query
    errors = []
    res = None
    for root in (GRAPH_ROOT, "https://graph.facebook.com/v24.0"):
        try:
            res = call_graph("ig_audio", params, root=root)
            break
        except RuntimeError as error:
            errors.append(str(error)[:300])
    if res is None:
        raise RuntimeError(" | ".join(errors))
    items = res.get("data", res.get("audio", []))
    keep = ("audio_id", "id", "title", "display_artist", "duration_in_ms", "audio_type", "is_ads_eligible",
            "on_platform_audio_preview_link", "download_url")
    return [{k: x.get(k) for k in keep if k in x} for x in items[:limit]], root


def upload_by_url(container_id, url):
    """The documented alternative: Meta fetches the file itself from a public URL (header file_url)."""
    request = urllib.request.Request(
        f"https://rupload.facebook.com/ig-api-upload/{GRAPH_VERSION}/{container_id}", data=b"", method="POST",
        headers={"Authorization": f"OAuth {os.environ['IG_ACCESS_TOKEN']}", "file_url": url})
    try:
        with urllib.request.urlopen(request, timeout=300) as response:
            body = json.loads(response.read() or b"{}")
    except urllib.error.HTTPError as error:
        body = error.read().decode(errors="replace").replace(os.environ["IG_ACCESS_TOKEN"], "<token>")
        raise RuntimeError(f"rupload (file_url) {error.code}: {body}") from None
    if not body.get("success"):
        raise RuntimeError(f"rupload did not confirm the upload: {body}")


def upload_binary(container_id, data):
    """Send the video bytes to Meta's upload host (rupload), the documented resumable flow."""
    request = urllib.request.Request(
        f"https://rupload.facebook.com/ig-api-upload/{GRAPH_VERSION}/{container_id}", data=data, method="POST",
        headers={"Authorization": f"OAuth {os.environ['IG_ACCESS_TOKEN']}", "offset": "0", "file_size": str(len(data))})
    try:
        with urllib.request.urlopen(request, timeout=300) as response:
            body = json.loads(response.read() or b"{}")
    except urllib.error.HTTPError as error:
        body = error.read().decode(errors="replace").replace(os.environ["IG_ACCESS_TOKEN"], "<token>")
        raise RuntimeError(f"rupload {error.code}: {body}") from None
    if not body.get("success"):
        raise RuntimeError(f"rupload did not confirm the upload: {body}")


def delete_branch(branch):
    """Remove the temporary reel/<slug> branch once the Reel is live (best effort; needs contents: write)."""
    token = os.environ.get("GITHUB_TOKEN")
    if not token or not branch.startswith("reel/"):
        return
    request = urllib.request.Request(f"https://api.github.com/repos/{REPO}/git/refs/heads/{urllib.parse.quote(branch)}",
                                     method="DELETE", headers={"Authorization": f"Bearer {token}",
                                                               "Accept": "application/vnd.github+json"})
    try:
        urllib.request.urlopen(request, timeout=30)
        print(f"  deleted branch {branch}")
    except Exception as error:
        print(f"  branch {branch} not deleted: {error}", file=sys.stderr)


def cleanup_media_branches(manifest):
    """Delete reel/* branches no unpublished Reel needs (test uploads, Reels already live). Needs GITHUB_TOKEN."""
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        return
    keep = {p.get("media_branch") for p in manifest["posts"] if is_reel(p) and not p.get("published_id")}
    request = urllib.request.Request(f"https://api.github.com/repos/{REPO}/git/matching-refs/heads/reel/",
                                     headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            refs = [r["ref"][len("refs/heads/"):] for r in json.loads(response.read())]
    except Exception as error:
        print(f"  media branches not listed: {error}", file=sys.stderr)
        return
    for branch in refs:
        if branch not in keep:
            delete_branch(branch)


# 30 Dec 2026 (Pietro): every Reel carries a relevant, trending track from Instagram's own library, chosen at posting
# time by trending_audio.py. reel_queue.py puts a music-free copy (video_clean) beside the library-music file. The
# engine only ever touches that copy, so two tracks never play together. Whatever goes wrong with the music, the
# library-music file is posted exactly as before. Off switch: "enabled": false in music.json, or MUSIC_ENABLED=false.
def voice_loudness(url):
    try:
        return audio_engine.listen(url, seconds=30)["lufs"] if audio_engine.ensure_tools() else None
    except Exception:
        return None


def music_engine(ig_user_id):
    return audio_engine.Engine(call_graph, ig_user_id, fatal=is_block_error)


def reel_with_instagram_music(ig_user_id, post):
    """A finished container of the music-free copy with an Instagram track attached, or None: then the caller posts the
    library-music file. Never raises. Bounded: at most 4 tracks offered, at most 2 containers processed."""
    post.pop("ig_music", None)
    branch, clean = post.get("media_branch"), post.get("video_clean")
    if post.get("audio"):
        return None                              # a track was chosen by hand when the Reel was queued
    if not branch or not clean:
        post["ig_music_skipped"] = "no music-free copy: the file already carries music"
        print(f"  music: {post['ig_music_skipped']}")
        return None
    reason = "no eligible track"
    try:
        engine = music_engine(ig_user_id)
        if not audio_engine.switched_on(engine.cfg):
            post["ig_music_skipped"] = "switched off"
            print("  music: switched off")
            return None
        url = branch_url(branch, clean)
        tracks = engine.choose(dict(id=post["id"], text=post["caption"], profile=post.get("audio_profile"),
                                    seconds=post.get("seconds"), voice_lufs=voice_loudness(url),
                                    louder_db=engine.cfg.get("trial_louder_db") if post.get("trial") else 0,
                                    commercial=post.get("commercial")))
        processed = 0
        for track in tracks:
            name = f"{track['title']} - {track['artist']}"
            params = {"media_type": "REELS", "video_url": url, "share_to_feed": "true",
                      "caption": audio_engine.without_credit(post["caption"]),
                      "audio_configuration": audio_engine.audio_configuration(track, engine.cfg)}
            if post.get("ai_label", True):
                params["is_ai_generated"] = "true"
            if post.get("cover"):
                params["cover_url"] = branch_url(branch, post["cover"])
            params.update(reel_extras(post))     # the trial settings stay on: a refused trial is never a normal Reel
            try:
                if not engine.still_available(track):
                    reason = f"{name}: no longer available"
                    continue
                container_id = call_graph(f"{ig_user_id}/media", params, method="POST")["id"]
                processed += 1
                wait_until_ready(container_id, attempts=REEL_POLL_ATTEMPTS // 2)
            except Exception as error:
                if is_block_error(error):
                    raise
                reason = f"{name}: {str(error)[:200]}"
                print(f"  music: {reason}")
                if processed >= 2:
                    break
                continue
            check = audio_engine.copyright_result(call_graph, container_id)
            if (check or {}).get("matches_found"):
                reason = f"{name}: Meta's copyright check found a match"
                print(f"  music: {reason}")
                if processed >= 2:
                    break
                continue
            post["ig_music"] = dict(track, copyright_check=check)
            post.pop("ig_music_skipped", None)
            print(f"  music: attached {name} at volume {track['volume']}; copyright check: {check}"
                  + ("; as a Trial Reel" if "trial_params" in params else ""))
            return container_id
    except Exception as error:
        reason = f"{type(error).__name__}: {str(error)[:200]}"
    post["ig_music_skipped"] = reason[:300]
    print(f"  music: not used ({reason[:200]}); posting the library-music file")
    return None


def record_music(ig_user_id, manifest, post):
    """The Reel's line in docs/daily/music-log.json, with or without a track. The Reel is live: never raises."""
    try:
        track = post.pop("ig_music", None)
        if track:                                # the queue keeps the short version, the log has the rest
            post["instagram_track"] = dict(audio_id=track["audio_id"], title=track["title"], artist=track["artist"],
                                           volume=track["volume"])
        music_engine(ig_user_id).record(post["id"], post["published_id"], manifest.get("account"), track,
                                        reason=None if track else post.get("ig_music_skipped"),
                                        copyright_check=(track or {}).get("copyright_check"),
                                        extra=dict(slot=post.get("slot"), trial=bool(post.get("trial")),
                                                   file_music=None if track else (post.get("music") or {}).get("credit")))
    except Exception as error:
        print(f"  music log not written: {error}", file=sys.stderr)


def find_live(ig_user_id, post, days=3):
    """The id of this Reel if it is already on the account (same opening line, posted in the last days), else None."""
    line = lambda text: (text or "").strip().split("\n")[0].strip()
    want = line(post.get("caption"))
    if not want:
        return None
    since = datetime.now(timezone.utc) - timedelta(days=days)
    for m in call_graph(f"{ig_user_id}/media", {"fields": "id,caption,timestamp", "limit": "25"}).get("data", []):
        if line(m.get("caption")) == want and _utc(m["timestamp"].replace("+0000", "+00:00")) >= since:
            return m["id"]
    return None


def publish_reel_once(ig_user_id, post, container_id):
    """media_publish, once. When the answer is lost or is an error, look before anyone tries again: a Reel that did go up
    is recorded, and one whose outcome cannot be told is held for a person, never sent twice."""
    try:
        return publish_container(ig_user_id, container_id)
    except Exception as error:
        time.sleep(POLL_SECONDS)
        try:
            live = find_live(ig_user_id, post)
            code = None if live else call_graph(container_id, {"fields": "status_code"}).get("status_code")
        except Exception:
            live, code = None, "unknown" if not isinstance(error, RuntimeError) else None
        if live:
            print(f"  the answer was lost but the Reel is live: {live}")
            return live
        if code in ("PUBLISHED", "unknown"):
            post["hold"] = True
            post["hold_reason"] = f"container {container_id} is {code}: check the profile before posting this again"
        raise


def publish_one_reel(ig_user_id, post, image_base, publish=True):
    """Publish a single Reel: with an Instagram track when one fits, otherwise the file as queued."""
    if publish:
        try:
            live = find_live(ig_user_id, post)
        except Exception as error:               # a first attempt may go on; a repeat never posts blind
            if post.get("attempts") or is_block_error(error):
                raise
            live = None
        if live:
            print(f"  already on the account as {live}; not posted again")
            return live
    container_id = reel_with_instagram_music(ig_user_id, post) or reel_container(ig_user_id, post, image_base)
    if not publish:
        return container_id
    media_id = publish_reel_once(ig_user_id, post, container_id)
    print(f"  published as {media_id}")
    if post.get("media_branch"):
        delete_branch(post["media_branch"])
    return media_id


def reel_container(ig_user_id, post, image_base):
    """Upload and transcode a single Reel; returns the finished container. Entries made by build/reel_queue.py carry
    media_branch, video (a file name on that branch) and cover; an entry whose video is a full URL uses the older URL path."""
    branch = post.get("media_branch")
    # 16 Nov, measured: the resumable binary upload (and its file_url variant) refused every Reel of 40 s or more
    # tried (ProcessingFailedError), while the same 55 s file went through by video_url. So video_url is the default
    # for branch media; post["upload"] = "resumable" forces the other path.
    if branch and post.get("upload", "url") == "url":
        # 16 Nov: the standard (non-resumable) path, Meta fetching video_url from the branch; kept as an alternative
        # while the resumable path refused some longer Reels with ProcessingFailedError.
        params = {"media_type": "REELS", "video_url": branch_url(branch, post["video"]), "caption": post["caption"],
                  "share_to_feed": "true"}
        if post.get("ai_label", True):
            params["is_ai_generated"] = "true"
        if post.get("cover"):
            params["cover_url"] = branch_url(branch, post["cover"])
        params.update(reel_extras(post))
        print(f"  reel {post['video']} from {branch} by video_url"
              + (f" with music {post['audio'].get('title', post['audio']['audio_id'])}" if post.get("audio") else "")
              + (" as a Trial Reel" if post.get("trial") else ""))
        container_id = create_with_fallback(ig_user_id, params, post)
    elif branch:
        data = fetch_bytes(branch_url(branch, post["video"]))
        cover = branch_url(branch, post["cover"]) if post.get("cover") else None
        print(f"  reel {post['video']} from {branch}: {len(data) / 1e6:.1f} MB")
        container_id = reel_container_resumable(ig_user_id, post, cover)["id"]
        try:
            upload_binary(container_id, data)
        except RuntimeError as error:
            # 16 Nov: a 28 MB Reel came back "ProcessingFailedError, retriable false" on the binary upload while a
            # 12.6 MB one went through. Fall back to letting Meta fetch the same file from its branch URL, on a
            # fresh container (a failed container is not reused).
            if "ProcessingFailedError" not in str(error):
                raise
            print(f"  binary upload refused ({str(error)[:80]}); retrying with file_url on a new container")
            container_id = reel_container_resumable(ig_user_id, post, cover)["id"]
            upload_by_url(container_id, branch_url(branch, post["video"]))
    else:
        video_url = post["video"] if post["video"].startswith("http") else image_base + post["video"]
        cover = post.get("cover")
        if cover and not cover.startswith("http"):
            cover = image_base + cover
        print(f"  reel {video_url.rsplit('/', 1)[-1]}")
        container_id = create_reel_container(ig_user_id, video_url, post["caption"], cover)
    print(f"  reel container: {container_id}")
    # Transcoding a 60-second reel can take several minutes.
    wait_until_ready(container_id, attempts=REEL_POLL_ATTEMPTS)
    return container_id


def load_manifest():
    with open(MANIFEST) as handle:
        return json.load(handle)


def save_manifest(manifest):
    with open(MANIFEST, "w") as handle:
        json.dump(manifest, handle, indent=2, ensure_ascii=False)
        handle.write("\n")


def find_due_posts(manifest, now):
    """Return manifest entries that are scheduled in the past and unpublished."""
    due = []
    for post in manifest["posts"]:
        if post.get("published_id"):
            continue
        if post.get("hold"):                         # 1 Dec: waits for Pietro's approval; never posts while held
            continue
        if manifest.get("carousels_paused") and not is_reel(post) and not post["id"].startswith("story-"):
            continue                                 # 1 Dec (Pietro): carousels paused for the trial; they stay queued
        if post.get("kind3d") and now.astimezone(EASTERN).date() != _utc(post["scheduled_utc"]).astimezone(EASTERN).date():
            continue                                 # 31 Dec: a 3D carousel belongs to its own day (dates in it go stale); a missed one is moved by hand
        if post.get("product_story") and not post["id"].endswith(now.astimezone(EASTERN).date().isoformat()):
            continue                                 # 30 Dec: a product Story belongs to its own day and never posts late
        if manifest.get("stories_paused") and is_story(post) and not post.get("product_story"):
            continue                                 # 14 Dec (Pietro): one Kinetic Reel a day and nothing else
        if post.get("attempts", 0) >= 3:            # 16 Nov: a post that failed 3 times waits for a person
            print(f"Skipping {post['id']}: failed {post['attempts']} times ({post.get('last_error', '')[:120]})")
            continue
        scheduled = datetime.fromisoformat(post["scheduled_utc"]).replace(tzinfo=timezone.utc)
        if is_reel(post) and post.get("slot") and (now - scheduled).total_seconds() > 6 * 3600:
            # 16 Nov: a Reel that missed its slot by more than 6 hours (a block, an outage) moves to the next time its
            # slot comes round, instead of going out at an odd hour.
            hh, mm = map(int, manifest.get("reel_slots_et", {}).get(post["slot"], "12:30").split(":"))
            nxt = datetime.combine(now.astimezone(EASTERN).date(), clock(hh, mm), EASTERN)
            if nxt.astimezone(timezone.utc) <= now:
                nxt += timedelta(days=1)
            post["scheduled_utc"] = nxt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S")
            print(f"Reel {post['id']} missed its slot; moved to {post['scheduled_utc']} UTC")
            continue
        if scheduled <= now:
            due.append(post)
    due.sort(key=lambda post: post["scheduled_utc"])
    return due


def _utc(stamp):
    parsed = datetime.fromisoformat(stamp)
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)


def apply_daily_cap(manifest, due, now):
    """Trim the due list so no Eastern day gets more than its share.

    Two limits, both counted in America/New_York:
      - at most MAX_PER_EASTERN_DAY manifest posts publish per Eastern day;
      - no more posts than slots that have already passed today, so backlog
        is released one per slot (at slot times) rather than at midnight.
    Today's slots are the scheduled times of today's manifest entries plus
    DEFAULT_SLOTS_ET. Held posts stay queued
    and go out oldest first on later runs.
    """
    today = now.astimezone(EASTERN).date()

    # Stories are outside the cap: they never take a carousel's place, and
    # their times are not carousel slots.
    stories = [post for post in due if is_story(post)]
    reels = [post for post in due if is_reel(post) and not is_story(post)]
    due = [post for post in due if not is_story(post) and not is_reel(post)]
    feed = [post for post in manifest["posts"] if not is_story(post) and not is_reel(post)]

    # Reels (16 Nov): their own cap, at most MAX_REELS_PER_EASTERN_DAY a day, oldest first; they post at or
    # after their own scheduled slot and never use a carousel slot.
    split = today.isoformat() >= TRIALS_FROM          # from then on a Trial Reel has its own allowance
    trials = [post for post in reels if split and post.get("trial")]
    reels = [post for post in reels if not (split and post.get("trial"))]
    trials_today = sum(
        1 for post in manifest["posts"]
        if split and is_reel(post) and post.get("trial") and post.get("published_id") and post.get("published_at_utc")
        and _utc(post["published_at_utc"]).astimezone(EASTERN).date() == today
    )
    trial_allowance = max(MAX_TRIALS_PER_EASTERN_DAY - trials_today, 0)
    if len(trials) > trial_allowance:
        print(f"Trial cap: {trials_today} Trial Reel(s) published today (ET). Holding: "
              + ", ".join(post["id"] for post in trials[trial_allowance:]))
    trials = trials[:trial_allowance]
    reels_today = sum(
        1 for post in manifest["posts"]
        if is_reel(post) and not (split and post.get("trial")) and post.get("published_id") and post.get("published_at_utc")
        and _utc(post["published_at_utc"]).astimezone(EASTERN).date() == today
    )
    cap = MAX_REELS_PER_EASTERN_DAY if today.isoformat() >= ONE_REEL_FROM else 3
    if today.isoformat() >= ONE_KINETIC_FROM:     # 14 Dec (Pietro): one Kinetic Reel a day, nothing else
        cap = 1
    if today.isoformat() >= TWO_REELS_FROM:       # 23 Dec (Pietro, Gazette constitution v1.0): exactly two Reels a day
        cap = 2
    cap = REEL_CAP_OVERRIDE.get(today.isoformat(), cap)
    reel_allowance = max(cap - reels_today, 0)
    if len(reels) > reel_allowance:
        print(f"Reel cap: {reels_today} Reel(s) published today (ET). Holding: "
              + ", ".join(post["id"] for post in reels[reel_allowance:]))
    reels = reels[:reel_allowance] + trials

    published_today = sum(
        1 for post in feed
        if post.get("published_id") and post.get("published_at_utc")
        and _utc(post["published_at_utc"]).astimezone(EASTERN).date() == today
    )

    slots = {
        _utc(post["scheduled_utc"]) for post in feed
        if _utc(post["scheduled_utc"]).astimezone(EASTERN).date() == today
    }
    slots |= {datetime.combine(today, t, EASTERN) for t in DEFAULT_SLOTS_ET}
    slots_passed = sum(1 for slot in slots if slot <= now)

    cap = 1 if today.isoformat() >= ONE_CAROUSEL_FROM else MAX_PER_EASTERN_DAY
    allowance = min(cap, slots_passed) - published_today
    allowance = max(allowance, 0)
    if len(due) > allowance:
        held = [post["id"] for post in due[allowance:]]
        print(
            f"Daily cap: {published_today} published today (ET), "
            f"{slots_passed} slot(s) passed, cap {cap}. "
            f"Holding {len(held)}: {', '.join(held)}"
        )
    return due[:allowance] + reels + stories




def resolve_ig_user_id():
    """Find the Instagram account id from the token, so nobody has to paste it.

    The token's Pages are listed, and the professional Instagram account
    connected to one of them is the account we publish to. Set IG_USER_ID
    explicitly to override this.
    """
    explicit = os.environ.get("IG_USER_ID", "").strip()
    if explicit:
        return explicit

    result = call_graph("me/accounts", {"fields": "name,instagram_business_account{id,username}"})
    found = []
    for page in result.get("data", []):
        account = page.get("instagram_business_account")
        if account:
            found.append((page.get("name"), account["id"], account.get("username")))

    if not found:
        raise RuntimeError(
            "No Instagram professional account is reachable from this token. "
            "Check that the Page is assigned to the system user and that the "
            "Instagram account is connected to that Page."
        )
    if len(found) > 1:
        listing = ", ".join(f"{u} ({i})" for _, i, u in found)
        raise RuntimeError(f"Several Instagram accounts reachable: {listing}. Set IG_USER_ID.")

    page_name, ig_id, username = found[0]
    print(f"Resolved @{username} ({ig_id}) via Page '{page_name}'")
    return ig_id


def selftest(ig_user_id, manifest):
    """Prove the credentials and the pipeline work, without publishing anything.

    Creates a single carousel item container from the first image in the
    manifest. An unpublished container simply expires after 24 hours, so this
    leaves nothing behind on the account. This is the test that settles whether
    a Development-mode app can publish without App Review.
    """
    post = manifest["posts"][0]
    image_url = manifest["image_base"] + post["images"][0]
    print(f"Self-test against {image_url}")

    print(f"  remaining quota in this 24h window: {remaining_quota(ig_user_id)}")
    container_id = create_item_container(ig_user_id, image_url)
    print(f"  container created: {container_id}")
    wait_until_ready(container_id)
    print("  container reached FINISHED")
    print("PASS - credentials, image hosting and the publishing API all work.")
    print("Nothing was posted. The container expires on its own in 24 hours.")
    return 0


# --------------------------------------------------------------------------------------------- performance
# 16 Nov 2026 (Pietro: "use your own intelligence to analyze the top performing reels ... decide at what time to
# post"). Every day the publisher records how each Reel and carousel did and when followers are online, into
# docs/daily/performance.json (committed by the workflow) and a readable docs/daily/performance.md. The daily
# Reel runs read them to choose formats, hooks and slots. Metrics a token cannot read are recorded as missing.

PERF_JSON = os.path.join(os.path.dirname(__file__), "docs", "daily", "performance.json")
PERF_MD = os.path.join(os.path.dirname(__file__), "docs", "daily", "performance.md")
REEL_METRICS = ("reach", "views", "saved", "shares", "total_interactions", "likes", "comments",
                "ig_reels_avg_watch_time", "ig_reels_video_view_total_time", "follows")
FEED_METRICS = ("reach", "views", "saved", "shares", "total_interactions", "likes", "comments", "follows")


def media_metrics(media_id, names):
    """Ask for all metrics at once; if Meta rejects one, ask one by one so the others are still recorded."""
    try:
        res = call_graph(f"{media_id}/insights", {"metric": ",".join(names)})
        return {m["name"]: (m.get("values") or [{}])[0].get("value", m.get("total_value", {}).get("value")) for m in res.get("data", [])}, []
    except Exception:
        got, missing = {}, []
        for name in names:
            try:
                res = call_graph(f"{media_id}/insights", {"metric": name})
                for m in res.get("data", []):
                    got[m["name"]] = (m.get("values") or [{}])[0].get("value", m.get("total_value", {}).get("value"))
            except Exception as error:
                missing.append(f"{name}: {str(error)[:300]}")
        return got, missing


def collect_insights(ig_user_id, limit=40):
    base = "id,caption,media_product_type,media_type,timestamp,permalink,like_count,comments_count"
    try:                                          # is_ai_generated is readable on IG Media since 22 Jun 2026
        res = call_graph(f"{ig_user_id}/media", {"fields": base + ",is_ai_generated", "limit": str(limit)})
    except Exception:
        res = call_graph(f"{ig_user_id}/media", {"fields": base, "limit": str(limit)})
    rows, problems, first_error = [], set(), []
    supported = {}                       # kind -> metrics Meta accepted on the first post of that kind (call budget:
    for m in res.get("data", []):        # one call a post after that, well inside 200 calls an hour)
        reel = m.get("media_product_type") == "REELS"
        kind = "reel" if reel else "feed"
        if kind in supported:
            got, missing = media_metrics(m["id"], supported[kind]) if supported[kind] else ({}, [])
        else:
            got, missing = media_metrics(m["id"], REEL_METRICS if reel else FEED_METRICS)
            bad = {x.split(":")[0] for x in missing}
            supported[kind] = [x for x in (REEL_METRICS if reel else FEED_METRICS) if x not in bad]
        problems.update(f"{kind} {x.split(':')[0]}" for x in missing)
        if missing and not first_error:
            first_error.append(missing[0][:300])
        when = _utc(m["timestamp"].replace("+0000", "+00:00"))
        rows.append(dict(id=m["id"], kind="reel" if reel else m.get("media_type", "").lower(), permalink=m.get("permalink"),
                         ai_label=m.get("is_ai_generated"),
                         posted_et=when.astimezone(EASTERN).strftime("%Y-%m-%d %a %H:%M"),
                         hours_live=round((datetime.now(timezone.utc) - when).total_seconds() / 3600, 1),
                         caption=(m.get("caption") or "").split("\n")[0][:90],
                         **{"likes": m.get("like_count"), "comments": m.get("comments_count"), **got}))
    online = None
    try:
        res = call_graph(f"{ig_user_id}/insights", {"metric": "online_followers", "period": "lifetime"})
        vals = (res.get("data") or [{}])[0].get("values") or []
        online = vals[-1].get("value") if vals else None        # {hour (account time zone, Pacific): followers online}
    except Exception as error:
        problems.add("online_followers")
        first_error.append("online_followers: " + str(error)[:300])
    followers = None                             # 10 Dec (Pietro: convert more followers): daily follower count, so
    try:                                         # follows per day can be set against what was posted that day
        followers = call_graph(ig_user_id, {"fields": "followers_count"}).get("followers_count")
    except Exception as error:
        problems.add("followers_count")
        first_error.append("followers_count: " + str(error)[:300])
    history = {}
    try:
        history = json.load(open(PERF_JSON)).get("followers_by_day_et", {}) or {}
    except Exception:
        pass
    if followers is not None:
        history[datetime.now(EASTERN).date().isoformat()] = followers
    granted, comments_read = None, None
    try:                                         # which permissions the token carries, and a read-only comments check
        granted = sorted(x["permission"] for x in call_graph("me/permissions", {}).get("data", []) if x.get("status") == "granted")
    except Exception as error:
        granted = f"not readable: {str(error)[:120]}"
    if rows:
        try:
            call_graph(f"{rows[0]['id']}/comments", {"limit": "1"})
            comments_read = True
        except Exception as error:
            comments_read = f"no: {str(error)[:160]}"
    return dict(updated_utc=datetime.now(timezone.utc).isoformat(timespec="seconds"), media=rows,
                token_permissions=granted, comments_access=comments_read,
                online_followers_by_hour_pacific=online, followers_by_day_et=history, unavailable=sorted(problems), first_errors=first_error)


def write_performance(perf):
    try:                                          # 30 Dec: the same figures, next to each Reel's track
        audio_engine.Engine(None, None).update_metrics(perf["media"])
    except Exception as error:
        print(f"  music log not updated: {error}", file=sys.stderr)
    with open(PERF_JSON, "w") as handle:
        json.dump(perf, handle, indent=1, ensure_ascii=False)
        handle.write("\n")
    reels = sorted([r for r in perf["media"] if r["kind"] == "reel" and r["hours_live"] >= 24],
                   key=lambda r: -(r.get("reach") or 0))
    lines = ["# Performance (written by publish.py; do not edit by hand)", "",
             f"Updated {perf['updated_utc']} UTC. Reels live at least 24 hours, best reach first. "
             "Watch time in milliseconds as Meta reports it.", "",
             "| Posted (ET) | Reach | Views | Shares | Saves | Likes | Comments | Follows | Avg watch | Opening line |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    for r in reels:
        lines.append(f"| {r['posted_et']} | {r.get('reach', '')} | {r.get('views', '')} | {r.get('shares', '')} | {r.get('saved', '')} | "
                     f"{r.get('likes', '')} | {r.get('comments', '')} | {r.get('follows', '')} | {r.get('ig_reels_avg_watch_time', '')} | "
                     f"{r['caption'].replace('|', '/')} |")
    if perf.get("online_followers_by_hour_pacific"):
        lines += ["", "Followers online by hour (Pacific time, as Meta reports it): "
                  + ", ".join(f"{h}h {v}" for h, v in sorted(perf["online_followers_by_hour_pacific"].items(), key=lambda kv: int(kv[0])))]
    fh = perf.get("followers_by_day_et") or {}
    if fh:
        days = sorted(fh)
        lines += ["", "Followers by day (Eastern, read at each publish run): " + ", ".join(
            f"{d} {fh[d]}" + (f" ({fh[d] - fh[days[i - 1]]:+d})" if i else "") for i, d in enumerate(days[-14:], start=len(days) - min(14, len(days))))]
    if perf.get("unavailable"):
        lines += ["", "Not readable with the current token: " + ", ".join(perf["unavailable"])]
        lines += [f"- {e}" for e in perf.get("first_errors", [])]
    with open(PERF_MD, "w") as handle:
        handle.write("\n".join(lines) + "\n")


def insights_if_stale(ig_user_id, max_age_hours=20):
    try:
        with open(PERF_JSON) as handle:
            age = (datetime.now(timezone.utc) - _utc(json.load(handle)["updated_utc"])).total_seconds() / 3600
    except Exception:
        age = 1e9
    if age < max_age_hours:
        return
    perf = collect_insights(ig_user_id)
    write_performance(perf)
    print(f"  performance recorded: {len(perf['media'])} posts; unavailable: {perf['unavailable'] or 'none'}")


def reel_selftest(ig_user_id, branch, name):
    """16 Nov: prove the Reel path end to end WITHOUT publishing: fetch the file from its branch, create a REELS
    container with the AI label, upload the bytes, wait for FINISHED. Then read insights and the Audio API once.
    The container expires unpublished after 24 hours."""
    post = dict(caption="Self-test, not published.", media_branch=branch, video=name, upload="url")
    if name.startswith("url:"):
        post.update(video=name[4:], upload="url")
    elif name.startswith("resumable:"):
        post.update(video=name[10:], upload="resumable")
    # 26 Nov: optional music and trial settings, to prove Meta accepts them on a real container before a Reel relies
    # on them (REEL_AUDIO_ID, REEL_TRIAL=1)
    if os.environ.get("REEL_AUDIO_ID"):
        post["audio"] = {"audio_id": os.environ["REEL_AUDIO_ID"], "title": "self-test"}
    if os.environ.get("REEL_TRIAL") == "1":
        post["trial"] = True
    container = publish_one_reel(ig_user_id, post, "", publish=False)
    if post.get("dropped"):
        print(f"  DROPPED by Meta: {post['dropped']}")
    elif post.get("audio") or post.get("trial"):
        print(f"  accepted: music={bool(post.get('audio'))} trial={bool(post.get('trial'))}")
    status = call_graph(container, {"fields": "status_code,status"})
    print(f"  container {container}: {status.get('status_code')} (nothing published)")
    try:
        res = call_graph(container, {"fields": "is_ai_generated"})
        print(f"  container reports is_ai_generated={res.get('is_ai_generated')}")
    except Exception as error:
        print(f"  is_ai_generated not readable on a container: {str(error)[:120]}")
    perf = collect_insights(ig_user_id, limit=10)
    print(f"  insights: {len(perf['media'])} posts read; unavailable: {perf['unavailable'] or 'none'}")
    print(f"  online followers by hour: {'yes' if perf['online_followers_by_hour_pacific'] else 'no'}")
    try:
        res = call_graph("ig_audio", {"audio_type": "music", "user_id": ig_user_id})
        print(f"  Audio API: {len(res.get('audio', res.get('data', [])))} tracks returned")
    except Exception as error:
        print(f"  Audio API not available to this token: {str(error)[:160]}")
    print("PASS - the Reel upload path works. Nothing was posted.")
    return 0


def music_selftest(ig_user_id, manifest, post_id=None):
    """30 Dec: the whole music path on the next queued Reel, or on `post_id`, up to a finished container. Posts nothing;
    the container expires after 24 hours."""
    waiting = [p for p in manifest["posts"] if is_reel(p) and not p.get("published_id") and not p.get("hold")]
    post = next((p for p in waiting if p["id"] == post_id), None) if post_id else (
        sorted(waiting, key=lambda p: p["scheduled_utc"]) or [None])[0]
    if not post:
        print("FAIL - no such queued Reel")
        return 1
    post = json.loads(json.dumps(post))
    print(f"Music self-test on {post['id']} (nothing is published)")
    engine = music_engine(ig_user_id)
    for kind, query in (("music", None), ("original_sound", None), ("music", (engine.cfg["search_terms"] or ["piano"])[0])):
        tracks = engine.fetch(kind, query)
        print(f"  ig_audio {kind} {query or '(trending)'}: {len(tracks)} tracks; first: "
              + "; ".join(f"{t['title'][:40]} - {t['artist'][:30]}" for t in tracks[:4]))
    print(f"  duplicate guard: already live = {find_live(ig_user_id, post)}")
    container_id = reel_with_instagram_music(ig_user_id, post)
    if not container_id:
        print(f"FAIL - no track attached: {post.get('ig_music_skipped')}")
        return 1
    print(f"  container {container_id}: {call_graph(container_id, {'fields': 'status_code'}).get('status_code')}")
    print("PASS - a Reel with an Instagram track is ready to publish. Nothing was posted.")
    return 0


def main():
    now = datetime.now(timezone.utc)
    manifest = load_manifest()

    if "OWNER/REPO" in manifest["image_base"]:
        print("image_base still contains the OWNER/REPO placeholder.", file=sys.stderr)
        return 1

    if "--selftest" in sys.argv:
        return selftest(resolve_ig_user_id(), manifest)
    if "--music-selftest" in sys.argv:
        i = sys.argv.index("--music-selftest")
        return music_selftest(resolve_ig_user_id(), manifest, sys.argv[i + 1] if len(sys.argv) > i + 1 else None)
    if "--reel-selftest" in sys.argv:
        i = sys.argv.index("--reel-selftest")
        return reel_selftest(resolve_ig_user_id(), sys.argv[i + 1], sys.argv[i + 2])
    if "--audio" in sys.argv:
        i = sys.argv.index("--audio")
        query = sys.argv[i + 1] if len(sys.argv) > i + 1 and sys.argv[i + 1] else None
        if query and query.startswith("loudness:"):      # our own published Reels, measured as Instagram plays them; nothing kept
            audio_engine.ensure_tools()
            for mid in query.split(":", 1)[1].split():
                try:
                    link = call_graph(mid, {"fields": "media_url"}).get("media_url")
                    if not link:
                        print(f"  {mid}: Instagram gives no video link")
                        continue
                    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", link, "-map", "0:a:0", "-af", "ebur128=framelog=info",
                                          "-f", "null", "-"], capture_output=True, text=True, timeout=120).stderr
                    m = sorted(float(x) for x in re.findall(r"M:\s*(-?[\d.]+)", err) if float(x) > -100)
                    print(f"  {mid}: whole {re.findall(r'I:\s*(-?[0-9.]+)', err)[-1]} LUFS; quiet moments (5/10/20%) "
                          f"{[m[int(len(m) * k)] for k in (.05, .1, .2)]}; loud (90%) {m[int(len(m) * .9)]}")
                except Exception as error:
                    print(f"  {mid}: {type(error).__name__}")
            return 0
        if query and ";" in query:                # several searches, licensed music and original sounds, only printed
            uid = resolve_ig_user_id()
            for q in [x.strip() for x in query.split(";") if x.strip()]:
                for kind in ("music", "original_sound"):
                    try:
                        res = call_graph("ig_audio", {"audio_type": kind, "user_id": uid, "search_query": q})
                        items = res.get("data") or res.get("audio") or []
                    except RuntimeError as error:
                        print(f"[{q}] {kind}: {str(error)[:160]}")
                        continue
                    print(f"[{q}] {kind}: {len(items)}")
                    for t in items[:8]:
                        print(f"    {t.get('audio_id') or t.get('id')}  {t.get('title')} - {t.get('display_artist') or t.get('ig_username')} "
                              f"({(t.get('duration_in_ms') or 0) / 1000:.0f} s) ads {t.get('is_ads_eligible')}")
            return 0
        tracks, root = trending_audio(resolve_ig_user_id(), query)
        for t in tracks:
            t.pop("download_url", None)          # temporary signed links: not worth committing
        out = {"updated_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "query": query,
               "graph_root": root, "tracks": tracks}
        os.makedirs(os.path.join(os.path.dirname(__file__), "docs", "daily"), exist_ok=True)
        with open(os.path.join(os.path.dirname(__file__), "docs", "daily", "trending-audio.json"), "w") as handle:
            json.dump(out, handle, indent=1, ensure_ascii=False)
        print(f"Audio API: {len(tracks)} tracks via {root}")
        for t in tracks[:30]:
            print(f"  {t.get('audio_id') or t.get('id')}  {t.get('title')} - {t.get('display_artist')} "
                  f"({(t.get('duration_in_ms') or 0) / 1000:.0f} s)")
        return 0
    if "--insights" in sys.argv:
        cleanup_media_branches(manifest)
        perf = collect_insights(resolve_ig_user_id())
        write_performance(perf)
        print(f"performance recorded: {len(perf['media'])} posts; unavailable: {perf['unavailable'] or 'none'}")
        print(f"token permissions: {perf.get('token_permissions')}; comments access: {perf.get('comments_access')}")
        return 0

    if not manifest.get("api_block"):
        queue_product_stories(manifest, now)
    due = apply_daily_cap(manifest, find_due_posts(manifest, now), now)

    # 16 Nov: a circuit breaker. Meta blocked the app on 2 Nov and again on 16 Nov ("API access blocked", subcode
    # 5258005). While a block is recorded, runs make no API call at all except one probe every PROBE_HOURS, so a
    # blocked app is not hit every few minutes by cron and dispatches; the probe clears the flag when access is back.
    block = manifest.get("api_block")
    if due and block:
        last = _utc(block.get("last_probe_utc") or block["since_utc"])
        if (now - last).total_seconds() < PROBE_HOURS * 3600:
            print(f"API BLOCKED since {block['since_utc']} ({block.get('error', '')[:120]}). "
                  f"{len(due)} post(s) waiting; next probe after {PROBE_HOURS} h. Pietro must restore access in Meta's "
                  "developer dashboard.", file=sys.stderr)
            return 1

    if not due:
        # The cron runs every 15 minutes, so most runs end here. Nothing has
        # touched the network yet, which keeps the quiet runs genuinely free.
        print("Nothing due.")
        return 0

    try:
        ig_user_id = resolve_ig_user_id()
        quota = remaining_quota(ig_user_id)
    except Exception as error:
        if is_block_error(error):
            manifest["api_block"] = dict(since_utc=(block or {}).get("since_utc") or now.isoformat(timespec="seconds"),
                                         last_probe_utc=now.isoformat(timespec="seconds"), error=str(error)[:300])
            save_manifest(manifest)
            print(f"API BLOCKED: {error}. Recorded; no more calls for {PROBE_HOURS} h.", file=sys.stderr)
            return 1
        raise
    if block:
        manifest.pop("api_block", None)
        save_manifest(manifest)
        print(f"API access is back (blocked since {block['since_utc']}).")
    print(f"{len(due)} post(s) due, {quota} remaining in the 24h window")
    if quota < len(due):
        print("Quota too low for everything due; publishing what fits.")
        due = due[:max(quota, 0)]

    failures = 0
    for post in due:
        print(f"Publishing {post['id']} (scheduled {post['scheduled_utc']})")
        try:
            publisher = (publish_one_story if is_story(post)
                         else publish_one_reel if post.get("video") else publish_one_post)
            post["published_id"] = (publish_product_story(ig_user_id, post, manifest) if post.get("product_story")
                                    else publisher(ig_user_id, post, manifest["image_base"]))
            post["published_at_utc"] = datetime.now(timezone.utc).isoformat()
            save_manifest(manifest)
            if is_reel(post):
                record_music(ig_user_id, manifest, post)
            if not is_story(post):
                post_first_comment(post["published_id"], post)
            save_manifest(manifest)
        except Exception as error:
            failures += 1
            post["last_error"] = str(error)[:300]
            post["attempts"] = post.get("attempts", 0) + 1
            save_manifest(manifest)
            print(f"  FAILED: {error}", file=sys.stderr)
            if is_block_error(error):
                if "access blocked" in str(error).lower():
                    manifest["api_block"] = dict(since_utc=now.isoformat(timespec="seconds"),
                                                 last_probe_utc=now.isoformat(timespec="seconds"), error=str(error)[:300])
                    save_manifest(manifest)
                # 16 Nov: never push on when Meta signals a block or a rate limit; everything waits for a person.
                print("STOPPING: the error looks like a block or a rate limit. Nothing else is published this run.",
                      file=sys.stderr)
                break

    try:
        record_story_insights(manifest, datetime.now(timezone.utc))
    except Exception as error:
        print(f"  Story numbers not read: {error}", file=sys.stderr)
    try:
        insights_if_stale(ig_user_id)
    except Exception as error:                     # measuring must never fail a publishing run
        print(f"  insights not refreshed: {error}", file=sys.stderr)

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
