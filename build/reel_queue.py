"""
Queue a finished Reel for automatic posting (16 Nov 2026, Pietro: "We will post two each day. You won't need my
approval. ... You will decide at what time to post each day").

    python3 build/reel_queue.py <slug> --slot A|B|C [--date YYYY-MM-DD] [--master scored|clean] [--dry-run]
                                [--caption build/captions/<slug>.txt] [--comment "the comment question"]

What it does, in order, and it stops at the first failed check:
  1. Picks the master: the scored one (build/out/<slug>/<slug>-scored.mp4) when it exists and its report passed
     (words within 5% of the clean file, loudness within 1 LU of -16, true peak at or under -1.0 dBTP); otherwise the clean one.
     Instagram music cannot be added by a person any more, so the scored file is the default.
  2. Checks the file Instagram will get: H.264 and AAC, 1080 x 1920, 3 to 90 seconds, under 100 MB, audio present.
  3. Checks the caption: present, at most 2,200 characters, at most 5 hashtags, the AI-narration line, no em dash,
     the follow ask (23 Nov).
  4. Makes the cover with build/reel_cover.py (designed for the 3:4 profile-grid tile: everything inside y 240 to
     1680, centred; a video frame is never the cover) unless --cover is given.
  5. Pushes the video and the cover to a temporary branch reel/<slug> (one commit, no history; main never holds an
     MP4). The publisher deletes the branch once the Reel is live.
  6. Adds the entry to posts.json at the slot's time (America/New_York) and commits it to main.

The slots live in posts.json "reel_slots_et" so a run can move them from the performance data
(docs/daily/performance.md) and record why in docs/decisions-log.md. The publisher posts at or after the slot, sets
Instagram's AI label (is_ai_generated) and posts the comment question as the page's first comment.
"""
import argparse
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from datetime import date, datetime, time
from zoneinfo import ZoneInfo

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "build" / "out"
MANIFEST = ROOT / "posts.json"
ET = ZoneInfo("America/New_York")
DEFAULT_SLOTS = {"A": "12:30", "B": "18:00", "C": "21:00"}      # C: 22 Nov, three Reels a day
AI_LINE = "Narration: AI-generated voice; script is our original work."
# 23 Nov (Pietro: "Make sure all the reels created from today on have a call to follow action"): every caption
# carries the follow ask with the handle
FOLLOW_ASK = "Follow @investmentbankinginterviews"


def run(*cmd, cwd=ROOT, check=True):
    return subprocess.run(cmd, cwd=cwd, check=check, capture_output=True, text=True)


def probe(mp4):
    r = run("ffprobe", "-v", "error", "-show_entries", "stream=codec_type,codec_name,width,height:format=duration,size",
            "-of", "json", str(mp4))
    j = json.loads(r.stdout)
    v = next((s for s in j["streams"] if s["codec_type"] == "video"), {})
    a = next((s for s in j["streams"] if s["codec_type"] == "audio"), {})
    return dict(vcodec=v.get("codec_name"), w=v.get("width"), h=v.get("height"), acodec=a.get("codec_name"),
                dur=float(j["format"]["duration"]), mb=int(j["format"]["size"]) / 1e6)


def library_master(slug):
    """28 Nov (Pietro: "the music on instagram appears terrible - I want you to use for IG the music library as you used
    for the youtube one"): the Instagram file is the library-music mix build/yt_short_from_reel.py makes
    (<slug>-youtube.mp4: same picture, a Pixabay track from his library under the voice). Returns (path, report) or
    exits when the mix is missing or failed its checks."""
    work = OUT / slug
    mp4, rep_f = work / f"{slug}-youtube.mp4", work / f"{slug}-youtube.json"
    if not mp4.exists() or not rep_f.exists():
        sys.exit(f"NOT QUEUED: no library-music mix; run python3 build/yt_short_from_reel.py {slug} --mood <mood> first")
    rep = json.loads(rep_f.read_text())
    ok = ((rep.get("wer_music_vs_clean") == 0 or rep.get("wer_music_vs_script") == 0) and rep.get("clipped_samples", 1) == 0 and rep.get("true_peak", 0) <= -1.0
          and rep.get("voice_over_music_db", 0) >= 2 and rep.get("credit"))
    if not ok:
        sys.exit(f"NOT QUEUED: the library-music mix failed its checks: {rep}")
    return mp4, rep


def pick_master(slug, want):
    work = OUT / slug
    clean = work / f"{slug}.mp4"
    scored = work / f"{slug}-scored.mp4"
    if want in (None, "scored") and scored.exists():
        rep = json.loads((work / f"{slug}-scored.json").read_text()) if (work / f"{slug}-scored.json").exists() else {}
        # 16 Nov: within 5% of the clean file's transcript, the long-video gate's figure. On Levels #15 the 2.6% left
        # was all formatting ("$7.50." against "750.", "four" against "4", commas), not a changed word.
        w = rep.get("wer_scored_vs_clean")
        ok = (isinstance(w, (int, float)) and w <= .05 and abs(rep.get("lufs", 0) + 16) <= 1.0
              and rep.get("true_peak", 0) <= -1.0 and rep.get("clipped_samples", 1) == 0)
        if ok:
            return scored, "scored"
        if want == "scored":
            sys.exit(f"scored master failed its checks: {rep}")
        print(f"scored master not used (checks: {rep and {k: rep.get(k) for k in ('wer_scored_vs_clean', 'lufs', 'true_peak')}})")
    if not clean.exists():
        sys.exit(f"no master in {work}")
    return clean, "clean"


def check_video(mp4):
    p = probe(mp4)
    problems = []
    if p["vcodec"] != "h264" or p["acodec"] != "aac":
        problems.append(f"codecs {p['vcodec']}/{p['acodec']} (need h264/aac)")
    if (p["w"], p["h"]) != (1080, 1920):
        problems.append(f"size {p['w']}x{p['h']} (need 1080x1920)")
    if not 3 <= p["dur"] <= 90:
        problems.append(f"length {p['dur']:.1f} s (3 to 90)")
    if p["mb"] >= 100:
        problems.append(f"{p['mb']:.0f} MB (under 100)")
    return p, problems


def check_caption(text):
    problems = []
    if not text.strip():
        problems.append("empty caption")
    if len(text) > 2200:
        problems.append(f"{len(text)} characters (at most 2,200)")
    tags = re.findall(r"(?<!\w)#\w+", text)
    if len(tags) > 5:
        problems.append(f"{len(tags)} hashtags (at most 5)")
    if AI_LINE not in text:
        problems.append("missing the AI-narration line")
    if "—" in text:
        problems.append("em dash")
    # 23 Dec (Pietro, Gazette constitution v1.0 §37): ONE principal call to action per caption; the share line
    # ("Send this to a friend with a Superday coming up.") or a follow / save line, not a stack of asks
    has_share = re.search(r"\b(send|share) (this|it)\b", text, re.I)
    has_follow = FOLLOW_ASK in text or re.search(r"\b(follow|save) (this|for)\b", text, re.I)
    if not (has_share or has_follow):
        problems.append("missing the one call to action (share, save or follow line)")
    return problems


def push_media_branch(slug, files, dry):
    branch = f"reel/{slug}"
    if dry:
        return branch
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="reelq-"))
    try:
        run("git", "init", "-q", str(tmp))
        for src, name in files:
            shutil.copy(src, tmp / name)
        run("git", "add", "-A", cwd=tmp)
        run("git", "-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com", "commit", "-q", "-m",
            f"Media for Reel {slug} (temporary; deleted after posting)", cwd=tmp)
        url = run("git", "remote", "get-url", "origin").stdout.strip()
        r = run("git", "push", "-q", url, f"HEAD:refs/heads/{branch}", cwd=tmp, check=False)
        if r.returncode:
            sys.exit(f"push of {branch} failed: {r.stderr.strip()[:400]}")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return branch


EXPLICIT = ("shit", "fuck", "bitch", "nigg", "hoe", "pussy", "dick", "sex", "drug", "kill")


def backup_tracks(chosen, volume, n=2):
    """Two more tracks from docs/daily/trending-audio.json for publish.py to try if Meta refuses the chosen one."""
    f = ROOT / "docs" / "daily" / "trending-audio.json"
    if not f.exists():
        return []
    out = []
    for t in json.loads(f.read_text()).get("tracks", []):
        tid = str(t.get("audio_id") or t.get("id") or "")
        name = f"{t.get('title', '')} - {t.get('display_artist', '')}"
        if not tid or tid == str(chosen) or any(w in name.lower() for w in EXPLICIT) or "christmas" in name.lower():
            continue
        out.append(dict(audio_id=tid, title=name, audio_volume=volume, video_volume=100))
        if len(out) == n:
            break
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--slot", choices=["A", "B", "C", "D"], required=True)
    ap.add_argument("--date", help="Eastern date, default today")
    ap.add_argument("--master", choices=["library", "scored", "clean"], help="28 Nov default: library (the library-music mix)")
    ap.add_argument("--caption")
    ap.add_argument("--comment", default="")
    ap.add_argument("--cover", help="a ready 1080 x 1920 cover; default: build/reel_cover.py makes a grid-safe one")
    ap.add_argument("--title", help="cover title, default the Reel's hook question")
    ap.add_argument("--audio-id", help="26 Nov: an Instagram Audio API track id (docs/daily/trending-audio.json); "
                    "Instagram attaches the licensed track at posting, so the clean master (voice and effects) is used")
    ap.add_argument("--audio-title", default="", help="the track's title and artist, for the logs")
    ap.add_argument("--music-volume", type=int, default=15, help="0-100, one level for the whole Reel (no ducking)")
    ap.add_argument("--trending-ok", action="store_true", help="28 Nov: allow --audio-id (only if Pietro asks)")
    ap.add_argument("--trial", action="store_true", help="26 Nov: post as a Trial Reel (non-followers first)")
    ap.add_argument("--format", dest="trial_format", help="10 Dec: slot D format-trial key (build/trial_formats.py); checked against the day's format")
    ap.add_argument("--series-no", type=int, help="the Reel's number in posts.json reel_series (default: next free)")
    ap.add_argument("--no-music", action="store_true", help="only if Pietro asks for a Reel without music")
    ap.add_argument("--no-instagram-music", action="store_true", help="30 Dec: post the library-music file as it is")
    ap.add_argument("--audio-profile", choices=["voiceover", "dialogue", "tutorial", "text", "cinematic"],
                    help="30 Dec: how loud Instagram's track may be (music.json volumes); default: the channel's, voiceover")
    ap.add_argument("--commercial", action="store_true", help="30 Dec: sponsored or promotional: only tracks Meta clears for ads")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    # 28 Nov (Pietro: "the music on instagram appears terrible"): no Instagram trending track unless he asks again
    if a.audio_id and not a.trending_ok:
        sys.exit("NOT QUEUED: --audio-id is off since 28 Nov (Pietro: use his music library in the Instagram file). Drop "
                 "--audio-id: the library-music mix is the default master. --trending-ok only if Pietro asks for a trending track")
    # 28 Nov (Pietro): Instagram gets the library-music file by default, no Instagram track on top
    if a.master is None and not a.audio_id and not a.no_music:
        a.master = "library"
    if a.audio_id and a.master in ("scored", "library"):
        sys.exit("--audio-id with --master scored would play two pieces of music at once: use the clean master")
    # 26 Nov (Pietro: "make sure to add the music"): every Reel carries music; since 28 Nov the library track in the
    # file (--master library, the default), else a trending track (--audio-id)
    if not a.audio_id and not a.no_music and a.master != "library":
        sys.exit("NOT QUEUED: no --audio-id. Every Reel gets a trending track (dispatch the audio mode, pick from "
                 "docs/daily/trending-audio.json); --no-music only if Pietro asks for it")
    if a.audio_id:
        a.master = "clean"

    manifest = json.loads(MANIFEST.read_text())
    slots = manifest.get("reel_slots_et", DEFAULT_SLOTS)
    day = date.fromisoformat(a.date) if a.date else datetime.now(ET).date()
    hh, mm = map(int, slots[a.slot].split(":"))
    when_utc = datetime.combine(day, time(hh, mm), ET).astimezone(ZoneInfo("UTC"))

    lib = None
    if a.master == "library":
        master, lib = library_master(a.slug)
        kind = "library"
    else:
        master, kind = pick_master(a.slug, a.master)
    p, problems = check_video(master)
    cap_path = pathlib.Path(a.caption) if a.caption else ROOT / "build" / "captions" / f"{a.slug}.txt"
    caption = cap_path.read_text().strip() if cap_path.exists() else ""
    problems += check_caption(caption)
    if lib and lib["credit"] not in caption:
        problems.append(f"caption lacks the music credit line '{lib['credit']}'")
    # 3 Dec (Pietro chose idea 5, "a numbered series"): every Reel from 4 Dec carries the series name and its number
    # (posts.json "reel_series"), on the cover kicker and in the entry; the episode shows the same "#N" in its hook.
    series = manifest.get("reel_series")
    series_no = series_kicker = None
    if series and not a.trial:                     # 4 Dec: a hook trial re-cuts an older Reel, it takes no new number
        used = [x.get("series_no") or 0 for x in manifest["posts"] if x.get("type") == "reel"]
        series_no = a.series_no or max([series.get("start", 1) - 1] + used) + 1
        series_kicker = f"{series['name'].upper()} #{series_no}"
    # 16 Nov (Pietro: the cover on the profile grid was cut and off centre): every queued Reel gets a cover designed
    # for the 3:4 grid tile (build/reel_cover.py), unless --cover names another file; a video frame is never used.
    if a.cover:
        cover = pathlib.Path(a.cover)
    else:
        import reel_cover
        cover = reel_cover.make(a.slug, title=a.title, kicker=series_kicker)
    print(f"cover: {cover} (grid tile preview: {cover.with_name('cover_grid_preview.jpg')})")
    if problems:
        sys.exit("NOT QUEUED: " + "; ".join(problems))
    # 26 Nov: one Reel a day. 27 and 28 Nov (Pietro: "I want you to post two reels and one carousel per day"): two
    # Reels a day, publish.py's MAX_REELS_PER_EASTERN_DAY; refuse a third (publish.py would only hold it) and a taken slot
    same_day = [x for x in manifest["posts"] if x.get("type") == "reel" and not x.get("deleted")   # 23 Dec: a Reel Pietro deleted frees its place
                and datetime.fromisoformat(x["scheduled_utc"]).replace(tzinfo=ZoneInfo("UTC")).astimezone(ET).date() == day]
    main_reels = [x for x in same_day if not x.get("trial")]
    if not a.trial and len(main_reels) >= 2:        # 23 Dec (Pietro, constitution v1.0): exactly two Reels a day, A 12:30 and B 18:00 ET
        sys.exit(f"NOT QUEUED: {', '.join(x['id'] for x in main_reels)} already on {day}; two Reels a day")
    if a.slot == "C" and not a.trial:               # 3 Dec (Pietro): slot C (21:00 ET) is only for the daily hook trial
        sys.exit("NOT QUEUED: slot C is the daily hook trial; pass --trial")
    # 10 Dec (Pietro): a fourth Reel a day, the 90-day format trial in slot D (15:30 ET), always a Trial Reel with the
    # day's format from build/trial_formats.py; slot C stays the hook trial
    if a.slot == "D":
        # 29 Dec (Pietro: "Add one trial a day", with two example Reels): slot D is the daily Playbook trial
        # (build/playbook/); the 90-day format calendar ended on 14 Dec
        import trial_formats
        fmt = dict(key="playbook", number=None) if day.isoformat() >= "2026-12-29" else trial_formats.format_for(day)
        if not a.trial:
            sys.exit("NOT QUEUED: slot D is the daily format trial; pass --trial")
        if fmt is None:
            sys.exit(f"NOT QUEUED: {day} is outside the 90-day format trial ({trial_formats.START} to {trial_formats.END})")
        if a.trial_format != fmt["key"]:
            sys.exit(f"NOT QUEUED: {day} is format {fmt['number']} '{fmt['key']}'; pass --format {fmt['key']}")
    elif a.trial_format:
        sys.exit("NOT QUEUED: --format is only for slot D")
    if len(same_day) >= 4:
        sys.exit(f"NOT QUEUED: four Reels already on {day} (two main, the format trial and the hook trial)")
    if any(x.get("slot") == a.slot for x in same_day):
        sys.exit(f"NOT QUEUED: slot {a.slot} on {day} is taken")
    pid = f"reel-{a.slug}"
    if any(x["id"] == pid for x in manifest["posts"]):
        sys.exit(f"{pid} is already in posts.json")

    files = [(master, f"{a.slug}.mp4")] + ([(cover, f"{a.slug}.jpg")] if cover else [])
    # 30 Dec 2026 (Pietro: trending music from Instagram's library on every Reel): a music-free copy travels with the
    # library-music file. publish.py puts an Instagram track on the copy at posting and posts the library file if it
    # cannot (docs/production/instagram-music.md). Without the copy the Reel posts with the library music, as before.
    clean = None
    if lib and not a.no_instagram_music:
        try:
            import ig_clean
            clean, crep = ig_clean.make(a.slug)
            files.append((clean, f"{a.slug}-clean.mp4"))
            print(f"music-free copy for Instagram's track: {clean} {crep}")
        except Exception as error:
            print(f"NO INSTAGRAM TRACK FOR THIS REEL: the music-free copy could not be made ({error}). It needs voice.wav and "
                  f"sfx.wav in build/out/{a.slug}/. Fix it and queue again; as it is, the Reel posts with the library music.")
    branch = push_media_branch(a.slug, files, a.dry_run)
    entry = dict(id=pid, type="reel", scheduled_utc=when_utc.strftime("%Y-%m-%dT%H:%M:%S"), slot=a.slot,
                 media_branch=branch, video=f"{a.slug}.mp4", cover=f"{a.slug}.jpg" if cover else None,
                 master=kind, caption=caption, first_comment=a.comment.strip(), ai_label=True, published_id=None)
    if clean:
        entry.update(video_clean=f"{a.slug}-clean.mp4", seconds=round(p["dur"], 1))
    if a.audio_profile:
        entry["audio_profile"] = a.audio_profile
    if a.commercial:
        entry["commercial"] = True
    if a.audio_id:
        entry["audio"] = dict(audio_id=a.audio_id, title=a.audio_title, audio_volume=a.music_volume, video_volume=100)
        entry["audio_backups"] = backup_tracks(a.audio_id, a.music_volume)
    if lib:
        entry["music"] = dict(track=lib["track"], credit=lib["credit"], source="Pietro's library (Pixabay), in the file")
    if a.trial:
        entry["trial"] = True
    if a.slot == "D":
        entry["trial_format"] = a.trial_format
        if fmt["number"]:
            entry["trial_format_no"] = fmt["number"]
    if series_no:
        entry["series_no"] = series_no
    if not cover:
        entry.pop("cover")
        entry["thumb_offset_ms"] = 1500
    print(json.dumps({k: v for k, v in entry.items() if k != "caption"}, indent=1))
    print(f"video: {p['w']}x{p['h']} {p['vcodec']}/{p['acodec']}, {p['dur']:.1f} s, {p['mb']:.1f} MB, master {kind}")
    if a.dry_run:
        print("dry run: nothing pushed or written")
        return
    manifest["posts"].append(entry)
    MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
    print(f"queued {pid} for {slots[a.slot]} ET on {day} ({entry['scheduled_utc']} UTC). Commit posts.json and push.")
    # 27 Nov (Pietro: "for the short youtube video make sure to use the same reels ... provide the same description and
    # tabs for youtube"): every queued Reel also gets its YouTube Short copy, made here so no run can forget it
    try:
        import yt_short_from_reel
        if lib:                                    # already made: it is the Instagram file too
            raise StopIteration
        out, text = yt_short_from_reel.main(a.slug)
        print(f"YouTube Short: {out} and {out.with_name('youtube.txt')}: deliver both with the Reel")
    except StopIteration:
        print(f"YouTube Short: {master} (the same library-music file) and youtube.txt: deliver both with the Reel")
    except Exception as error:                     # the Reel stays queued; say so loudly
        print(f"YOUTUBE SHORT NOT MADE ({type(error).__name__}: {error}); run python3 build/yt_short_from_reel.py {a.slug}")


if __name__ == "__main__":
    main()
