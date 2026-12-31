"""Unlevering beta: the debt counts after tax (31 Dec 2026 slot A, built 30 Dec 13:49 ET run; Gazette constitution
v1.0; pillar C, accounting and corporate finance; a technical tutorial). The first Reel with a people hook: `clock`
(docs/production/reel-hooks.md, rotation starts here).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. Unlevered beta with the tax term: levered beta 1.4, debt / equity 0.5, tax 20%. Hamada (debt beta zero):
   1.4 / (1 + 0.8 x 0.5) = 1.4 / 1.4 = 1.0. The trap leaves out the tax: 1.4 / 1.5 = 0.93. A WACC / DCF staple
   ("how do you unlever and relever beta, and why?"), three givens (fits the clock hook), never used (topics.md: the
   24 Nov Reel was beta and CAPM, not unlevering). 48.
2. PP&E roll-forward (beginning + capex - depreciation): simple, little payoff. 36.
3. Cash conversion cycle (DSO + DIO - DPO): close to the 12 Dec collection-days trial. 37.
4. Preferred stock in the EV bridge: inside the 15 Nov EV Reel's ground. 34.
5. Interest tax shield value (t x D): inside the 10 Nov WACC Reel's ground. 35.
Pillar: slot A went A (30 Dec goodwill), B (29), C (28), A (27); C is allowed; no LBO (playbook-lbo posted 30 Dec).
Share reason: everyone memorises "divide by one plus D/E" and forgets the tax; the picture shows WHY the tax is in it.
Creative distance (repetition register, last ten rows): no frame, pit, board, tower, vessel, grid of cash, caliper,
lines over time, fraction or Marimekko. Hero: a row of RISK COLUMNS, one per $10M of capital, holding stacked risk
CHIPS (0.1 of beta each). Equity's ten columns hold all the chips (debt is paid a fixed amount, beta zero); unlevering
moves chips across to the debt columns, wave by wave, until every column stands level. The level is the unlevered beta.
Palette: warm charcoal with copper, gold chips, sky debt, coral tax, mint level. New end: the level line.

MODEL (hypothetical; Hamada, debt beta zero, locked): E = 100, D = 50, t = 0.2, BL = 1.4.
   risk = BL x E = 140 (chips of 0.1 per $10M column: 14 a column x 10 columns = 140 chips);
   no tax: 140 / (E + D) x 10 = 9.33 chips a column -> 0.93; after tax: D' = (1 - t) D = 40, columns 14, 140 / 14 = 10
   chips -> 1.0. Unlevering moves 4 waves of 10 chips (the top chip of every equity column) into debt column j.
   Labels change only on completed states (a wave landing); the equity readout equals the chips left on every frame.

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; every text 36 px or more. No real images.

    python3 build/studio/unlever.py [--stills '{"name": t}'] [--audit]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
import hooks
from cut import fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY = (246, 240, 232), (190, 180, 170)
BG0, BG1 = (40, 28, 22), (9, 7, 8)                       # warm charcoal with copper: distinct from the last covers
GOLD, SKY, CORAL, MINT, COPPER = (255, 194, 72), (120, 190, 255), (255, 108, 92), (110, 226, 176), (214, 132, 84)
INKD = (14, 10, 8)

E_, D_, TAX, BL = 100, 50, .2, 1.4
RISK = round(BL * E_ / 10 * 10)                          # 140 chips of 0.1 across $10M columns
NE, ND = E_ // 10, D_ // 10                              # 10 equity columns, 5 debt columns
ND2 = round(D_ * (1 - TAX)) // 10                         # 4 debt columns after tax
BU = BL / (1 + (1 - TAX) * D_ / E_)
assert RISK == 140 and NE == 10 and ND == 5 and ND2 == 4 and abs(BU - 1.0) < 1e-9
assert round(BL / (1 + D_ / E_), 2) == .93 and RISK % (NE + ND2) == 0
PER = RISK // NE                                         # 14 chips a column before
LEVEL = RISK // (NE + ND2)                               # 10 after
WAVES = PER - LEVEL                                      # 4 waves
assert WAVES == ND2

X, TW = 124, 736
P, CW = 41, 33                                           # column pitch and chip width
CX0 = 124                                                # column 0 left edge
BASE, CH = 1362, 43                                      # base line, px per 0.1 of beta
LBX = CX0 + 15 * P + 10                                  # level labels, x 764 to 860
lvl = lambda b: BASE - b * 10 * CH
colx = lambda i: CX0 + i * P + (P - CW) / 2

AUDIT = []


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


def chip(c, x, y, col, a=1.0, glow=0.0, h=None):
    """One 0.1 of beta: a rounded bar, top edge lit."""
    if a <= 0:
        return
    h = CH if h is None else h
    g = cairo.LinearGradient(0, y, 0, y + h - 4)
    g.add_color_stop_rgba(0, *rgba(lerp_c(col, (255, 255, 255), .3 + .3 * glow), a))
    g.add_color_stop_rgba(1, *rgba(lerp_c(col, INKD, .25), a))
    rrect(c, x, y, x + CW, y + h - 4, min(7, h / 3)); c.set_source(g); c.fill()


def background():
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(420, 1120, 40, 420, 1120, 820)
    g.add_color_stop_rgba(0, *rgba(COPPER, .14)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_line_width(1)
    for k in range(0, 16):                                # faint 0.1 ruling behind the columns
        y = BASE - k * CH
        c.move_to(CX0 - 6, y); c.line_to(CX0 + 15 * P, y); c.set_source_rgba(1, 1, 1, .035); c.stroke()
    return over(np.zeros((H, W, 3), np.uint8), s)


def render(stills=None, audit=False):
    global AUDIT
    AUDIT = [] if audit else None
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["unlever"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    HOOK = hooks.Hook("clock", ask="the unlevered beta", facts=[("Levered beta", "1.4"), ("Debt / equity", "0.5"), ("Tax rate", "20%")],
                      trap="0.93")
    HK = HOOK.start(tl)
    T = {}
    T["l1"] = L["L1"]["a"]; T["trap"] = w("L1", "trap"); T["work"] = w("L1", "each")
    T["l2"] = L["L2"]["a"]; T["mkt"] = w("L2", "ten"); T["stock"] = w("L2", "fourteen")
    T["l3"] = L["L3"]["a"]; T["eq"] = w("L3", "equity"); T["debt"] = w("L3", "debt"); T["fifty3"] = w("L3", "fifty")
    T["fixed"] = w("L3", "fixed"); T["swing"] = w("L3", "swing")
    T["l4"] = L["L4"]["a"]; T["spread"] = w("L4", "spread"); T["zero4"] = w("L4", "zero"); T["tax"] = w("L4", "tax")
    T["tw4"] = w("L4", "twenty"); T["forty4"] = w("L4", "forty")
    T["l5"] = L["L5"]["a"]; T["biz"] = w("L5", "business"); T["one5"] = w("L5", "one", 3); T["res"] = w("L5", "zero", 0, True)
    T["l6"] = L["L6"]["a"]; T["rel"] = w("L6", "relever"); T["q12"] = w("L6", "one"); T["qtr"] = w("L6", "quarter")
    T["cta"] = L["L7"]["a"] - .15
    BG = background()

    # ---------------- the state model
    FILL = (HK, HK + 1.3)                                  # equity chips stack up as the film starts
    DEBT_IN = (T["debt"] - .1, T["debt"] + .5)             # the five debt columns slide in, empty
    GHOST = (T["zero4"] - .1, T["zero4"] + .4)             # the no-tax level, 0.93, across all fifteen
    TAXC = (T["tax"] - .05, T["forty4"] + .2)              # the fifth debt column turns coral and drops out
    W0 = max(T["biz"] - .2, TAXC[1] + .2)                  # four waves of ten chips, landing in step to "one point zero"
    W1 = T["one5"] + .05
    BIZ = T["l5"] - .1                                  # the columns become the business without debt
    WD = (W1 - W0) / WAVES
    RES = W1
    assert T["l3"] > FILL[1] and GHOST[1] < TAXC[0] < TAXC[1] < W0 < W1 < T["l6"], (T, W0, W1)

    def waves_done(t):
        return int(min(WAVES, max(0, (t - W0) // WD + (1 if t >= W1 else 0)))) if t >= W0 else 0

    def eq_chips(t):                                       # chips standing on each equity column (committed)
        return PER - waves_done(t)

    def eq_label(t):
        return eq_chips(t) / 10

    for tt in (W0 - .01, W0 + WD * 1.01, W0 + WD * 2.01, W1, W1 + 1):
        assert eq_chips(tt) * NE + waves_done(tt) * NE == RISK
    assert eq_chips(W1) == LEVEL

    def pulse(t, a0, a1, per=1.0):
        if not (a0 <= t < a1):
            return 0.0
        return (.5 - .5 * math.cos(2 * math.pi * (t - a0) / per)) * min(1, (t - a0) / .3, (a1 - t) / .3)

    def bob(t, beta):                                      # the market's pulse: a column moves beta times as much
        amp = 10 * (1 + 1.6 * pulse(t, T["fixed"] - .2, T["l4"] - .1, T["l4"] - T["fixed"] + .1)) if beta > 1.05 else 10
        return -amp * beta * math.sin(2 * math.pi * (t - HK) / 1.5) * ease_out(prog(t, FILL[1], .8))

    SQ = RISK / (NE + ND) / PER                            # 9.33 / 14: the no-tax spread over fifteen columns

    def spread0(t):                                        # 0..1: the 140 chips spread over $150M (the trap), then pulled back
        return eio(prog(t, T["spread"] + .3, GHOST[0] + .2 - T["spread"] - .3)) * (1 - eio(prog(t, TAXC[0], 1.0)))

    def mkt_now(t):                                        # L2: the market bar wanders, then lands on +10% on "ten"
        return 10 * eio(prog(t, T["l2"] + .3, T["mkt"] + .2 - T["l2"] - .3))   # one move: grows to +10% as "ten" is said

    def bump(t, a, d=1.0):
        return math.sin(math.pi * prog(t, a - .1, d)) if a is not None else 0.0

    # ---------------- drawing
    def columns(img, t, labels=True):
        s, c = surface()
        kd = ease_out(prog(t, DEBT_IN[0], DEBT_IN[1] - DEBT_IN[0]))
        ktx = eio(prog(t, TAXC[0] + .3, TAXC[1] - TAXC[0] - .3))      # the tax column leaves
        shake = 0.0
        for a0 in (T["stock"], T["swing"]):
            q = prog(t, a0 - .05, 1.0)
            if 0 < q < 1:
                shake += 16 * math.sin(q * 6 * math.pi) * (1 - q)
        # column slots
        for i in range(NE + ND):
            if i >= NE and kd <= 0:
                continue
            dx = (1 - kd) * 380 if i >= NE else 0
            x = colx(i) + dx
            dy = 0
            al = 1.0
            col = GOLD if i < NE else SKY
            if i < NE + ND2 and t >= BIZ:
                col = lerp_c(col, MINT, ease_out(prog(t, BIZ, .5)))
            if i == NE + ND - 1 and t >= TAXC[0]:
                col = CORAL
                dy = 0
                al = 1 - ktx
            if al <= 0:
                continue
            top = lvl(1.45)
            gw = pulse(t, TAXC[1] - .2, W0 + .2, 1.0) if NE <= i < NE + ND2 else 0
            rrect(c, x - 3, top, x + CW + 3, BASE + 4 + dy, 9)
            c.set_source_rgba(*rgba(col, (.07 + .25 * gw) * al * (kd if i >= NE else 1))); c.fill_preserve()
            c.set_source_rgba(*rgba(col, .38 * al * (kd if i >= NE else 1))); c.set_line_width(2); c.stroke()
            if i == NE + ND - 1 and t >= TAXC[0]:          # hatched: the tax saving takes this $10M off
                c.save(); rrect(c, x - 3, top + dy, x + CW + 3, BASE + 4 + dy, 9); c.clip()
                c.set_source_rgba(*rgba(CORAL, .35 * al)); c.paint()
                c.set_line_width(4); c.set_source_rgba(*rgba(INKD, .5 * al))
                for yy in range(int(top) - 60, BASE + 400, 18):
                    c.move_to(x - 10, yy + dy); c.line_to(x + CW + 10, yy + dy + 22); c.stroke()
                c.restore()
        # equity chips: stack up from the hook's end; shake on "fourteen" and "swing"
        ne = eq_chips(t)
        wi = waves_done(t)
        flying = W0 <= t < W1 and wi < WAVES
        for i in range(NE):
            for r in range(PER):
                kin = ease_out(prog(t, FILL[0] + .055 * i + .03 * r, .35))
                if kin <= 0:
                    continue
                if r >= ne:
                    continue                                # already moved
                if flying and r == ne - 1:
                    continue                                # this one is in the air
                hcut = lerp(PER, PER * SQ, spread0(t))      # the trap: chips above 9.33 pour into the debt columns
                y = BASE - (r + 1) * CH + 2 + (1 - kin) * -120 + shake + bob(t, eq_label(t))
                gl = max(bump(t, T["stock"], .8), bump(t, RES, .8) * (r < LEVEL))
                col = lerp_c(GOLD, MINT, ease_out(prog(t, RES, .5)))
                if r + 1 <= hcut + 1e-6:
                    chip(c, colx(i), y, col, min(1, kin * 1.5), gl)
                else:
                    chip(c, colx(i), y, col, .16)              # where it came from
                    if r < hcut:                               # the part of this chip that stays
                        hh = (hcut - r) * CH
                        chip(c, colx(i), BASE - hcut * CH + 2 + bob(t, eq_label(t)), col, 1, 0, max(8, hh))
        # debt column j holds 10 chips once wave j has landed
        for j in range(WAVES):
            if j < wi:
                for r in range(LEVEL):
                    chip(c, colx(NE + j), BASE - (r + 1) * CH + 2 + bob(t, 1.0), MINT, 1, bump(t, RES, .8) + bump(t, W0 + (j + 1) * WD, .5))
        if flying:                                          # wave wi in the air: the top chip of each equity column
            k = eio(prog(t, W0 + wi * WD, WD * .92))
            for i in range(NE):
                x0, y0 = colx(i), BASE - ne * CH + 2
                x1, y1 = colx(NE + wi), BASE - (i + 1) * CH + 2
                kk = eio(prog(k, i * .04, .64))
                x = lerp(x0, x1, kk)
                y = lerp(y0, y1, kk) - 160 * math.sin(math.pi * kk)
                chip(c, x, y, lerp_c(GOLD, MINT, kk), 1, .4)
        # the base line
        c.move_to(CX0 - 8, BASE + 6); c.line_to(CX0 + (NE + ND) * P + 6, BASE + 6)
        c.set_source_rgba(*rgba(IVORY, .8)); c.set_line_width(4); c.stroke()
        kp = spread0(t)
        if kp > 0:                                          # the same chips, full size, poured over all five debt columns
            ch = CH
            n = RISK / (NE + ND) * kp                       # chips (in 0.1 units) standing in each debt column
            for j in range(ND):
                x = colx(NE + j)
                full = int(n)
                for r in range(full):
                    chip(c, x, BASE - (r + 1) * ch + 2, GOLD, .9, 0, ch)
                fr_ = n - full
                if fr_ > .05:
                    chip(c, x, BASE - full * ch - fr_ * ch + 2, GOLD, .9, 0, max(6, fr_ * ch))
        # the no-tax ghost level: 0.93 across fifteen columns, struck as the tax column leaves
        kg = ease_out(prog(t, GHOST[0], GHOST[1] - GHOST[0])) * (1 - prog(t, TAXC[0] + .2, .4))
        if kg > 0:
            y = lvl(RISK / (NE + ND) / 10)
            xr = CX0 + (NE + ND) * P * ease_out(prog(t, GHOST[0], .5))
            c.set_dash([14, 9]); c.move_to(CX0 - 6, y); c.line_to(xr, y)
            c.set_source_rgba(*rgba(CORAL, .95 * kg)); c.set_line_width(5 + 3 * pulse(t, GHOST[1], TAXC[1], 1.0)); c.stroke(); c.set_dash([])
        # the equity level (follows the committed chips) and, at the commit, the level line across all fourteen
        if t >= FILL[1] and t < RES:
            y = BASE - ne * CH - 2 + bob(t, eq_label(t))
            c.set_dash([8, 8]); c.move_to(CX0 - 6, y); c.line_to(CX0 + NE * P, y)
            c.set_source_rgba(*rgba(GOLD, .6 * (1 - min(1, 3 * spread0(t))))); c.set_line_width(3); c.stroke(); c.set_dash([])
        if t >= RES:
            kr = ease_out(prog(t, RES, .5))
            y = lvl(1.0) - 2 + bob(t, 1.0)
            c.move_to(CX0 - 8, y); c.line_to(CX0 - 8 + ((NE + ND2) * P + 16) * kr, y)
            c.set_source_rgba(*rgba(MINT, 1)); c.set_line_width(6 + 4 * bump(t, RES, .8)); c.stroke()
        img[:] = over(img, s)
        if not labels:
            return
        # level labels, right of the columns
        if t >= FILL[1] - .2:
            a = ease_out(prog(t, FILL[1] - .2, .3))
            if t < RES:
                y = BASE - ne * CH - 30
                text(img, f"{eq_label(t):.1f}", "display", 56, GOLD, LBX, y, a * (1 - min(1, 3 * spread0(t))), t=t)
            else:
                kr = ease_out(prog(t, RES, .3))
                text(img, "1.0", "display", 64, MINT, LBX, lvl(1.0) - 34, kr, t=t)
        if kg > 0:
            s_, c_ = surface(); rrect(c_, LBX - 8, lvl(.933) + 6, 868, lvl(.933) + 62, 14)
            c_.set_source_rgba(*rgba(INKD, .9 * kg)); c_.fill(); img[:] = over(img, s_)
            text(img, "0.93", "display", fit("0.93", "display", 50, 90), (255, 140, 120), LBX, lvl(.933) + 10, kg, t=t)
        # column groups
        kz = 1.0 if t >= BIZ else 0.0
        ke = ease_out(prog(t, T["eq"] - .1, .3)) * (1 - kz)
        if kz > 0:
            lb = "Unlevered firm: $140M"
            text(img, lb, "display", fit(lb, "display", 46, 600), MINT, CX0 + (NE + ND2) * P / 2, BASE + 16, kz, anchor="c", t=t)
        if ke > 0:
            text(img, "Equity $100M", "display", 46, GOLD, CX0 + NE * P / 2, BASE + 16, ke, anchor="c", t=t)
        if kd > .5 and kz < 1:
            a = ease_out(prog(t, T["fifty3"] - .1, .3)) * (1 - kz)
            lab = "Debt $50M"
            lw = ND * P
            text(img, lab, "display", fit(lab, "display", 46, lw + 70), SKY, CX0 + NE * P + lw / 2, BASE + 16, a, anchor="c", t=t)
        kb0 = ease_out(prog(t, T["fixed"] - .1, .3)) * (1 - prog(t, T["spread"] - .2, .3))
        if kb0 > 0:                                         # debt is paid a fixed amount: no chips
            text(img, "Beta 0", "display", 46, SKY, CX0 + NE * P + ND * P / 2, lvl(1.45) - 60, kb0, anchor="c", t=t)
        kt = 0
        if kt > 0:
            lb = "Tax shield $10M"
            text(img, lb, "display", fit(lb, "display", 46, 330), CORAL, X + TW - 24, lvl(1.45) - 60, kt, anchor="r", t=t)
        ka = ease_out(prog(t, T["tax"] + .2, .3)) * (1 - prog(t, BIZ, .3))
        if ka > 0:
            lb = "$50M counts as $40M"
            text(img, lb, "display", fit(lb, "display", 46, 450), SKY, X + TW - 24, lvl(1.45) - 60, ka, anchor="r", t=t)
            lb2 = "Debt beta 0, fixed debt"
            text(img, lb2, "display", 44, IVORY, X + TW - 24, lvl(1.45) - 116, ka * ease_out(prog(t, T["tw4"], .3)), anchor="r", t=t)
        k01 = ease_out(prog(t, T["work"] + .2, .3)) * (1 - prog(t, T["l2"] + 1.2, .3))
        if k01 > 0:                                         # one chip called out: 0.1 of beta
            yy = BASE - PER * CH + 2 + bob(t, eq_label(t))
            s_, c_ = surface()
            rrect(c_, colx(NE - 1) - 6, yy - 6, colx(NE - 1) + CW + 6, yy + CH + 2, 10)
            c_.set_source_rgba(*rgba(IVORY, .95 * k01)); c_.set_line_width(4); c_.stroke()
            c_.move_to(colx(NE - 1) + CW + 8, yy + CH / 2); c_.line_to(CX0 + 10 * P + 16, yy + CH / 2)
            c_.set_line_width(3); c_.stroke(); img[:] = over(img, s_)
            text(img, "= 0.1", "display", 52, GOLD, CX0 + 10 * P + 24, yy - 6, k01, t=t)

    def market(img, t):
        a = ease_out(prog(t, T["l2"] - .1, .3)) * (1 - prog(t, T["l3"] + .2, .3))
        if a <= 0:
            return
        s, c = surface()
        K = 26
        for j, (lab, v, col, at) in enumerate((("Market", 10, IVORY, T["mkt"]), ("Stock", 14, GOLD, T["stock"]))):
            y = 584 + j * 86
            mv = mkt_now(t) * (1 if j == 0 else 1.4)
            rrect(c, 330, y + 8, 330 + mv * K, y + 58, 12); c.set_source_rgba(*rgba(col, .9 * a)); c.fill()
        img[:] = over(img, s)
        for j, (lab, v, col, at) in enumerate((("Market", 10, IVORY, T["mkt"]), ("Stock", 14, GOLD, T["stock"]))):
            y = 584 + j * 86
            text(img, lab, "display", 50, col, X, y + 6, a, t=t)
            if t >= at:                                     # the figure appears once its bar has landed on the word
                text(img, f"+{v}%", "display", 50, col, 330 + v * K + 14, y + 6, a * ease_out(prog(t, at, .2)), t=t)

    def formula(img, t):
        a = ease_out(prog(t, T["l6"] - .1, .4)) * (1 - prog(t, T["cta"] - .3, .2))
        if a <= 0:
            return
        s, c = surface()
        rrect(c, X - 4, 448, X + TW - 24, 748, 24); c.set_source_rgba(*rgba(INKD, .82 * a)); c.fill_preserve()
        c.set_source_rgba(*rgba(MINT, .7 * a)); c.set_line_width(3); c.stroke()
        img[:] = over(img, s)
        l0, l0b = "Unlever: levered beta /", "(1 + (1 - tax) x D/E)"
        l1 = "1.4 / (1 + 0.8 x 0.5) = 1.0"
        l2 = "Relever at D/E 0.25: 1.2"
        text(img, l0, "display", 50, IVORY, X + 22, 462, a, t=t)
        text(img, l0b, "display", 50, IVORY, X + 22, 518, a, t=t)
        text(img, l1, "display", fit(l1, "display", 56, TW - 64), MINT, X + 22, 586, a * ease_out(prog(t, T["l6"] + .5, .3)), t=t)
        k2 = a * ease_out(prog(t, T["qtr"] - .1, .3))
        if k2 > 0:
            s, c = surface(); gp = pulse(t, T["q12"] + .1, T["cta"] - .3, 1.0)
            rrect(c, X + 8, 654, X + TW - 40, 730, 18); c.set_source_rgba(*rgba(GOLD, (.12 + .18 * gp) * k2)); c.fill()
            img[:] = over(img, s)
        sz2 = fit(l2, "display", 58, TW - 64)
        w2 = text(img, "Relever at D/E 0.25:", "display", sz2, GOLD, X + 22, 662, k2, t=t)
        text(img, " 1.2", "display", sz2, GOLD, X + 22 + w2, 662, a * ease_out(prog(t, T["q12"] - .05, .2)), t=t)

    def pills(img, t):
        a = ease_out(prog(t, HK - .05, .3)) * (1 - prog(t, T["l6"] - .3, .3))
        if a <= 0:
            return
        kres = ease_out(prog(t, RES, .3))
        yb, ph = 486, 84
        for i in range(2):
            x0 = X + i * 380
            win = i == 1 and t >= RES
            pul = 0 if t >= RES else (.35 + .25 * math.sin(2 * math.pi * t / 1.4) if i == 1 else max(0, bump(t, T["trap"], 1.2), bump(t, T["zero4"], 1.0)))
            s, c = surface()
            rrect(c, x0, yb, x0 + 330, yb + ph, 40)
            c.set_source_rgba(*rgba(MINT if win else (52, 38, 32), .96 * a)); c.fill_preserve()
            edge = CORAL if i == 0 else MINT
            c.set_source_rgba(*rgba(edge, (.6 + .4 * pul) * a)); c.set_line_width(4 + 3 * pul); c.stroke()
            if i == 0 and t >= T["trap"] - .1:              # struck on "That's the trap"
                ks = ease_out(prog(t, T["trap"] - .1, .3))
                c.move_to(x0 + 56, yb + ph / 2); c.line_to(x0 + 56 + 218 * ks, yb + ph / 2)
                c.set_source_rgba(*rgba(CORAL, a)); c.set_line_width(6); c.stroke()
            if win:
                cx, cy = x0 + 280, yb + ph / 2
                c.move_to(cx - 16, cy); c.line_to(cx - 4, cy + 13); c.line_to(cx + 18, cy - 14)
                c.set_source_rgba(*rgba(INKD, a * kres)); c.set_line_width(7); c.stroke()
            img[:] = over(img, s)
            lab = "0.93" if i == 0 else ("1.0" if t >= RES else "?")
            text(img, lab, "display", 62, INKD if win else IVORY, x0 + 165 - (20 if win else 0) * kres, yb + 3, a, anchor="c", shadow=None, t=t)

    def header(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW - 24))
        seg = lambda a0, a1: ease_out(prog(t, a0 - .1, .12)) * (1 - prog(t, a1 - .22, .12))

        def line(s_, col, y, a, sz=76):
            text(img, s_, "display", FF(s_, sz), col, X, y, a, t=t)
        if t < T["l2"] - .1:
            a = seg(HK, T["l2"])
            text(img, "HYPOTHETICAL EXAMPLE", "display", 46, COPPER, X, 250, a, t=t)
            line("0.93 is the trap", CORAL, 300, a * ease_out(prog(t, T["trap"] - .3, .2)))
            line("Height = beta, 1 chip = 0.1", GOLD, 378, a * ease_out(prog(t, T["work"] - .1, .2)))
            kk_ = a * ease_out(prog(t, T["work"] + .4, .3))
            text(img, "1 column = $10M of capital", "display", fit("1 column = $10M of capital", "display", 46, TW - 30), IVORY, X, 604, kk_, t=t)
        elif t < T["l3"] - .1:
            a = seg(T["l2"], T["l3"])
            line("Levered beta 1.4", GOLD, 270, a)
            line("On average, 1.4x the market", IVORY, 356, a * ease_out(prog(t, T["stock"] - .1, .2)))
        elif t < T["l4"] - .1:
            a = seg(T["l3"], T["l4"])
            line("$100M equity, $50M debt", IVORY, 270, a)
            line("Equity takes the swings", GOLD, 356, a * ease_out(prog(t, T["fixed"] - .1, .2)))
        elif t < T["l5"] - .1:
            a = seg(T["l4"], T["l5"])
            if t < T["tax"] - .2:
                line("Over all $150M?", IVORY, 270, a)
                line("0.93: no tax", CORAL, 356, a * ease_out(prog(t, T["zero4"] - .1, .2)))
            else:
                ka = ease_out(prog(t, T["tax"] - .2, .2))
                line("Interest cuts tax", IVORY, 270, a * ka)
                line("$50M x 80% = $40M", SKY, 356, a * ease_out(prog(t, T["forty4"] - .1, .2)))
        elif t < T["l6"] - .1:
            a = seg(T["l5"], T["l6"])
            line("Unlevered value: $140M", IVORY, 270, a * (t >= BIZ))
            if t >= RES:
                line("1.4 x 100 / 140 = 1.0", MINT, 356, a * ease_out(prog(t, RES, .2)))
            else:
                line("$100M + $40M", GOLD, 356, a * (t >= BIZ))
        elif t < T["cta"] - .1:
            a = seg(T["l6"], T["cta"])
            line("Unlever to compare,", IVORY, 270, a)
            line("relever at the target's", MINT, 356, a * ease_out(prog(t, T["rel"] - .1, .2)))

    def cta(img, t):
        ac = ease_out(prog(t, T["cta"] - .1, .15))
        if ac <= 0:
            return
        text(img, "Send this to a friend", "display", min(80, fit("Send this to a friend", "display", 80, TW)), IVORY, X, 250, ac, t=t)
        text(img, "with a superday", "display", 80, GOLD, X, 340, ac, t=t)
        text(img, "coming up.", "display", 80, GOLD, X, 430, ac, t=t)
        k3 = ac * ease_out(prog(t, T["cta"] + .4, .25))
        k3b = ac * ease_out(prog(t, T["cta"] + .7, .25))
        s3, c3 = surface()
        for j, fill_ in enumerate((False, True)):
            y0 = 600 + j * 120
            rrect(c3, X, y0, X + 712, y0 + 96, 48)
            if fill_:
                c3.set_source_rgba(*rgba(MINT, .95 * k3b)); c3.fill_preserve()
                gp = .5 + .5 * math.sin(2 * math.pi * (t - T["cta"]) / 1.2)
                c3.set_source_rgba(*rgba(IVORY, .8 * gp * k3b)); c3.set_line_width(4 + 4 * gp); c3.stroke()
            else:
                c3.set_source_rgba(*rgba(CORAL, .9 * k3)); c3.set_line_width(5); c3.stroke()
        img[:] = over(img, s3)
        r1, r2 = "0.93 ignores the tax shield", "1.0 = 1.4 / (1 + 0.8 x 0.5)"
        text(img, r1, "display", fit(r1, "display", 56, 640), IVORY, X + 356, 616, k3, anchor="c", t=t)
        text(img, r2, "display", fit(r2, "display", 56, 640), INKD, X + 356, 736, k3b, anchor="c", shadow=None, t=t)
        k4 = ac * ease_out(prog(t, T["cta"] + .5, .3))
        for i_, q_ in enumerate(("Hypothetical figures.", "Hamada: MM with taxes,", "debt beta zero.")):
            text(img, q_, "display", 46, IVORY, X, 880 + 60 * i_, k4, t=t)

    GL = np.zeros((H + 400, W + 400), np.float32)
    cv2.circle(GL, (W // 2 + 200, H // 2 + 200), 420, 1.0, -1)
    GL = cv2.GaussianBlur(GL, (0, 0), 160) * 12

    RG = np.linspace(.20, 0, 300, dtype=np.float32)[:, None, None]

    def reflect(img):                                      # the columns' soft reflection on the floor, below the text area
        src = img[BASE + 8 - 300:BASE + 8][::-1].astype(np.float32)
        y0 = BASE + 66
        dst = img[y0:y0 + 300].astype(np.float32)
        img[y0:y0 + 300] = np.clip(dst + src * RG, 0, 255).astype(np.uint8)

    def draw(t):
        if t < HK:
            return HOOK.frame(t)
        dx, dy = int(200 + 150 * math.sin(t / 3.3)), int(200 + 120 * math.cos(t / 3.9))
        base_img = np.clip(BG.astype(np.float32) + GL[dy:dy + H, dx:dx + W, None] * np.array([.25, .45, .7], np.float32), 0, 255).astype(np.uint8)
        img = base_img.copy()
        if t < T["cta"] - .1:
            columns(img, t)
            market(img, t)
            formula(img, t)
            pills(img, t)
            header(img, t)
            kin = 1 - ease_out(prog(t, HK, .25))           # out of the hook's push: a quick fade in
            if kin > 0:
                img[:] = (img * (1 - .6 * kin)).astype(np.uint8)
        else:
            sub = base_img.copy()
            columns(sub, T["cta"] - .2, False)
            k = ease_out(prog(t, T["cta"] - .1, .35))
            img[:] = cv2.addWeighted(base_img, k, sub, 1 - k, 0)
            cta(img, t)
        return img

    meta = dict(total=total, hk=round(HK, 2), T={k_: round(float(v), 2) for k_, v in T.items()}, waves=(round(W0, 2), round(W1, 2)))
    if audit:
        for i in range(int(HK * 4) + 1, int(total * 4)):
            draw(i / 4)
        bad = [b for b in AUDIT if b[2] < 120 or b[3] > 860 or b[4] < 240 or b[5] > 1450 or b[6] < 36]
        meta["audit"] = dict(boxes=len(AUDIT), bad=bad[:30], n_bad=len(bad))
        return meta
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"sp_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = list(HOOK.events())
    events += [(HK + .1, "glow", .4), (FILL[1], "settle", .35), (T["stock"], "creak", .4), (DEBT_IN[1], "settle", .35)]
    events += [(T["swing"], "creak", .35), (GHOST[0], "paper", .3), (T["tax"], "stamp", .35), (TAXC[1], "dissolve", .4)]
    events += [(W0 + (j + 1) * WD - .05, "clink", .22) for j in range(WAVES)]
    events += [(RES, "zero", .5), (T["l6"], "paper", .3), (T["cta"], "settle", .35)]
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
    audio = F.mix(work, voice, starts, events, total, music, (RES - .9, RES - .2))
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
