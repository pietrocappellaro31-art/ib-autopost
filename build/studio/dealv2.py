"""Adobe-Figma V2 (20 Dec 2026): "the deal died, the promise survived". Graphics only, one continuous world (deal.html).

Brief: Pietro's "Adobe-Figma reverse break fee V2" + master prompt v9.6. Distinct visual states:
  proposed consideration = ghost two-lane bridge (cash lane, stock lane; 20 x $1B from DATA)
  conditional ownership  = Figma's keystone, which never leaves Figma
  regulatory review      = amber gates (EC, UK CMA): concerns, not prohibitions
  termination fee        = a separate gold conduit under the bridge, one SOLID $1B unit in a locked clasp
  actual payment         = the clasp opens and the unit travels to Figma (20 Dec 2023)
Every on-screen number comes from DATA. The narration is the primary typography (no competing caption box).

    python3 build/studio/dealv2.py figma2 [--to s] [--stills json] [--opening A|B|C] [--sig A|B] [--from s --base file]
"""
import argparse, json, re, subprocess, sys, time

import cv2

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS

F = C.F
E = C.E
DATA = dict(total=20, cash=10, stock=10, fee=1)          # $ billions, announced approximate consideration
PCT = round(DATA["fee"] / DATA["total"] * 100)            # 5
IVORY, GOLD, MUTED, AMBER = (244, 238, 226), (232, 186, 92), (160, 168, 184), (255, 176, 64)
DARK = "dark"


def wrap(s, role, size, width):
    out, cur = [], ""
    for wd in s.split():
        t = (cur + " " + wd).strip()
        if E.font(role, size).getlength(t) > width and cur:
            out.append(cur); cur = wd
        else:
            cur = t
    return out + [cur]


def block(f, s, role, size, color, x, y, a, width=900, lead=1.18):
    if a <= .003:
        return y
    for i, ln in enumerate(wrap(s, role, size, width)):
        text(f, ln, role, size, color, x, y + i * size * lead, a, shadow=DARK)
    return y + len(wrap(s, role, size, width)) * size * lead


def show(t, a, b, fin=.2, fout=.15):
    """Visible on [a, b): fades in from a, fades out to zero by b. Consecutive beats never overlap."""
    if t < a or t >= b:
        return 0.0
    return ease_out(prog(t, a, fin)) * (1 - prog(t, b - fout, fout))


def render(key, t_to=None, stills=None, tag="", opening=None, sig=None, t_from=None, base=None):
    film = F.FILMS[key]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    tl["data"] = DATA
    json.dump(tl, open(work / "timeline.json", "w"), indent=1)
    L, Wd = tl["lines"], tl["words"]
    has = lambda k, wd: any(x["n"] == wd for x in Wd[k])
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    last = "L7" if "L7" in L else "L6"
    # ---- key times
    T = dict(
        flash=L["L2"]["a"] - .05,
        build0=w("L2", "agreed"), build1=w("L2", "dollars", end=True), half=(w("L2", "half") if has("L2", "half") else w("L2", "dollars", end=True)),
        sep=L["L3"]["a"] - .05, iff=w("L3", "if"), owe=w("L3", "owe"),
        reg=L["L4"]["a"] - .05, concern=w("L4", "concerns"), walk=w("L4", "walked"),
        died=L["L5"]["a"] - .05, promise=w("L5", "promise"), paid=w("L5", "paid"),
        principle=L["L6"]["a"] - .05, cta=L["L7"]["a"] - .05 if "L7" in L else 1e9)
    T["adobe5"] = w("L5", "adobe")

    def state(t):
        o = dict(build=0, retract=0, gates=0, concern=0, open=0, lit=0, travel=0)
        if t < T["flash"]:                                     # cold open: the payment, with no bridge at all
            o.update(open=1, lit=1, travel=1)
            o["cam"] = dict(a="landed", b="open", k=prog(t, .6, 3.0))
            o["drift"] = 1
            return o
        o["build"] = prog(t, T["build0"], max(1.2, T["build1"] - T["build0"]))
        o["lit"] = .15 + .2 * prog(t, T["sep"], .6)
        if t >= T["sep"]:
            o["agate"] = prog(t, T["iff"] - .2, .6); o["wire"] = prog(t, T["iff"] + .2, 1.0)
        if t >= T["owe"]:
            o["lit"] = .35 + .25 * (1 - prog(t, T["owe"], .8))             # a pulse on "owe": the promise is set
        if t >= T["reg"]:
            o["gates"] = prog(t, T["reg"] + .1, .9)
            o["concern"] = prog(t, T["concern"] - .1, .7)
        if t >= T["died"]:
            o["agate"] = 1; o["wire"] = 1; o["snap"] = prog(t, T["promise"] - .15, .1)
            o["retract"] = prog(t, T["died"] + .05, 1.0)
            o["gates"] = 1 - prog(t, T["died"] + .9, .5)
            o["concern"] = o["gates"]
            o["open"] = prog(t, T["promise"] - .05, .5)
            o["lit"] = .3 + .7 * prog(t, T["promise"], .4)
            o["travel"] = prog(t, T["adobe5"] - .3, 1.5)
        # the camera: each move is motivated by the story
        if t < T["sep"]:
            o["cam"] = dict(a="wide", b="bridge", k=prog(t, T["build1"] - .6, max(.8, T["sep"] - T["build1"] + .6)))
        elif t < T["reg"]:
            o["cam"] = dict(a="bridge", b="conduit", k=prog(t, T["sep"], 1.4)) if t < T["iff"] else \
                dict(a="conduit", b="agate", k=prog(t, T["iff"], 1.6))   # along the wire to the approval gate
        elif t < T["died"]:
            o["cam"] = dict(a="agate", b="gate", k=prog(t, T["reg"], 1.3)) if t < T["walk"] - .4 else \
                dict(a="gate", b="wide", k=prog(t, T["walk"] - .4, 1.2))
        elif t < T["promise"] - .1:
            o["cam"] = dict(a="wide", b="wide", k=0)
        elif t < T["principle"]:
            o["cam"] = dict(a="follow", b="follow", k=0) if t < T["adobe5"] else dict(a="follow", b="final", k=prog(t, T["adobe5"] + .2, 1.9))
        else:
            o["cam"] = dict(a="final", b="wide", k=prog(t, T["principle"], 7.0))   # a slow pull-back keeps the end alive
            o["drift"] = 1.2
        return o

    # ---- opening tests and signature tests (video only)
    def state_test(t):
        if opening == "A":                                     # refined payment unit, macro
            return dict(open=1, lit=1, travel=ease_io(prog(t, .2, 3.0)) * .34, cam=dict(a="macro", b="follow", k=prog(t, .2, 3.0)))
        if opening == "C" or sig == "B":                       # the contract separates
            span = 3.2 if opening == "C" else 6.0
            return dict(mode="contract", split=prog(t, .3, span * .35), feeTravel=prog(t, .3 + span * .3, span * .55),
                        cam=dict(a="contract", b="contract", k=0), drift=1)
        if sig == "A":                                         # the bridge mechanism, uninterrupted
            return dict(build=1, gates=min(prog(t, .2, .8), 1 - prog(t, 2.6, .5)), concern=prog(t, .8, .6) * (1 - prog(t, 2.6, .5)),
                        retract=prog(t, 1.8, 1.2), open=prog(t, 3.1, .5), lit=.3 + .7 * prog(t, 3.1, .4), travel=prog(t, 3.6, 1.8),
                        cam=dict(a="wide", b="final", k=prog(t, 3.4, 2.4)))
        return state(t)

    page = F.Page(film, tl)
    p3 = C.Page3D(page)

    def anchors():
        return page.p.evaluate("window.ANCH")

    def frame_at(t):
        o = state_test(t) if (opening or sig) else state(t)
        mode = o.pop("mode", "deal")
        f = p3.frame(t, "x", mode=mode, **o)
        A = anchors()
        if opening or sig:
            if opening:
                text(f, "Adobe paid $1 billion", "display", fit("Adobe paid $1 billion", "display", 112, 900), IVORY, 88, 230, 1, shadow=DARK)
                text(f, "for a company it never bought.", "emphasis", 66, IVORY, 92, 372, 1, shadow=DARK)
                lab = dict(A="A: the payment unit, refined", B="B: two companies, a payment with no bridge", C="C: the agreement separates")[opening]
            else:
                lab = dict(A="Signature A: bridge retracts, the conduit pays", B="Signature B: the agreement splits, the fee plate pays")[sig]
            text(f, "TEST  " + lab, "headline", 30, AMBER, 92, 1800, 1, tracking=2, shadow=DARK)
            return f
        # ---- primary typography: the narration line, one beat at a time
        if t < T["flash"]:
            text(f, "Adobe paid $1 billion", "display", fit("Adobe paid $1 billion", "display", 112, 900), IVORY, 88, 230, 1, shadow=DARK)
            text(f, "for a company it never bought.", "emphasis", 66, IVORY, 92, 372, 1, shadow=DARK)
            text(f, "FIGMA", "headline", 44, IVORY, min(max(A["figmaBase"][0], 150), 930), A["figmaBase"][1] + 24, 1, anchor="c", tracking=8, shadow=DARK)
            text(f, "paid by Adobe", "headline", 38, GOLD, A["unit"][0], A["unit"][1] + 70, ease_out(prog(t, .5, .4)), anchor="c", tracking=2, shadow=DARK)
        elif t < T["sep"]:
            a = show(t, T["flash"], T["sep"])
            text(f, "15 SEP 2022", "headline", 34, MUTED, 92, 220, a, tracking=8)
            block(f, f"Proposed acquisition: about ${DATA['total']} billion", "display", 74, IVORY, 88, 268, a)
            ah = a * ease_out(prog(t, T["half"] - .3, .3))
            block(f, f"half cash, half stock: proposed, not paid", "emphasis", 60, IVORY, 92, 460, ah)
            for nm, k, col in (("CASH LANE", "cash", GOLD), ("STOCK LANE", "stock", (140, 180, 255))):
                text(f, nm, "headline", 32, col, A[k][0] + 10, A[k][1] - 18, ah, tracking=4, shadow=DARK)
            for nm, k in (("ADOBE", "adobeBase"), ("FIGMA", "figmaBase")):
                text(f, nm, "headline", 38, IVORY, A[k][0], A[k][1] + 24, a * (1 - prog(t, T["half"], .5)), anchor="c", tracking=8, shadow=DARK)
        elif t < T["reg"]:
            a1 = show(t, T["sep"], T["iff"])
            block(f, "But the contract held a separate promise.", "display", 78, IVORY, 88, 240, a1)
            a2 = show(t, T["iff"], T["reg"])
            y = block(f, "If antitrust approval failed,", "emphasis", 70, IVORY, 92, 240, a2)
            ao = a2 * ease_out(prog(t, T["owe"] - .05, .3))
            y = block(f, f"Adobe would owe Figma ${DATA['fee']} billion.", "display", 84, GOLD, 88, y + 10, ao)
            block(f, "a reverse termination fee, set in the merger agreement", "headline", 40, IVORY, 92, y + 14, ao)
            aw = a2 * ease_out(prog(t, T["iff"] + .4, .3))
            text(f, "THE CONDITION: ANTITRUST APPROVAL", "headline", 40, AMBER, 92, 1610, aw, tracking=2, shadow=DARK)
            text(f, "THE FEE: $1B, LOCKED TO IT", "headline", 40, GOLD, 92, 1668, aw * ease_out(prog(t, T["iff"] + 1.2, .3)), tracking=2, shadow=DARK)
        elif t < T["died"]:
            a1 = show(t, T["reg"], T["walk"] - .05)
            yb = block(f, "Europe and the UK raised competition concerns.", "display", 74, IVORY, 88, 230, a1) if a1 > .003 else 500
            ac = a1 * ease_out(prog(t, T["concern"] - .1, .3))
            for i, (nm, dt) in enumerate((("EUROPEAN COMMISSION", "objections, 17 Nov 2023"), ("UK CMA", "provisional findings, 28 Nov 2023"))):
                text(f, nm, "headline", 36, AMBER, 92, yb + 24 + i * 96, ac, tracking=3, shadow=DARK)
                text(f, dt, "regular", 34, IVORY, 92, yb + 66 + i * 96, ac, shadow=DARK)
            a2 = show(t, T["walk"] - .05, T["died"])
            y = block(f, "The companies walked away.", "display", 84, IVORY, 88, 240, a2)
            text(f, "mutual termination agreement, 17 Dec 2023", "headline", 36, MUTED, 92, y + 16, a2, shadow=DARK)
        elif t < T["principle"]:
            a1 = show(t, T["died"], T["promise"] - .05)
            block(f, "The deal died.", "display", 120, IVORY, 84, 250, a1)
            a2 = show(t, T["promise"] - .05, T["adobe5"])
            block(f, "The promise survived.", "display", 110, GOLD, 84, 250, a2)
            a3 = show(t, T["adobe5"], T["principle"])
            y = block(f, "Adobe paid $1 billion.", "display", fit("Adobe paid $1 billion.", "display", 100, 900), GOLD, 84, 240, a3, width=960)
            text(f, "paid 20 Dec 2023 \u00b7 Adobe 10-K, fiscal 2023", "headline", 40, IVORY, 92, y + 10, a3, tracking=1, shadow=DARK)
            ap = a3 * ease_out(prog(t, T["adobe5"] + .9, .3))
            y2 = block(f, f"{PCT}% of the price. 0% of the company.", "display", 76, IVORY, 88, y + 80, ap)
            text(f, f"${DATA['fee']}B fee \u00f7 about ${DATA['total']}B announced", "headline", 36, MUTED, 92, y2 + 6, ap, shadow=DARK)
        else:
            a = ease_out(prog(t, T["principle"], .3))
            y = block(f, "Even when a deal dies, its obligations can survive.", "display", 84, IVORY, 88, 220, a)
            ad = a * ease_out(prog(t, T["principle"] + 1.0, .4))
            block(f, "Reverse break fee: the buyer pays if the deal fails under agreed conditions.", "headline", 42, GOLD, 92, y + 24, ad)
            ak = a * ease_out(prog(t, T["principle"] + .8, .4))
            text(f, "Figma's ownership never moved", "headline", 34, IVORY, min(A["key"][0], 760), A["key"][1] - 74, ak, anchor="c", tracking=1, shadow=DARK)
            if T["cta"] < 1e8:
                ac = ease_out(prog(t, T["cta"], .3))
                for i, ln in enumerate(wrap(film["cta_text"], "headline", 50, 880)):
                    text(f, ln, "headline", 50, IVORY, 92, 1560 + i * 62, ac, shadow=DARK)
                text(f, "@investmentbankinginterviews", "headline", 30, MUTED, 92, 1560 + len(wrap(film["cta_text"], "headline", 50, 880)) * 62 + 14, ac, tracking=2)
            else:
                text(f, "@investmentbankinginterviews", "headline", 30, MUTED, 92, 1640, a, tracking=2)
        return f

    events = [(.25, "slide", .7), (T["flash"], "dissolve", .35), (T["build0"] + .1, "settle", .5), (T["build1"], "clink", .5),
              (T["iff"] + .2, "type", .4), (T["owe"], "lock", .8), (T["concern"], "glow", .6), (T["walk"], "type", .4),
              (T["died"] + .05, "crack", .7), (T["died"] + .35, "dissolve", .7), (T["promise"] - .15, "shard", .8), (T["promise"], "lock", .9), (T["adobe5"] + .05, "slide", .9),
              (T["adobe5"] + 1.7, "zero", .8)]
    try:
        if stills:
            for name, t in stills.items():
                cv2.imwrite(str(work / f"v2_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 92])
            return dict(total=total, T={k: round(v, 2) for k, v in T.items()})
        t0 = t_from or 0.0
        t1 = min(t_to or total, total)
        vid = work / f"video{tag}.mp4"
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                                "-i", "-", "-c:v", "libx264", "-preset", "medium", "-b:v", "12M", "-maxrate", "14M", "-bufsize", "24M",
                                "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(vid)],
                               stdin=subprocess.PIPE)
        clock = time.time()
        i0, n = int(round(t0 * FPS)), int(round(t1 * FPS))
        for i in range(i0, n):
            enc.stdin.write(frame_at(i / FPS).tobytes())
            if i % 150 == 0:
                print(f"frame {i}/{n} {time.time() - clock:.0f}s", flush=True)
        enc.stdin.close(); enc.wait()
    finally:
        page.close()
    if opening or sig or t_to:
        return dict(video=str(vid))
    if t_from:                                                 # a CTA variant: reuse the identical prefix frames
        pre = work / f"prefix{tag}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base, "-t", "%.4f" % (i0 / FPS), "-an", "-c:v", "libx264", "-preset", "medium",
                        "-b:v", "12M", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(pre)], check=True)
        lst = work / f"concat{tag}.txt"
        lst.write_text(f"file '{pre}'\nfile '{vid}'\n")
        joined = work / f"video{tag}_joined.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(joined)], check=True)
        vid = joined
    music = dict(film["music"])
    libj = json.load(open(C.BUILD / "music_library" / "library.json"))
    tr = next(x for x in libj["tracks"] if x["id"] == music["id"])
    music["file"] = str(C.BUILD / "music_library" / "audio" / tr["file"])
    audio = F.mix(work, voice, starts, events, total, music, (T["died"] - .1, T["promise"] - .05))   # the interruption
    final = work / f"{film['slug']}{tag}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(audio), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-shortest", str(final)], check=True)
    res = F.check(final, work, film, tl)
    credit = re.search(r'"(Music: [^"]+)"', tr.get("note", ""))
    res["music"] = dict(ok=True, detail=credit.group(1) if credit else tr["title"])
    json.dump(res, open(work / f"checks{tag}.json", "w"), indent=1)
    return dict(final=str(final), total=total, checks={k: (v["ok"], v["detail"][:160]) for k, v in res.items()})


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("film")
    ap.add_argument("--to", type=float)
    ap.add_argument("--from", dest="t_from", type=float)
    ap.add_argument("--base")
    ap.add_argument("--stills")
    ap.add_argument("--tag", default="")
    ap.add_argument("--opening")
    ap.add_argument("--sig")
    a = ap.parse_args()
    print(json.dumps(render(a.film, a.to, json.loads(a.stills) if a.stills else None, a.tag, a.opening, a.sig, a.t_from, a.base),
                     indent=1, default=str))
