"""Sum of the parts: value each business at its own multiple, never at the average multiple (27 Dec 2026 slot A, built
26 Dec 13:49 ET run; Gazette constitution v1.0; pillar A, investment banking).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. Sum of the parts with the average-multiple trap: steel $80M EBITDA at 6x, software $20M at 15x. Averaging the
   multiples (10.5x on $100M = $1,050M) overstates the SOTP ($480M + $300M = $780M) by $270M; the blended multiple is
   EBITDA-weighted, 7.8x. Binary numeric opening, a trap with a visual cause (the flat lid gives software's multiple to
   steel's EBITDA), a repeatable rule. Never used (topics.md has no SOTP or conglomerate line). 47.
2. Accretion / dilution with debt funding: accretion was used 18 Nov (inside 60 days). Rejected.
3. Treasury stock method: used 9 Nov (inside 60 days). Rejected.
4. Purchase price allocation and goodwill with asset write-ups: needs the deferred tax line to be complete; 45 s is
   tight. 40.
5. Interest coverage and debt capacity: a definition more than a trap; weak payoff. 33.
Share reason: "why can't you just average the peer multiples?" is a standard follow-up on a conglomerate or a
multi-segment comps question; the picture (width x height = area) is a rule a friend can repeat in an interview.
Creative distance (repetition register, last ten rows): no tank, beam, window, ring, glass, share tower, coin splitter
or tile count on an EV track. The 25 Dec forward-multiple Reel counted EBITDA tiles inside an EV; here value is an
AREA (Marimekko blocks: width = EBITDA, height = multiple) and the signature is a flat lid that breaks and snaps to
each block's own height while the phantom slab falls away. New palette: olive graphite with steel blue and mint.

MODEL (hypothetical; locked): steel EBITDA 80 at 6.0x = 480; software 20 at 15.0x = 300; SOTP 780. Shortcut lid
10.5x (simple average) x 100 = 1,050. Steel lid 10.5 -> 6 removes 80 x 4.5 = 360 (1,050 -> 690); software lid
10.5 -> 15 adds 20 x 4.5 = 90 (690 -> 780). 1,050 - 780 = 270. Blended 780 / 100 = 7.8x. The readout is computed every
frame from the two lid heights (value = 80 x lidS + 20 x lidW), so the number moves only with the lid; labels name a
state only once it is complete.

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; every text 40 px or more. No real images.

    python3 build/studio/sotp.py [--stills '{"name": t}'] [--audit]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY = (246, 244, 230), (196, 196, 170)
BG0, BG1 = (40, 44, 28), (10, 12, 6)                    # olive graphite: distinct from espresso, violet, slate, wine, teal
STEEL, MINT, CORAL, GOLD = (126, 168, 222), (110, 226, 176), (255, 118, 98), (255, 204, 92)
INKD = (16, 18, 8)

E_S, M_S, E_W, M_W = 80, 6.0, 20, 15.0                  # $M EBITDA, multiple
AVG = (M_S + M_W) / 2
V_S, V_W = E_S * M_S, E_W * M_W
SOTP = V_S + V_W
NAIVE = (E_S + E_W) * AVG
BLEND = SOTP / (E_S + E_W)
assert (AVG, V_S, V_W, SOTP, NAIVE, BLEND) == (10.5, 480, 300, 780, 1050, 7.8)
assert E_S * (AVG - M_S) == 360 and E_W * (M_W - AVG) == 90 and NAIVE - SOTP == 270

X, TW = 124, 736
BASE = 1380                                              # chart baseline
YS = 47                                                  # px per 1.0x
PX = 7.0                                                 # px per $1M of EBITDA
SX0 = 140; SX1 = SX0 + E_S * PX                          # steel 140 .. 700
GAP = 14
WX0 = SX1 + GAP; WX1 = WX0 + E_W * PX                    # software 714 .. 854
yof = lambda m: BASE - m * YS

AUDIT = []
ROT = {}


def text(img, s, role, size, color, x, y, alpha=1.0, anchor="l", shadow="dark", t=None):
    w = C.text(img, s, role, size, color, x, y, alpha, anchor=anchor, shadow=shadow)
    if AUDIT is not None and alpha > .05 and s:
        x0 = x - (w / 2 if anchor == "c" else w if anchor == "r" else 0)
        AUDIT.append((t, s, round(x0), round(x0 + w), round(y), round(y + size), size))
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
    g = cairo.RadialGradient(480, 1100, 40, 480, 1100, 800)
    g.add_color_stop_rgba(0, *rgba((120, 130, 70), .20)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_line_width(1)
    for m in range(1, 16):                                # faint multiple grid behind the chart
        y = yof(m)
        c.move_to(SX0 - 10, y); c.line_to(WX1 + 30, y); c.set_source_rgba(1, 1, 1, .025 if m % 5 else .05); c.stroke()
    return over(np.zeros((H, W, 3), np.uint8), s)


def render(stills=None, audit=False):
    global AUDIT
    AUDIT = [] if audit else None
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["sotp"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    T = {}
    T["steel"] = w("L1", "steel"); T["six"] = w("L1", "six"); T["soft"] = w("L1", "software"); T["fifteen"] = w("L1", "fifteen")
    T["worth"] = w("L1", "worth"); T["o780"] = w("L1", "seven"); T["o1050"] = w("L1", "billion")
    T["l2"] = L["L2"]["a"]; T["width"] = w("L2", "width"); T["height"] = w("L2", "height"); T["area"] = w("L2", "area")
    T["l3"] = L["L3"]["a"]; T["avg"] = w("L3", "averages"); T["half"] = w("L3", "half"); T["lid"] = w("L3", "billion")
    T["l4"] = L["L4"]["a"]; T["drops"] = w("L4", "drops"); T["vanish"] = w("L4", "vanishes"); T["s480"] = L["L4"]["b"]
    T["l5"] = L["L5"]["a"]; T["rises"] = w("L5", "rises"); T["ninety"] = w("L5", "ninety"); T["w300"] = L["L5"]["b"]
    T["l6"] = L["L6"]["a"]; T["add"] = w("L6", "add"); T["sum780"] = w("L6", "seven"); T["high"] = w("L6", "shortcut")
    T["l7"] = L["L7"]["a"]; T["blend"] = w("L7", "blended"); T["value"] = w("L7", "value")
    T["cta"] = L["L8"]["a"] - .15
    BG = background()

    # ---------------- the state model: block heights (rise in the hook) and the two lid heights
    def blocks(t):
        hs = M_S * eio(prog(t, 0, .5))                    # both blocks stand within the first second (motion at once)
        hw = M_W * eio(prog(t, .15, .55))
        return hs, hw

    LID_IN = (T["avg"] - .1, T["half"] + .5 - T["avg"])    # round 8: the two block tops slide together and meet at 10.5x
    DROP = (T["l4"] + .3, 1.2)                          # steel lid 10.5 -> 6
    RISE = (T["rises"] - .1, .8)                           # software lid 10.5 -> 15

    def lids(t):
        """(lid present 0..1, steel lid, software lid) in multiples; None before the lid exists"""
        if t < LID_IN[0]:
            return 0.0, None, None
        k = eio(prog(t, *LID_IN))
        ls = lerp(M_S, AVG, k); lw = lerp(M_W, AVG, k)        # averaging, drawn: 6x rises and 15x falls to meet
        k = ease_out(prog(t, LID_IN[0], .3))                  # (presence alpha)
        ls = lerp(ls, M_S, eio(prog(t, *DROP)))
        lw = lerp(lw, M_W, eio(prog(t, *RISE)))
        return k, ls, lw

    lid_done = LID_IN[0] + LID_IN[1]
    drop_done = DROP[0] + DROP[1]
    rise_done = RISE[0] + RISE[1]
    assert lid_done < T["l4"] and drop_done < T["l5"] and rise_done < T["l6"], (lid_done, drop_done, rise_done, T)

    SL0 = T["blend"] - .2                                  # L7: software's slab above 7.8x moves onto steel (equal areas)
    SL1 = SL0 + 2.0
    assert SL1 < T["cta"] - .5

    def value_now(t):
        k, ls, lw = lids(t)
        if ls is None:
            return None
        return E_S * min(ls, 10.5 if t < DROP[0] else ls) + E_W * lw if t >= lid_done else None

    SLAB = [None]

    def chart(img, t):
        SLAB[0] = None
        s, c = surface()
        hs, hw = blocks(t)
        ka = ease_out(prog(t, 0, .35))
        k_lid, ls, lw = lids(t)
        # axis
        c.move_to(SX0 - 14, BASE + 2); c.line_to(WX1 + 30, BASE + 2)
        c.set_source_rgba(*rgba(GREY, .7 * ka)); c.set_line_width(3); c.stroke()
        # blocks
        hw_solid = hw if ls is None else min(hw, lw)     # under the shortcut, software counts only up to its lid
        if t >= SL0:
            hw_solid = BLEND
        if ls is not None and hw > hw_solid + .01 and t < SL0:
            rrect(c, WX0, yof(hw), WX1, yof(hw_solid) + 8, 8)
            c.set_source_rgba(*rgba(MINT, .10)); c.fill_preserve()
            c.set_dash([10, 8], -t * 30); c.set_source_rgba(*rgba(MINT, .8)); c.set_line_width(3); c.stroke(); c.set_dash([])
        for x0, x1, h, col in ((SX0, SX1, hs, STEEL), (WX0, WX1, hw_solid, MINT)):
            if h <= .01:
                continue
            y = yof(h)
            g = cairo.LinearGradient(0, y, 0, BASE)
            g.add_color_stop_rgba(0, *rgba(lerp_c(col, (255, 255, 255), .15), .95)); g.add_color_stop_rgba(1, *rgba(lerp_c(col, INKD, .45), .95))
            rrect(c, x0, y, x1, BASE, 8); c.set_source(g); c.fill()
        # L2: the area shimmer (a light sweep across both blocks while "area")
        # round 8: the hook's spoken block gets a vertical light sweep (steel on "steel" and "six", software on
        # "software" and "fifteen"), so the opening never holds still
        for t0, which in ((T["steel"], "s"), (T["six"], "s"), (T["soft"], "w"), (T["fifteen"] - .3, "w"), (T["area"], "sw")):
            ksh = prog(t, t0 - .1, 1.0 if which == "sw" else 1.3)
            if not 0 < ksh < 1:
                continue
            xs = lerp(SX0 - 120, WX1 + 120, ksh) if which == "sw" else None
            ys = lerp(BASE + 100, yof(M_W) - 100, ksh)
            for x0, x1, h, tag in ((SX0, SX1, hs, "s"), (WX0, WX1, hw, "w")):
                if tag not in which or h <= .05:
                    continue
                c.save(); rrect(c, x0, yof(h), x1, BASE, 8); c.clip()
                if xs is not None:
                    g = cairo.LinearGradient(xs - 90, 0, xs + 90, 0)
                else:
                    g = cairo.LinearGradient(0, ys + 90, 0, ys - 90)
                g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(.5, 1, 1, 1, .35); g.add_color_stop_rgba(1, 1, 1, 1, 0)
                c.rectangle(x0, yof(h), x1 - x0, BASE - yof(h)); c.set_source(g); c.fill(); c.restore()
        if False:
            for x0, x1, h in ():
                c.save(); rrect(c, x0, yof(h), x1, BASE, 8); c.clip()
                g = cairo.LinearGradient(xs - 90, 0, xs + 90, 0)
                g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(.5, 1, 1, 1, .35); g.add_color_stop_rgba(1, 1, 1, 1, 0)
                c.rectangle(x0, yof(h), x1 - x0, BASE - yof(h)); c.set_source(g); c.fill(); c.restore()
        # L2 height ruler: ticks climb software's left edge 0 -> 15x on "height"
        kr = prog(t, T["height"] - .1, .9); kro = 1 - prog(t, T["l3"] + .2, .3)
        if kr > 0 and kro > 0:
            top = M_W * ease_out(kr)
            c.move_to(WX0 - 10, BASE); c.line_to(WX0 - 10, yof(top))
            c.set_source_rgba(*rgba(MINT, kro)); c.set_line_width(4); c.stroke()
            for m in range(1, int(top) + 1):
                ln_ = 22 if m % 5 == 0 else 11
                c.move_to(WX0 - 10, yof(m)); c.line_to(WX0 - 10 - ln_, yof(m)); c.stroke()
        # L2 dimension markers: width bracket under the steel block, height bracket beside software
        kwd = ease_out(prog(t, T["width"] - .1, .3)) * (1 - prog(t, T["l3"] + .2, .3))
        if kwd > 0:
            yb = BASE + 82
            c.move_to(SX0, yb - 12); c.line_to(SX0, yb); c.line_to(SX1, yb); c.line_to(SX1, yb - 12)
            c.set_source_rgba(*rgba(IVORY, kwd)); c.set_line_width(4); c.stroke()
        # the lid: coral hatched rectangle from the baseline to the lid height over each block
        if ls is not None:
            for x0, x1, lh, bh in ((SX0, SX1, ls, M_S), (WX0, WX1, lw, M_W)):
                y = yof(lh)
                # phantom value: the part of the lid above the block (over steel), the shortfall below (over software)
                if lh > bh + .01 and not (x0 == SX0 and t >= DROP[0]):
                    c.rectangle(x0, y, x1 - x0, yof(bh) - y)
                    c.set_source_rgba(*rgba(CORAL, .30 * k_lid)); c.fill_preserve()
                    c.save(); c.clip()
                    off = (t * 36) % 26                    # the hatch crawls: the phantom value never sits still
                    for q in range(-40, int(x1 - x0) + 400, 26):
                        c.move_to(x0 + q + off, y); c.line_to(x0 + q + off - 300, y + 300)
                    c.set_source_rgba(*rgba(CORAL, .45 * k_lid)); c.set_line_width(3); c.stroke(); c.restore()
                # the lid bar
                if t >= SL0:
                    continue
                c.rectangle(x0 - 6, y - 5, x1 - x0 + 12, 10)
                c.set_source_rgba(*rgba(CORAL if t < RISE[0] + RISE[1] else GOLD, .95 * k_lid)); c.fill()
            # the falling phantom slab over steel (360) leaving after the drop: drawn from the old lid, sliding down-left
            kf = prog(t, DROP[0], 1.1)
            if 0 < kf < 1:
                y0 = yof(AVG) + 260 * kf * kf; hgt = (AVG - M_S) * YS
                c.save(); c.translate(SX0 - 120 * kf, y0); c.rotate(-.35 * kf * kf)
                c.rectangle(0, 0, SX1 - SX0, hgt)
                c.set_source_rgba(*rgba(CORAL, .45 * (1 - kf))); c.fill_preserve()
                c.set_source_rgba(*rgba(CORAL, .9 * (1 - kf))); c.set_line_width(3); c.stroke(); c.restore()
        # L7: the slab: 20 wide x 7.2 high lifts off software, slides over steel and reshapes (area held) to 80 x 1.8
        if t >= SL0:
            A = (WX1 - WX0) * (M_W - BLEND) * YS
            k1 = eio(prog(t, SL0, .5)); k2 = eio(prog(t, SL0 + .5, 1.5))
            wd = lerp(WX1 - WX0, SX1 - SX0, k2); hg = A / wd
            cx = lerp((WX0 + WX1) / 2, (SX0 + SX1) / 2, k2)
            top0 = yof(M_W) - 40 * k1
            ybot = lerp(yof(BLEND) - 40 * k1, yof(M_S), k2)
            y0 = ybot - hg
            g = cairo.LinearGradient(0, y0, 0, ybot)
            g.add_color_stop_rgba(0, *rgba(lerp_c(MINT, (255, 255, 255), .2), .95)); g.add_color_stop_rgba(1, *rgba(lerp_c(MINT, INKD, .3), .95))
            rrect(c, cx - wd / 2, y0, cx + wd / 2, ybot, 6); c.set_source(g); c.fill_preserve()
            c.set_source_rgba(*rgba(GOLD, .9 * (1 - k2) + .5)); c.set_line_width(3); c.stroke()
            SLAB[0] = (cx, y0, ybot, wd, k2)
        # L7: the blended 7.8x lid over the whole width (same area as the two blocks)
        kb = ease_out(prog(t, SL1, .5))
        if kb > 0:
            y = yof(BLEND)
            c.set_dash([18, 12], -t * 40); c.move_to(SX0 - 6, y); c.line_to(lerp(SX0 - 6, WX1 + 6, kb), y)
            c.set_source_rgba(*rgba(GOLD, 1)); c.set_line_width(6); c.stroke(); c.set_dash([])
            c.rectangle(SX0, y, (WX1 - SX0) * kb, BASE - y); c.set_source_rgba(*rgba(GOLD, (.10 + .06 * math.sin(2 * math.pi * t / 1.4)) * kb)); c.fill()
        img[:] = over(img, s)

        # chart labels
        kt = lambda a: ease_out(prog(t, a - .1, .3))
        # widths (EBITDA) under the baseline
        text(img, "$80M", "headline", 54, STEEL, (SX0 + SX1) / 2 + 60, BASE + 14, kt(.4) * ka, anchor="c", t=t)
        text(img, "$20M", "headline", 54, MINT, (WX0 + WX1) / 2, BASE + 14, kt(.5) * ka, anchor="c", t=t)
        if kwd > 0:
            text(img, "EBITDA", "headline", 42, IVORY, SX0 + 8, BASE + 20, kwd, t=t)
        # multiples on the block tops (once the block is up)
        hs, hw = blocks(t)
        if hs > .05:
            text(img, "STEEL 6x", "display", 56, INKD, SX0 + 22, yof(hs) + 20, kt(.9) * (1 - prog(t, SL1 - .3, .3)), shadow=None, t=t)
        hs_solid = min(hw, lids(t)[2]) if lids(t)[2] is not None else hw
        if hs_solid > 9.9 and hw > M_W - .05 and t < SL0:
            kws = kt(.8)
            key = ("SOFTWARE", kws > 0)
            if "rot" not in ROT:
                sp = C.E.text_sprite("SOFTWARE", "display", 50, INKD)
                ROT["rot"] = np.ascontiguousarray(np.rot90(sp))
            sp = ROT["rot"]
            C.E.blend(img, sp, (WX0 + WX1) / 2 - sp.shape[1] / 2, BASE - 24 - sp.shape[0], kws)
        if hw > .05 and t < SL0:
            kw_ = kt(.7)
            text(img, "15x", "display", 52, INKD, (WX0 + WX1) / 2, yof(hw) + 18, kw_, anchor="c", shadow=None, t=t)
        if kt(T["height"]) > 0 and t < T["l3"] + .4:
            text(img, "height = multiple", "headline", 52, IVORY, WX0 - 22, yof(M_W) + 14, kt(T["height"]) * (1 - prog(t, T["l3"] + .1, .3)), anchor="r", t=t)
        if kt(T["area"]) > 0 and t < T["l3"] + .4:
            text(img, "area = value", "display", 62, IVORY, (SX0 + SX1) / 2, yof(M_S) + 96, kt(T["area"]) * (1 - prog(t, T["l3"] + .1, .3)), anchor="c", shadow=None, t=t)
        # the lid's tag and the phantom / extra labels
        k_lid, ls, lw = lids(t)
        if ls is not None:
            if t >= lid_done and t < DROP[0] + .2:
                text(img, "10.5x lid", "display", 56, CORAL, SX0 + 22, yof(AVG) - 72, kt(lid_done) * (1 - prog(t, DROP[0], .2)), t=t)
            kv = (kt(drop_done) if t >= drop_done else 0) * (1 - prog(t, T["l5"] - .2, .3))
            if kv > 0:
                pz = 1 + .08 * max(0, math.sin(2 * math.pi * (t - drop_done) / 1.0))
                text(img, "-$360M", "display", int(64 * pz), CORAL, SX0 + 22, yof(AVG) - 72, kv, t=t)
            k9 = kt(T["ninety"]) * (1 - prog(t, T["l6"] - .3, .3))
            if k9 > 0:
                text(img, "+$90M", "display", 60, GOLD, WX0 - 22, yof(M_W) + 10, k9, anchor="r", t=t)
            # completed values: only after each lid has settled
            k48 = (kt(drop_done + .1) if t >= drop_done else 0) * (1 - prog(t, SL1, .3))
            if k48 > 0:
                text(img, "$480M", "display", 76, INKD, (SX0 + SX1) / 2, yof(M_S) + 92, k48, anchor="c", shadow=None, t=t)
            k30 = kt(T["l6"]) if t >= T["l6"] - .1 else 0
            k30 *= 1 - ease_out(prog(t, T["high"] - .6, .3)) * (1 - prog(t, T["l7"] - .2, .3))
            k30 *= 1 - prog(t, SL0, .25)
            if k30 > 0:                                    # a leader ties the $300M to its bar
                s2, c2 = surface()
                c2.move_to(WX0 - 18, yof(M_W) + 128); c2.line_to(WX0 + 10, yof(M_W) + 128)
                c2.set_source_rgba(*rgba(MINT, k30)); c2.set_line_width(4); c2.stroke()
                c2.arc(WX0 + 12, yof(M_W) + 128, 6, 0, 2 * math.pi); c2.fill()
                img[:] = over(img, s2)
            if k30 > 0:
                text(img, "$300M", "display", 76, MINT, WX0 - 22, yof(M_W) + 90 if t > T["l6"] - .2 else yof(M_W) + 90, k30, anchor="r", t=t)
        if ls is not None:
            knc = kt(lid_done) * (1 - prog(t, RISE[0], .3)) if t >= lid_done - .1 else 0
            if knc > 0:
                text(img, "not counted", "headline", 52, IVORY, WX0 - 22, yof(M_W) + 14, knc, anchor="r", t=t)
        if SLAB[0] is not None and t < SL1 + .4:
            cx, y0, yb_, wd, k2 = SLAB[0]
            ks = prog(k2, .35, .2) * (1 - prog(t, SL1 + .1, .3))
            if ks > 0:
                text(img, "$144M", "display", 50, INKD, cx, (y0 + yb_) / 2 - 27, ks, anchor="c", shadow=None, t=t)
        if kb > 0:
            text(img, "BLENDED 7.8x", "display", 56, GOLD, SX0 + 22, yof(BLEND) - 70, kb, t=t)
            text(img, "$780M", "display", 96, INKD, (SX0 + WX1) / 2, yof(BLEND) + 130, kb, anchor="c", shadow=None, t=t)
            text(img, "100 x 7.8 = $780M", "display", 64, GOLD, X, yof(BLEND) - 170, kb, t=t)

    def ghost(img, t):
        """L6: the shortcut's 10.5x outline returns over the true blocks; the gap is the $270M"""
        kg = ease_out(prog(t, T["high"] - .2, .4)) * (1 - prog(t, T["l7"] - .2, .3))
        if kg <= 0:
            return
        s, c = surface()
        c.set_dash([16, 10], -t * 40)
        c.rectangle(SX0, yof(AVG), WX1 - SX0, BASE - yof(AVG))
        c.set_source_rgba(*rgba(CORAL, .9 * kg)); c.set_line_width(5); c.stroke(); c.set_dash([])
        c.rectangle(SX0, yof(AVG), SX1 - SX0, yof(M_S) - yof(AVG))
        c.set_source_rgba(*rgba(CORAL, (.22 + .1 * math.sin(2 * math.pi * t / 1.2)) * kg)); c.fill()
        img[:] = over(img, s)
        s, c = surface()
        rrect(c, WX0, yof(M_W), WX1, yof(AVG), 6)
        c.set_source_rgba(*rgba((255, 255, 255), (.18 + .12 * math.sin(2 * math.pi * t / 1.2)) * kg)); c.fill_preserve()
        c.set_source_rgba(*rgba(IVORY, .9 * kg)); c.set_line_width(4); c.stroke()
        img[:] = over(img, s)
        text(img, "$360M too much", "display", 58, IVORY, SX0 + 22, yof(AVG) + 64, kg, t=t)
        text(img, "$90M missed", "display", 58, MINT, WX0 - 22, yof(M_W) + 10, kg, anchor="r", t=t)
        text(img, "Net: $270M too high", "display", 72, CORAL, X, 572, kg, t=t)

    def needle(img, t):
        """the hook's tension: a dashed value line swinging between the two candidate answers (7.8x and 10.5x over all
        $100M), never resting on either until the question ends"""
        kn = ease_out(prog(t, T["worth"] - .4, .3)) * (1 - prog(t, T["l2"] - .3, .3))
        if kn <= 0:
            return
        m = BLEND + (AVG - BLEND) * (.5 + .5 * math.sin(2 * math.pi * (t - T["worth"]) / 1.6))
        s, c = surface()
        c.set_dash([16, 10], -t * 40); c.move_to(SX0 - 6, yof(m)); c.line_to(WX1 + 6, yof(m))
        c.set_source_rgba(*rgba(IVORY, .9 * kn)); c.set_line_width(5); c.stroke(); c.set_dash([])
        img[:] = over(img, s)
        text(img, "?", "display", 72, IVORY, SX0 + 22, yof(m) - 84, kn, t=t)

    def readout(img, t):
        """the value readout above the chart: computed from the lids every frame; its label names completed states only"""
        k_lid, ls, lw = lids(t)
        if ls is None or t >= T["cta"] - .1:
            return
        a = ease_out(prog(t, lid_done - .05, .25)) * (1 - prog(t, T["cta"] - .35, .25))
        a *= 1 - prog(t, T["sum780"] + .1, .25)          # from the quiz close on, the header carries the total
        if t < lid_done or a <= 0:
            return
        v = E_S * ls + E_W * lw
        v = round(v)
        if t < DROP[0]:
            lab, col = "SHORTCUT EV", CORAL
        elif t < T["add"] - .1:
            lab, col = "EV", IVORY
        else:
            lab, col = "SUM OF THE PARTS EV", GOLD
        text(img, lab, "headline", 50, col, X, 580, a, t=t)
        text(img, f"${v:,}M", "display", 84, col, 856, 560, a, anchor="r", t=t)


    def pills(img, t, yb, a, resolved):
        ph = 100
        for i, lab in enumerate(("$780M", "$1,050M")):
            x0 = 124 + i * 370
            kk = T["o780"] if i == 0 else T["o1050"]
            pul = 0 if resolved else math.sin(math.pi * min(1, prog(t, kk - .1, .8)))
            pin = 1.0 if not resolved else 1.0
            win = resolved and i == 0
            y0 = yb + 40 * (1 - pin)
            sub, cc = surface()
            rrect(cc, x0, y0, x0 + 350, y0 + ph, 34)
            cc.set_source_rgba(*rgba(GOLD if win else ((58, 64, 40) if pul < .01 else (92, 100, 60)), .96 * a * pin)); cc.fill_preserve()
            cc.set_source_rgba(*rgba(GOLD if i == 0 else CORAL, (.6 + .4 * pul) * a * pin)); cc.set_line_width(4 + 3 * pul); cc.stroke()
            img[:] = over(img, sub)
            text(img, lab, "display", 70, INKD if win else IVORY, x0 + 175, y0 + 13, a * pin, anchor="c", shadow=None, t=t)
            if resolved and i == 1:
                sub, cc = surface()
                cc.move_to(x0 + 36, y0 + ph / 2); cc.line_to(x0 + 314, y0 + ph / 2)
                cc.set_source_rgba(*rgba(CORAL, a)); cc.set_line_width(7); cc.stroke()
                img[:] = over(img, sub)

    def header(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW))
        seg = lambda a0, a1: ease_out(prog(t, a0 - .1, .2)) * (1 - prog(t, a1 - .3, .2))
        ap = lambda k_: ease_out(prog(t, k_ - .1, .25))
        def line(s_, col, y, a, sz=84):
            text(img, s_, "display", FF(s_, sz), col, X, y, a, t=t)
        if t < T["l2"] - .1:
            a = 1 - prog(t, T["l2"] - .3, .2)
            k_ = "SUM OF THE PARTS  |  HYPOTHETICAL"
            text(img, k_, "headline", min(46, fit(k_, "headline", 46, TW)), GOLD, X, 244, a, t=t)
            line("Steel: $80M at 6x", STEEL, 300, a, 80)
            line("Software: $20M at 15x", MINT, 392, a, 80)
            pills(img, t, 500, a, False)
        elif t < T["l3"] - .1:
            a = seg(T["l2"], T["l3"])
            line("Width = EBITDA", IVORY, 250, a * ap(min(T["width"], T["l2"] + .6)))
            line("Height = multiple", MINT, 346, a * ap(T["height"]))
            line("Area = value", GOLD, 442, a * ap(T["area"]))
        elif t < T["l4"] - .1:
            a = seg(T["l3"], T["l4"])
            line("Shortcut: one average", CORAL, 250, a)
            line("(6 + 15) / 2 = 10.5x", IVORY, 346, a * ap(T["half"]))
            line("on all $100M", IVORY, 442, a * ap(T["half"] + .5))
        elif t < T["l5"] - .1:
            a = seg(T["l4"], T["l5"])
            line("Steel trades at 6x,", STEEL, 250, a)
            line("not 10.5x", CORAL, 346, a * ap(T["drops"]))
            line("80 x 6 = $480M", STEEL, 442, a * ap(drop_done), 76)
        elif t < T["l6"] - .1:
            a = seg(T["l5"], T["l6"])
            line("Software: 15x,", MINT, 250, a)
            line("not 10.5x", CORAL, 346, a * ap(T["rises"]))
            line("20 x 15 = $300M", MINT, 442, a * ap(rise_done), 76)
        elif t < T["l7"] - .1:
            a = seg(T["l6"], T["l7"])
            line("$480M + $300M", IVORY, 250, a)
            line("= $780M", GOLD, 346, a * ap(T["sum780"]))
            pills(img, t, 462, a * ap(T["sum780"] + .3), True)
        elif t < T["cta"] - .1:
            a = seg(T["l7"], T["cta"])
            line("Level the blocks:", IVORY, 250, a * (1 - ap(SL1 - .1)))
            line("Blended: 7.8x", GOLD, 250, a * ap(SL1))
            line("(80x6 + 20x15) / 100", IVORY, 346, a * ap(SL1 + .3), 76)
            line("Weighted by EBITDA", MINT, 434, a * ap(SL1 + .8), 76)

    def cta(img, t):
        ac = ease_out(prog(t, T["cta"] - .05, .3))
        if ac <= 0:
            return
        text(img, "Send this to a friend", "display", min(84, fit("Send this to a friend", "display", 84, TW)), IVORY, X, 250, ac, t=t)
        text(img, "with a superday", "display", 84, GOLD, X, 342, ac, t=t)
        text(img, "coming up.", "display", 84, GOLD, X, 434, ac, t=t)
        k2 = ac * ease_out(prog(t, T["cta"] + .4, .4))
        s_ = "Value each part, then add."
        text(img, s_, "display", min(64, fit(s_, "display", 64, TW)), MINT, X, 540, k2, t=t)
        text(img, "Hypothetical example.", "headline", 50, IVORY, X, 632, ac * ease_out(prog(t, T["cta"] + .8, .3)), t=t)

    GL = np.zeros((H + 400, W + 400), np.float32)
    cv2.circle(GL, (W // 2 + 200, H // 2 + 200), 420, 1.0, -1)
    GL = cv2.GaussianBlur(GL, (0, 0), 160) * 18

    def draw(t):
        dx, dy = int(200 + 150 * math.sin(t / 3.1)), int(200 + 120 * math.cos(t / 3.7))
        img = np.clip(BG.astype(np.float32) + GL[dy:dy + H, dx:dx + W, None] * np.array([.45, .75, .7], np.float32), 0, 255).astype(np.uint8)
        chart(img, t)
        ghost(img, t)
        readout(img, t)
        header(img, t)
        cta(img, t)
        return img

    meta = dict(total=total, T={k_: round(float(v), 2) for k_, v in T.items()},
                lid_done=round(lid_done, 2), drop_done=round(drop_done, 2), rise_done=round(rise_done, 2))
    if audit:
        for i in range(int(total * 4)):
            draw(i / 4)
        bad = [b for b in AUDIT if b[2] < 120 or b[3] > 860 or b[4] < 240 or b[5] > 1450 or b[6] < 40]
        meta["audit"] = dict(boxes=len(AUDIT), bad=bad[:30], n_bad=len(bad))
        return meta
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"sp_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = [(0.0, "glow", .5), (T["six"], "lock", .3), (T["fifteen"], "lock", .3), (T["o780"], "type", .3), (T["o1050"], "type", .3)]
    events += [(T["area"], "paper", .3), (lid_done, "stamp", .45), (DROP[0], "slide", .4), (drop_done, "creak", .35)]
    events += [(RISE[0], "slide", .3), (rise_done, "lock", .35), (T["sum780"], "stamp", .4), (T["blend"], "paper", .3), (T["cta"], "settle", .35)]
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
    audio = F.mix(work, voice, starts, events, total, music, (T["sum780"] - .5, T["sum780"]))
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
