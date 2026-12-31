"""The people hooks: the first 2 to 5 seconds of every main Reel (30 Dec 2026).

Pietro, 30 Dec: "our reels do not have hooks - we need to build and add some"; "It needs to be hooks for the people".
He approved six. Each speaks to the VIEWER about their own career, then hands over to the finance question.
Rules, wording and rotation: docs/production/reel-hooks.md.

In a studio episode (build/studio/<name>.py) and its film entry (build/studio/film.py):

    import hooks
    HOOK = hooks.Hook("night")                                # or goldman, clock, rejection, nontarget, salary
    lines=[hooks.line("night"), dict(key="L1", say=...), ...] # film.py: the hook is the first line, key "HK"
    HK = HOOK.start(tl)                                       # after F.timeline(): returns when the hook hands over
    if t < HK: return HOOK.frame(t)                           # first thing in draw(t)
    events += HOOK.events()                                   # its sounds

Everything that ran "from frame 0" in the film must start from HK instead. The clock hook REPLACES the question line: pass
Hook("clock", ask="the goodwill", facts=[("Price paid", "$500M"), ...], trap="$100M") and hooks.line("clock", "the goodwill"),
and give the line after it pause=hooks.CLOCK_PAUSE, so the five seconds run before the voice comes back.

    python3 build/studio/hooks.py --stills            a frame of each, to build/out/hooks/
    python3 build/studio/hooks.py --clip night        one hook with voice and sound
"""
import argparse, math, os, random, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import ease_out, fit, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F
IVORY, GREY, INK = (244, 244, 240), (150, 162, 180), (8, 12, 20)
GOLD, CORAL, MINT, SKY = (255, 198, 72), (255, 96, 84), (112, 224, 176), (120, 186, 255)
X, TW = 124, 736                                             # essential text inside x 120 to 860, y 240 to 1450
TAU = 2 * math.pi

SAY = {
    "goldman": "Wanna get into Goldman Sachs? Try this one.",
    "clock": "You have five seconds. What's {ask}?",
    "night": "Your interview is tomorrow. Can you answer this?",
    "rejection": "Got rejected after the interview? It might be this question.",
    "nontarget": "Not at a target school? Then you can't miss this one.",
    "salary": "You want the banker salary? Prove it.",
}
KINDS = list(SAY)
CLOCK_PAUSE = 3.9
BG = dict(goldman=((14, 26, 52), (3, 6, 14)), clock=((40, 14, 18), (8, 4, 8)), night=((16, 22, 50), (4, 5, 14)),
          rejection=((44, 16, 24), (8, 4, 8)), nontarget=((10, 36, 40), (3, 9, 12)), salary=((12, 40, 30), (3, 10, 8)))


def line(kind, ask=None):
    """The film.py line for this hook."""
    return dict(key="HK", say=SAY[kind].format(ask=ask) if kind == "clock" else SAY[kind], pause=.05)


def eio(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


def back(x, s=1.9):
    x = min(1, max(0, x)) - 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2


def mixc(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))


def rr(c, x, y, w, h, r):
    r = max(0, min(r, w / 2, h / 2))
    c.new_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def fill(c, col, a=1.0, keep=False):
    c.set_source_rgba(*rgba(col, a)); (c.fill_preserve if keep else c.fill)()


def stroke(c, col, w, a=1.0):
    c.set_source_rgba(*rgba(col, a)); c.set_line_width(w); c.stroke()


def glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *rgba(col, a)); g.add_color_stop_rgba(.45, *rgba(col, a * .35)); g.add_color_stop_rgba(1, *rgba(col, 0))
    c.save(); c.set_source(g); c.rectangle(x - r, y - r, 2 * r, 2 * r); c.fill(); c.restore()


def vgrad(c, y0, y1, a, b, aa=1.0, ab=1.0):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *rgba(a, aa)); g.add_color_stop_rgba(1, *rgba(b, ab))
    c.set_source(g)


def person(c, x, y, h, body, rim, a=1.0, bag=False, step=0.0, front=False):
    """A standing figure seen from behind, feet at (x, y), height h, lit from beyond (rim)."""
    u = h / 100
    c.save(); c.translate(x, y); c.scale(u, u); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)

    def shape(col, grow, al):
        for s in (-1, 1):                                    # legs
            lift = 3 * max(0, math.sin(step + (0 if s < 0 else math.pi)))
            c.move_to(s * 5, -46); c.line_to(s * 6, -2 - lift); stroke(c, col, 9 + grow, al)
        c.move_to(-9, -46); c.curve_to(-13, -60, -16, -70, -14, -78); c.curve_to(-11, -84, -5, -84, 0, -84)
        c.curve_to(5, -84, 11, -84, 14, -78); c.curve_to(16, -70, 13, -60, 9, -46); c.close_path()
        c.set_source_rgba(*rgba(col, al)); c.fill_preserve(); c.set_line_width(grow + .5); c.stroke()
        for s in (-1, 1):
            sw = 2.2 * math.sin(step + (0 if s < 0 else math.pi))
            c.move_to(s * 14, -76); c.curve_to(s * 19, -66, s * 18, -56, s * 17 + sw, -46); stroke(c, col, 6 + grow, al)
        c.move_to(0, -84); c.line_to(0, -88); stroke(c, col, 6 + grow, al)
        c.arc(0, -93.5, 7 + grow / 2, 0, TAU); fill(c, col, al)
    shape(rim, 2.4, a); shape(body, 0, a)
    if bag:
        rr(c, -10, -80, 20, 27, 6); fill(c, mixc(body, rim, .22), a, True); stroke(c, rim, .9, a * .8)
        rr(c, -7, -66, 14, 10, 3); stroke(c, rim, .8, a * .6)
    c.restore()


class Hook:
    def __init__(self, kind, ask=None, facts=(), trap=None):
        assert kind in SAY, kind
        self.kind, self.ask, self.facts, self.trap = kind, ask, list(facts), trap
        if kind == "clock":
            assert ask and trap and 1 <= len(self.facts) <= 4, "clock needs ask, facts (1 to 4) and trap"
        r = random.Random(11)
        self.win = [[r.random() for _ in range(9)] for _ in range(40)]
        self.stars = [(r.uniform(0, W), r.uniform(0, 1300), r.uniform(.8, 2.4), r.random()) for _ in range(70)]
        s, c = surface()
        vgrad(c, 0, H, *BG[kind]); c.paint()
        self.bg = over(np.zeros((H, W, 3), np.uint8), s)

    # ---- time
    def start(self, tl):
        self.w = {}
        for x in tl["words"]["HK"]:
            self.w.setdefault(x["n"], x["a"])
        self.end = tl["lines"]["HK"]["b"]
        nxt = [v["a"] for k, v in tl["lines"].items() if k != "HK" and v["a"] >= self.end - .05]
        if self.kind == "clock":                             # five real seconds, counted from "five"
            self.t5 = self.w["five"]
            self.hk = self.t5 + 5.75                         # 0.75 s for the red cross
            assert not nxt or min(nxt) >= self.hk - .05, "the line after the clock needs pause=hooks.CLOCK_PAUSE or more"
        else:
            self.hk = min(nxt) - .1 if nxt else self.end + .3
        return self.hk

    def at(self, word):
        return self.w[word]

    def events(self):
        k = self.kind
        if k == "clock":
            return [(self.t5 + i, "type", .75) for i in range(5)] + [(self.t5 + 5, "stamp", .6)]
        return dict(goldman=lambda: [(0, "glow", .5), (self.at("goldman"), "settle", .5), (self.at("try"), "light", .35)],
                    night=lambda: [(0, "type", .4), (self.at("tomorrow"), "stamp", .5), (self.at("can"), "paper", .4)],
                    rejection=lambda: [(.05, "clink", .3), (self.at("rejected"), "stamp", .55), (self.at("might"), "paper", .4)],
                    nontarget=lambda: [(0, "settle", .4), (self.at("target"), "creak", .5), (self.at("then"), "light", .45)],
                    salary=lambda: [(0, "paper", .4), (self.at("salary"), "clink", .35), (self.at("prove"), "lock", .7)])[k]()

    # ---- type: big lines, each popping in as it is said; the first is on screen at frame 0
    def words(self, img, rows, t, y=250, size=118):
        """rows: (text, colour, time it appears[, size])."""
        for s, col, a, *z_ in rows:
            k = 1.0 if a <= 0 else prog(t, a - .08, .16)
            if k > 0:
                z = fit(s, "display", z_[0] if z_ else size, TW)
                C.text(img, s, "display", z, col, X, y + 26 * (1 - ease_out(k)), min(1, k * 1.6), shadow="dark")
            y += int((z_[0] if z_ else min(size, fit(s, "display", size, TW) * 1.12)) * 1.08)

    def frame(self, t):
        img = self.bg.copy()
        s, c = surface()
        getattr(self, "_" + self.kind)(c, t, img, s)
        if t > self.hk - .12 and self.kind != "clock":        # a short push into the question
            img = self._push(img, prog(t, self.hk - .12, .12))
        return img

    def _camera(self, img, z, deg=0.0, cx=490, cy=1050):
        """Zoom and tilt a finished picture (type on props moves with them); the big hook lines go on after."""
        m = cv2.getRotationMatrix2D((cx, cy), deg, z)
        img[:] = cv2.warpAffine(img, m, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

    def _push(self, img, k):
        z = 1 + .22 * k * k
        m = cv2.getRotationMatrix2D((W / 2, 1000), 0, z)
        return (cv2.warpAffine(img, m, (W, H), borderMode=cv2.BORDER_REPLICATE) * (1 - .55 * k)).astype(np.uint8)

    # ---- 1. Pietro's own line: walking up to the tower
    def _goldman(self, c, t, img, s):
        kd = eio(prog(t, self.at("goldman") - .1, .9))       # the doors open on the name
        z = 1 + .03 * t + .06 * eio(prog(t, self.at("try") - .1, 1.0))
        c.save(); c.translate(490, 1440); c.scale(z, z); c.translate(-490, -1440)
        for bx, bw, top in ((-60, 230, 960), (830, 330, 900), (690, 170, 1050), (150, 120, 1090)):
            c.rectangle(bx, top, bw, 1440 - top); fill(c, (13, 22, 42))
            for i in range(int((1440 - top) / 46)):
                for j in range(int(bw / 40)):
                    if self.win[i % 40][(j + bw) % 9] > .72:
                        c.rectangle(bx + 12 + j * 40, top + 18 + i * 46, 16, 22); fill(c, (150, 160, 170), .22)
        # the tower: perspective, converging upwards
        xb0, xb1, xt0, xt1, yb, yt = 215, 765, 315, 665, 1440, 770
        c.move_to(xb0, yb); c.line_to(xt0, yt); c.line_to(xt1, yt); c.line_to(xb1, yb); c.close_path()
        vgrad(c, yt, yb, (34, 54, 92), (22, 36, 64)); c.fill_preserve(); stroke(c, SKY, 3, .55)
        rows = 12
        for i in range(rows):
            f0, f1 = (i / rows) ** 1.25, ((i + .62) / rows) ** 1.25
            y0, y1 = yb - 235 - f1 * (yb - 235 - yt - 14), yb - 235 - f0 * (yb - 235 - yt - 14)
            for j in range(9):
                def px(u, y):
                    q = (yb - y) / (yb - yt)
                    a, b = xb0 + (xt0 - xb0) * q, xb1 + (xt1 - xb1) * q
                    return a + (b - a) * u
                u0, u1 = .05 + j * .1, .05 + j * .1 + .072
                v = self.win[i][j]
                on = v > .42 or t * 1.1 > v * 3
                c.move_to(px(u0, y0), y0); c.line_to(px(u1, y0), y0); c.line_to(px(u1, y1), y1); c.line_to(px(u0, y1), y1); c.close_path()
                fill(c, GOLD if on else (60, 84, 128), (.45 + .5 * v) if on else .35)
        # entrance
        glow(c, 490, 1360, 330 + 160 * kd, GOLD, .35 + .45 * kd)
        rr(c, 372, 1226, 236, 214, 8); fill(c, (255, 226, 160)); rr(c, 372, 1226, 236, 214, 8); stroke(c, GOLD, 5)
        for d in (-1, 1):
            w = 114 * (1 - .82 * kd)
            x0 = 376 if d < 0 else 604 - w
            c.rectangle(x0, 1230, w, 210); fill(c, (22, 34, 60)); c.rectangle(x0, 1230, w, 210); stroke(c, GOLD, 3, .8)
        g = cairo.LinearGradient(0, 1440, 0, 1700)            # light on the pavement
        g.add_color_stop_rgba(0, *rgba(GOLD, .25 + .4 * kd)); g.add_color_stop_rgba(1, *rgba(GOLD, 0))
        c.move_to(372, 1440); c.line_to(608, 1440); c.line_to(820, 1700); c.line_to(160, 1700); c.close_path(); c.set_source(g); c.fill()
        c.restore()
        hh = 420 - 50 * eio(prog(t, 0, self.hk))
        person(c, 490, 1650 - 50 * eio(prog(t, 0, self.hk)), hh, (10, 14, 26), GOLD, bag=True, step=t * 7)
        img[:] = over(img, s)
        self.words(img, [("Wanna get into", IVORY, 0), ("Goldman Sachs?", GOLD, 0), ("Try this one.", IVORY, self.at("try") - .1, 72)], t)
        C.text(img, "Not affiliated with Goldman Sachs", "display", 42, IVORY, X, 600, .85, shadow="dark")   # 30 Dec: 36 px read as small

    # ---- 2. five real seconds
    def _clock(self, c, t, img, s):
        el = t - self.t5
        left = 5 - max(0, el)
        n = max(0, math.ceil(left - 1e-6))
        done = el >= 5
        cx, cy, R = 490, 1130 if len(self.facts) else 1000, 250
        beat = max(0, 1 - 5 * (max(0, el) % 1)) if 0 <= el < 5 else 0
        glow(c, cx, cy, 460 + 50 * beat, CORAL, .30 + .22 * beat)
        c.arc(cx, cy, R, 0, TAU); fill(c, (24, 10, 16)); c.arc(cx, cy, R, 0, TAU); stroke(c, (110, 50, 54), 26)
        if left > 0 and not done:
            c.arc(cx, cy, R, -math.pi / 2, -math.pi / 2 + TAU * left / 5); c.set_line_cap(cairo.LINE_CAP_ROUND)
            stroke(c, mixc(CORAL, GOLD, left / 5), 26)
        for i in range(60):
            a = TAU * i / 60
            r0 = R - (46 if i % 12 == 0 else 32)
            c.move_to(cx + r0 * math.cos(a), cy + r0 * math.sin(a)); c.line_to(cx + (R - 22) * math.cos(a), cy + (R - 22) * math.sin(a))
            stroke(c, IVORY, 5 if i % 12 == 0 else 2, .5)
        img[:] = over(img, s)
        self.words(img, [("You have 5 seconds.", IVORY, 0), (f"What's {self.ask}?", GOLD, 0)], t, size=104)
        for i, (a, b) in enumerate(self.facts):              # the givens, two by two, all on screen while the clock runs
            k = prog(t, .25 + .12 * i, .25)
            x, y = X + (i % 2) * 380, 510 + (i // 2) * 144
            s2, c2 = surface()
            rr(c2, x, y, 356, 126, 18); fill(c2, (58, 24, 30), .95 * k, True); stroke(c2, CORAL, 3, .5 * k)
            img[:] = over(img, s2)
            C.text(img, a, "display", fit(a, "display", 46, 316), GREY, x + 20, y + 4, k)
            C.text(img, b, "display", fit(b, "display", 66, 316), IVORY, x + 20, y + 42, k)
        if not done:
            z = 1 + .12 * beat
            C.text(img, str(n), "display", int(300 * z), IVORY, cx, cy - 205 * z, 1, anchor="c")
        else:                                                # time: the obvious answer, crossed out
            k = ease_out(prog(el, 5.18, .22))
            s3, c3 = surface(); c3.set_line_cap(cairo.LINE_CAP_ROUND)
            for j, (x0, y0, x1, y1) in enumerate(((-200, -150, 200, 150), (200, -150, -200, 150))):
                kk = min(1, max(0, k * 2 - j))
                if kk > 0:
                    c3.move_to(cx + x0, cy + y0); c3.line_to(cx + x0 + (x1 - x0) * kk, cy + y0 + (y1 - y0) * kk); stroke(c3, CORAL, 30)
            img[:] = over(img, s3)
            C.text(img, self.trap, "display", fit(self.trap, "display", 150, 400), IVORY, cx, cy - 105, 1, anchor="c", shadow="dark")

    # ---- 3. the night before
    def _night(self, c, t, img, s):
        z = 1 + .012 * t
        c.save(); c.translate(490, 1250); c.scale(z, z); c.translate(-490, -1250)
        rr(c, 150, 640, 330, 360, 10); vgrad(c, 640, 1000, (38, 54, 104), (20, 30, 66)); c.fill()   # window
        c.save(); rr(c, 150, 640, 330, 360, 10); c.clip()
        glow(c, 385, 720, 150, IVORY, .35); c.arc(385, 720, 40, 0, TAU); fill(c, (236, 238, 226))
        c.arc(369, 710, 36, 0, TAU); fill(c, (44, 60, 110))
        for i, (bx, bh) in enumerate(((150, 130), (215, 190), (280, 110), (340, 160), (415, 220))):
            c.rectangle(bx, 1000 - bh, 60, bh); fill(c, (12, 18, 42))
            for r in range(int(bh / 34)):
                if self.win[i][r] > .45:
                    c.rectangle(bx + 12 + 22 * (r % 2), 1000 - bh + 14 + r * 34, 12, 14); fill(c, GOLD, .7)
        c.restore()
        rr(c, 150, 640, 330, 360, 10); stroke(c, (74, 92, 146), 10); c.move_to(315, 640); c.line_to(315, 1000); stroke(c, (74, 92, 146), 6)
        # calendar card: the red ring lands on "tomorrow"
        kt = prog(t, self.at("tomorrow") - .1, .3)
        rr(c, 560, 640, 290, 310, 16); fill(c, (238, 236, 228)); rr(c, 560, 640, 290, 60, 16); fill(c, CORAL); c.rectangle(560, 676, 290, 24); fill(c, CORAL)
        for i in range(12):
            gx, gy = 600 + (i % 4) * 70, 742 + (i // 4) * 70
            c.arc(gx, gy, 9, 0, TAU); fill(c, INK if i > 6 else GREY, .85 if i > 6 else .5)
            if i < 6:
                c.move_to(gx - 15, gy + 15); c.line_to(gx + 15, gy - 15); stroke(c, CORAL, 5, .7)
        if kt > 0:
            c.save(); c.translate(740, 812); q = 1 + .8 * (1 - ease_out(kt)); c.scale(q, q)
            c.arc(0, 0, 32, 0, TAU * ease_out(kt)); stroke(c, CORAL, 9); c.restore()
        # desk, lamp light, papers, laptop
        glow(c, 490, 1290, 560, SKY, .30 + .03 * math.sin(t * 9))
        c.rectangle(-200, 1420, W + 400, 600); vgrad(c, 1420, 1800, (46, 38, 58), (12, 10, 22)); c.fill()
        rr(c, 270, 1090, 440, 300, 16); fill(c, (30, 36, 60)); rr(c, 288, 1108, 404, 264, 8); vgrad(c, 1108, 1372, (176, 212, 255), (110, 156, 230)); c.fill()
        for i in range(6):                                   # notes scrolling by on the screen
            y = 1130 + (i * 46 - t * 60) % 236
            rr(c, 316, y, 150 + 170 * self.win[i][2], 14, 7); fill(c, (30, 54, 104), .55)
        c.move_to(230, 1420); c.line_to(270, 1390); c.line_to(710, 1390); c.line_to(750, 1420); c.close_path(); fill(c, (62, 72, 104))
        for x, r in ((150, -.16), (800, .14)):
            c.save(); c.translate(x, 1470); c.rotate(r)
            for j in range(3):
                rr(c, -90 + j * 7, -60 - j * 9, 180, 110, 4); fill(c, (214, 214, 222), .55 + .2 * j)
            for j in range(4):
                c.rectangle(-60, -64 + j * 20, 120, 5); fill(c, (90, 96, 120), .7)
            c.restore()
        # you, from behind, head sinking into your hands on "tomorrow"
        d = 26 * eio(kt) + 4 * math.sin(t * 2.2)
        body = (12, 14, 30)
        c.move_to(215, 2000); c.line_to(215, 1760); c.curve_to(215, 1540, 330, 1500, 490, 1494 + d * .3); c.curve_to(650, 1500, 765, 1540, 765, 1760); c.line_to(765, 2000); c.close_path()
        fill(c, body, 1, True); stroke(c, SKY, 6, .9)
        for q in (-1, 1):
            c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
            for col, w in ((SKY, 62), (body, 52)):
                c.move_to(490 + q * 215, 1600); c.line_to(490 + q * 185, 1470); c.line_to(490 + q * 88, 1392 + d); stroke(c, col, w)
        c.save(); c.translate(490, 1385 + d); c.scale(1, 1.12); c.arc(0, 0, 92, 0, TAU); c.restore(); fill(c, body, 1, True); stroke(c, SKY, 6, .9)
        c.restore()
        img[:] = over(img, s)
        mm = 47 + (1 if t >= self.at("can") else 0)
        C.text(img, f"11:{mm} PM", "headline", 54, CORAL, 705, 975, .95 if (t * 2) % 1 < .8 else .6, anchor="c")
        self.words(img, [("Your interview", IVORY, 0), ("is tomorrow.", GOLD, 0), ("Can you answer this?", IVORY, self.at("can") - .1, 64)], t)

    # ---- 4. the email
    def _rejection(self, c, t, img, s):
        kr, km = ease_out(prog(t, self.at("rejected") - .05, .25)), eio(prog(t, self.at("might") - .1, .5))
        cx, top = 490, 610
        glow(c, cx, 1050, 620, CORAL, .16 + .26 * kr)
        sh = 9 * math.sin(t * 60) * (1 - prog(t, self.at("rejected"), .4)) * (kr > 0)
        c.save(); c.translate(sh, 0)
        rr(c, 190, top, 600, 930, 70); fill(c, (18, 20, 28), 1, True); stroke(c, (120, 126, 142), 6)
        rr(c, 212, top + 22, 556, 886, 52); fill(c, (240, 240, 244))
        rr(c, 410, top + 40, 160, 32, 16); fill(c, (18, 20, 28))
        c.arc(282, top + 158, 38, 0, TAU); fill(c, (120, 128, 150))
        for i, (w, y) in enumerate(((440, 468), (380, 506), (450, 586), (300, 624))):
            rr(c, 262, top + y, w, 16, 8); fill(c, (150, 154, 168), .55)
        # the highlighter finds the one line that cost it
        if km > 0:
            rr(c, 252, top + 568, 476 * km, 88, 12); fill(c, GOLD, .55)
        c.restore()
        img[:] = over(img, s)
        C.text(img, "Recruiting", "display", 44, INK, 342 + sh, top + 118)
        C.text(img, "Your application", "display", 38, (96, 100, 116), 342 + sh, top + 166)
        C.text(img, "Unfortunately,", "display", 66, CORAL if kr > .5 else INK, 262 + sh, top + 240)
        C.text(img, "we won't be", "display", 48, INK, 262 + sh, top + 322)
        C.text(img, "moving forward.", "display", 48, INK, 262 + sh, top + 376)
        if kr > 0:                                           # the stamp
            z = 1 + .9 * (1 - kr)
            sp = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c4 = cairo.Context(sp)
            c4.translate(500, top + 780); c4.rotate(-.16); c4.scale(z, z); rr(c4, -240, -72, 480, 144, 16); fill(c4, (240, 240, 244), .92 * kr, True); stroke(c4, CORAL, 12, kr)
            img[:] = over(img, sp)
            spr = C.E.text_sprite("REJECTED", "headline", 84, CORAL)
            m = cv2.getRotationMatrix2D((spr.shape[1] / 2, spr.shape[0] / 2), math.degrees(.16), z)
            pw, ph = spr.shape[1], spr.shape[0]
            big = np.zeros((ph + 400, pw + 400, 4), np.uint8); big[200:200 + ph, 200:200 + pw] = spr
            m = cv2.getRotationMatrix2D((big.shape[1] / 2, big.shape[0] / 2), math.degrees(.16), z)
            big = cv2.warpAffine(big, m, (big.shape[1], big.shape[0]))
            C.E.blend(img, big, 500 - big.shape[1] / 2, top + 780 - big.shape[0] / 2, kr)
        self._camera(img, .97 + .012 * t, 2.4 * math.sin(t * .9 + .6), cy=1080)
        self.words(img, [("Got rejected", IVORY, 0), ("after the interview?", GOLD, 0), ("It might be this question.", IVORY, self.at("might") - .15, 60)], t)

    # ---- 5. the other door
    def _nontarget(self, c, t, img, s):
        kc = eio(prog(t, self.at("target") - .1, .5))         # the main gate shuts
        ko = eio(prog(t, self.at("then") - .05, .8))          # yours opens
        hz = 1180
        c.rectangle(0, hz, W, H - hz); vgrad(c, hz, H, (18, 48, 52), (4, 12, 14)); c.fill()
        # the campus gate
        lit = 1 - .75 * kc
        glow(c, 300, 1010, 420, GOLD, .42 * lit)
        for x in (110, 172, 392, 454):
            c.rectangle(x, 760, 38, hz - 760); vgrad(c, 760, hz, (70, 104, 108), (32, 58, 62)); c.fill()
        c.move_to(80, 760); c.line_to(300, 650); c.line_to(522, 760); c.close_path(); fill(c, (52, 84, 88), 1, True); stroke(c, MINT, 3, .5)
        c.rectangle(80, 740, 442, 26); fill(c, (80, 116, 120))
        c.rectangle(216, 830, 170, hz - 830); fill(c, mixc((20, 34, 38), (255, 226, 160), lit))
        for i in range(4):                                   # the others walking in
            u = .92 - i * .27 + t * .13
            if u < 1 and kc < 1:
                person(c, 300 - 250 * (1 - u), 1400 - 212 * u, 330 - 130 * u, (16, 34, 38), mixc(MINT, GOLD, lit), a=min(1, (1 - u) * 8) * (1 - kc), step=t * 7 + i)
        for q in (-1, 1):                                    # iron gates swinging shut in front of you
            w = 85 * kc
            x0 = 216 if q < 0 else 386 - w
            if w > 2:
                c.rectangle(x0, 830, w, hz - 830); fill(c, (10, 24, 28), .92, True); stroke(c, CORAL, 4, .9)
                for b in range(1, 4):
                    c.move_to(x0 + w * b / 4, 830); c.line_to(x0 + w * b / 4, hz); stroke(c, CORAL, 3, .7)
        # your door
        glow(c, 745, 1030, 200 + 380 * ko, GOLD, .1 + .75 * ko)
        c.rectangle(650, 840, 190, hz - 840); fill(c, mixc((22, 50, 54), (255, 232, 176), ko), 1, True); stroke(c, mixc((70, 110, 114), GOLD, ko), 8)
        if ko < 1:
            c.move_to(654, 844); c.line_to(654 + 182 * (1 - ko), 844 + 26 * ko); c.line_to(654 + 182 * (1 - ko), hz + 26 * ko); c.line_to(654, hz); c.close_path(); fill(c, (24, 56, 60), 1, True); stroke(c, (80, 120, 124), 3)
        if ko > 0:
            c.move_to(650, hz); c.line_to(840, hz); c.line_to(840 - 40 * 1, 1720); c.line_to(360, 1720); c.close_path()
            g = cairo.LinearGradient(0, hz, 0, 1720); g.add_color_stop_rgba(0, *rgba(GOLD, .6 * ko)); g.add_color_stop_rgba(1, *rgba(GOLD, 0)); c.set_source(g); c.fill()
        x = 560 + 90 * eio(prog(t, self.at("then"), 1.2))
        person(c, x, 1620 - 60 * eio(prog(t, self.at("then"), 1.2)), 400 - 30 * ko, (8, 18, 22), mixc(SKY, GOLD, ko), bag=True, step=t * 7 * (ko > 0))
        img[:] = over(img, s)
        C.text(img, "TARGET", "headline", 44, CORAL if kc > .5 else IVORY, 301, 692, 1, anchor="c")
        s2, c2 = surface(); yy = 1128 - 34 * ko
        rr(c2, x - 66, yy, 132, 62, 31); fill(c2, INK, .95, True); stroke(c2, GOLD, 4); img[:] = over(img, s2)
        C.text(img, "YOU", "headline", 44, GOLD, x, yy + 3, 1, anchor="c")
        self.words(img, [("Not at a", IVORY, 0), ("target school?", GOLD, 0), ("Don't miss this one.", IVORY, self.at("then"), 64)], t)

    # ---- 6. the offer, locked
    def _salary(self, c, t, img, s):
        ks, kp = ease_out(prog(t, self.at("salary") - .1, .35)), back(prog(t, self.at("prove") - .06, .24))
        cx, cy = 490, 1060
        glow(c, cx, cy, 640, GOLD if kp < .3 else CORAL, .24 + .12 * ks)
        r = random.Random(3)
        for i in range(26):                                  # notes raining behind the letter
            x, sp, ph, z = r.uniform(-40, W), r.uniform(240, 460), r.uniform(0, 1500), r.uniform(.55, 1.1)
            y = 560 + (ph + sp * t) % 1420
            c.save(); c.translate(x + 26 * math.sin(t * 2 + i), y); c.rotate(.6 * math.sin(t * 1.7 + i * 1.3)); c.scale(z, z * (.45 + .55 * abs(math.cos(t * 2.4 + i))))
            rr(c, -62, -30, 124, 60, 6); fill(c, (52, 150, 104), .55, True); stroke(c, MINT, 3, .5); c.arc(0, 0, 15, 0, TAU); stroke(c, MINT, 3, .5); c.restore()
        c.save()
        rr(c, 170 + 10, 640 + 14, 640, 850, 18); fill(c, (0, 0, 0), .4)
        rr(c, 170, 640, 640, 850, 18); vgrad(c, 640, 1490, (250, 248, 240), (226, 224, 214)); c.fill()
        c.rectangle(170, 640, 640, 16); fill(c, GOLD)
        for w, y in ((420, 868), (500, 902), (460, 1258), (500, 1296), (300, 1334)):
            rr(c, 230, y, w, 15, 7); fill(c, (150, 150, 156), .5)
        rr(c, 216, 950, 548, 252, 18); fill(c, (20, 58, 44), 1, True); stroke(c, GOLD, 6, .5 + .5 * ks)
        c.restore()
        img[:] = over(img, s)
        C.text(img, "OFFER", "headline", 88, INK, 230, 690)
        C.text(img, "Analyst, investment banking", "display", 38, (70, 74, 84), 230, 790)
        C.text(img, "Salary + bonus", "display", 50, IVORY, cx, 968, 1, anchor="c")
        n = int(t * 24)                                      # the figure never settles: no invented salary on screen
        dig = "".join(str((n * (3 + 2 * i) + 5 * i) % 10) for i in range(6))
        if kp <= .3:
            sp = np.zeros_like(img); C.text(sp, f"${dig[:3]},{dig[3:]}", "display", 112, GOLD, cx, 1046, 1, anchor="c")
            sp = cv2.GaussianBlur(sp, (0, 0), 13)
            img[:] = np.clip(img.astype(np.int16) + sp, 0, 255).astype(np.uint8)
        else:
            C.text(img, "$ ? ? ?", "display", 128, GOLD, cx, 1034, 1, anchor="c")
        if kp > 0:                                           # the padlock drops on "prove"
            s2, c2 = surface(); y = 1340 - 260 * (1 - min(1, kp))
            c2.translate(cx, y); c2.scale(.7 + .3 * kp, .7 + .3 * kp)
            glow(c2, 0, 0, 320, CORAL, .35)
            c2.arc(0, -72, 70, math.pi, 0); c2.line_to(70, -20); c2.move_to(-70, -72); c2.line_to(-70, -20); stroke(c2, (210, 214, 224), 30)
            rr(c2, -120, -40, 240, 190, 26); fill(c2, CORAL, 1, True); stroke(c2, (255, 170, 160), 5)
            c2.arc(0, 40, 24, 0, TAU); fill(c2, INK); c2.move_to(0, 46); c2.line_to(0, 98); c2.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c2, INK, 18)
            img[:] = over(img, s2)
        self._camera(img, 1.0 + .02 * kp, 1.6 * math.sin(t * 1.5), cy=1060)
        k = self.at("prove") - .1
        if t < k:
            self.words(img, [("You want the", IVORY, 0), ("banker salary?", GOLD, 0)], t)
        else:
            self.words(img, [("Prove it.", CORAL, k)], t, size=190)


DEMO = dict(ask="the goodwill", facts=[("Price paid", "$500M"), ("Book equity", "$300M"), ("Asset write-up", "$100M"), ("Tax rate", "25%")], trap="$100M")


def demo(kind):
    return Hook(kind, **DEMO) if kind == "clock" else Hook(kind)


def _timeline(kind):
    os.environ["REEL_NO_ASK"] = "1"
    film = dict(lines=[line(kind, DEMO["ask"])], display=[], tail=.4)
    work = C.BUILD / "out" / "hooks" / kind
    work.mkdir(parents=True, exist_ok=True)
    return film, work, F.timeline(film, work)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", action="store_true"); ap.add_argument("--clip"); ap.add_argument("--only")
    a = ap.parse_args()
    for kind in ([a.clip] if a.clip else [a.only] if a.only else KINDS):
        film, work, (voice, starts, tl) = _timeline(kind)
        h = demo(kind); hk = h.start(tl)
        print(kind, round(hk, 2), {k: round(v, 2) for k, v in h.w.items()})
        if not a.clip:
            fr = [cv2.resize(h.frame(hk * q), (360, 640), interpolation=cv2.INTER_AREA) for q in (0, .2, .4, .6, .8, .985)]
            cv2.imwrite(str(work.parent / f"{kind}.jpg"), np.hstack(fr), [cv2.IMWRITE_JPEG_QUALITY, 88])
            continue
        vid = work / "v.mp4"
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                                "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", str(vid)], stdin=subprocess.PIPE)
        for i in range(int(round(hk * FPS))):
            enc.stdin.write(h.frame(i / FPS).tobytes())
        enc.stdin.close(); enc.wait()
        n = int(hk * F.SR); v = np.zeros(n, np.float32); fx = np.zeros(n, np.float32)
        for m, s0 in zip(voice, starts):
            x = C.E.read_wav_mono(m["wav"]); i = int(s0 * F.SR); x = x[:n - i]; v[i:i + len(x)] += x
        for t0, name, g in h.events():
            x = F.snd(name, g); i = int(max(0, t0) * F.SR); x = x[:max(0, n - i)]; fx[i:i + len(x)] += x
        C.E.write_wav(work / "a.wav", np.clip(v + .35 * fx, -1, 1))
        out = work / f"hook-{kind}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(work / "a.wav"), "-c:v", "copy", "-af",
                        "loudnorm=I=-14.4:TP=-2", "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)], check=True)
        print(out)


if __name__ == "__main__":
    main()
