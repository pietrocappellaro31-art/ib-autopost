"""Return the fund: the exit a VC fund needs is the fund size over its stake AT EXIT (29 Dec 2026 slot B, built 28 Dec
21:49 ET run; Gazette constitution v1.0; pillar E, venture capital; complementary to slot A's PE catch-up: A shows how a
fund's profit is split, B what one company must be worth for a venture fund to get its money back).

CONCEPT GATE (five angles, 1 to 5 on curiosity, interview relevance, value, originality, usefulness, animation potential,
accuracy, payoff, shares, saves, follows; out of 55):
1. Return the fund: a $100M VC fund buys 20% of a startup; later rounds cut the stake to 10%. The exit that returns the
   fund is $100M / 10% = $1B, not $100M / 20% = $500M. Binary numeric opening ($500M or $1B), the VC "fund returner" test
   that VC interviews ask about, a formula the viewer can repeat. Never used (topics.md has no fund-returner line; the
   26 Dec dilution Reel teaches how stakes shrink, this one what the shrunk stake means for the exit). 47.
2. MOIC vs IRR: used 14 Nov, inside 60 days. Rejected.
3. Dividend recap and IRR: an LBO topic, and LBO V6 ran on 24 Dec (no second LBO within a week). Rejected.
4. Treasury stock method: used 9 Nov, inside 60 days. Rejected.
5. Goodwill in an acquisition: used 8 Nov, inside 60 days. Rejected.
Pillar: slot B's last pillar was A (28 Dec premium); E is allowed (last E in slot B was 26 Dec).
Share reason: "a billion-dollar exit just to get the money back" surprises students who think 20% of $500M is enough.
Creative distance (repetition register, last ten rows): no grid poured in waterfall order with a trace (catch-up), no
caliper, lines, fraction, lid, tower squeeze, tank. Hero: an EXIT TOWER built one $100M floor at a time beside the FUND
VESSEL (ten rows of ten $1M cells, each row level with a floor); the fund's stake is a gold strip on every floor's right
edge and its share of each floor flies across into the vessel. 20%: each floor fills two rows (full at five floors);
at the cut, half of every strip turns lavender (later investors) and the top five rows drain; then each new floor
fills exactly the row level with it, so the tower and the vessel top out together at ten floors. Palette: espresso
brown-black with slate floors, gold stake, lavender later investors.

MODEL (hypothetical; locked): FUND 100, FLOOR 100 ($M of exit per floor), STAKE 20% until the cut, 10% after.
rows(stake) per floor = FLOOR * stake / 10. Exit = floors x 100; back to fund = filled rows x 10.
Labels change only on commits (a floor landing, a slab landing, a row draining); the counters equal the graphics on
every frame (asserted at each commit).

LAYOUT (Instagram-safe): essential text inside x 120 to 860, y 240 to 1450; every text 36 px or more. No real images.

    python3 build/studio/fundreturn.py [--stills '{"name": t}'] [--audit]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import fit, ease_out, prog, W, H, FPS
from fig35 import rgba, surface, over

F = C.F

IVORY, GREY = (246, 240, 230), (184, 172, 160)
BG0, BG1 = (52, 34, 24), (12, 8, 6)                       # espresso: distinct from teal-ink, burgundy, olive, violet, navy
SLATE, GOLD, CORAL, LAV, MINT = (168, 182, 196), (255, 196, 70), (255, 112, 96), (190, 160, 255), (120, 226, 180)
INKD = (14, 10, 8)

FUND, FLOOR = 100, 100
ENTRY, EXIT = .20, .10
rows_per = lambda s: round(FLOOR * s / 10)
assert rows_per(ENTRY) == 2 and rows_per(EXIT) == 1
assert FUND / ENTRY == 500 and FUND / EXIT == 1000

X, TW = 124, 736
Y0, FH = 1440, 72                                         # floor k spans [Y0 - k FH, Y0 - (k-1) FH]; 10 floors reach y 720
TX0, TX1 = 124, 424                                       # exit tower
VX0, VX1 = 504, 804                                       # fund vessel (ten $1M cells a row)
fy = lambda k: (Y0 - k * FH, Y0 - (k - 1) * FH)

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


def grad_fill(c, x0, y0, x1, y1, col, a=1.0, r=6):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *rgba(lerp_c(col, (255, 255, 255), .22), .97 * a))
    g.add_color_stop_rgba(1, *rgba(lerp_c(col, INKD, .3), .97 * a))
    rrect(c, x0, y0, x1, y1, r); c.set_source(g); c.fill()


def money(m):
    return "$1B" if m == 1000 else f"${m}M"


def background():
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(480, 1080, 40, 480, 1080, 820)
    g.add_color_stop_rgba(0, *rgba((150, 96, 50), .16)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_line_width(1)
    for k in range(0, 11):                                 # faint floor ruling
        y = Y0 - k * FH
        c.move_to(60, y); c.line_to(W - 60, y); c.set_source_rgba(1, 1, 1, .025); c.stroke()
    c.move_to(TX0 - 20, Y0 + 3); c.line_to(VX1 + 20, Y0 + 3); c.set_source_rgba(*rgba(GREY, .5)); c.set_line_width(3); c.stroke()
    return over(np.zeros((H, W, 3), np.uint8), s)


def render(stills=None, audit=False):
    global AUDIT
    AUDIT = [] if audit else None
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["fundreturn"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "tl.json", "w"))
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    L = tl["lines"]
    T = {}
    T["tw1"] = w("L1", "twenty"); T["te1"] = w("L1", "ten"); T["q500"] = w("L1", "five"); T["q1b"] = w("L1", "billion")
    T["l2"] = L["L2"]["a"]; T["floor"] = w("L2", "floor"); T["hund2"] = w("L2", "hundred"); T["tw2"] = w("L2", "twenty")
    T["sends"] = w("L2", "sends"); T["fund2"] = w("L2", "fund"); T["l2b"] = L["L2"]["b"]
    T["l3"] = L["L3"]["a"]; T["hund3"] = w("L3", "hundred"); T["full"] = w("L3", "full"); T["trap"] = w("L3", "trap")
    T["l4"] = L["L4"]["a"]; T["ten4"] = w("L4", "ten"); T["half"] = w("L4", "half"); T["later"] = w("L4", "later")
    T["l5"] = L["L5"]["a"]; T["ten5"] = w("L5", "ten")
    for k_, wd in ((6, "six"), (7, "seven"), (8, "eight"), (9, "nine"), (10, "ten")):
        T[f"f{k_}"] = w("L5", wd, 1 if wd == "ten" else 0)
    T["bil5"] = w("L5", "billion")
    T["l6"] = L["L6"]["a"]; T["over"] = w("L6", "divided"); T["one6"] = w("L6", "one")
    T["cta"] = L["L7"]["a"] - .15; T["l7"] = T["cta"]
    BG = background()

    # ---------------- the state model
    RISE, FLY = .28, .32
    floors = []                                            # (rise start, land, slab start, slab land, floor k, rows)
    MORPH = (T["l2"] - .2, T["floor"] + .2)
    floors.append((MORPH[1] - .01, MORPH[1], T["tw2"] + .45, T["sends"] + .2, 1, (1, 2)))
    a0, a1 = T["l2b"] - .15, T["hund3"] + .25
    st = (a1 - a0) / 4
    for i, k in enumerate((2, 3, 4, 5)):
        s0 = a0 + i * st
        floors.append((s0, s0 + FLY, s0 + .02, s0 + FLY, k, (2 * k - 1, 2 * k)))
    CUT0 = T["ten4"] - .05
    drains = [(CUT0, r) for r in (10, 9, 8, 7, 6)]          # all five rows leave on one frame
    CUT1 = CUT0 + .01
    for k in (6, 7, 8, 9, 10):
        land = T[f"f{k}"]
        floors.append((land - FLY, land, land - FLY + .02, land, k, (k,)))
    for p_, q_ in zip(floors, floors[1:]):
        assert p_[1] <= q_[1] and p_[3] <= q_[3] + 1e-6, (p_, q_)
    assert floors[4][3] < CUT0 - .3, (floors[4], CUT0)
    assert CUT1 < floors[5][0], (CUT1, floors[5])
    RES1 = floors[4][3]                                    # vessel full at 20% (the trap)
    RES2 = max(floors[-1][3], T["bil5"] - .05)             # the quiz closes

    def p2l(t):
        return ease_out(prog(t, CUT0 + .5, .3)) * (1 - prog(t, T["l5"] - .3, .3))

    def stake(t):
        return ENTRY if t < CUT0 else EXIT

    def kcut(t):                                           # the strip's left half turns lavender on the commit frame
        return 1.0 if t >= CUT0 else 0.0

    def n_floors(t):
        return sum(1 for f in floors if t >= f[1])

    def filled(t):
        rows = set()
        for f in floors:
            if t >= f[3]:
                rows.update(f[5])
        for d, r in drains:
            if t >= d and not any(f[3] > d and r in f[5] and t >= f[3] for f in floors):
                rows.discard(r)
        return rows

    for f in floors:                                       # counters equal the graphics at each commit
        assert n_floors(f[1]) == f[4], f
        assert abs(f[1] - f[3]) < 1e-6 or f[4] == 1, f
        assert all(r in filled(f[3]) for r in f[5]), f
    assert len(filled(RES1)) == 10 and len(filled(CUT1)) == 5 and len(filled(RES2)) == 10
    assert n_floors(RES1) == 5 and n_floors(RES2) == 10

    # ---------------- drawing
    def scene(img, t, labels=True):
        s, c = surface()
        nf = n_floors(t)
        sw0 = (TX1 - TX0) * ENTRY
        kc = kcut(t)
        trap = math.sin(math.pi * prog(t, T["trap"] - .15, 1.6))
        # vessel: 100 empty cells (dashed), filled rows in gold
        rows = filled(t)
        cw = (VX1 - VX0) / 10
        for r in range(1, 11):
            y0, y1 = fy(r)
            for q in range(10):
                x0 = VX0 + q * cw
                rrect(c, x0 + 3, y0 + 4, x0 + cw - 3, y1 - 4, 4)
                c.set_source_rgba(*rgba(GREY, .28)); c.set_line_width(2); c.stroke()
        for r in rows:
            y0, y1 = fy(r)
            for q in range(10):
                x0 = VX0 + q * cw
                grad_fill(c, x0 + 3, y0 + 4, x0 + cw - 3, y1 - 4, GOLD, r=4)
        for d, r in drains:                                 # a draining row: coral flash, then empty
            kd = prog(t, d, .7)
            if 0 < kd < 1:
                y0, y1 = fy(r)
                rrect(c, VX0, y0 + 2, VX1, y1 - 2, 6); c.set_source_rgba(*rgba(CORAL, .9 * (1 - kd))); c.set_line_width(5); c.stroke()
        hv = max(math.sin(math.pi * prog(t, T["full"] - .1, 1.2)), math.sin(math.pi * prog(t, RES2, 1.4)))
        rrect(c, VX0 - 8, fy(10)[0] - 8, VX1 + 8, Y0 + 8, 12)
        c.set_source_rgba(*rgba(GOLD if t >= CUT0 else (CORAL if t >= T["trap"] - .15 else GOLD), .25 + .7 * max(hv, trap if t < CUT0 else 0)))
        c.set_line_width(4 + 4 * max(hv, 0)); c.stroke()
        # the hook: the startup as one block with the fund's 20% strip, which shrinks into floor 1 on "floor"
        if t < MORPH[1]:
            km = eio(prog(t, MORPH[0], MORPH[1] - MORPH[0]))
            y0 = lerp(Y0 - 320, fy(1)[0] + 3, km)
            kin = ease_out(prog(t, 0, .4))
            grad_fill(c, TX0, y0, TX1, Y0 - 3, SLATE, a=kin, r=8)
            ks = ease_out(prog(t, T["tw1"] - .15, .4))
            if ks > 0:
                grad_fill(c, TX1 - sw0 * ks, y0, TX1, Y0 - 3, GOLD, a=kin, r=4)
                hp = math.sin(math.pi * prog(t, T["tw1"] - .1, 1.2))
                if T["tw1"] + 1.1 <= t < T["q500"] - .3:          # the fund's 20% keeps breathing while the hook is read
                    hp = max(hp, .55 + .45 * math.sin(2 * math.pi * (t - T["tw1"] - 1.1) / 1.1 - math.pi / 2))
                    rrect(c, TX1 - sw0, y0, TX1, Y0 - 3, 4); c.set_source_rgba(*rgba(IVORY, .35 * hp)); c.fill()
                if hp > 0:
                    rrect(c, TX1 - sw0 - 5, y0 - 5, TX1 + 5, Y0 + 2, 8); c.set_source_rgba(*rgba(GOLD, hp)); c.set_line_width(5); c.stroke()
            # the two candidate exits as ghost towers, rising on the spoken answers: 5 floors ($500M), 10 floors ($1B)
            for kk_, nfl, col, inset in ((T["q500"], 5, CORAL, 10), (T["q1b"], 10, GOLD, 0)):
                kq = ease_out(prog(t, kk_ - .2, .6)) * (1 - km)
                if kq <= 0:
                    continue
                top = lerp(Y0, fy(nfl)[0], kq)
                c.set_dash([14, 9]); rrect(c, TX0 - 8 - inset, top - inset / 2, TX1 + 8 + inset, Y0 + 2, 10)
                c.set_source_rgba(*rgba(col, .95 * kq)); c.set_line_width(5); c.stroke(); c.set_dash([])
        # tower floors
        for f in floors:
            r0, land, sa, sb, k, rr = f
            if t < r0 or (k == 1 and t < MORPH[1]):
                continue
            kr = 1.0 if k == 1 else ease_out(prog(t, r0, land - r0))
            y0, y1 = fy(k)
            dy = -24 * (1 - kr)
            grad_fill(c, TX0, y0 + 3 + dy, TX1, y1 - 3 + dy, SLATE, a=.35 + .65 * kr, r=6)
            if t >= land:
                pop = math.sin(math.pi * prog(t, land, .25))
                rrect(c, TX0 - 3, y0, TX1 + 3, y1, 8); c.set_source_rgba(*rgba(IVORY, .7 * pop)); c.set_line_width(4); c.stroke()
            # the stake strip on the floor's right edge: 20% gold; after the cut, the left half lavender
            if kr > .6:
                ka = min(1, (kr - .6) / .4)
                built_before_cut = k <= 5
                if built_before_cut:
                    grad_fill(c, TX1 - sw0, y0 + 3 + dy, TX1 - sw0 / 2, y1 - 3 + dy, lerp_c(GOLD, LAV, kc), a=ka, r=3)
                    grad_fill(c, TX1 - sw0 / 2, y0 + 3 + dy, TX1, y1 - 3 + dy, GOLD, a=ka, r=3)
                else:
                    grad_fill(c, TX1 - sw0, y0 + 3 + dy, TX1 - sw0 / 2, y1 - 3 + dy, LAV, a=ka, r=3)
                    grad_fill(c, TX1 - sw0 / 2, y0 + 3 + dy, TX1, y1 - 3 + dy, GOLD, a=ka, r=3)
                c.move_to(TX1 - sw0 / 2, y0 + 6 + dy); c.line_to(TX1 - sw0 / 2, y1 - 6 + dy)
                c.set_source_rgba(*rgba(INKD, .5 * ka * kc)); c.set_line_width(2); c.stroke()
        # sustained pulses while a beat explains something already on screen (no frozen stretches)
        def pulse(a0, a1, per=1.0):
            if not (a0 <= t < a1):
                return 0.0
            return (.5 - .5 * math.cos(2 * math.pi * (t - a0) / per)) * min(1, (t - a0) / .3, (a1 - t) / .3)
        p1 = pulse(T["l2"] + .6, floors[0][2], 1.0)                # floor 1 and its 20% strip
        if p1 > 0 and nf:
            rrect(c, TX0 - 5, fy(1)[0] - 4, TX1 + 5, Y0 + 4, 10); c.set_source_rgba(*rgba(IVORY, .9 * p1)); c.set_line_width(5); c.stroke()
            rrect(c, TX1 - sw0, fy(1)[0] + 3, TX1, Y0 - 3, 3); c.set_source_rgba(*rgba(GOLD, .5 * p1)); c.fill()
        p2 = pulse(CUT0 + .8, T["l5"] - .1, 1.0)                   # the later investors' halves
        kl2 = p2l(t)
        if kl2 > 0:                                                # a lavender tag on floors 3 and 4, pointing at the halves
            rrect(c, TX0 + 10, fy(4)[0] + 4, TX1 - sw0 - 14, fy(3)[1] - 4, 18); c.set_source_rgba(*rgba(LAV, .97 * kl2)); c.fill()
            yy = fy(4)[1]
            c.move_to(TX1 - sw0 - 14, yy - 16); c.line_to(TX1 - sw0 - 2, yy); c.line_to(TX1 - sw0 - 14, yy + 16); c.close_path(); c.fill()
        if p2 > 0:
            for k in range(1, nf + 1):
                y0, y1 = fy(k)
                rrect(c, TX1 - sw0 - 6, y0 - 2, TX1 - sw0 / 2 + 3, y1 + 2, 5); c.set_source_rgba(*rgba(LAV, .95 * p2)); c.set_line_width(6); c.stroke()
                rrect(c, TX1 - sw0, y0 + 3, TX1 - sw0 / 2, y1 - 3, 3); c.set_source_rgba(*rgba(IVORY, .45 * p2)); c.fill()
            rrect(c, VX0 - 4, fy(10)[0] - 4, VX1 + 4, fy(6)[1] + 2, 8); c.set_source_rgba(*rgba(CORAL, .14 * p2)); c.fill_preserve()
            c.set_source_rgba(*rgba(CORAL, .8 * p2)); c.set_line_width(5); c.stroke()
        # highlight the strips (L2 "twenty percent", L3 trap, L5 "ten million")
        hs = max(math.sin(math.pi * prog(t, T["tw2"] - .1, 1.0)), math.sin(math.pi * prog(t, T["ten5"] - .1, 1.0)), trap if t < CUT0 else 0)
        if hs > 0 and nf:
            wstrip = sw0 if t < CUT0 else sw0 / 2
            rrect(c, TX1 - wstrip - 4, fy(nf)[0] - 2, TX1 + 4, Y0 + 2, 6)
            c.set_source_rgba(*rgba(CORAL if (trap > 0 and t < CUT0) else GOLD, .95 * hs)); c.set_line_width(5); c.stroke()
        hl = math.sin(math.pi * prog(t, T["later"] - .1, 1.4))
        if hl > 0 and nf:
            rrect(c, TX1 - sw0 - 4, fy(nf)[0] - 2, TX1 - sw0 / 2 + 2, Y0 + 2, 6)
            c.set_source_rgba(*rgba(LAV, .95 * hl)); c.set_line_width(5); c.stroke()
        # L5: after the cut every floor lines up with exactly one row; gold connectors, one per landed floor
        k10 = ease_out(prog(t, T["ten5"] - .1, .3)) * (1 - prog(t, T["l6"] - .3, .3))
        if k10 > 0:
            for f in floors:
                if t >= f[3] or (f[4] <= 5 and t >= CUT1):
                    yc = sum(fy(f[4])) / 2
                    c.set_dash([8, 6]); c.move_to(TX1 + 6, yc); c.line_to(VX0 - 6, yc)
                    c.set_source_rgba(*rgba(GOLD, .9 * k10)); c.set_line_width(4); c.stroke(); c.set_dash([])
                    c.arc(VX0 - 8, yc, 6, 0, 2 * math.pi); c.fill()
        # L6 and L7: a ripple climbs the tower, each floor lighting with the one row it pays for (ten floors, ten rows)
        kr6 = 0
        if kr6 > 0:
            ph = ((t - T["l6"] - .2) / 2.2) % 1
            for k in range(1, 11):
                g_ = max(0, 1 - abs(ph * 11 - k) / 1.3)
                if g_ <= 0:
                    continue
                y0, y1 = fy(k)
                rrect(c, TX0 - 4, y0 + 1, TX1 + 4, y1 - 1, 8); c.set_source_rgba(*rgba(IVORY, .85 * g_ * kr6)); c.set_line_width(5); c.stroke()
                rrect(c, VX0 - 2, y0 + 1, VX1 + 2, y1 - 1, 8); c.set_source_rgba(*rgba(IVORY, .85 * g_ * kr6)); c.set_line_width(5); c.stroke()
                c.move_to(TX1 + 8, (y0 + y1) / 2); c.line_to(VX0 - 8, (y0 + y1) / 2)
                c.set_source_rgba(*rgba(GOLD, g_ * kr6)); c.set_line_width(6); c.stroke()
        # slabs flying from the strip to the vessel rows
        for f in floors:
            r0, land, sa, sb, k, rr = f
            if not (sa <= t < sb):
                continue
            kk = eio((t - sa) / (sb - sa))
            y0, y1 = fy(k)
            wst = sw0 if k <= 5 and sa < CUT0 else sw0 / 2
            src = (TX1 - wst, y0 + 3, TX1, y1 - 3)
            dst = (VX0 + 3, fy(max(rr))[0] + 4, VX1 - 3, fy(min(rr))[1] - 4)
            kx = ease_out(min(1, kk * 1.4)); ky = eio(kk)
            r_ = [lerp(src[q], dst[q], kx if q in (0, 2) else ky) for q in range(4)]
            lift = -14 * math.sin(math.pi * kk)
            grad_fill(c, r_[0], r_[1] + lift, r_[2], r_[3] + lift, GOLD, a=.65, r=5)
        kp = ease_out(prog(t, T["l6"] + .1, .35)) * (1 - prog(t, T["cta"] - .4, .3))
        if kp > 0:
            gp = .5 + .5 * math.sin(2 * math.pi * (t - T["l6"]) / 1.4)
            for yv, col in ((fy(5)[0], CORAL), (fy(10)[0], GOLD)):
                c.set_dash([16, 10]); c.move_to(TX0 - 10, yv); c.line_to(VX1 + 10, yv)
                c.set_source_rgba(*rgba(col, (.7 + .3 * gp) * kp)); c.set_line_width(5 + 2 * gp); c.stroke(); c.set_dash([])
            for k, col in ((5, CORAL), (10, GOLD)):
                y0, y1 = fy(k)
                rrect(c, TX0 + 6, y0 + 5, TX1 - 6, y1 - 5, 22); c.set_source_rgba(*rgba(col, .97 * kp)); c.fill()
                gk = gp if k == 10 else 1 - gp
                rrect(c, TX0 - 2, y0 - 3, TX1 + 2, y1 + 3, 26); c.set_source_rgba(*rgba(IVORY, .9 * gk * kp)); c.set_line_width(3 + 5 * gk); c.stroke()
                rrect(c, VX0 - 2, (fy(10)[0] if k == 10 else fy(5)[0]) - 3, VX1 + 2, Y0 + 3, 10)
                c.set_source_rgba(*rgba(col, .8 * gk * kp)); c.set_line_width(3 + 4 * gk); c.stroke()
        img[:] = over(img, s)
        if not labels:
            return
        if p2l(t) > 0:
            for i_, s_ in enumerate(("Later", "investors")):
                text(img, s_, "display", fit("investors", "display", 50, TX1 - sw0 - TX0 - 50), INKD, (TX0 + TX1 - sw0) / 2 - 2, fy(4)[0] + 14 + 62 * i_, p2l(t), anchor="c", shadow=None, t=t)
        if kp > 0:
            for k, lab in ((5, "$500M: half"), (10, "$1B: full")):
                text(img, lab, "display", fit(lab, "display", 54, TX1 - TX0 - 24), INKD, (TX0 + TX1) / 2, fy(k)[0] + 10, kp, anchor="c", shadow=None, t=t)
        kh = 1 - prog(t, MORPH[0], .3)
        if kh > 0:
            for kk_, nfl, col, lab in ((T["q500"], 5, CORAL, "$500M?"), (T["q1b"], 10, GOLD, "$1B?")):
                kq = ease_out(prog(t, kk_ + .3, .3)) * kh
                yl = fy(nfl)[0] - 66 if nfl == 5 else fy(nfl)[0] + 10
                text(img, lab, "display", 52, col, (TX0 + TX1) / 2, yl, kq, anchor="c", t=t)
            text(img, "STARTUP", "display", fit("STARTUP", "display", 56, TX1 - TX0 - sw0 - 24), INKD, (TX0 + TX1 - sw0) / 2, Y0 - 186, kh * ease_out(prog(t, 0, .4)), anchor="c", shadow=None, t=t)
            text(img, "$100M", "display", 56, GREY, (VX0 + VX1) / 2, fy(6)[0] + 4, kh, anchor="c", t=t)
            text(img, "FUND", "display", 56, GREY, (VX0 + VX1) / 2, fy(5)[0] + 4, kh, anchor="c", t=t)
        # floor 1's label: what a floor is
        kf = ease_out(prog(t, MORPH[1] - .05, .2)) if nf else 0
        if kf > 0:
            text(img, "$100M", "display", 58, INKD, (TX0 + TX1 - sw0) / 2, fy(1)[0] + 6, kf, anchor="c", shadow=None, t=t)
        # each floor's share, on the slab's row once it lands (L2 and L5 explanation beats)



    def readouts(img, t):
        a = ease_out(prog(t, floors[0][3], .25)) * (1 - prog(t, T["cta"] - .4, .3))
        if a <= 0:
            return
        nf = n_floors(t)
        back = 10 * len(filled(t))

        last_f = max([f[1] for f in floors if f[1] <= t] or [-9])
        pf = 1 + .1 * math.sin(math.pi * prog(t, last_f, .3))
        text(img, f"Exit {money(nf * FLOOR)}" if nf else "Exit $0", "display", int(58 * pf), IVORY, TX0, 606, a, t=t)
        evs = [f[3] for f in floors if f[3] <= t] + [d for d, _ in drains if d <= t]
        pb = 1 + .05 * math.sin(math.pi * prog(t, max(evs or [-9]), .3))
        col = GOLD if back == 100 else (CORAL if CUT0 <= t < floors[5][1] else IVORY)
        text(img, f"${back}M back", "display", 58, col, VX0, 606, a, t=t)

    def chips(img, t):
        """hook: the two stakes, said and shown"""
        a = 1 - prog(t, T["l2"] - .2, .3)
        if a <= 0:
            return
        s, c = surface()
        for i, (kk, col) in enumerate(((T["tw1"], GOLD), (T["te1"], LAV))):
            kq = ease_out(prog(t, kk - .15, .35)) * a
            x0 = X + i * 380
            rrect(c, x0, 596, x0 + 352, 680, 20); c.set_source_rgba(*rgba(col, .9 * kq)); c.set_line_width(4); c.stroke()
        img[:] = over(img, s)
        for i, (kk, lab, col) in enumerate(((T["tw1"], "Buys 20%", GOLD), (T["te1"], "At exit: 10%", LAV))):
            kq = ease_out(prog(t, kk - .15, .35)) * a
            text(img, lab, "display", fit(lab, "display", 58, 330), col, X + i * 380 + 176, 612, kq, anchor="c", t=t)

    def pills(img, t):
        a = 1 - prog(t, T["cta"] - .3, .3)
        if a <= 0:
            return
        res = t >= RES2
        kres = ease_out(prog(t, RES2, .3))
        yb, ph = 490, 76
        for i, (lab, kk) in enumerate((("$500M", T["q500"]), ("$1B", T["q1b"]))):
            x0 = X + i * 380
            pul = 0 if (res or t >= T["l2"]) else max(0, math.sin(math.pi * min(1, prog(t, kk - .1, .8))))
            pul = max(pul, .8 * math.sin(math.pi * prog(t, T["trap"] - .15, 1.4))) if i == 0 else pul
            win = res and i == 1
            s, c = surface()
            rrect(c, x0, yb, x0 + 352, yb + ph, 38)
            c.set_source_rgba(*rgba(GOLD if win else (70, 50, 38), .96 * a)); c.fill_preserve()
            edge = CORAL if (i == 0 and t >= T["trap"] - .15) else GOLD
            c.set_source_rgba(*rgba(edge, (.6 + .4 * pul) * a)); c.set_line_width(4 + 3 * pul); c.stroke()
            if win:
                cx, cy = x0 + 290, yb + ph / 2
                c.move_to(cx - 16, cy); c.line_to(cx - 4, cy + 13); c.line_to(cx + 18, cy - 14)
                c.set_source_rgba(*rgba(INKD, a * kres)); c.set_line_width(7); c.stroke()
            img[:] = over(img, s)
            if i == 0:
                kt = ease_out(prog(t, T["trap"] - .1, .12))
                text(img, lab, "display", 60, IVORY, x0 + 176, yb + 6, a * (1 - kt), anchor="c", shadow=None, t=t)
                text(img, "$500M at 20%", "display", fit("$500M at 20%", "display", 56, 320), CORAL, x0 + 176, yb + 10, a * kt * (1 - .3 * kres), anchor="c", shadow=None, t=t)
            else:
                text(img, lab, "display", 60, INKD if win else IVORY, x0 + 176 - (18 if win else 0) * kres, yb + 6, a, anchor="c", shadow=None, t=t)

    def header(img, t):
        FF = lambda s_, sz: min(sz, fit(s_, "display", sz, TW))
        seg = lambda a0, a1: ease_out(prog(t, a0 - .1, .12)) * (1 - prog(t, a1 - .22, .12))
        def line(s_, col, y, a, sz=78):
            text(img, s_, "display", FF(s_, sz), col, X, y, a, t=t)
        if t < T["l2"] - .1:
            a = 1 - prog(t, T["l2"] - .3, .2)
            text(img, "INTERVIEW Q | HYPOTHETICAL", "display", fit("INTERVIEW Q | HYPOTHETICAL", "display", 52, TW), GOLD, X, 242, a, t=t)
            line("What exit returns", IVORY, 300, a)
            line("a $100M VC fund?", GOLD, 388, a)
        elif t < T["l3"] - .1:
            a = seg(T["l2"], T["l3"])
            line("Each floor: $100M", IVORY, 300, a)
            b_ = ease_out(prog(t, T["tw2"] - .1, .25))
            line("20% of it: $20M", GOLD, 388, a * b_)
        elif t < T["l4"] - .1:
            a = seg(T["l3"], T["l4"])
            nf = n_floors(t)
            line(f"{nf} floors = {money(nf * 100)}" if nf < 5 else "5 floors = $500M", IVORY, 300, a)
            if t < T["trap"] - .1:
                line("returns the fund?", GOLD, 388, a * ease_out(prog(t, T["full"] - .1, .25)))
            else:
                line("That's the trap", CORAL, 388, a * ease_out(prog(t, T["trap"] - .1, .25)))
        elif t < T["l5"] - .1:
            a = seg(T["l4"], T["l5"])
            if t >= CUT0:
                line("At exit you own 10%", IVORY, 300, a)
            else:
                line("But by the exit...", IVORY, 300, a)
            b_ = ease_out(prog(t, CUT0 + .3, .25))
            line("Half went to later rounds", LAV, 388, a * b_, 70)
        elif t < T["l6"] - .1:
            a = seg(T["l5"], T["l6"])
            nf = n_floors(t)
            line("Each floor: $10M back", IVORY, 300, a)
            if t >= RES2:
                line("10 floors = $1B", GOLD, 388, a * ease_out(prog(t, RES2, .25)))
            elif nf > 5:
                line(f"{nf} floors = {money(nf * 100)}", GOLD, 388, a)
        elif t < T["l7"] - .1:
            a = seg(T["l6"], T["l7"])
            line("Exit needed = fund / stake", IVORY, 300, a)
            line("$100M / 10% = $1B", GOLD, 388, a * ease_out(prog(t, T["over"] + .6, .3)))
        elif t < T["cta"] - .1:
            a = seg(T["l7"], T["cta"])
            line("The VC test: could", IVORY, 300, a)
            line("one company return it?", GOLD, 388, a)

    def cta(img, t):
        ac = ease_out(prog(t, T["cta"] - .1, .15))
        if ac <= 0:
            return
        text(img, "Send this to a friend", "display", min(80, fit("Send this to a friend", "display", 80, TW)), IVORY, X, 250, ac, t=t)
        text(img, "with a superday", "display", 80, GOLD, X, 340, ac, t=t)
        text(img, "coming up.", "display", 80, GOLD, X, 430, ac, t=t)
        k2 = ac * ease_out(prog(t, T["cta"] + .4, .4))
        text(img, "Exit to return the fund =", "display", fit("Exit to return the fund =", "display", 58, TW), LAV, X, 560, k2, t=t)
        text(img, "fund / stake AT EXIT", "display", 58, LAV, X, 632, k2, t=t)
        k3 = ac * ease_out(prog(t, T["cta"] + .5, .25))
        k3b = ac * ease_out(prog(t, T["cta"] + .8, .25))
        s3, c3 = surface()
        for j, fill in enumerate((False, True)):
            y0 = 760 + j * 120
            rrect(c3, X, y0, X + 736, y0 + 96, 48)
            if fill:
                c3.set_source_rgba(*rgba(GOLD, .95 * k3b)); c3.fill_preserve()
                gp = .5 + .5 * math.sin(2 * math.pi * (t - T["cta"]) / 1.2)
                c3.set_source_rgba(*rgba(IVORY, .8 * gp * k3b)); c3.set_line_width(4 + 4 * gp); c3.stroke()
            else:
                c3.set_source_rgba(*rgba(GREY, .9 * k3)); c3.set_line_width(5); c3.stroke()
        img[:] = over(img, s3)
        r1, r2 = "$500M: the 20% entry stake", "$1B: the 10% stake at exit"
        text(img, r1, "display", fit(r1, "display", 56, 650), IVORY, X + 368, 783, k3, anchor="c", t=t)
        text(img, r2, "display", fit(r2, "display", 56, 650), INKD, X + 368, 903, k3b, anchor="c", shadow=None, t=t)
        k4 = ac * ease_out(prog(t, T["cta"] + .9, .3))
        for i_, q_ in enumerate(("Hypothetical figures.", "Gross proceeds, before", "fees and preferences.")):
            text(img, q_, "display", 52, IVORY, X, 1030 + 66 * i_, k4, t=t)

    GL = np.zeros((H + 400, W + 400), np.float32)
    cv2.circle(GL, (W // 2 + 200, H // 2 + 200), 420, 1.0, -1)
    GL = cv2.GaussianBlur(GL, (0, 0), 160) * 12

    def draw(t):
        dx, dy = int(200 + 150 * math.sin(t / 3.3)), int(200 + 120 * math.cos(t / 3.9))
        base_img = np.clip(BG.astype(np.float32) + GL[dy:dy + H, dx:dx + W, None] * np.array([.25, .4, .6], np.float32), 0, 255).astype(np.uint8)
        img = base_img.copy()
        if t < T["cta"] - .1:
            scene(img, t)
            chips(img, t)
            readouts(img, t)
            pills(img, t)
            header(img, t)
        else:
            sub = base_img.copy()
            scene(sub, T["cta"] - .2, False)
            k = ease_out(prog(t, T["cta"] - .1, .35))
            img[:] = cv2.addWeighted(base_img, k, sub, 1 - k, 0)
            cta(img, t)
        return img

    meta = dict(total=total, T={k_: round(float(v), 2) for k_, v in T.items()}, cut=(round(CUT0, 2), round(CUT1, 2)),
                floors=[(round(f[1], 2), round(f[3], 2), f[4]) for f in floors], res=(round(RES1, 2), round(RES2, 2)))
    if audit:
        for i in range(int(total * 4)):
            draw(i / 4)
        bad = [b for b in AUDIT if b[2] < 120 or b[3] > 860 or b[4] < 240 or b[5] > 1450 or b[6] < 36]
        meta["audit"] = dict(boxes=len(AUDIT), bad=bad[:30], n_bad=len(bad))
        return meta
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"sp_{name}.jpg"), draw(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return meta

    events = [(0.0, "glow", .5), (T["q500"], "type", .3), (T["q1b"], "type", .3)]
    events += [(f[1], "settle", .5) for f in floors] + [(f[3], "clink", .22) for f in floors]
    events += [(RES1, "stamp", .35), (CUT0, "dissolve", .6)]
    events += [(RES2, "stamp", .5), (T["l6"], "paper", .3), (T["cta"], "settle", .35)]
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
    audio = F.mix(work, voice, starts, events, total, music, (RES2 - .9, RES2 - .2))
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
