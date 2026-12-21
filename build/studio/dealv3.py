"""Adobe-Figma V3 (21 Dec 2026): editorial consolidation of V2 (Pietro's V3 brief + master prompt v9.8).

Same world (deal.html, Signature A). Changes: a 56-word script, a combined opening (large $1B, then both companies
labelled within 1.5 s), a counted 20 x $1B proposed bridge, two labelled pathways ("Proposed acquisition" /
"Conditional termination fee"), barrier arms that close the ACQUISITION path only (EC, UK CMA), a simultaneous climax
(units retract into Adobe while the fee crosses and lands with a pulse), and one final composition. The CTA is on screen
only, so the three variants share narration, footage and duration; only the CTA text differs.

    python3 build/studio/dealv3.py [--cta general|ib|none] [--stills json] [--from s --base file]
"""
import argparse, json, os, re, subprocess, time

import cv2

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from dealv2 import wrap, block, show, DATA, PCT, IVORY, GOLD, MUTED, AMBER, DARK

F, E = C.F, C.E
CTA = {"general": "Send this to someone who thinks failed deals cost nothing.",
       "ib": "Send this to someone preparing for an IB interview.",
       "none": ""}
SLUG = {"general": "studio-figma31", "ib": "studio-figma31-ib", "none": "studio-figma31-nocta"}
SAFE_L, SAFE_T, SAFE_R, SAFE_B = 90, 220, 910, 1440      # the Kinetic engine's safe box (Instagram UI)


def lab(f, s, size, color, x, y, a, anchor="c", track=3):
    if anchor == "c":
        half = E.font("headline", size).getlength(s) / 2 + track * len(s) / 2 + 10
        x = min(max(x, SAFE_L + half), SAFE_R - half)      # V3.1: whole label inside the platform-safe box
    y = min(max(y, SAFE_T), SAFE_B - size)
    if -200 < x < W + 200 and 120 < y < H - 120:
        text(f, s, "headline", size, color, x, y, a, anchor=anchor, tracking=track, shadow=DARK)


def tag(f, top, big, c1, c2, x, y, a):
    """A two-line outcome tag on a dark plate (readable over the set)."""
    if a <= .003:
        return
    w1 = E.font("headline", 28).getlength(top) + 2 * len(top); w2 = E.font("display", 46).getlength(big)
    w = max(w1, w2) + 40; x = min(max(x, SAFE_L + w / 2), SAFE_R - w / 2)
    x0, y0, x1, y1 = int(x - w / 2), int(y - 8), int(x + w / 2), int(y + 92)
    roi = f[y0:y1, x0:x1]; plate = roi.copy(); plate[:] = (40, 26, 14)
    cv2.addWeighted(plate, .78 * a, roi, 1 - .78 * a, 0, roi)
    text(f, top, "headline", 28, c1, x, y, a, anchor="c", tracking=2)
    text(f, big, "display", 46, c2, x, y + 30, a, anchor="c")


def render(cta="general", stills=None, t_from=None, base=None):
    os.environ["REEL_NO_ASK"] = "1"                       # the CTA is on screen, not spoken (controlled variants)
    film = dict(F.FILMS["figma3"]); film["slug"] = SLUG[cta]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    tl["data"] = DATA
    json.dump(tl, open(work / "timeline.json", "w"), indent=1)
    L = tl["lines"]
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    T = dict(L2=L["L2"]["a"] - .05, agreed=w("L2", "agreed"), dollars=w("L2", "dollars", end=True),
             L3=L["L3"]["a"] - .05, fee3=w("L3", "fee"), cond=w("L3", "owed"),
             L4=L["L4"]["a"] - .05, concerns=w("L4", "concerns"), called=w("L4", "called"), due=w("L4", "due"),
             L5=L["L5"]["a"] - .05, survived=w("L5", "survived"))
    T["pay0"] = T["due"] - .5
    T["land"] = T["pay0"] + 2.2

    def state(t):
        o = dict(build=0, retract=0, gates=0, concern=0, lower=0, open=0, lit=.2, travel=0, dim=0, feeLight=0, pulse=0)
        if t < T["L2"]:                                    # opening: the $1B, already at Figma; pull back to both companies
            o.update(open=1, lit=1, travel=1, feeLight=.6)
            o["cam"] = dict(a="landed", b="open2", k=prog(t, .35, 1.3)) if t < 1.65 else dict(a="open2", b="open3", k=prog(t, 1.65, 2.6))
            return o
        o["build"] = prog(t, T["agreed"], max(1.0, T["dollars"] - T["agreed"]))
        o["lit"] = .25 + .45 * prog(t, T["fee3"] - .2, .5)
        o["feeLight"] = .5 * prog(t, T["fee3"] - .2, .5)
        if t >= T["L4"]:
            o["gates"] = prog(t, T["L4"] + .1, .6)
            o["concern"] = prog(t, T["concerns"] - .4, .5)
            o["lower"] = prog(t, T["concerns"] - .3, .7)
        if t >= T["fee3"] - .1:
            o["lit"] = .9; o["feeLight"] = .8                  # the fee lights on "fee"
        if t >= T["called"] - .1:                          # the climax: what disappears and what remains, together
            o["retract"] = prog(t, T["called"] + .1, 1.9)
            o["dim"] = prog(t, T["called"], 1.2)
            o["gates"] = 1 - prog(t, T["called"] + 1.6, .5)
            o["open"] = prog(t, T["pay0"] - .3, .4)
            o["lit"] = .7 + .3 * prog(t, T["pay0"] - .3, .3)
            o["feeLight"] = .5 + .5 * prog(t, T["pay0"] - .3, .4)
            o["travel"] = prog(t, T["pay0"], T["land"] - T["pay0"])
            o["pulse"] = prog(t, T["land"], .9)
            o["halo"] = prog(t, T["land"] + .2, .5)

        # camera
        if t < T["L3"]:
            o["cam"] = dict(a="open3", b="wide", k=prog(t, T["L2"], 1.2))
        elif t < T["L4"]:
            o["cam"] = dict(a="wide", b="feepush", k=prog(t, T["fee3"] - .3, T["L4"] - T["fee3"] + .3))   # toward the fee path
        elif t < T["called"] - .2:
            o["cam"] = dict(a="feepush", b="gate", k=prog(t, T["L4"], 1.4))
        elif t < T["L5"] - .15:
            o["cam"] = dict(a="gate", b="wide", k=prog(t, T["called"] - .2, 1.3))
        else:
            o["cam"] = dict(a="wide", b="end", k=prog(t, T["L5"], 3.0)); o["drift"] = .8
        return o

    page = F.Page(film, tl)
    p3 = C.Page3D(page)

    def companies(f, A, a=1.0):
        pa = (A["adobeBase"][0], A["adobeBase"][1] + 26); pf = (A["figmaBase"][0], A["figmaBase"][1] + 26)
        if abs(pa[0] - pf[0]) < 260 and abs(pa[1] - pf[1]) < 60:      # never let the two names collide
            pf = (pf[0], pf[1] + 56)
        if 0 < pa[0] < W:                                   # only label a company that is in frame
            lab(f, "ADOBE", 42, IVORY, pa[0], pa[1], a, track=8)
        if 0 < pf[0] < W:
            lab(f, "FIGMA", 42, IVORY, pf[0], pf[1], a, track=8)

    def frame_at(t):
        o = state(t)
        f = p3.frame(t, "x", mode="deal", **o)
        A = page.p.evaluate("window.ANCH")
        if t >= T["land"] - .2:
            ao = ease_out(prog(t, T["land"] - .2, .35))
            tag(f, "$20B ACQUISITION", "CANCELLED", IVORY, (190, 196, 210), A["deck"][0], A["deck"][1] - 70, ao)
            tag(f, "$1B TERMINATION FEE", "PAID", GOLD, GOLD, A["deck"][0], A["unit"][1] - 150, ao)
        if t < T["L2"]:
            text(f, "Adobe paid $1 billion", "display", fit("Adobe paid $1 billion", "display", 112, 900), IVORY, 88, 230, 1, shadow=DARK)
            text(f, "for a company it never bought.", "emphasis", 66, IVORY, 92, 372, 1, shadow=DARK)
            companies(f, A, ease_out(prog(t, .5, .4)))
            return f
        companies(f, A)
        if t < T["L3"]:
            a = show(t, T["L2"], T["L3"])
            text(f, "15 SEP 2022", "headline", 36, MUTED, 92, 220, a, tracking=8)
            block(f, "Proposed acquisition: about $20 billion", "display", 78, IVORY, 88, 268, a)
            n = 2 * min(10, int(o["build"] * 13 + .999))
            if n > 0:
                text(f, f"{min(n, DATA['total'])} \u00d7 $1B", "display", 96, IVORY, 88, 470, a, shadow=DARK)
            ah = a * ease_out(prog(t, T["dollars"] - .6, .3))
            text(f, "half cash, half stock", "headline", 46, IVORY, 92, 590, ah, shadow=DARK)
        elif t < T["L4"]:
            a = show(t, T["L3"], T["L4"])
            y = block(f, "But the contract included a fee, owed only under specified conditions.", "display", 72, IVORY, 88, 230, a)
            ak = a * ease_out(prog(t, T["fee3"] - .1, .3))
            block(f, "a reverse termination fee, set in the merger agreement", "headline", 40, GOLD, 92, y + 14, ak)
            lab(f, "PROPOSED ACQUISITION", 34, IVORY, A["deck"][0], A["deck"][1] - 150, a)
            lab(f, "CONDITIONAL", 32, GOLD, A["deck"][0], A["unit"][1] - 118, ak)
            lab(f, "TERMINATION FEE", 32, GOLD, A["deck"][0], A["unit"][1] - 78, ak)
        elif t < T["called"] - .05:
            a = show(t, T["L4"], T["called"] - .05)
            y = block(f, "European and UK regulators raised concerns.", "display", 76, IVORY, 88, 230, a)
            al = a * ease_out(prog(t, T["concerns"] - .3, .3))
            text(f, "European Commission: objections, 17 Nov 2023", "headline", 38, AMBER, 92, y + 20, al, shadow=DARK)
            text(f, "UK CMA: provisional findings, 28 Nov 2023", "headline", 38, AMBER, 92, y + 72, al, shadow=DARK)
            text(f, "concerns, not a final ruling", "headline", 38, IVORY, 92, y + 124, al, shadow=DARK)
            lab(f, "EUROPEAN COMMISSION", 34, AMBER, A["gb0"][0], A["gb0"][1] + 40, al, track=2)
            lab(f, "UK CMA", 34, AMBER, A["gb1"][0], A["gb1"][1] + 40, al, track=2)
        elif t < T["L5"] - .15:
            a = show(t, T["called"] - .05, T["L5"] - .15)
            y = block(f, "The companies called off the deal, and the fee came due.", "display", 76, IVORY, 88, 230, a)
            text(f, "mutual termination agreement, 17 Dec 2023", "headline", 38, IVORY, 92, y + 16, a, shadow=DARK)
            text(f, "$1B paid to Figma, 20 Dec 2023 (Adobe 10-K)", "headline", 38, GOLD, 92, y + 66, a * ease_out(prog(t, T["pay0"], .3)), shadow=DARK)
            lab(f, "$1B", 46, GOLD, A["unit"][0], A["unit"][1] - 100, a * ease_out(prog(t, T["pay0"], .3)))
        else:
            a = ease_out(prog(t, T["L5"] - .15, .2))
            y = block(f, "The deal died.", "display", 76, IVORY, 88, 230, a, width=820)
            a2 = ease_out(prog(t, T["survived"] - .5, .3))
            y = block(f, "The payment obligation survived.", "display", 92, GOLD, 84, y + 4, a2, width=900)
            ad = ease_out(prog(t, T["survived"] + .2, .35))
            block(f, "Reverse termination fee: an agreed payment the buyer may owe if specified conditions prevent closing.",
                  "headline", 34, MUTED, 92, y + 18, ad, width=800)
            if CTA[cta]:
                ac = ease_out(prog(t, T["survived"] - .2, .3))
                lines = wrap(CTA[cta], "headline", 46, 810)
                for i, ln in enumerate(lines):
                    text(f, ln, "headline", 46, IVORY, 92, SAFE_B - 6 - (len(lines) - i) * 56, ac, shadow=DARK)
        return f

    events = [(.05, "clink", .5), (T["agreed"], "settle", .5), (T["dollars"] - .2, "clink", .5),
              (T["fee3"], "lock", .8), (T["concerns"] - .2, "type", .5), (T["concerns"] + .1, "glow", .5),
              (T["called"] + .05, "crack", .6), (T["called"] + .3, "dissolve", .8), (T["pay0"] - .3, "lock", .9),
              (T["pay0"], "slide", 1.0), (T["land"], "zero", .9)]
    try:
        if stills:
            for name, t in stills.items():
                cv2.imwrite(str(work / f"v3_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 92])
            return dict(total=total, T={k: round(v, 2) for k, v in T.items()})
        i0, n = int(round((t_from or 0) * FPS)), int(round(total * FPS))
        vid = work / "video.mp4"
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                                "-i", "-", "-c:v", "libx264", "-preset", "medium", "-b:v", "12M", "-maxrate", "14M", "-bufsize", "24M",
                                "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(vid)],
                               stdin=subprocess.PIPE)
        clock = time.time()
        for i in range(i0, n):
            enc.stdin.write(frame_at(i / FPS).tobytes())
            if i % 150 == 0:
                print(f"frame {i}/{n} {time.time() - clock:.0f}s", flush=True)
        enc.stdin.close(); enc.wait()
    finally:
        page.close()
    if t_from:
        pre = work / "prefix.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base, "-t", "%.4f" % (i0 / FPS), "-an", "-c:v", "libx264", "-preset", "medium",
                        "-b:v", "12M", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(pre)], check=True)
        (work / "concat.txt").write_text(f"file '{pre}'\nfile '{vid}'\n")
        joined = work / "video_joined.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(work / "concat.txt"), "-c", "copy", str(joined)], check=True)
        vid = joined
    music = dict(film["music"])
    libj = json.load(open(C.BUILD / "music_library" / "library.json"))
    tr = next(x for x in libj["tracks"] if x["id"] == music["id"])
    music["file"] = str(C.BUILD / "music_library" / "audio" / tr["file"])
    audio = F.mix(work, voice, starts, events, total, music, (T["called"] - .05, T["called"] + .9))   # the interruption
    final = work / f"{film['slug']}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(audio), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-shortest", str(final)], check=True)
    res = F.check(final, work, film, tl)
    credit = re.search(r'"(Music: [^"]+)"', tr.get("note", ""))
    res["music"] = dict(ok=True, detail=credit.group(1) if credit else tr["title"])
    json.dump(res, open(work / "checks.json", "w"), indent=1)
    return dict(final=str(final), total=total, checks={k: (v["ok"], v["detail"][:120]) for k, v in res.items()})


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cta", default="general")
    ap.add_argument("--stills")
    ap.add_argument("--from", dest="t_from", type=float)
    ap.add_argument("--base")
    a = ap.parse_args()
    print(json.dumps(render(a.cta, json.loads(a.stills) if a.stills else None, a.t_from, a.base), indent=1, default=str))
