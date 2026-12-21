"""Adobe-Figma V3.2 (21 Dec 2026): one film, studio-figma32.mp4 (Pietro's V3.2 brief + master prompt v10.7).

World: deal32.html. The $1B medallion is the persistent hero: it rolls to Figma in the cold open; in the flashback it sits
in a clasp on its own rail (the conditional fee) while a ghosted arch of 20 x $1B (the proposed price, 10 cash, 10
stock) springs between the companies, waiting for its keystone (closing). Two review rings (EC, UK CMA) hold the
keystone up. When the deal is called off the keystone leaves, the arch falls stone by stone, the clasp opens and the
medallion rolls to Figma. One CTA, on screen.

    python3 build/studio/dealv32.py [--stills json]
"""
import argparse, json, os, re, subprocess, time

import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from dealv2 import wrap, block, show, DATA, IVORY, GOLD, MUTED, AMBER, DARK
from dealv3 import lab, tag, SAFE_L, SAFE_T, SAFE_R, SAFE_B

F, E = C.F, C.E
CTA = "Send this to someone who thinks failed deals cost nothing."


def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["figma32"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    tl["data"] = DATA
    json.dump(tl, open(work / "timeline.json", "w"), indent=1)
    L = tl["lines"]
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    T = dict(L2=L["L2"]["a"] - .05, agreed=w("L2", "agreed"), bil=w("L2", "billion", end=True),
             L3=L["L3"]["a"] - .05, fee=w("L3", "fee"), owed=w("L3", "owed"),
             L4=L["L4"]["a"] - .05, concerns=w("L4", "concerns"), called=w("L4", "called"), due=w("L4", "due"),
             L5=L["L5"]["a"] - .05, survived=w("L5", "survived"))
    T["roll0"] = T["due"] - .45
    T["land"] = T["roll0"] + 1.7
    OPEN_LAND = 2.15

    def state(t):
        if t < T["L2"]:                                    # cold open: the medallion rolls into Figma's cradle
            o = dict(roll=.42 + .58 * ease_io(prog(t, 0, OPEN_LAND)), lit=1, bloom=prog(t, OPEN_LAND, .8),
                     cam=dict(a="wide", b="wide", k=0))
            o["track"] = 1 - prog(t, OPEN_LAND - .25, 1.1)
            return o
        o = dict(build=prog(t, T["agreed"], max(1.0, T["bil"] - T["agreed"])), lit=.15)
        o["clasp"] = prog(t, T["fee"] - .1, .45)
        o["lit"] = .15 + .45 * prog(t, T["fee"], .4)
        if t >= T["L4"]:
            o["rings"] = prog(t, T["L4"] + .05, .7) * (1 - prog(t, T["called"] - .05, .4))
            o["concern"] = prog(t, T["concerns"] - .3, .5)
        if t >= T["called"] - .1:                          # the climax: the arch loses its keystone and falls
            o["keyUp"] = prog(t, T["called"] - .05, .5)
            o["collapse"] = prog(t, T["called"] + .2, 2.1)
            o["dim"] = prog(t, T["called"], .8) * (1 - prog(t, T["land"], .8))
            o["claspOpen"] = prog(t, T["roll0"] - .3, .4)
            o["lit"] = .6 + .4 * prog(t, T["roll0"] - .3, .3)
            o["roll"] = prog(t, T["roll0"], T["land"] - T["roll0"])
            o["bloom"] = prog(t, T["land"], .9)
        if t < T["L3"]:
            o["cam"] = dict(a="wide", b="arch", k=prog(t, T["L2"] + .3, 1.8))
        elif t < T["L4"]:
            o["cam"] = dict(a="arch", b="rail", k=prog(t, T["L3"], 1.2)) if t < T["owed"] + .3 else \
                dict(a="rail", b="arch", k=prog(t, T["owed"] + .3, 1.6))     # back out: the rail AND the arch
        elif t < T["called"] - .55:
            o["cam"] = dict(a="arch", b="review", k=prog(t, T["L4"], 1.2))
        elif t < T["L5"]:
            o["cam"] = dict(a="review", b="fall", k=prog(t, T["called"] - .55, .75))   # settle wide BEFORE the arch falls
        else:
            o["cam"] = dict(a="fall", b="final", k=prog(t, T["land"] - .1, 2.6)); o["drift"] = .7   # push in on the paid $1B
        return o

    page = F.Page(film, tl)
    p3 = C.Page3D(page)

    def companies(f, A, a=1.0):
        for nm, k in (("ADOBE", "adobe"), ("FIGMA", "figma")):
            x, y = A[k]
            mx, my = A["medal"]
            if abs(x - mx) < 260 and abs(y - my) < 260:      # never print a name across the medallion
                continue
            if 0 < x < W and y < SAFE_B - 20:
                lab(f, nm, 40, IVORY, x, y + 18, a, track=8)

    rows = np.clip(1 - (np.arange(800) - 80) / 720, 0, 1) ** 1.4 * .62      # a soft navy field behind the top text
    SCRIM = np.repeat(rows[:, None, None], W, 1).astype(np.float32)
    NAVY = np.array([30, 14, 7], np.float32)

    def frame_at(t):
        o = state(t)
        f = p3.frame(t, "x", **o)
        top = f[:800].astype(np.float32)
        f[:800] = (top * (1 - SCRIM) + NAVY * SCRIM).astype(np.uint8)
        A = page.p.evaluate("window.ANCH")
        if t < T["L2"]:
            text(f, "Adobe paid $1 billion", "display", fit("Adobe paid $1 billion", "display", 116, 880), IVORY, 88, 236, 1, shadow=DARK)
            text(f, "for a company it never bought.", "emphasis", 68, IVORY, 92, 382, 1, shadow=DARK)
            companies(f, A, ease_out(prog(t, OPEN_LAND + .3, .4)))
            return f
        companies(f, A)
        if t < T["L3"]:
            a = show(t, T["L2"], T["L3"])
            text(f, "SEP 2022", "headline", 36, MUTED, 92, 220, a, tracking=8)
            y = block(f, "Proposed acquisition: $20 billion", "display", 80, IVORY, 88, 268, a)
            n = 2 * min(10, int(o.get("build", 0) * 13 + .999))
            if n > 0:
                text(f, f"{min(n, DATA['total'])} \u00d7 $1B", "display", 92, GOLD, 88, y + 6, a, shadow=DARK)
            text(f, "half cash, half stock", "headline", 42, IVORY, 92, y + 122, a * ease_out(prog(t, T["bil"] - .5, .3)), shadow=DARK)
        elif t < T["L4"]:
            a = show(t, T["L3"], T["L4"])
            y = block(f, "The contract set a $1 billion fee,", "display", 80, IVORY, 88, 240, a)
            ao = a * ease_out(prog(t, T["owed"] - .1, .3))
            y = block(f, "owed only under specified conditions.", "emphasis", 62, GOLD, 92, y + 6, ao)
            text(f, "a reverse termination fee, set in the merger agreement", "headline", 38, IVORY, 92, y + 18, ao, shadow=DARK)
        elif t < T["called"] - .05:
            a = show(t, T["L4"], T["called"] - .05)
            y = block(f, "Regulators raised concerns.", "display", 84, IVORY, 88, 240, a)
            al = a * ease_out(prog(t, T["concerns"] - .3, .3))
            text(f, "European Commission and UK CMA, Nov 2023", "headline", 40, AMBER, 92, y + 18, al, shadow=DARK)
            text(f, "concerns, not a final ruling", "headline", 40, IVORY, 92, y + 72, al, shadow=DARK)
        elif t < T["L5"] - .1:
            a1 = show(t, T["called"] - .05, T["roll0"] - .2)
            y = block(f, "The deal was called off.", "display", 84, IVORY, 88, 240, a1)
            text(f, "mutual termination, 17 Dec 2023", "headline", 40, MUTED, 92, y + 14, a1, shadow=DARK)
            a2 = show(t, T["roll0"] - .2, T["L5"] - .1)
            y = block(f, "The fee came due.", "display", 96, GOLD, 84, 240, a2)
            text(f, "$1 billion paid in cash, 20 Dec 2023", "headline", 42, IVORY, 92, y + 14, a2, shadow=DARK)
        else:
            a = ease_out(prog(t, T["L5"] - .1, .2))
            y = block(f, "The deal died.", "display", 72, IVORY, 88, 228, a)
            a2 = ease_out(prog(t, T["survived"] - .5, .3))
            y = block(f, "The payment obligation survived.", "display", 88, GOLD, 84, y + 2, a2, width=900)
            at = ease_out(prog(t, T["L5"] + .2, .35))
            tag(f, "$20B ACQUISITION", "CANCELLED", IVORY, (190, 196, 210), 270, y + 22, at)
            tag(f, "$1B FEE", "PAID", GOLD, GOLD, 640, y + 22, at)
            ac = ease_out(prog(t, T["survived"] - .1, .3))
            for i, ln in enumerate(wrap(CTA, "headline", 44, 810)):
                text(f, ln, "headline", 44, IVORY, 92, y + 150 + i * 54, ac, shadow=DARK)
        return f

    events = [(.1, "slide", 1.0), (OPEN_LAND, "zero", .8), (T["agreed"] + .05, "settle", .45), (T["agreed"] + .6, "clink", .35),
              (T["agreed"] + 1.1, "clink", .35), (T["bil"] - .1, "settle", .5), (T["fee"], "lock", .9),
              (T["L4"] + .1, "glow", .45), (T["concerns"] - .2, "glow", .6),
              (T["called"] + .3, "crack", .8), (T["called"] + .5, "shard", .7), (T["called"] + .9, "settle", .5),
              (T["roll0"] - .3, "lock", .8), (T["roll0"], "slide", 1.0), (T["land"], "zero", 1.0)]
    try:
        if stills:
            for name, t in stills.items():
                cv2.imwrite(str(work / f"v32_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 92])
            return dict(total=total, T={k: round(v, 2) for k, v in T.items()})
        n = int(round(total * FPS))
        vid = work / "video.mp4"
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                                "-i", "-", "-c:v", "libx264", "-preset", "medium", "-b:v", "12M", "-maxrate", "14M", "-bufsize", "24M",
                                "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(vid)],
                               stdin=subprocess.PIPE)
        clock = time.time()
        for i in range(n):
            enc.stdin.write(frame_at(i / FPS).tobytes())
            if i % 150 == 0:
                print(f"frame {i}/{n} {time.time() - clock:.0f}s", flush=True)
        enc.stdin.close(); enc.wait()
    finally:
        page.close()
    music = dict(film["music"])
    libj = json.load(open(C.BUILD / "music_library" / "library.json"))
    tr = next(x for x in libj["tracks"] if x["id"] == music["id"])
    music["file"] = str(C.BUILD / "music_library" / "audio" / tr["file"])
    audio = F.mix(work, voice, starts, events, total, music, (T["called"] + .15, T["called"] + 1.0))
    final = work / f"{film['slug']}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(audio), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-shortest", str(final)], check=True)
    res = F.check(final, work, film, tl)
    json.dump(res, open(work / "checks.json", "w"), indent=1)
    return dict(final=str(final), total=total, checks={k: (v["ok"], v["detail"][:120]) for k, v in res.items()})


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills")
    a = ap.parse_args()
    print(json.dumps(render(json.loads(a.stills) if a.stills else None), indent=1, default=str))
