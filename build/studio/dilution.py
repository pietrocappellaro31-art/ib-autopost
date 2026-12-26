"""Dilution across funding rounds: multiply, don't add (26 Dec 2026 slot B, built 25 Dec 21:49 ET run; Gazette
constitution v1.0; pillar E, venture capital; complement to slot A's gross vs net: what investors keep after fees, then
what a founder keeps after rounds).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. Dilution compounds: you own 50%, two rounds each sell 20% of the company in new shares: 32%, not 30%. Binary numeric
   opening (30% or 32%?), a trap paid off (round two dilutes the first investors too: you lose 8 points, not 10), a
   repeatable rule (multiply what you keep). Never used (topics.md: pre-money 7 Dec, option pool 11 Dec, SAFE 12 Dec,
   liquidation preference 9 Dec; multi-round dilution never). 47.
2. Hurdle rate and catch-up (pillar B again, too close to A's waterfall the same day). 36.
3. IRR vs MOIC: used 14 Nov (inside 60 days). Rejected.
4. Pre-money vs post-money: used 7 Dec. Rejected.
5. Down round and the price per share: needs more assumptions in 40 s. 37.
Share reason: VC and startup interviews ask "you own X, after two rounds what's left?"; the 30% answer is the common slip.
Creative distance (repetition register): no tank, beam, window, tiles, column of value, ruler, glass or ring. A SHARE
TOWER of 1M-share bricks inside a fixed 100% frame: new bricks are issued on top (the tower grows past 100%), then the
tower is SQUEEZED back into the frame, and every holder's band thins. Ghost outlines show the steps 50, 40, 32.

MODEL (hypothetical; each round sells 20% of the post-money company in new shares; no option pool, no secondaries;
locked): 16M shares, you hold 8M (50%), other holders 8M. Round 1 issues 4M (4 / 20 = 20%): you 8 / 20 = 40%.
Round 2 issues 5M (5 / 25 = 20%): you 8 / 25 = 32%, Series A 4 / 25 = 16%. The trap 30% = 50% x (1 - 20% - 20%).
Every share counter counts LANDED bricks; ownership percentages are shown only when the tower sits in its 100% frame
(the completed state), and they change on the squeeze's last frame.

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; every text 40 px or more. No real images.

    python3 build/studio/dilution.py [--stills '{"name": t}'] [--audit]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY, LAV = (246, 242, 252), (196, 186, 214), (172, 160, 206)
BG0, BG1 = (44, 22, 70), (12, 6, 22)                   # deep violet: distinct from wine, slate, forest, indigo, teal
GOLD, MINT, SKY, CORAL = (255, 204, 92), (120, 232, 190), (150, 204, 255), (255, 128, 110)
OTHER = (118, 106, 156)
INKD = (30, 14, 40)

YOU, OTH, RA, RB = 8, 8, 4, 5
N0, N1, N2 = YOU + OTH, YOU + OTH + RA, YOU + OTH + RA + RB
assert (N0, N1, N2) == (16, 20, 25) and RA / N1 == .2 and RB / N2 == .2
assert YOU / N0 == .5 and YOU / N1 == .4 and YOU / N2 == .32 and RA / N2 == .16
assert round(.5 * .8 * .8, 4) == .32 and round(.5 * (1 - .2 - .2), 4) == .3
HOLD = ["you"] * YOU + ["oth"] * OTH + ["a"] * RA + ["b"] * RB
COL = dict(you=GOLD, oth=OTHER, a=MINT, b=SKY)

X, TW = 124, 736
FR_TOP, FR_BOT = 660, 1380                              # the 100% frame
FH = FR_BOT - FR_TOP
TX0, TX1 = 310, 640                                     # tower (26 Dec polish: wider)
LBX = 658                                               # band labels (left-aligned, to x <= 860)

AUDIT = []


def text(img, s, role, size, color, x, y, alpha=1.0, anchor="l", shadow=None, t=None):
    w = C.text(img, s, role, size, color, x, y, alpha, anchor=anchor, shadow=shadow)
    if AUDIT is not None and alpha > .05 and s:
        x0 = x - (w / 2 if anchor == "c" else w if anchor == "r" else 0)
        AUDIT.append((t, s, round(x0), round(x0 + w), round(y), round(y + size)))
    return w


def eio(x):
    x = min(1, max(0, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, k):
    return a + (b - a) * k


def lerp_c(a, b, k):
    return tuple(int(a[q] + (b[q] - a[q]) * k) for q in range(3))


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
    g = cairo.RadialGradient(470, 1000, 40, 470, 1000, 760)
    g.add_color_stop_rgba(0, *rgba((120, 70, 170), .22)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_line_width(1)
    for k in range(0, H, 60):
        c.move_to(0, k); c.line_to(W, k); c.set_source_rgba(1, 1, 1, .018); c.stroke()
    return over(np.zeros((H, W, 3), np.uint8), s)


def render(stills=None, audit=False):
    global AUDIT
    AUDIT = [] if audit else None
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["dilution"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    T = {}
    T["fifty"] = w("L1", "fifty"); T["rounds"] = w("L1", "rounds"); T["o30"] = w("L1", "thirty"); T["o32"] = w("L1", "thirty", 1)
    T["l2"] = L["L2"]["a"]; T["eight2"] = w("L2", "eight"); T["issues"] = w("L2", "issues"); T["four"] = w("L2", "four"); T["l2e"] = L["L2"]["b"]
    T["l3"] = L["L3"]["a"]; T["bigger"] = w("L3", "bigger"); T["forty"] = w("L3", "forty")
    T["l4"] = L["L4"]["a"]; T["five"] = w("L4", "five"); T["eight4"] = w("L4", "eight"); T["thirty4"] = w("L4", "thirty")
    T["l5"] = L["L5"]["a"]; T["adding"] = w("L5", "adding"); T["lose"] = w("L5", "takes"); T["pts"] = w("L5", "points", 1); T["ten"] = w("L5", "ten", 2)
    T["first"] = -10.0
    T["l6"] = L["L6"]["a"]; T["mult"] = w("L6", "multiply"); T["x1"] = w("L6", "times"); T["x2"] = w("L6", "times", 1); T["eq"] = w("L6", "thirty"); T["rule"] = w("L6", "each")
    T["cta"] = L["L8"]["a"] - .15
    # 26 Dec polish: the hypothetical third round is cut (a reviewer read it as a contradiction with the 32% tower)
    T["l7"] = L["L8"]["a"]; T["comp"] = T["x3"] = T["keep"] = 1e9
    BG = background()

    # ---------------- the brick model
    DROP = .32
    land = [.02 + .03 * i for i in range(N0)]
    r1a, r1b = T["issues"] - .05, max(T["four"] + .9, T["l2e"] - .05)
    land += [r1a + (r1b - r1a) * k / (RA - 1) for k in range(RA)]
    r2a, r2b = T["five"] - .05, max(T["five"] + .9, T["eight4"] - .55)
    land += [r2a + (r2b - r2a) * k / (RB - 1) for k in range(RB)]
    land = [x + DROP for x in land]                    # land[i] = the frame brick i touches down
    SQ = .6
    sq1a = max(land[N1 - 1] + .25, T["bigger"] - .25)
    sq1 = (sq1a, sq1a + SQ)
    sq2a = max(land[N2 - 1] + .2, T["eight4"] - .35)
    sq2 = (sq2a, sq2a + SQ)
    assert sq1[1] < T["forty"] + .1, (sq1, T["forty"])
    assert sq2[1] < T["thirty4"] + .1, (sq2, T["thirty4"])
    S0, S1, S2 = FH / N0, FH / N1, FH / N2

    def scale(t):
        if t < sq1[0]:
            return S0
        if t < sq1[1]:
            return lerp(S0, S1, eio((t - sq1[0]) / SQ))
        if t < sq2[0]:
            return S1
        if t < sq2[1]:
            return lerp(S1, S2, eio((t - sq2[0]) / SQ))
        return S2

    def landed(t):
        return sum(1 for x in land if t >= x)

    def stable(t):
        """the tower sits in its 100% frame: the completed state on which ownership is defined"""
        if t < land[N0] - DROP - .02:
            return 0
        if t < sq1[1]:
            return None
        if t < land[N1] - DROP - .02:
            return 1
        if t < sq2[1]:
            return None
        return 2

    def pct(h, st):
        n = (N0, N1, N2)[st]
        cnt = dict(you=YOU, oth=OTH, a=RA, b=RB)[h]
        return round(100 * cnt / n)

    def band(h, t):
        idx = [i for i, x in enumerate(HOLD) if x == h and t >= land[i]]
        if not idx:
            return None
        s = scale(t)
        return FR_BOT - (idx[-1] + 1) * s, FR_BOT - idx[0] * s, len(idx)

    def tower(img, t):
        s, c = surface()
        sc = scale(t)
        # the 100% frame: a bracket on the tower's left
        kf = ease_out(prog(t, .2, .4))
        c.set_line_width(4); c.set_source_rgba(*rgba(LAV, .8 * kf))
        c.move_to(TX0 - 8, FR_TOP); c.line_to(TX0 - 18, FR_TOP); c.line_to(TX0 - 18, FR_BOT); c.line_to(TX0 - 8, FR_BOT); c.stroke()
        over_ = None
        ntop = FR_BOT - landed(t) * sc
        if ntop < FR_TOP - 2:                         # the tower over 100%: the excess marked
            over_ = ntop
            c.set_dash([10, 8]); c.set_line_width(3); c.set_source_rgba(*rgba(CORAL, .8))
            c.move_to(TX0 - 18, FR_TOP); c.line_to(TX1 + 20, FR_TOP); c.stroke(); c.set_dash([])
        # ghost outlines (the trap and the formula)
        def ghost(frac, col, a, dash=False, fill=None, lo=None):
            if a <= 0:
                return
            y = FR_BOT - frac * FH
            if fill is not None:
                y2 = FR_BOT - lo * FH
                c.rectangle(TX0 - 6, y, TX1 - TX0 + 12, y2 - y)
                c.set_source_rgba(*rgba(fill, (.38 + .2 * math.sin(2 * math.pi * t / 1.1)) * a)); c.fill()
            c.set_line_width(5 if not dash else 4)
            if dash:
                c.set_dash([14, 10])
            c.set_source_rgba(*rgba(col, a)); c.move_to(TX0 - 10, y); c.line_to(TX1 + 10, y); c.stroke(); c.set_dash([])
        kt = ease_out(prog(t, T["lose"] - .1, .3)) * (1 - prog(t, T["l6"] - .3, .25))
        ghost(.40, GOLD, kt, fill=CORAL, lo=.32)
        k6 = 1 - prog(t, T["l7"] - .2, .3)
        ghost(.50, IVORY, k6 * ease_out(prog(t, T["mult"] - .1, .3)))
        ghost(.40, IVORY, k6 * ease_out(prog(t, T["x1"] - .1, .3)))
        k7 = ease_out(prog(t, T["x3"] - .1, .3)) * (1 - prog(t, T["cta"] - .3, .25))
        f7 = lerp(.32, .256, eio(prog(t, T["x3"], T["keep"] - T["x3"] + .2)))      # hypothetical round 3: you slide from 32% to 25.6%

        # bricks
        for i, h in enumerate(HOLD):
            if t < land[i] - DROP:
                continue
            u = prog(t, land[i] - DROP, DROP)
            y1 = FR_BOT - i * sc
            y0 = y1 - sc
            dy = -90 * (1 - u * u) if u < 1 else 0
            a = min(1, .2 + u * 1.4)
            col = COL[h]
            glow = 0.0
            kb_ = i - HOLD.index(h)                    # position inside its band, bottom first
            rip = lambda t0, step=.08, g=.55: g * math.exp(-((t - t0 - step * kb_) / .16) ** 2)
            if h == "you":                              # the founder's band counted, then lit on each new percentage
                glow = max(rip(T["fifty"]), rip(T["eight2"], .11, .6), rip(sq1[1], .05), rip(sq2[1], .05), rip(T["keep"] - .2, .06))
            if h == "a":
                glow = rip(T["first"] - .1, .1, .6)
            sweep = 0.0                                 # a slow light sweep up the tower in the hook and on the end card
            for a0, a1, per in ((1.3, T["l2"] - .3, 1.8), (T["l6"] - .3, T["x1"] + .3, 1.6), (T["adding"] + .5, T["lose"] + .3, 1.7), (T["rule"] - .2, T["cta"] - .2, 1.7), (T["comp"] - .2, T["comp"] + 1.4, 1.6), (T["cta"] + .3, total, 1.7)):
                if a0 <= t <= a1:
                    ph = ((t - a0) % per) / per
                    sweep = .28 * math.exp(-((i / N2 - ph * 1.3 + .15) / .08) ** 2)
            glow = max(glow, sweep)
            col = lerp_c(col, (255, 252, 240), glow)
            rrect(c, TX0, y0 + dy + 2, TX1, y1 + dy - 2, min(8, sc / 4))
            gr = cairo.LinearGradient(0, y0 + dy, 0, y1 + dy)
            gr.add_color_stop_rgba(0, *rgba(col, a)); gr.add_color_stop_rgba(1, *rgba(lerp_c(col, (20, 10, 30), .35), a))
            c.set_source(gr); c.fill()
            if u >= 1 and t - land[i] < .25:            # a touch-down flash
                k = 1 - (t - land[i]) / .25
                rrect(c, TX0 - 4, y0 - 2, TX1 + 4, y1 + 2, 9)
                c.set_source_rgba(*rgba(IVORY, .6 * k)); c.set_line_width(3); c.stroke()
        if k7 > 0:                                      # drawn over the bricks: the slice round 3 would take from you
            c.rectangle(TX0 - 6, FR_BOT - .32 * FH, TX1 - TX0 + 12, (.32 - f7) * FH)
            c.set_source_rgba(*rgba(SKY, .55 * k7)); c.fill()
        ghost(f7, SKY, k7, dash=True)
        img[:] = over(img, s)
        # labels: name, and ownership only in the 100% frame (else the share count)
        st = stable(t)
        ka = ease_out(prog(t, .5, .4))
        names = dict(you="YOU", oth="OTHERS", a="ROUND 1", b="ROUND 2")
        for h in ("you", "oth", "a", "b"):
            bd = band(h, t)
            if not bd:
                continue
            y0, y1, n = bd
            yc = (y0 + y1) / 2
            kb = ka * ease_out(prog(t, land[HOLD.index(h)], .25))
            col = COL[h] if h != "oth" else LAV
            rnd = dict(you=0, oth=0, a=1, b=2)[h]
            if rnd and n < (RA if h == "a" else RB) and st is None:
                continue                                # an incoming round is labelled once all its bricks have landed
            if st is None or (h == "a" and st == 0) or (h == "b" and st < 2):
                val, vcol = f"{n}M sh", GREY
            else:
                val, vcol = f"{pct(h, st)}%", col
            text(img, names[h], "headline", 46, col, LBX, yc - 58, kb, shadow="dark", t=t)
            text(img, val, "display", 62, vcol, LBX, yc - 12, kb, shadow="dark", t=t)
        # left column: 100% and the share counter
        ntop_ = FR_BOT - landed(t) * scale(t)
        ov = ntop_ < FR_TOP - 2                        # while new shares sit above the frame, the old line is not 100% any more
        text(img, "100%", "display", 58, LAV, X, FR_TOP - 8, (0 if ov else 1) * ease_out(prog(t, T["l2"] - .2, .3)) * (1 - prog(t, T["cta"] - .3, .25)), shadow="dark", t=t)
        # what 100% stands for: the share total of the last completed state (the dashed line while the tower grows)
        ntot = N0 if t < sq1[1] else N1 if t < sq2[1] else N2
        k100 = ease_out(prog(t, T["l2"] - .2, .3)) * (1 - prog(t, T["l5"] - .2, .25))
        if over_ is not None:                          # the old total, struck, sits on the old line until the squeeze
            wt = text(img, f"{ntot}M", "display", 56, CORAL, X, FR_TOP - 8, k100, shadow="dark", t=t)
        else:
            wt = text(img, f"= {ntot}M", "display", 50, LAV, X, FR_TOP + 56, k100, shadow="dark", t=t)
        if over_ is not None and k100 > 0:              # the old total struck while new shares pile on top; the new total under it
            sub, cc = surface()
            cc.move_to(X - 4, FR_TOP - 8 + 32); cc.line_to(X + wt + 4, FR_TOP - 8 + 32)
            cc.set_source_rgba(*rgba(CORAL, k100)); cc.set_line_width(6); cc.stroke()
            img[:] = over(img, sub)
        kc = ease_out(prog(t, T["l2"] - .1, .3)) * (1 - prog(t, T["l5"] - .2, .25))
        if kc > 0:
            text(img, "SHARES", "headline", 48, GREY, X, 1214, kc, shadow="dark", t=t)
            text(img, f"{landed(t)}M", "display", 88, IVORY, X, 1266, kc, shadow="dark", t=t)
        k1 = ka * (1 - prog(t, T["l5"] - .2, .25))
        text(img, "1 brick = 1M shares", "headline", 52, GREY, 470, 1394, k1, anchor="c", shadow="dark", t=t)
        # the trap labels
        if kt > 0:
            text(img, "was 40%", "headline", 52, GOLD, X, FR_BOT - .40 * FH - 54, kt, shadow="dark", t=t)
            text(img, "-8 pts", "display", 56, CORAL, X, FR_BOT - .40 * FH + 2, kt * ease_out(prog(t, T["pts"] - .2, .25)), shadow="dark", t=t)
        if k6 > 0:
            text(img, "50%", "display", 58, IVORY, X, FR_BOT - .50 * FH - 28, k6 * ease_out(prog(t, T["mult"] - .1, .3)), shadow="dark", t=t)
            text(img, "40%", "display", 58, IVORY, X, FR_BOT - .40 * FH - 28, k6 * ease_out(prog(t, T["x1"] - .1, .3)), shadow="dark", t=t)
            text(img, "32%", "display", 58, GOLD, X, FR_BOT - .32 * FH + 8, k6 * ease_out(prog(t, T["x2"] - .1, .3)), shadow="dark", t=t)
        if k7 > 0:
            text(img, "32%", "display", 58, GOLD, X, FR_BOT - .32 * FH - 28, k7, shadow="dark", t=t)
            text(img, "25.6%", "display", 56, SKY, X, FR_BOT - f7 * FH + 6, k7 * ease_out(prog(t, T["keep"] - .1, .25)), shadow="dark", t=t)

    def pills(img, t, yb, a, resolved, ph=104):
        for i, lab in enumerate(("30%", "32%")):
            x0 = 124 + i * 340
            kk = T["o30"] if i == 0 else T["o32"]
            pul = 0 if resolved else math.sin(math.pi * min(1, prog(t, kk - .1, .8)))
            pin = ease_out(prog(t, .05 + .15 * i, .25)) if not resolved else 1.0
            win = resolved and i == 1
            y0 = yb + 40 * (1 - pin)
            sub, cc = surface()
            rrect(cc, x0, y0, x0 + 320, y0 + ph, 34)
            cc.set_source_rgba(*rgba(GOLD if win else ((70, 40, 100) if pul < .01 else (110, 70, 150)), .96 * a * pin)); cc.fill_preserve()
            cc.set_source_rgba(*rgba(CORAL if i == 0 else GOLD, (.6 + .4 * pul) * a * pin)); cc.set_line_width(4 + 3 * pul); cc.stroke()
            img[:] = over(img, sub)
            text(img, lab, "display", 78, INKD if win else IVORY, x0 + 160, y0 + 10, a * pin, anchor="c", t=t)
            if resolved:
                tag = "ADDED" if i == 0 else "MULTIPLIED"
                text(img, tag, "headline", 48, CORAL if i == 0 else GOLD, x0 + 160, y0 + ph + 8, a, anchor="c", shadow="dark", t=t)
                sub, cc = surface()
                cc.move_to(x0 + 50, y0 + ph / 2); cc.line_to(x0 + 270, y0 + ph / 2)
                if i == 0:
                    cc.set_source_rgba(*rgba(CORAL, a)); cc.set_line_width(7); cc.stroke()
                img[:] = over(img, sub)

    def header(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW))
        def two(l1, c1, l2, c2, a, a2=None, s1=92, s2=92):
            text(img, l1, "display", FF(l1, s1), c1, X, 250, a, shadow="dark", t=t)
            text(img, l2, "display", FF(l2, s2), c2, X, 360, a if a2 is None else a2, shadow="dark", t=t)
        seg = lambda a0, a1: ease_out(prog(t, a0 - .1, .2)) * (1 - prog(t, a1 - .3, .2))
        if t < T["l2"] - .1:
            a = 1 - prog(t, T["l2"] - .3, .2)
            k_ = "FOUNDER  |  HYPOTHETICAL"
            text(img, k_, "headline", min(50, fit(k_, "headline", 50, TW - 10)), MINT, X, 244, a, shadow="dark", t=t)
            text(img, "You own 50%.", "display", 96, IVORY, X, 296, a, shadow="dark", t=t)
            s_ = "2 rounds each sell 20%"
            text(img, s_, "headline", min(60, fit(s_, "headline", 60, TW)), MINT, X, 402, a, shadow="dark", t=t)
            text(img, "You end with?", "display", 76, GOLD, X, 468, a, shadow="dark", t=t)
            pills(img, t, 552, a, False, 98)
        elif t < T["l3"] - .1:
            a = seg(T["l2"], T["l3"])
            if t < T["issues"] - .4:
                two("16M shares,", IVORY, "8M are yours", GOLD, a, a * ease_out(prog(t, T["eight2"] - .1, .25)))
            else:
                two("Round 1 sells 20%:", IVORY, "4M new shares", MINT, ease_out(prog(t, T["issues"] - .4, .2)), ease_out(prog(t, T["issues"] - .1, .25)))
        elif t < T["l4"] - .1:
            a = seg(T["l3"], T["l4"])
            two("Still 8M shares,", IVORY, "8 of 20 = 40%", GOLD, a, a * ease_out(prog(t, sq1[1] - .05, .2)))
        elif t < T["l5"] - .1:
            a = seg(T["l4"], T["l5"])
            two("Round 2: 5M more.", IVORY, "8 of 25 = 32%", GOLD, a, a * ease_out(prog(t, sq2[1] - .05, .2)))
        elif t < T["l6"] - .1:
            a = seg(T["l5"], T["l6"])
            two("Why not 30%?", IVORY, "Round 2 hits your 40%", GOLD, a, a * ease_out(prog(t, T["lose"] - .1, .25)))
            r1 = "Adding: 50 - 10 - 10 = 30%"
            r2 = "Real: 50 - 10 - 8 = 32%"
            ka_ = a * ease_out(prog(t, T["adding"] - .1, .25))
            kr_ = a * ease_out(prog(t, T["pts"] - .3, .25))
            sz_ = min(60, fit(r1, "display", 60, TW - 6))
            wr = text(img, r1, "display", sz_, CORAL, X, 486, ka_, shadow="dark", t=t)
            if kr_ > 0:
                sub, cc = surface()
                cc.move_to(X, 486 + sz_ * .55); cc.line_to(X + wr * kr_, 486 + sz_ * .55)
                cc.set_source_rgba(*rgba(CORAL, a)); cc.set_line_width(6); cc.stroke()
                img[:] = over(img, sub)
            text(img, r2, "display", sz_, GOLD, X, 566, kr_, shadow="dark", t=t)
        elif t < T["l7"] - .1:
            a = seg(T["l6"], T["l7"])
            text(img, "Multiply, don't add:", "display", FF("Multiply, don't add:", 92), IVORY, X, 250, a, shadow="dark", t=t)
            parts = [("50%", T["l6"] + .3), (" x 0.8", T["x1"] - .1), (" x 0.8", T["x2"] - .1), (" = 32%", T["eq"] - .1)]
            full = "".join(p for p, _ in parts)
            sz = FF(full, 92)
            xx = X
            for p, tt in parts:
                xx += text(img, p, "display", sz, GOLD, xx, 360, a * ease_out(prog(t, tt, .2)), shadow="dark", t=t)
            r_ = "Each round: you keep 80%"                 # 26 Dec polish: the rule to repeat in an interview
            rsz = min(64, fit(r_, "display", 64, TW))
            text(img, r_, "display", rsz, MINT, X, 470, a * ease_out(prog(t, T["rule"] - .1, .3)), shadow="dark", t=t)
            r_ = "of what you had."
            text(img, r_, "display", rsz, MINT, X, 470 + rsz + 14, a * ease_out(prog(t, T["rule"] - .1, .3)), shadow="dark", t=t)
        elif t < T["cta"] - .1:
            a = seg(T["l7"], T["cta"])
            two("Third round of 20%?", IVORY, "32% x 0.8 = 25.6%", SKY, a, a * ease_out(prog(t, T["x3"] - .2, .25)))

    def cta(img, t):
        ac = ease_out(prog(t, T["cta"] - .05, .3))
        if ac <= 0:
            return
        text(img, "Send this to a friend", "display", min(84, fit("Send this to a friend", "display", 84, TW)), IVORY, X, 250, ac, shadow="dark", t=t)
        text(img, "with a superday", "display", 84, GOLD, X, 342, ac, shadow="dark", t=t)
        text(img, "coming up.", "display", 84, GOLD, X, 434, ac, shadow="dark", t=t)
        k2 = ac * ease_out(prog(t, T["cta"] + .4, .4))
        s_ = "50% to 32%, not 30%"
        text(img, s_, "display", min(64, fit(s_, "display", 64, TW)), IVORY, X, 534, k2, shadow="dark", t=t)
        s_ = "Hypothetical; no option pool."
        text(img, s_, "headline", min(52, fit(s_, "headline", 52, TW)), GREY, 470, 1394, ac * ease_out(prog(t, T["cta"] + .8, .3)), anchor="c", shadow="dark", t=t)

    GL = np.zeros((H + 400, W + 400), np.float32)
    cv2.circle(GL, (W // 2 + 200, H // 2 + 200), 420, 1.0, -1)
    GL = cv2.GaussianBlur(GL, (0, 0), 160) * 22

    def draw(t):
        dx, dy = int(200 + 150 * math.sin(t / 3.1)), int(200 + 120 * math.cos(t / 3.7))
        img = np.clip(BG.astype(np.float32) + GL[dy:dy + H, dx:dx + W, None] * np.array([1.0, .4, .7], np.float32), 0, 255).astype(np.uint8)
        tower(img, t)
        header(img, t)
        cta(img, t)
        return img

    meta = dict(total=total, T={k_: round(float(v), 2) for k_, v in T.items()}, sq1=sq1, sq2=sq2,
                land=[round(x, 2) for x in land[N0 - 1:]])
    if audit:
        for i in range(int(total * 4)):
            draw(i / 4)
        bad = [b for b in AUDIT if b[2] < 120 or b[3] > 860 or b[4] < 240 or b[5] > 1450]
        meta["audit"] = dict(boxes=len(AUDIT), bad=bad[:30], n_bad=len(bad))
        return meta
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"dl_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = [(0.0, "glow", .5)] + [(land[i], "type", .18) for i in range(0, N0, 2)]
    events += [(T["o30"], "type", .3), (T["o32"], "type", .3)]
    events += [(land[i], "stamp", .3) for i in range(N0, N2)]
    events += [(sq1[0], "creak", .45), (sq1[1], "lock", .4), (sq2[0], "creak", .45), (sq2[1], "lock", .4)]
    events += [(T["lose"], "paper", .3), (T["eq"], "zero", .35), (T["cta"], "settle", .35)]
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
    audio = F.mix(work, voice, starts, events, total, music, (T["l6"] - .5, T["l6"]))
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
    ap.add_argument("--audit", action="store_true")
    a = ap.parse_args()
    print(json.dumps(render(json.loads(a.stills) if a.stills else None, a.audit), indent=1, default=str))
