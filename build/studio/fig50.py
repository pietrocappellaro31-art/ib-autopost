"""Adobe-Figma V5.0 (22 Dec 2026): studio-figma50.mp4. The puzzle pieces.

Animation-first idea: a merger is two pieces made to fit. Adobe (navy, engraved) and Figma (ivory) are two monumental
cut-paper puzzle pieces filling the canvas. Figma's piece has an empty socket; the proposed $20B is the tab that
unfolds out of Adobe's edge to fill it (top half gold for cash, bottom half blue for stock). The fee is not part of the
fit: it is the coin in a separate die-cut pocket in Adobe's piece. Competition concerns: the pieces push together and
stop short; the tab cannot seat; they try twice. Mutual termination: the tab rolls back up into Adobe like a scroll,
the pieces part, each whole on its own. Then the coin leaves Adobe's pocket, crosses the gap toward the camera and
drops into the socket the $20B was meant to fill: Figma received the fee, not the deal.
Script and duration as V3.9.

    python3 build/studio/fig50.py [--stills json]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from dealv2 import wrap, block, show, IVORY, GOLD, MUTED, DARK
from fig35 import rgba, surface, over, to_sprite, paste, tsprite, background

F, E = C.F, C.E
CTA = "Send this to someone who thinks failed deals cost nothing."
GOLD_C, NAVY_C, IVORY_C, AMBER_C = (232, 190, 104), (16, 28, 58), (242, 234, 218), (232, 128, 30)
PW, PH = 640, 930                  # piece size
PY = 1000                          # piece vertical centre
KY = 990                           # knob / socket centre height
KR = 128                           # knob radius
NECK = 84
COIN_R = 58


def eio(x):
    return ease_io(min(1, max(0, x)))


def piece(adobe):
    """A cut-paper piece: Adobe's is solid on its right edge (its tab is separate), Figma's has a socket on its left."""
    pad = 40
    s, c = surface(PW + 2 * pad, PH + 2 * pad)
    x0, y0 = pad, pad
    ky = KY - (PY - PH / 2) + pad

    def path(dx=0, dy=0):
        c.new_path()
        r = 26
        c.move_to(x0 + r + dx, y0 + dy)
        c.line_to(x0 + PW - r + dx, y0 + dy); c.arc(x0 + PW - r + dx, y0 + r + dy, r, -math.pi / 2, 0)
        if adobe:
            c.line_to(x0 + PW + dx, y0 + PH - r + dy)
        else:
            c.line_to(x0 + PW + dx, y0 + PH - r + dy)
        c.arc(x0 + PW - r + dx, y0 + PH - r + dy, r, 0, math.pi / 2)
        c.line_to(x0 + r + dx, y0 + PH + dy); c.arc(x0 + r + dx, y0 + PH - r + dy, r, math.pi / 2, math.pi)
        if not adobe:                                                # the socket, cut into the left edge
            c.line_to(x0 + dx, ky + NECK / 2 + dy)
            c.arc_negative(x0 + 60 + dx, ky + dy, KR + 8, math.pi - .55, -math.pi + .55)
        c.line_to(x0 + dx, y0 + r + dy); c.arc(x0 + r + dx, y0 + r + dy, r, math.pi, 1.5 * math.pi)
        c.close_path()
    path(8, 16); c.set_source_rgba(0, 0, 0, .5); c.fill()          # shadow
    path()
    if adobe:
        g = cairo.LinearGradient(0, y0, PW, y0 + PH); g.add_color_stop_rgba(0, *rgba((48, 76, 138))); g.add_color_stop_rgba(1, *rgba((12, 22, 50)))
        ink = GOLD_C
    else:
        g = cairo.LinearGradient(PW, y0, 0, y0 + PH); g.add_color_stop_rgba(0, *rgba((252, 246, 232))); g.add_color_stop_rgba(1, *rgba((212, 198, 168)))
        ink = (150, 108, 44)
    c.set_source(g); c.fill_preserve()
    c.save(); c.clip()
    c.set_line_width(.8)
    for i in range(60):                                              # engraving
        c.set_source_rgba(*rgba(ink, .14)); x = x0 - 40 + i * 13
        c.move_to(x, y0)
        for y in range(int(y0), int(y0 + PH) + 1, 10):
            c.line_to(x + 16 * math.sin(y / 60 + i * .5) + 6 * math.sin(y / 15 + i), y)
        c.stroke()
    for k in range(3):                                               # a rosette, low in each piece
        cx_, cy_ = x0 + PW / 2, y0 + PH - 210
        for i in range(36):
            a = i / 36 * 2 * math.pi
            c.set_source_rgba(*rgba(ink, .22)); c.arc(cx_ + 26 * math.cos(a), cy_ + 26 * math.sin(a), 70 + 8 * k, 0, 2 * math.pi); c.stroke()
    c.restore()
    path(); c.set_source_rgba(*rgba(GOLD_C if adobe else (176, 132, 58))); c.set_line_width(4); c.stroke()
    if not adobe:                                                    # a dark empty socket interior shows through
        pass
    img = to_sprite(s)
    name = tsprite("ADOBE" if adobe else "FIGMA", "display", 92, IVORY_C if adobe else NAVY_C, 16)
    role = tsprite("THE BUYER" if adobe else "THE SELLER", "headline", 24, ink, 8)
    cxn = (pad + PW - 215) if adobe else (pad + 225)
    paste(img, name, cxn, pad + 120)
    paste(img, role, cxn, pad + 190)
    return img


def tab():
    """The $20B: a knob of engraved paper, gold (cash) above and blue (stock) below."""
    w, h = KR * 2 + 60, KR * 2 + 20
    s, c = surface(w, h)
    cy = h / 2
    def path():
        c.new_path()
        c.move_to(0, cy - NECK / 2); c.line_to(30, cy - NECK / 2)
        c.arc(30 + KR - 10, cy, KR, math.pi + .62, math.pi - .62)
        c.line_to(0, cy + NECK / 2); c.close_path()
    path(); c.save(); c.clip()
    g1 = cairo.LinearGradient(0, 0, 0, cy); g1.add_color_stop_rgba(0, *rgba((255, 230, 160))); g1.add_color_stop_rgba(1, *rgba((206, 156, 64)))
    c.rectangle(0, 0, w, cy); c.set_source(g1); c.fill()
    g2 = cairo.LinearGradient(0, cy, 0, h); g2.add_color_stop_rgba(0, *rgba((84, 130, 224))); g2.add_color_stop_rgba(1, *rgba((24, 50, 120)))
    c.rectangle(0, cy, w, h - cy); c.set_source(g2); c.fill()
    c.set_line_width(.8)
    for i in range(40):
        a = i / 40 * 2 * math.pi
        c.set_source_rgba(1, 1, 1, .18); c.arc(30 + KR - 10 + 30 * math.cos(a), cy + 30 * math.sin(a), 70, 0, 2 * math.pi); c.stroke()
    c.restore()
    path(); c.set_source_rgba(*rgba((255, 236, 180))); c.set_line_width(3); c.stroke()
    img = to_sprite(s)
    paste(img, tsprite("$20B", "display", 76, (255, 255, 255), 0), 30 + KR - 10, cy + 4)
    paste(img, tsprite("CASH", "headline", 18, (96, 60, 12), 6), 30 + KR - 10, cy - 70)
    paste(img, tsprite("STOCK", "headline", 18, (236, 242, 255), 6), 30 + KR - 10, cy + 72)
    return img


def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["figma50"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    L = tl["lines"]
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    T = dict(L2=L["L2"]["a"] - .05, offered=w("L2", "offered"), bil=w("L2", "billion", end=True),
             L3=L["L3"]["a"] - .05, cond=w("L3", "conditional"), fee=w("L3", "fee"),
             L4=L["L4"]["a"] - .05, concerns=w("L4", "concerns"), called=w("L4", "called"),
             L5=L["L5"]["a"] - .05, died=w("L5", "died"), survived=w("L5", "survived"))
    T["in0"], T["in1"] = 0.0, 3.9                     # the pieces arrive
    T["tab0"], T["tab1"] = T["L2"] - .35, T["bil"] + .1  # the $20B unfolds out of Adobe's edge
    T["roll0"], T["roll1"] = T["called"] + .05, T["called"] + .8
    T["part1"] = T["called"] + 1.3
    T["go"] = T["died"] - .15
    T["dock"] = T["survived"] - .05

    bg = background()
    PA, PF, TAB = piece(True), piece(False), tab()
    coins = [cv2.imread(str(C.BUILD / "out" / "studio-figma34" / "coin" / f"c{i:02d}.png"), cv2.IMREAD_UNCHANGED) for i in range(25)]

    def edges(t):
        """x of Adobe's right edge and of Figma's left edge."""
        k = eio(prog(t, T["in0"], T["in1"] - T["in0"]))
        xa = 120 + (380 - 120) * k
        xf = 960 + (700 - 960) * k
        k2 = eio(prog(t, T["tab0"], T["tab1"] - T["tab0"] + .4))       # drawing closer as the deal is agreed
        xa += 70 * k2; xf -= 70 * k2
        k3 = eio(prog(t, T["L4"] + .05, T["concerns"] - .4 - T["L4"]))  # pushing to close
        xa += 50 * k3; xf -= 50 * k3                                     # 10 px short of seating
        for tp in (T["concerns"] - .3, T["concerns"] + .5):             # two attempts, each pushed back
            p = min(1, max(0, (t - tp) / .45))
            d = 22 * math.sin(p * math.pi) - 8 * math.sin(p * 2 * math.pi) * (p > .5)
            xa += d * .5; xf -= d * .5
        kp = eio(prog(t, T["roll0"] + .2, T["part1"] - T["roll0"] - .2))  # the pieces part
        xa -= 40 * kp; xf += 40 * kp
        return xa, xf

    def pocket(t):
        xa, _ = edges(t)
        return xa - 210, 1290

    def coin_state(t):
        if t < 2.0:                                                     # the hook: a huge coin, then into Adobe's pocket
            k = eio(prog(t, .9, 1.1))
            px, py = pocket(t)
            r0 = COIN_R * (4.6 - .6 * ease_out(prog(t, 0, .9)))           # settles in from the first frame
            return 540 + (px - 540) * k, 900 + (py - 900) * k, r0 + (COIN_R - r0) * k, 12 + int(round(6 * (1 - prog(t, 0, .9)))), 1.0
        px, py = pocket(t)
        if t < T["go"]:
            lift = 14 * ease_out(prog(t, T["cond"] - .1, .4)) * (1 - prog(t, T["L4"], .3))
            return px, py - lift, COIN_R, 12 + int(round(3 * math.sin(t * 1.7))), 1.0
        _, xf = edges(t)
        sx, sy = xf + 60, KY
        u = prog(t, T["go"], T["dock"] - T["go"]); k = eio(u)
        x = px + (sx - px) * k
        y = py + (sy - py) * k - 360 * math.sin(k * math.pi)
        r = COIN_R * (1 + 1.1 * math.sin(k * math.pi)) + (KR * .78 - COIN_R) * k
        b = prog(t, T["dock"], .3); y -= 10 * math.sin(b * math.pi) * (b < 1)
        return x, y, r, 12 + int(round(10 * math.sin(k * 2 * math.pi) * (u < 1))), 1.0

    def cam(t):
        if False:
            k = eio(prog(t, T["L3"] - .1, .6)) * (1 - eio(prog(t, T["L4"] - .45, .6)))
            px, py = pocket(t)
            return 1 + .3 * k, 540 + (px + 120 - 540) * k, 960 + (py - 160 - 960) * k
        return 1.0, 540, 960

    def frame_at(t):
        img = bg.copy()
        xa, xf = edges(t)
        # the empty socket's floor (seen through Figma's cut), drawn before the pieces
        s0, c0 = surface()
        c0.arc(xf + 60, KY, KR + 8, 0, 2 * math.pi); c0.set_source_rgba(*rgba((8, 14, 30), .9)); c0.fill()
        img = over(img, s0)
        # the $20B tab, unfolding out of Adobe's edge and, at the end, rolling back up into it
        unf = ease_out(prog(t, T["tab0"], T["tab1"] - T["tab0"]))
        roll = eio(prog(t, T["roll0"], T["roll1"] - T["roll0"]))
        sxs = unf * (1 - roll)
        if sxs > .02:
            tw = max(2, int(TAB.shape[1] * sxs))
            t2 = cv2.resize(TAB, (tw, TAB.shape[0]))
            if roll > 0:                                                # the rolled edge: a bright cylinder
                band = max(2, int(14 * (1 - roll) + 6))
                hl = t2.copy(); hl[:, max(0, tw - band):, :3] = np.clip(hl[:, max(0, tw - band):, :3].astype(int) + 70, 0, 255)
                t2 = hl
            paste(img, t2, xa - 6 + tw / 2, KY)
        # the pieces
        pa_x = xa - PW / 2 - 40 + 40
        paste(img, PA, xa - PW / 2, PY)
        paste(img, PF, xf + PW / 2, PY)
        # the pocket in Adobe's piece (a die-cut circle)
        px, py = pocket(t)
        s1, c1 = surface()
        c1.arc(px, py, COIN_R + 20, 0, 2 * math.pi); c1.set_source_rgba(*rgba((6, 10, 24), .95)); c1.fill()
        c1.arc(px, py, COIN_R + 20, 0, 2 * math.pi); c1.set_source_rgba(*rgba(GOLD_C)); c1.set_line_width(3); c1.stroke()
        gl = ease_out(prog(t, T["cond"] - .2, .4)) * (1 - prog(t, T["L4"], .4))
        if gl > 0:
            g = cairo.RadialGradient(px, py, 10, px, py, 200)
            g.add_color_stop_rgba(0, *rgba((255, 220, 140), .4 * gl)); g.add_color_stop_rgba(1, *rgba((255, 220, 140), 0))
            c1.arc(px, py, 200, 0, 2 * math.pi); c1.set_source(g); c1.fill()
        img = over(img, s1)
        # the conditional route: where the fee would go if the deal failed, traced while the clause is read
        if T["cond"] - .1 <= t < T["L4"] + .3:
            dr = ease_out(prog(t, T["cond"] + .1, T["fee"] - T["cond"]))
            fa_ = 1 - prog(t, T["L4"], .3)
            s6, c6 = surface()
            c6.set_dash([10, 10], -40 * t); c6.set_line_width(4); c6.set_source_rgba(*rgba((255, 214, 120), .85 * fa_))
            n_ = 60
            for i in range(int(n_ * dr) + 1):
                u = i / n_
                xx = px + (xf + 60 - px) * u; yy = py + (KY - py) * u - 360 * math.sin(u * math.pi)
                (c6.move_to if i == 0 else c6.line_to)(xx, yy)
            c6.stroke()
            img = over(img, s6)
            if dr > .97:
                lab_route = True
        # amber where the tab cannot seat
        if T["concerns"] - .5 <= t < T["called"] + .2:
            am = ease_out(prog(t, T["concerns"] - .5, .3)) * (1 - prog(t, T["called"] - .05, .3))
            for tp in (T["concerns"] - .3, T["concerns"] + .5):
                am += .7 * math.exp(-((t - tp - .2) / .12) ** 2)
            s2, c2 = surface()
            g = cairo.RadialGradient(xf + 20, KY, 10, xf + 20, KY, 230)
            g.add_color_stop_rgba(0, *rgba(AMBER_C, .5 * min(1, am))); g.add_color_stop_rgba(1, *rgba(AMBER_C, 0))
            c2.arc(xf + 20, KY, 230, 0, 2 * math.pi); c2.set_source(g); c2.fill()
            img = over(img, s2)
        # arrival rings in the socket
        if t >= T["dock"]:
            s3, c3 = surface()
            for j in range(3):
                pr = prog(t, T["dock"] + j * .1, .9)
                if 0 < pr < 1:
                    c3.set_source_rgba(*rgba((255, 214, 120), (1 - pr) ** 1.5 * .85)); c3.set_line_width(3.5 - 2.5 * pr)
                    c3.arc(xf + 60, KY, KR + 20 + 300 * ease_out(pr), 0, 2 * math.pi); c3.stroke()
            img = over(img, s3)
        # the coin
        cs = coin_state(t)
        x, y, r, idx, al = cs
        sp = coins[max(0, min(24, idx))]
        if T["go"] <= t < T["dock"]:
            for j in range(1, 5):
                p = coin_state(t - j * .03)
                paste(img, sp, p[0], p[1], 0, (p[2] * 2) / (sp.shape[0] * .74), .12 * (5 - j) / 4)
        paste(img, sp, x, y, 0, (r * 2) / (sp.shape[0] * .74), al)
        # camera
        z, cxw, cyw = cam(t)
        if abs(z - 1) > 1e-3:
            M = np.float32([[z, 0, 540 - z * cxw], [0, z, 960 - z * cyw]])
            img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        # headline field
        top = img[:520].astype(np.float32)
        strong = min(1, max(0, (z - 1.03) / .25))
        a = (np.clip(1 - (np.arange(520) - 60) / 470, 0, 1) ** (1.3 - .7 * strong) * (.75 + .2 * strong))[:, None, None]
        img[:520] = (top * (1 - a) + np.array((40, 20, 9), np.float32) * a).astype(np.uint8)

        def lab(s_, size, rgb, cx_, cy_, al, role="headline", tr=3):
            if al > .01:
                text(img, s_, role, size, rgb, cx_, cy_, al, anchor="c", tracking=tr, shadow=DARK)
        wide = abs(z - 1) < .03
        if wide and T["bil"] - .2 <= t < T["L3"] + .1:
            la = ease_out(prog(t, T["bil"] - .2, .3)) * (1 - prog(t, T["L3"] - .1, .2))
            lab("PROPOSED: HALF CASH, HALF STOCK", 34, GOLD, 540, 1490 - 70, la, tr=2)
        if T["cond"] - .1 <= t < T["L4"] - .2:
            la = ease_out(prog(t, T["cond"] - .1, .3)) * (1 - prog(t, T["L4"] - .45, .25))
            sx_, sy_ = 540 + z * (px - cxw), 960 + z * (py - cyw)
            lab("$1B FEE", 46, GOLD, sx_ - 20, sy_ - 160, la, tr=3)
            lab("in its own pocket", 30, IVORY, sx_ - 20, sy_ - 118, la, tr=1)
        if wide and t >= T["dock"] + .25:
            ap = ease_out(prog(t, T["dock"] + .25, .4))
            lab("$1B FEE PAID", 36, NAVY_C, xf + 200, KY + 190, ap, tr=2)
            lab("20 DEC 2023", 30, (120, 80, 20), xf + 200, KY + 232, ap, tr=2)

        # narration typography
        if t < T["L2"]:
            y_ = block(img, "Adobe never bought Figma.", "display", 80, IVORY, 88, 150, 1, width=920)
            text(img, "It still paid $1 billion.", "display", 84, GOLD, 88, y_ - 4, 1, shadow=DARK)
        elif t < T["L3"]:
            a_ = show(t, T["L2"], T["L3"])
            text(img, "15 SEP 2022", "headline", 36, MUTED, 92, 156, a_, tracking=8)
            y_ = block(img, "Adobe offered about", "display", 72, IVORY, 88, 202, a_, width=940)
            text(img, "$20 billion for Figma.", "display", 80, GOLD, 88, y_ - 6, a_, shadow=DARK)
        elif t < T["L4"]:
            a_ = show(t, T["L3"], T["L4"])
            y_ = block(img, "The contract included a conditional", "display", 64, IVORY, 88, 156, a_)
            text(img, "$1 billion termination fee.", "display", fit("$1 billion termination fee.", "display", 80, 900), GOLD, 88, y_ - 6, a_, shadow=DARK)
        elif t < T["called"] - .05:
            a_ = show(t, T["L4"], T["called"] - .05)
            y_ = block(img, "Regulators raised concerns.", "display", 80, IVORY, 88, 156, a_)
            ar = a_ * ease_out(prog(t, T["concerns"] - .3, .3))
            text(img, "EU and UK competition concerns,", "headline", 40, (255, 196, 120), 92, y_ + 4, ar, shadow=DARK)
            text(img, "Nov 2023. Not a final ruling.", "headline", 40, IVORY, 92, y_ + 52, ar, shadow=DARK)
        elif t < T["L5"] - .1:
            a1 = show(t, T["called"] - .05, T["L5"] - .1)
            y_ = block(img, "The deal was called off.", "display", 80, IVORY, 88, 156, a1)
            text(img, "Mutual termination, 17 Dec 2023", "headline", 42, IVORY, 92, y_ + 8, a1, shadow=DARK)
        else:
            a_ = ease_out(prog(t, T["L5"] - .1, .2))
            y_ = block(img, "The deal died.", "display", 66, IVORY, 88, 120, a_)
            a2 = ease_out(prog(t, T["survived"] - .5, .3))
            y_ = block(img, "The payment obligation survived.", "display", 70, GOLD, 84, y_ + 2, a2, width=920)
            if t < T["survived"] - .2:
                text(img, "$1 billion paid in cash, 20 Dec 2023", "headline", 40, IVORY, 92, y_ + 6, a_, shadow=DARK)
            ac = ease_out(prog(t, T["survived"] + .05, .3))
            for i, ln in enumerate(wrap(CTA, "headline", 44, 900)):
                text(img, ln, "headline", 44, IVORY, 92, y_ + 8 + i * 52, ac, shadow=DARK)
        return img

    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"v50_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return dict(total=total, T={k: round(v, 2) for k, v in T.items()})

    events = [(0.05, "glow", .5), (.5, "slide", .45), (2.0, "clink", .5), (T["in0"], "paper", .8), (T["in1"] - .2, "settle", .6),
              (T["tab0"], "paper", .8), (T["tab0"] + .5, "paper", .6), (T["tab1"], "settle", .6),
              (T["cond"] - .15, "lock", .8), (T["cond"] + .1, "clink", .5),
              (T["L4"] + .1, "slide", .5), (T["concerns"] - .3, "stamp", .9), (T["concerns"] + .5, "stamp", .8),
              (T["roll0"], "rewind", .7), (T["roll0"] + .1, "paper", .8), (T["roll1"], "settle", .6), (T["part1"] - .3, "slide", .5),
              (T["go"], "rewind", .55), (T["dock"], "zero", 1.0), (T["dock"] + .02, "clink", .7)]
    n = int(round(total * FPS))
    vid = work / "video.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "medium", "-b:v", "12M", "-maxrate", "14M", "-bufsize", "24M",
                            "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(vid)],
                           stdin=subprocess.PIPE)
    for i in range(n):
        enc.stdin.write(frame_at(i / FPS).tobytes())
    enc.stdin.close(); enc.wait()
    music = dict(film["music"])
    libj = json.load(open(C.BUILD / "music_library" / "library.json"))
    tr = next(x for x in libj["tracks"] if x["id"] == music["id"])
    music["file"] = str(C.BUILD / "music_library" / "audio" / tr["file"])
    audio = F.mix(work, voice, starts, events, total, music, (T["called"] + .05, T["called"] + .6))
    mixed = work / "pre_tp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(audio), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-ac", "2", "-shortest", str(mixed)], check=True)
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(mixed), "-af", "loudnorm=I=-14.5:TP=-1.5:LRA=11:print_format=json",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    d = json.loads(out[out.rindex("{"):out.rindex("}") + 1])
    ln = (f"loudnorm=I=-14.5:TP=-1.5:LRA=11:measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:"
          f"measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true,aresample=48000")
    final = work / f"{film['slug']}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mixed), "-c:v", "copy", "-af", ln, "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-ac", "2", "-movflags", "+faststart", str(final)], check=True)
    res = F.check(final, work, film, tl)
    return dict(final=str(final), total=total, checks={k: (v["ok"], v["detail"][:110]) for k, v in res.items()})


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills")
    a = ap.parse_args()
    print(json.dumps(render(json.loads(a.stills) if a.stills else None), indent=1, default=str))
