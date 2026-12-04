"""
Re-act A/B (3 Dec 2026, YouTube #20): measures what the quote re-act and the chapter-card re-act add, on the same
film, with nothing else changed. In one process (so every drawing gets the same seed) it builds the film's page twice,
with youtube.QUOTE_REACT / CARD_REACT on and off, renders only the spans that differ (each quote card's sentence and
each chapter card, plus 2 s either side) at 6 frames a second on a 160 x 90 grey copy, and reports per span the mean
motion (the films' own measure, yt_preview.motion_stats: the mean grey-level change per second) and the quietest
6 s window that starts inside it.

    python3 build/react_ab.py youtube_ep020        writes build/out/<slug>/react_ab.json
    python3 build/react_ab.py youtube_ep021 --compare-sketch
        (4 Dec, #21) the same for the compare re-act and the sketch re-act (youtube.COMPARE_REACT / SKETCH_REACT): the
        spans are each compare card's and each sketch's own sentence; writes react_ab_compare_sketch.json
"""

import importlib
import io
import json
import pathlib
import sys

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import youtube as Y          # noqa: E402

FPS = 6


MODE = ["quote_card"]


def build(ep, items, quote, card):
    if MODE[0] == "compare_sketch":
        Y.COMPARE_REACT, Y.SKETCH_REACT = quote, card
        Y.QUOTE_REACT = Y.CARD_REACT = True
    else:
        Y.QUOTE_REACT, Y.CARD_REACT = quote, card
    Y.PACING.clear(); Y.CINE.clear(); Y.BEATS.clear(); Y.CAM_USE.clear()
    sc, chapters, sounds, total = Y.scenes(ep, items)
    beats = list(Y.BEATS)
    html, total = Y.page(sc)
    if MODE[0] == "compare_sketch":
        return html, sc, beats, total, (len(Y.COMPARE_REACTS), len(Y.SKETCH_REACTS))
    return html, sc, beats, total, (len(Y.QUOTE_REACTS), len(Y.CARD_REACTS))


def spans(ep, sc, beats):
    if MODE[0] == "compare_sketch":
        out = []
        for b in beats:
            beat = ep["chapters"][b["chapter"]]["beats"][b["b"]]
            shows = beat.get("shows") or [beat.get("show")]
            for j, sh in enumerate(shows):
                if sh and sh.get("kind") in ("compare", "sketch"):
                    _, s0, s1 = b["segs"][j] if len(b["segs"]) > j else (None, b["t"], b["t"] + b["dur"])
                    lab = sh["kind"] + " " + (sh.get("right", ("", ""))[0] if sh["kind"] == "compare" else sh.get("art", ""))
                    out.append((lab[:40], s0, s1))
        return out
    out, t = [], 0.0
    for s in sc:                                          # chapter cards: the red-ground scenes
        if s.get("bg") == Y.RED:
            out.append(("card " + ep["chapters"][s["ci"]]["title"], t, t + s["dur"]))
        t += s["dur"]
    for b in beats:                                       # quote cards: their own sentence
        beat = ep["chapters"][b["chapter"]]["beats"][b["b"]]
        shows = beat.get("shows") or [beat.get("show")]
        for j, sh in enumerate(shows):
            if sh and sh.get("kind") == "quote":
                _, s0, s1 = b["segs"][j] if len(b["segs"]) > j else (None, b["t"], b["t"] + b["dur"])
                out.append(("quote " + sh["text"][:34], s0, s1))
    return out


def motion(pg, a, b):
    frames = []
    for k in range(int(a * FPS), int(b * FPS) + 1):
        pg.evaluate(f"seek({k / FPS})")
        im = Image.open(io.BytesIO(pg.screenshot(type="jpeg", quality=80))).convert("L").resize((160, 90))
        frames.append(np.asarray(im, np.float32))
    f = np.stack(frames)
    d = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
    return [float(d[i:i + FPS].mean()) for i in range(0, len(d) - FPS + 1, FPS)]


def main(mod):
    ep = importlib.import_module(mod).EP
    work = Y.OUT / ep["slug"]
    items = Y.synth(ep, Y.YOUTUBE_VOICE, work)
    on = build(ep, items, True, True)
    off = build(ep, items, False, False)
    sp = spans(ep, on[1], on[2])
    names = ("compares", "sketches") if MODE[0] == "compare_sketch" else ("quotes", "chapter cards")
    print(f"  re-acts with the change: {on[4][0]} {names[0]}, {on[4][1]} {names[1]} (without: {off[4][0]}, {off[4][1]})", flush=True)
    res = []
    with sync_playwright() as p:
        br = p.chromium.launch()
        pages = []
        for html, name in ((on[0], "ab_on.html"), (off[0], "ab_off.html")):
            (work / name).write_text(html)
            pg = br.new_page(viewport={"width": Y.W, "height": Y.Hh})
            pg.goto((work / name).resolve().as_uri())
            pg.evaluate("Promise.all([400,500,600].map(w => document.fonts.load(w + ' 40px Sans')).concat([document.fonts.load(\"700 40px 'Serif'\")]))")
            pg.evaluate("fitSketches()")
            pages.append(pg)
        for name, a, b in sp:
            a0, b0 = max(a - 2, 0), b + 2
            row = dict(span=name, t=round(a, 2), dur=round(b - a, 2))
            for key, pg in zip(("on", "off"), pages):
                per = motion(pg, a0, b0)
                inside = per[int(a - a0): int(b - a0) + 1] or per
                win = [float(np.mean(per[i:i + 6])) for i in range(0, max(len(per) - 5, 1))]
                row[key] = dict(mean=round(float(np.mean(inside)), 2), lowest_6s=round(min(win), 2))
            row["mean_gain"] = f"{row['on']['mean'] / max(row['off']['mean'], 1e-6) - 1:+.0%}"
            res.append(row)
            print(f"  {name:44s} mean {row['off']['mean']:.2f} -> {row['on']['mean']:.2f} ({row['mean_gain']}), "
                  f"lowest 6 s {row['off']['lowest_6s']:.2f} -> {row['on']['lowest_6s']:.2f}", flush=True)
        br.close()
    out = "react_ab_compare_sketch.json" if MODE[0] == "compare_sketch" else "react_ab.json"
    json.dump(dict(mode=MODE[0], reacts=on[4], spans=res), open(work / out, "w"), indent=1)
    return res


if __name__ == "__main__":
    if "--compare-sketch" in sys.argv:
        MODE[0] = "compare_sketch"
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    main(args[0] if args else "youtube_ep020")
