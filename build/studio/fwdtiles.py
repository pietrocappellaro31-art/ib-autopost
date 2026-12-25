"""Forward vs trailing multiples (25 Dec 2026, slot B, built 24 Dec 21:49 ET run; Gazette constitution v1.0; pillar A,
investment banking: trading comps; the complement to slot A's LTM window).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. Forward (NTM) vs trailing (LTM) EV / EBITDA for a fast grower: EV $1.2B, LTM $100M = 12.0x, NTM forecast $150M =
   8.0x; a slower peer at EV $1.0B, $100M / $105M = 10.0x / 9.5x; mixing bases (our 8.0x forward vs its 10.0x
   trailing) makes us look cheap; on one basis we are pricier trailing (12.0 vs 10.0) and cheaper forward (8.0 vs 9.5).
   Binary opening (higher or lower?). Picks up slot A's "same twelve months" rule from the other side. 48.
2. Adjusted EBITDA and one-off add-backs: strong, but the 4 Dec Reel covered a one-off gain. 41.
3. Treasury stock method: used 9 Nov (within 60 days). 35.
4. PEG ratio: weaker interview relevance for IB. 36.
5. EV / revenue for loss-makers: used 11 Dec. 33.
Picked 1. Share reason: a friend spreading comps learns to label every multiple LTM or NTM, with one picture they can
redraw (how many EBITDAs fit inside the EV).
Creative distance: no bars over a calendar, no window, no column, no glass, no ruler, no ring: the multiple as a COUNT
of EBITDA tiles laid end to end along an EV track (12 thin tiles vs 8 wide tiles), then a 2 x 2 board of four tracks
where coral and gold brackets pair the rows.

MODEL (hypothetical; locked): ours EV 1,200, LTM 100 (12.0x), NTM 150 (8.0x); peer EV 1,000, LTM 100 (10.0x),
NTM 105 (9.52x, shown 9.5x: nine whole tiles and a 0.52 tile). NTM is a forecast, labelled so. Tiles and counters
come from one table; a counter shows only landed tiles; a multiple commits when its last tile lands.

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; essential text 50 px or more (footnotes 46).
No real images.

    python3 build/studio/fwdtiles.py [--stills '{"name": t}']
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY, INKD = (246, 242, 234), (186, 184, 204), (26, 22, 34)
BG0, BG1 = (40, 22, 50), (14, 8, 22)               # plum: distinct from slot A's navy and forest covers
TRAIL, TRAIL_D = (150, 186, 236), (96, 130, 196)   # trailing tiles: cool blue
FWD, FWD_D = (255, 200, 96), (222, 152, 56)        # forward tiles: gold
PEER, PEER_D = (126, 222, 190), (70, 168, 140)     # peer tiles: mint
CORAL, MINT, GOLD = (255, 116, 104), (126, 226, 190), (255, 200, 96)

OURS = dict(ev=1200, ltm=100, ntm=150)
PEERS = dict(ev=1000, ltm=100, ntm=105)
M = {p + b: d["ev"] / d[b] for p, d in (("o", OURS), ("p", PEERS)) for b in ("ltm", "ntm")}
assert f"{M['oltm']:.1f}" == "12.0" and f"{M['ontm']:.1f}" == "8.0" and f"{M['pltm']:.1f}" == "10.0" and f"{M['pntm']:.1f}" == "9.5"

X, TW = 124, 736


def eio(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, k):
    return a + (b - a) * k


def mixc(a, b, k):
    return tuple(int(lerp(a[i], b[i], k)) for i in range(3))


def rrect(c, x0, y0, x1, y1, r):
    r = max(0, min(r, (x1 - x0) / 2, (y1 - y0) / 2))
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def background():
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_line_width(1)
    for k in range(0, W, 30):                                          # faint vertical hairlines: a measuring track
        c.move_to(k, 0); c.line_to(k, H); c.set_source_rgba(1, 1, 1, .022); c.stroke()
    g = cairo.RadialGradient(490, 1000, 40, 490, 1000, 760)
    g.add_color_stop_rgba(0, *rgba((120, 70, 150), .22)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    return over(np.zeros((H, W, 3), np.uint8), s)


def tw_(s, role, size):
    return C.E.font(role, size).getlength(s)


def track(c, x0, y, h, ev, unit, landed, colr, cold, alpha, scale, slot_alpha=1.0):
    """an EV track (outline) with EBITDA tiles laid end to end; landed = list of (fraction of tile width, drop 0..1)"""
    rrect(c, x0 - 6, y - 6, x0 + ev * scale + 6, y + h + 6, 14)
    c.set_source_rgba(*rgba(IVORY, .07 * alpha * slot_alpha)); c.fill_preserve()
    c.set_source_rgba(*rgba(IVORY, .55 * alpha * slot_alpha)); c.set_line_width(3); c.stroke()
    for i, (frac, d) in enumerate(landed):
        if d <= 0:
            continue
        tx = x0 + i * unit * scale
        wpx = unit * scale * frac - 4
        yy = y - 70 * (1 - ease_out(d))
        gr = cairo.LinearGradient(0, yy, 0, yy + h)
        gr.add_color_stop_rgba(0, *rgba(colr, alpha * min(1, d * 2))); gr.add_color_stop_rgba(1, *rgba(cold, alpha * min(1, d * 2)))
        rrect(c, tx + 2, yy, tx + 2 + max(2, wpx), yy + h, 8); c.set_source(gr); c.fill()


def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["fwdtiles"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    T = {}
    T["higher"] = w("L1", "higher"); T["lower1"] = w("L1", "lower"); T["g50"] = w("L1", "growing")
    T["ev"] = w("L2", "billion"); T["ltm"] = w("L2", "hundred"); T["fit12"] = w("L2", "twelve", 0) - .3
    T["fc"] = w("L3", "forecast"); T["n150"] = w("L3", "fifty"); T["only"] = w("L3", "only"); T["eight"] = w("L3", "eight")
    T["lower"] = w("L3", "lower")
    T["l4"] = L["L4"]["a"]
    T["peer"] = L["L5"]["a"]; T["p100"] = w("L5", "ten"); T["p105"] = w("L5", "nine")
    T["mix8"] = w("L6", "eight", 0); T["mix10"] = w("L6", "ten", 0); T["cheap"] = w("L6", "cheap")
    T["match"] = w("L6", "same"); T["tr"] = w("L6", "twelve"); T["fw"] = w("L6", "eight", 1)
    T["l7"] = L["L7"]["a"]; T["pricier"] = w("L7", "pricier"); T["cheaper"] = w("L7", "cheaper"); T["gap"] = w("L7", "because"); T["cta"] = L["L8"]["a"] - .15; T["like"] = T["cta"] + .1
    BG = background()

    # ---------------- scene 1 timings: tile i of each track lands at a time
    S1 = .6                                                             # px per $1M (EV $1.2B = 720 px)
    o_ltm = [T["ltm"] - .2 + (T["fit12"] + .3 - T["ltm"]) * i / 11 for i in range(12)]   # round 9: the twelve land on "over a hundred million: twelve fit"                          # the hook lays the twelve through the question
    o_ntm = [T["fc"] - .1] + [T["fc"] + .25 + .16 * i for i in range(1, 8)]   # tiles land from "forecast"

    def landed(times, t, last_frac=1.0):
        out = []
        for i, t0 in enumerate(times):
            out.append((last_frac if i == len(times) - 1 else 1.0, prog(t, t0, .28)))
        return out

    def ncount(times, t):
        return sum(1 for t0 in times if t >= t0 + .2)

    def scene1(img, t, alpha):
        Y1, Y2, HT = 930, 1220, 120
        s, c = surface()
        track(c, X, Y1, HT, OURS["ev"], OURS["ltm"], landed(o_ltm, t), TRAIL, TRAIL_D, alpha, S1)
        k2 = ease_out(prog(t, L["L3"]["a"] - .5, .3))
        track(c, X, Y2, HT, OURS["ev"], OURS["ntm"], landed(o_ntm, t), FWD, FWD_D, alpha, S1, slot_alpha=k2)
        # EV bracket over both tracks
        kb = ease_out(prog(t, .05, .3)) * alpha
        c.move_to(X, 836); c.line_to(X, 812); c.line_to(X + 720, 812); c.line_to(X + 720, 836)
        c.set_source_rgba(*rgba(IVORY, .8 * kb)); c.set_line_width(4); c.stroke()
        # the newest tile under the narration word glows
        for tt, (i, y0, u, col) in ((T["ltm"], (0, Y1, OURS["ltm"], TRAIL)), (T["n150"], (0, Y2, OURS["ntm"], FWD))):
            if tt - .1 <= t < tt + 1.2:
                g = math.sin(math.pi * prog(t, tt - .1, 1.3))
                rrect(c, X - 4, y0 - 10, X + u * S1 + 8, y0 + HT + 10, 12)
                c.set_source_rgba(*rgba(IVORY, .95 * g * alpha)); c.set_line_width(5); c.stroke()
        if T["ev"] - .1 <= t < T["ev"] + 1.0:                           # the EV track outline sweeps on its word
            g = math.sin(math.pi * prog(t, T["ev"] - .1, 1.1))
            sw = eio(prog(t, T["ev"] - .1, .6))
            for y0 in (Y1,):
                rrect(c, X - 8, y0 - 10, X + 8 + 720 * sw, y0 + HT + 10, 16)
                c.set_source_rgba(*rgba(IVORY, .9 * g * alpha)); c.set_line_width(5); c.stroke()
        if False:                                                       # round 8: the count shimmer is cut                    # "twelve of them fit": a light counts the tiles
            u = prog(t, T["fit12"] - .05, 1.0)
            i = min(11, int(u * 12))
            g = 1 - prog(t, T["fit12"] + 1.0, .4)
            for j in range(i + 1):
                rrect(c, X + j * 60 + 2, Y1, X + j * 60 + 58, Y1 + HT, 8)
                c.set_source_rgba(1, 1, 1, .35 * g * alpha); c.fill()
        img[:] = over(img, s)
        kp = 1 + .12 * math.sin(math.pi * prog(t, T["ev"] - .1, .6))
        text(img, "EV $1.2B", "display", int(60 * kp), IVORY, X + 360, 740 - int(30 * (kp - 1)), kb, anchor="c", shadow="dark")
        # track labels and counters (counters show only landed tiles)
        text(img, "TRAILING (LTM) EBITDA", "headline", 50, TRAIL, X, Y1 - 70, alpha * kb, shadow="dark")
        n1 = ncount(o_ltm, t)
        if n1:
            lab = f"{n1} of $100M" + (" fit: 12.0x" if n1 == 12 else "")
            text(img, lab, "display", 60, IVORY, X, Y1 + HT + 14, alpha, shadow="dark")
        text(img, "FORWARD (NTM): FORECAST", "headline", min(50, fit("FORWARD (NTM): FORECAST", "headline", 50, TW)), FWD, X, Y2 - 70, alpha * k2, shadow="dark")
        n2 = ncount(o_ntm, t)
        if n2:
            lab = f"{n2} of $150M" + (" fit: 8.0x" if n2 == 8 else "")
            text(img, lab, "display", 60, GOLD, X, Y2 + HT + 14, alpha, shadow="dark")

    def header1(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW))
        if t < L["L2"]["a"] - .1:
            a = 1 - prog(t, L["L2"]["a"] - .3, .2)
            text(img, "HYPOTHETICAL COMPS", "headline", 50, MINT, X, 244, a, shadow="dark")
            text(img, "12.0x trailing,", "display", 96, IVORY, X, 296, a, shadow="dark")
            text(img, "EBITDA growing 50%.", "display", FF("EBITDA growing 50%.", 64), MINT, X, 404, a, shadow="dark")
            text(img, "Forward multiple?", "display", FF("Forward multiple?", 76), GOLD, X, 476, a, shadow="dark")
        elif t < L["L3"]["a"] - .1:
            a = ease_out(prog(t, L["L2"]["a"] - .1, .2)) * (1 - prog(t, L["L3"]["a"] - .3, .2))
            text(img, "EV / EBITDA =", "display", 96, IVORY, X, 250, a, shadow="dark")
            text(img, "how many fit?", "display", 96, GOLD, X, 362, a, shadow="dark")
        elif t < T["l4"] - .1:
            a = ease_out(prog(t, L["L3"]["a"] - .1, .2)) * (1 - prog(t, T["l4"] - .3, .2))
            text(img, "Forward = next", "display", 96, IVORY, X, 250, a, shadow="dark")
            text(img, "twelve months.", "display", FF("twelve months.", 96), GOLD, X, 362, a, shadow="dark")
            text(img, "+50% EBITDA growth", "headline", 56, IVORY, X, 470, a * ease_out(prog(t, T["n150"] + .2, .25)), shadow="dark")
        else:
            a = ease_out(prog(t, T["l4"] - .1, .2)) * (1 - prog(t, T["peer"] - .4, .2))
            text(img, "Same price,", "display", 96, IVORY, X, 250, a, shadow="dark")
            text(img, "lower multiple.", "display", FF("lower multiple.", 96), GOLD, X, 362, a, shadow="dark")
        # the two answer pills: open during the hook, closed when "Lower" lands
        end = T["peer"] - .4
        if t < end + .2:
            a = (1 - prog(t, end, .2))
            res = t >= T["lower"]
            for i, lab in enumerate(("HIGHER", "LOWER")):
                x0, y0 = 124 + i * 366, 576
                kk = T["higher"] if i == 0 else T["lower1"]
                pul = .25 + .75 * math.sin(math.pi * min(1, prog(t, kk - .1, .8))) if t < L["L2"]["a"] else .25
                pin = ease_out(prog(t, .05 + .12 * i, .3))
                sub, cc = surface()
                rrect(cc, x0, y0, x0 + 350, y0 + 120, 34)
                fill = mixc((60, 40, 84), (120, 86, 150), pul)
                if res:
                    fill = GOLD if i == 1 else (50, 40, 60)
                cc.set_source_rgba(*rgba(fill, .96 * a * pin)); cc.fill_preserve()
                cc.set_source_rgba(*rgba(IVORY if (not res or i == 1) else GREY, .8 * a * pin)); cc.set_line_width(3); cc.stroke()
                if res and i == 0:
                    sx = ease_out(prog(t, T["lower"], .25))
                    cc.move_to(x0 + 26, y0 + 60); cc.line_to(x0 + 26 + 298 * sx, y0 + 60); cc.set_source_rgba(*rgba(CORAL, a)); cc.set_line_width(7); cc.stroke()
                img[:] = over(img, sub)
                colr = INKD if (res and i == 1) else (GREY if res else IVORY)
                text(img, lab, "display", 76, colr, x0 + 175, y0 + 16, a * pin, anchor="c")

    # ---------------- scene 2: the 2 x 2 board. Every tile here is ONE year of that row's EBITDA drawn at one width,
    # so a row's length is its multiple (12.0x is the longest, 8.0x the shortest); the EV sits in the row label.
    TU = 44                                                             # px per 1.0x: 12.0x = 600 px (x 124 .. 724)
    ROWS = [("OURS, LTM: $1.2B / $100M", "o", "ltm", TRAIL, TRAIL_D, 540, "oltm"), ("PEER, LTM: $1.0B / $100M", "p", "ltm", PEER, PEER_D, 745, "pltm"),
            ("OURS, NTM: $1.2B / $150M", "o", "ntm", FWD, FWD_D, 960, "ontm"), ("PEER, NTM: $1.0B / $105M", "p", "ntm", PEER, PEER_D, 1165, "pntm")]
    p_ltm = [T["p100"] - .1 + .08 * i for i in range(10)]
    p_ntm = [T["p105"] - .1 + .08 * i for i in range(10)]
    pfrac = PEERS["ev"] / PEERS["ntm"] - 9                               # 0.524 of the last tile

    def row(c, y, n, lst, colr, cold, alpha):
        for i, (frac, d) in enumerate(lst):
            if d <= 0:
                continue
            yy = y - 60 * (1 - ease_out(d))
            wpx = TU * frac - 4
            gr = cairo.LinearGradient(0, yy, 0, yy + 92)
            gr.add_color_stop_rgba(0, *rgba(colr, alpha * min(1, d * 2))); gr.add_color_stop_rgba(1, *rgba(cold, alpha * min(1, d * 2)))
            rrect(c, X + i * TU + 2, yy, X + i * TU + 2 + max(2, wpx), yy + 92, 8); c.set_source(gr); c.fill()

    def scene2(img, t):
        if t < T["peer"] - .2:
            return
        k = ease_out(prog(t, T["peer"] - .2, .35))
        s, c = surface()
        times = {"oltm": [T["peer"] - 1] * 12, "ontm": [T["peer"] - 1] * 8, "pltm": p_ltm, "pntm": p_ntm}
        sw = eio(prog(t, T["match"] - .05, .7))
        def ry(key, y):
            return {"pltm": lerp(960, 745, sw), "ontm": lerp(745, 960, sw)}.get(key, y)
        for lab, who, b, colr, cold, y, key in ROWS:
            lf = pfrac if key == "pntm" else 1.0
            row(c, ry(key, y) + 78, None, landed(times[key], t, lf), colr, cold, k)
        # a faint 1x scale under the board
        def box(y0, y1, colr, a_):
            rrect(c, X - 16, y0 - 12, 852, y1 + 12, 22); c.set_source_rgba(*rgba(colr, .95 * a_)); c.set_line_width(6); c.stroke()
        km = 1 - prog(t, T["match"] - .1, .25)
        for y, t0 in ((745, T["mix8"]), (960, T["mix10"])):
            kk = ease_out(prog(t, t0 - .1, .25)) * km
            if kk > 0:
                box(y, y + 170, CORAL, k * kk)
        kt = ease_out(prog(t, T["tr"] - .1, .25))
        kf = ease_out(prog(t, T["fw"] - .1, .25))
        for key, i0, i1, colr, t0 in (("oltm", 10, 12, CORAL, T["pricier"]), ("pntm", 8, 9.52, MINT, T["cheaper"])):
            kk = ease_out(prog(t, t0 - .1, .3)) * (1 - prog(t, T["cta"] - .2, .3))
            if kk > 0:
                yy = ry(key, {"oltm": 540, "pntm": 1165}[key]) + 78
                rrect(c, X + i0 * TU - 2, yy - 8, X + i1 * TU + 6, yy + 100, 12)
                c.set_source_rgba(*rgba(colr, .25 * k * kk)); c.fill_preserve()
                c.set_source_rgba(*rgba(colr, k * kk)); c.set_line_width(6); c.stroke()
        img_chips = []
        for key, i0, i1, colr, t0, lab in (("oltm", 10, 12, CORAL, T["pricier"], "+2.0x"), ("pntm", 8, 9.52, MINT, T["cheaper"], "-1.5x")):
            kk = ease_out(prog(t, t0 + .1, .3)) * (1 - prog(t, T["cta"] - .2, .3))
            if kk > 0:
                img_chips.append((lab, colr, X + (i0 + i1) / 2 * TU, ry(key, {"oltm": 540, "pntm": 1165}[key]) + 78 - 4 - 20 * kk, kk))
        pu = 1 - .45 * (.5 - .5 * math.cos(2 * math.pi * max(0, t - T["cta"]) / 1.2)) if t >= T["cta"] else 1
        if kt > 0:
            box(540, 745 + 170, GOLD, k * kt * pu)
        if kf > 0:
            box(960, 1165 + 170, GOLD, k * kf * (1.45 - pu if t >= T["cta"] else 1))
        img[:] = over(img, s)
        mv = math.sin(math.pi * sw)                                     # labels of the two moving rows fade while they swap
        for lab, who, b, colr, cold, y, key in ROWS:
            y = ry(key, y)
            if key in ("pltm", "ontm"):
                k_save = k; k = k * (1 - mv)
            else:
                k_save = k
            text(img, lab, "headline", min(50, fit(lab, "headline", 50, TW)), colr, X, y, k, shadow="dark")
            if b == "ntm":
                g = "+50%" if who == "o" else "+5%"
                ga = 1 if who == "o" else ease_out(prog(t, T["p105"] + .8, .25))
                gp = 1 + .15 * math.sin(math.pi * prog(t, T["gap"] - .1, .7))
                gx = X + TU * (8 if who == "o" else 9.52) + 18
                text(img, g, "headline", int(50 * gp), colr, gx, y + 94 - 6 * (gp - 1) * 10, k * ga, shadow="dark")
            tm = times[key]
            if t >= tm[-1] + .2:
                text(img, f"{M[key]:.1f}x", "display", 64, IVORY, 840, y + 86, k * ease_out(prog(t, tm[-1] + .2, .2)), anchor="r", shadow="dark")
            k = k_save
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW))
        HF = lambda s_, sz: min(sz, fit(s_, "headline", sz, TW))
        if t < T["mix8"] - .15:
            a = k * (1 - prog(t, T["mix8"] - .35, .2))
            text(img, "A slower peer.", "display", 96, IVORY, X, 250, a, shadow="dark")
            text(img, "1 tile = 1x that row's EBITDA", "headline", HF("1 tile = 1x that row's EBITDA", 56), MINT, X, 372, a, shadow="dark")
        elif t < T["match"] - .15:
            a = k * ease_out(prog(t, T["mix8"] - .15, .2)) * (1 - prog(t, T["match"] - .35, .2))
            text(img, "Mixed bases:", "display", 96, CORAL, X, 250, a, shadow="dark")
            text(img, "8.0x vs 10.0x?", "display", FF("8.0x vs 10.0x?", 96), IVORY, X, 362, a * ease_out(prog(t, T["mix10"], .2)), shadow="dark")
        elif t >= T["cta"]:
            a = ease_out(prog(t, T["cta"], .25))
            sz = FF("Send this to a friend", 76)
            text(img, "Send this to a friend", "display", sz, IVORY, X, 250, a, shadow="dark")
            text(img, "with a superday", "display", sz, GOLD, X, 250 + sz + 8, a, shadow="dark")
            text(img, "coming up.", "display", sz, GOLD, X, 250 + 2 * (sz + 8), a, shadow="dark")
        elif t >= T["l7"] - .15:
            a = ease_out(prog(t, T["l7"] - .15, .2)) * (1 - prog(t, T["cta"] - .2, .2))
            text(img, "Pricier on LTM,", "display", 90, IVORY, X, 250, a, shadow="dark")
            text(img, "cheaper on NTM:", "display", FF("cheaper on NTM:", 90), GOLD, X, 352, a, shadow="dark")
        else:
            a = k * ease_out(prog(t, T["match"] - .15, .2)) * (1 - prog(t, T["l7"] - .35, .2))
            text(img, "Same basis:", "display", 96, GOLD, X, 250, a, shadow="dark")
            sz = FF("LTM 12.0x vs 10.0x: pricier", 64)
            text(img, "LTM 12.0x vs 10.0x: pricier", "display", sz, IVORY, X, 362, a * kt, shadow="dark")
            text(img, "NTM 8.0x vs 9.5x: cheaper", "display", sz, GOLD, X, 446, a * kf, shadow="dark")
        verdict = ""
        if T["cheap"] - .1 <= t < T["tr"] - .1:
            verdict, vc, va = "Looks cheap. Not like for like.", CORAL, ease_out(prog(t, T["cheap"] - .1, .2)) * (1 - prog(t, T["tr"] - .3, .2))
        elif T["gap"] - .1 <= t < T["like"] - .1:
            verdict, vc, va = "Why: we grow 50%, the peer 5%.", MINT, ease_out(prog(t, T["gap"] - .1, .2)) * (1 - prog(t, T["like"] - .3, .2))
        elif T["pricier"] - .1 <= t < T["like"] - .1:
            verdict, vc, va = "Ours vs peer: +2.0x LTM, -1.5x NTM.", IVORY, ease_out(prog(t, T["pricier"] - .1, .2)) * (1 - prog(t, T["like"] - .3, .2))
        elif T["like"] - .1 <= t < T["cta"] - .1:
            verdict, vc, va = "Compare like with like.", GOLD, ease_out(prog(t, T["like"] - .1, .2)) * (1 - prog(t, T["cta"] - .3, .2))
        elif t >= T["cta"]:
            verdict, vc, va = "Say it: name the basis, LTM or NTM.", GOLD, ease_out(prog(t, T["cta"] + .3, .25))
        if verdict:
            text(img, verdict, "headline", HF(verdict, 56), vc, X, 1384, k * va, shadow="dark")
        text(img, "Hypothetical. NTM = a forecast.", "headline", 50, GREY, X, 1384, k * (1 - prog(t, T["cheap"] - .3, .2)) * ease_out(prog(t, T["peer"], .3)), shadow="dark")

    def cta(img, t):
        ac = ease_out(prog(t, T["cta"] - .05, .3))
        if ac <= 0:
            return
        img[:] = cv2.addWeighted(img, 1 - ac, BG, ac, 0)
        for j, cl in enumerate(("Send this to a friend", "with a superday coming up.")):
            text(img, cl, "display", min(80, fit("with a superday coming up.", "display", 80, TW)), GOLD if j else IVORY, X, 290 + j * 96, ac, shadow="dark")
        text(img, "Fast grower:", "display", 84, IVORY, X, 600, ac, shadow="dark")
        text(img, "NTM multiple < LTM", "display", min(84, fit("NTM multiple < LTM", "display", 84, TW)), GOLD, X, 700, ac, shadow="dark")
        s, c = surface()
        t0 = T["cta"] - 3.0
        track(c, X, 900, 100, OURS["ev"], OURS["ltm"], landed([t0 + .07 * i for i in range(12)], t), TRAIL, TRAIL_D, ac, S1)
        track(c, X, 1120, 100, OURS["ev"], OURS["ntm"], landed([t0 + .9 + .1 * i for i in range(8)], t), FWD, FWD_D, ac, S1)
        img[:] = over(img, s)
        text(img, "LTM: 12.0x", "headline", 54, TRAIL, X, 1010, ac * ease_out(prog(t, t0 + 1.0, .2)), shadow="dark")
        text(img, "NTM: 8.0x", "headline", 54, GOLD, X, 1230, ac * ease_out(prog(t, t0 + 1.8, .2)), shadow="dark")
        text(img, "Hypothetical example.", "headline", 46, GREY, X, 1330, ac, shadow="dark")

    def draw(t):
        img = BG.copy()
        k1 = 1 - ease_out(prog(t, T["peer"] - .45, .3))
        if k1 > 0:
            scene1(img, t, k1)
            header1(img, t)
        scene2(img, t)
        z = 1 + .012 * t / total
        Mx = cv2.getRotationMatrix2D((490, 960), 0, z)
        return cv2.warpAffine(img, Mx, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

    meta = dict(total=total, T={k_: round(float(v), 2) for k_, v in T.items()})
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"fw_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = [(0.0, "glow", .5)] + [(x, "clink", .16) for x in o_ltm] + [(T["ev"], "settle", .3), (T["ltm"], "glow", .35),
              (T["n150"], "clink", .3)] + [(x, "clink", .2) for x in o_ntm[1:]] + [(T["lower"], "stamp", .5),
              (T["peer"], "slide", .35)] + [(x, "clink", .12) for x in p_ltm + p_ntm] + [(T["mix8"], "type", .3), (T["mix10"], "type", .3),
              (T["tr"], "lock", .4), (T["fw"], "lock", .4), (T["cta"], "settle", .35)]
    n = int(round(total * FPS))
    vid = work / "video.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "medium", "-b:v", "12M", "-maxrate", "14M", "-bufsize", "24M",
                            "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(vid)],
                           stdin=subprocess.PIPE)
    for i in range(n):
        enc.stdin.write(draw(i / FPS).tobytes())
    enc.stdin.close(); enc.wait()
    music = dict(film["music"])
    libj = json.load(open(C.BUILD / "music_library" / "library.json"))
    tr = next(x for x in libj["tracks"] if x["id"] == music["id"])
    music["file"] = str(C.BUILD / "music_library" / "audio" / tr["file"])
    audio = F.mix(work, voice, starts, events, total, music, (T["peer"] - .5, T["peer"]))
    mixed = work / "pre_tp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(audio), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-ac", "2", "-shortest", str(mixed)], check=True)
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(mixed), "-af", "loudnorm=I=-14.4:TP=-2.2:LRA=11:print_format=json",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    d = json.loads(out[out.rindex("{"):out.rindex("}") + 1])
    ln = (f"loudnorm=I=-14.4:TP=-2.2:LRA=11:measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:"
          f"measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true,aresample=48000")
    final = work / f"{film['slug']}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mixed), "-c:v", "copy", "-af", ln, "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-ac", "2", "-movflags", "+faststart", str(final)], check=True)
    res = F.check(final, work, film, tl)
    meta.update(final=str(final), checks={k_: (v["ok"], v["detail"][:200]) for k_, v in res.items()})
    return meta


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills")
    a = ap.parse_args()
    print(json.dumps(render(json.loads(a.stills) if a.stills else None), indent=1, default=str))
