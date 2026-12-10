"""
YouTube Short from an Instagram Reel (27 Nov 2026, Pietro: "for the short youtube video make sure to use the same
reels. Simply when you produce the instagram reels, please provide the same description and tabs for youtube").

The Reel's picture, unchanged. Its file has voice and effects only (Instagram adds its licensed track at posting), so
the YouTube copy gets a track from Pietro's music library under the voice (Pietro, 27 Nov: "Use our library"; the IB
Music Library artifact, Pixabay tracks of class LICENSED_FOR_ALL_REQUIRED_PLATFORMS): picked by the Reel's mood, never
the same track as the last 3 days' Shorts, cut from its calm_start, faded, ducked under speech, -14 LUFS
(master.library_alternative), credited "Music: <title> by <artist> (Pixabay)" in the description. The audio must be
in build/music_library/audio/ (load it from the artifact with the ib-music-access skill: read_file on files.json, then
the track's paths, join .pNN parts in order, check sha256). --score uses our original score instead.

Text: the Reel's caption as the description (same words), with the Instagram follow line turned into a subscribe line
and the music credit added; #Shorts first among at most three hashtags; tags from the hashtags and the hook; title =
the caption's first line (the hook), at most 100 characters (aim under 70).

    python3 build/yt_short_from_reel.py <slug> [--mood curious]
writes build/out/<slug>/<slug>-youtube.mp4 and build/out/<slug>/youtube.txt (title, description, tags)
    python3 build/yt_short_from_reel.py <slug> --film --mood story
a long film: <slug>-clean.mp4 with library music as <slug>-music.mp4, credits added to description.txt
"""

import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))

MOODS = ("explain", "resolve")
SUBSCRIBE = "Subscribe for a new IB interview question, worked out, every day."
MUSIC = "Music: original score made for this video."
AUDIO = HERE / "music_library" / "audio"


def _secs(x):
    if isinstance(x, (int, float)):
        return float(x)
    m, sec = str(x or "0:00").split(":")
    return int(m) * 60 + float(sec)


def credit_line(t):
    import re as _re
    q = _re.search(r'"(Music: [^"]+)"', t.get("note", ""))
    return q.group(1) if q else f"Music: {t['title']} by {t['artist']} (Pixabay)"


def choose_track(slug, mood="curious", track_id=None, avoid_days=3):
    """The mixable library track nearest the mood, not used by a Short in the last avoid_days days."""
    import datetime
    import music_library as ML
    lib = ML.load()
    ok = [t for t in lib["tracks"] if ML.mixable(t, "youtube")]
    if track_id:
        t = next(t for t in ok if t["id"] == track_id)
    else:
        e, v = ML.MOODS[mood]
        today = datetime.date.today()
        recent = {u["id"] for u in lib.get("used", []) if u.get("kind") == "short" and u.get("slug") != slug
                  and (today - datetime.date.fromisoformat(u["date"])).days < avoid_days}
        t = min(ok, key=lambda t: (t["energy"] - e) ** 2 + (t["valence"] - v) ** 2 + (.5 if t["id"] in recent else 0))
    lib["used"] = [u for u in lib.get("used", []) if u.get("slug") != slug] + [
        dict(date=str(datetime.date.today()), slug=slug, kind="short", id=t["id"], mood=mood)]
    ML.save(lib)
    return t


def youtube_text(caption, music_line=MUSIC):
    lines = caption.strip().splitlines()
    title = lines[0].strip()
    if len(title) > 100:
        title = title[:97].rsplit(" ", 1)[0] + "..."
    tags_ig = re.findall(r"#([A-Za-z]\w*)", caption)   # 5 Dec: the series "#3" is not a hashtag
    body = [l for l in lines if not re.fullmatch(r"\s*(#\w+\s*)+", l)]
    out = []
    for l in body:
        if l.lower().startswith("follow @"):
            out.append(SUBSCRIBE)
        else:
            out.append(l)
    # 10 Dec (quality log 9 Dec open item 2): a caption written before the mix carries a placeholder credit
    # ("Music: TBD"); drop it so the real credit below takes its place instead of leaving TBD in youtube.txt
    out = [l for l in out if not re.match(r"\s*Music:\s*(TBD|TODO|\?)\s*$", l, re.I)]
    desc = "\n".join(out).rstrip()
    if music_line not in desc:          # 29 Nov: Reel captions carry the credit since 28 Nov; do not write it twice
        desc = desc.replace("Narration: AI-generated voice; script is our original work.",
                            music_line + "\nNarration: AI-generated voice; script is our original work.")
    if music_line not in desc:
        desc += "\n\n" + music_line
    desc += "\nEducational only, not financial advice."
    hashtags = ["#Shorts"] + [f"#{t}" for t in tags_ig[:2]]
    desc += "\n\n" + " ".join(hashtags)
    words = re.sub(r"[^A-Za-z0-9 ]", " ", re.sub(r"^Superday in 40s #\d+:\s*", "", title)).lower().split()   # 5 Dec: the hook, not the series name
    tags = list(dict.fromkeys(tags_ig + ["investment banking interview", "ib interview questions", "finance interview",
                                         "accounting interview questions", " ".join(words[:6])]))
    return dict(title=title, description=desc, tags=[t for t in tags if t][:15])


def _script(work):
    """7 Dec: the narration as written (cues.json from the episode build), for the music mix's word check."""
    try:
        return " ".join(v["text"] for v in json.loads((work / "cues.json").read_text())["voice"])
    except Exception:
        return None


def main(slug, mood="curious", track_id=None, score=False):
    import master
    work = HERE / "out" / slug
    clean = work / f"{slug}.mp4"
    if not clean.exists():
        raise SystemExit(f"no Reel master at {clean}")
    cap = (HERE / "captions" / f"{slug}.txt").read_text()
    out = work / f"{slug}-youtube.mp4"
    if score:
        rep = master.scored_alternative(clean, moods=MOODS, out=out, lufs=-14.0)
        line, music = MUSIC, dict(kind="original score", style=rep.get("style_label") or rep.get("style"), key=rep.get("key"))
        wer_key = "wer_scored_vs_clean"
    else:
        t = choose_track(slug, mood, track_id)
        mp3 = AUDIO / t["file"]
        if not mp3.exists():
            raise SystemExit(f"LOAD THE TRACK FIRST: {t['file']} ({t['title']} by {t['artist']}) is not in {AUDIO}. "
                             "Use the ib-music-access skill: read_file on the IB Music Library artifact "
                             "(slug 331a2c60-239a-4b00-acd3-dffde353a56a) files.json, then the track's paths; join .pNN parts "
                             f"in order; check sha256 {t.get('sha256', '')[:12]}...; then run this again.")
        line = credit_line(t)
        # 2 Dec: Pietro's level (27 Nov, voice about 3 dB over the music) first; if a dense track hides a word, the music
        # dips deeper only under speech (duck 8, then 10 dB) and keeps its level between lines
        for duck in (4.0, 8.0, 10.0):
            rep = master.library_alternative(clean, mp3, start_s=_secs(t.get("calm_start")), out=out, lufs=-14.0, credit=line,
                                             duck_db=duck, script=_script(work))
            rep["duck_db"] = duck
            if rep.get("wer_music_vs_clean") == 0 or rep.get("wer_music_vs_script") == 0:
                break
            print(f"  duck {duck} dB: a word was hidden ({rep.get('wer_music_vs_clean')}); dipping the music deeper under speech")
        import json as _j
        _j.dump(rep, open(out.with_suffix(".json"), "w"), indent=1)
        music = dict(kind="library", id=t["id"], title=t["title"], artist=t["artist"], mood=mood, start=t.get("calm_start"))
        wer_key = "wer_music_vs_clean"
    text = youtube_text(cap, line)
    text["music"] = music
    text["checks"] = {k: rep.get(k) for k in ("lufs", "true_peak", "clipped_samples", wer_key, "voice_over_music_db") if k in rep}
    (work / "youtube.json").write_text(json.dumps(text, indent=1))
    (work / "youtube.txt").write_text(f"TITLE\n{text['title']}\n\nDESCRIPTION\n{text['description']}\n\nTAGS\n{', '.join(text['tags'])}\n")
    try:
        thumbs(slug)
        with open(work / "youtube.txt", "a") as f:
            f.write("\nTHUMBNAILS\nthumbnail_short_a.jpg (vertical, spark yellow, hook on top) and thumbnail_short_b.jpg (hook below) for the Short\n")
    except Exception as error:                  # the file is still made; say so loudly
        print(f"THUMBNAILS NOT MADE ({type(error).__name__}: {error}); run yt_short_from_reel.thumbs({slug!r})")
    print(json.dumps({k: v for k, v in text.items() if k != "description"}, indent=1))
    return out, text


def thumbs(slug, big=None):
    """28 Nov (Pietro: "give me the thumbnail for youtube reels with yellow"; then "the thumbnail is for short - not
    long form"): two VERTICAL 1080 x 1920 Short thumbnails on the spark-yellow ground (youtube.SPARK). The hook in big
    black type in the top half with its last word in red, the IB mark, a black strap, and below it the Reel's own frame
    at the end of the wrong-answer beat (the struck-out answer and WRONG: the question, never the payoff), faded into
    the yellow. A: text top, picture bottom; B: picture top, text bottom (for Test & compare). Everything important
    stays clear of the right-hand 150 px and the bottom 380 px that the Shorts player covers."""
    import html as HT
    import subprocess
    from playwright.sync_api import sync_playwright
    import youtube as Y
    work = HERE / "out" / slug
    if big is None:
        hook = json.loads((work / "youtube.json").read_text())["title"]
        words = HT.escape(hook).split()
        big = " ".join(words[:-1]) + f" <span style='color:{Y.RED}'>{words[-1]}</span>"
    beats = json.loads((work / "cues.json").read_text())["beats"]
    t = max(.5, beats["shot_starts"][2] - .3) if len(beats["shot_starts"]) > 2 else beats["total"] * .25
    frame = work / "thumb-frame.png"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", str(work / f"{slug}.mp4"), "-frames:v", "1", "-vf", "crop=1080:1500:0:240", str(frame)], check=True)
    uri = frame.resolve().as_uri()       # the crop drops the video's own IB mark
    css = Y.CSS.replace("FONTS/", f"{Y.FONTS.resolve()}/") + "body{margin:0}.t{width:1080px;height:1920px;position:relative;overflow:hidden}"
    mark = (f"<div style='position:absolute;left:70px;top:{{mt}}px;width:96px;height:96px;background:{Y.INK};display:flex;align-items:center;"
            f"justify-content:center;font-family:Serif;font-weight:700;font-size:50px;color:#fff'>IB<span style='color:{Y.RED}'>.</span></div>")
    strap = (f"<div class='strap' style='position:absolute;left:70px;top:{{st}}px;background:{Y.INK};color:{Y.SPARK};font-family:Sans;"
             f"font-weight:600;font-size:46px;letter-spacing:.04em;padding:16px 28px;white-space:nowrap'>IB INTERVIEW QUESTION</div>")
    def page(text_top):
        if text_top:      # A: text 140 to 900, picture 860 to 1920 (its useful part above 1540)
            pic = (f"<div style='position:absolute;left:0;right:0;top:820px;height:1100px;background:url({uri}) 50% 0%/cover no-repeat'>"
                   f"<div style='position:absolute;inset:0;background:linear-gradient(180deg,{Y.SPARK} 0%,rgba(255,212,0,0) 16%)'></div></div>")
            txt = f"<div class='big' style='position:absolute;left:70px;right:150px;top:250px;font-family:Serif;font-weight:700;font-size:138px;line-height:1.0;letter-spacing:-.02em;color:{Y.INK}' data-lim='760'>{big}</div>"
            return pic + mark.format(mt=120) + txt + strap.format(st=860 - 100)
        pic = (f"<div style='position:absolute;left:0;right:0;top:0;height:1080px;background:url({uri}) 50% 0%/cover no-repeat'>"
               f"<div style='position:absolute;inset:0;background:linear-gradient(0deg,{Y.SPARK} 0%,rgba(255,212,0,0) 9%)'></div></div>")
        txt = f"<div class='big' style='position:absolute;left:70px;right:150px;top:1090px;font-family:Serif;font-weight:700;font-size:130px;line-height:1.0;letter-spacing:-.02em;color:{Y.INK}' data-lim='1480'>{big}</div>"
        return pic + mark.format(mt=60) + txt + strap.format(st=1500)
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        pg = br.new_page(viewport={"width": 1080, "height": 1920})
        for name, top in (("thumbnail_short_a.jpg", True), ("thumbnail_short_b.jpg", False)):
            (work / "thumb.html").write_text(f"<!doctype html><html><head><style>{css}</style></head><body><div class='t' style='background:{Y.SPARK}'>{page(top)}</div></body></html>")
            pg.goto((work / "thumb.html").resolve().as_uri())
            pg.evaluate("Promise.all([document.fonts.load(\"700 40px 'Serif'\"), document.fonts.load('600 40px Sans')])")
            pg.wait_for_timeout(300)
            fit = pg.evaluate("(() => { const b = document.querySelector('.big'); const lim = +b.dataset.lim; let f = parseFloat(b.style.fontSize);"
                              " while (b.getBoundingClientRect().bottom > lim && f > 70) { f -= 4; b.style.fontSize = f + 'px'; }"
                              " return [f, b.getBoundingClientRect().bottom <= lim]; })()")
            if not fit[1]:
                print(f"  {name}: hook still too long at {fit[0]} px; pass a shorter big=", flush=True)
            pg.screenshot(path=str(work / name), type="jpeg", quality=92)
        br.close()
    print(f"  Short thumbnails: {work / 'thumbnail_short_a.jpg'}, {work / 'thumbnail_short_b.jpg'}", flush=True)
    return work / "thumbnail_short_a.jpg", work / "thumbnail_short_b.jpg"


def film(slug, mood="story"):
    """A long film's delivered file with library music (Pietro, 27 Nov): build/out/<slug>/<slug>-clean.mp4 gets the
    best track for the mood from its calm_start, and a second track of the same mood with a crossfade if the first runs
    out; writes <slug>-music.mp4 and adds the credit lines to description.txt above the narration line."""
    import datetime
    import master
    import music_library as ML
    work = HERE / "out" / slug
    clean = work / f"{slug}-clean.mp4"
    total = float(subprocess_out(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(clean)]))
    lib = ML.load()
    e, v = ML.MOODS[mood]
    best = min((t for t in lib["tracks"] if ML.mixable(t, "youtube")),       # a long first track: fewer seams
               key=lambda t: (t["energy"] - e) ** 2 + (t["valence"] - v) ** 2 + (.3 if t["duration_s"] < .6 * total else 0))
    first = choose_track(slug, mood, best["id"])
    lib = ML.load()
    pieces = film_plan(first, lib, mood, total)
    chosen = [t for t, _ in pieces]
    missing = [t["file"] for t in chosen if not (AUDIO / t["file"]).exists()]
    if missing:
        raise SystemExit(f"LOAD THESE TRACKS FIRST from the IB Music Library artifact (ib-music-access skill): {missing}")
    lines = [credit_line(t) for t in chosen]
    out = work / f"{slug}-music.mp4"
    print(f"  music plan: " + " then ".join(f"{t['title']} from {st:.0f} s" for t, st in pieces), flush=True)
    rep = master.library_alternative(clean, [(AUDIO / t["file"], st) for t, st in pieces], out=out,
                                     lufs=-14.0, tp=-1.0, credit="; ".join(lines))
    desc = work / "description.txt"
    if desc.exists():
        d = desc.read_text()
        d = "\n".join(l for l in d.splitlines() if not l.startswith("Music: original score"))
        anchor = "Narration: AI-generated voice"
        d = d.replace(anchor, "\n".join(lines) + "\n" + anchor, 1) if anchor in d else d + "\n" + "\n".join(lines)
        desc.write_text(d)
    print(json.dumps(dict(file=str(out), tracks=[t["id"] for t in chosen], credits=lines,
                          checks={k: rep.get(k) for k in ("lufs", "true_peak", "clipped_samples", "wer_music_vs_clean", "voice_over_music_db")}), indent=1))
    return out, lines


XF = 2.5      # master.library_alternative's crossfade


def film_plan(first, lib, mood, total, most=.6):
    """1 Dec (YouTube #18, the 30 Nov next improvement): #17 (4:06) chained four tracks from their calm_starts, a
    crossfade about every 40 s, and was mixed by hand to two. Now: the first track runs from 0:00 when it covers most
    of the film (at least `most` of it), else from its calm_start; a second track, the nearest in mood among those
    that cover the rest, comes in with one crossfade. More than two only when no single track covers the rest, and
    it says so. Returns [(track, start_s), ...]."""
    import music_library as ML
    e, v = ML.MOODS[mood]
    calm = _secs(first.get("calm_start"))
    start = calm if first["duration_s"] - calm >= total else 0.0     # the calm start only when it still covers it all
    if first["duration_s"] < most * total:
        print(f"  {first['title']} covers only {first['duration_s'] / total:.0%} of the film", flush=True)
    pieces, cover = [(first, start)], first["duration_s"] - start
    if cover >= total:
        return pieces
    rest = total - cover + XF
    near = sorted((t for t in lib["tracks"] if ML.mixable(t, "youtube") and t["id"] != first["id"]),
                  key=lambda t: (t["energy"] - e) ** 2 + (t["valence"] - v) ** 2)
    for t in near:                       # one track that covers the rest: from its calm_start if that is enough, else 0:00
        c = _secs(t.get("calm_start"))
        if t["duration_s"] - c >= rest:
            return pieces + [(t, c)]
        if t["duration_s"] >= rest:
            return pieces + [(t, 0.0)]
    print("  no single track covers the rest of the film: chaining more than two", flush=True)
    for t in near:
        if cover >= total:
            break
        pieces.append((t, 0.0))
        cover += t["duration_s"] - XF
    return pieces


def subprocess_out(cmd):
    import subprocess
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout.strip()


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("--mood", default="curious", help="calm reflective melancholy curious warm hopeful playful upbeat tense dark dramatic story")
    ap.add_argument("--track", help="a library track id, to override the pick")
    ap.add_argument("--score", action="store_true", help="our original score instead of a library track")
    ap.add_argument("--film", action="store_true", help="a long film: <slug>-clean.mp4 gets library music, <slug>-music.mp4")
    a = ap.parse_args()
    if a.film:
        film(a.slug, a.mood if a.mood != "curious" else "story")
    else:
        main(a.slug, a.mood, a.track, a.score)
