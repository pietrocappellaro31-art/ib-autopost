"""LBO 1 (22 Dec 2026): studio-lbo-double.mp4. Double the money without raising enterprise value.

Hypothetical, simplified model (one source of truth, MODEL below): enterprise value 100 at entry and exit; 50 equity +
50 debt at entry; the company's own cash repays 50 of debt over the holding period (illustrated as 10 a year for 5
years); exit equity = 100 - 0 = 100; gross multiple 100 / 50 = 2.0x. No excess cash, fees, costs or other flows.

The picture is the model: the company is a fixed engraved frame of 100 coins ($1M each). The frame never changes
size (enterprise value constant). Borrowing turns the bottom 50 coins to the lenders' burgundy side; each year copper
cash coins rise out of the company and fly to the lenders, and as they land one row turns back to gold. The three
plaques (equity, value, debt) and the multiple are counted from the coins themselves.

    python3 build/studio/lbo1.py [--stills json]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from dealv2 import wrap
from fig35 import rgba, surface, to_sprite, paste, tsprite
from fig100 import engraved_ground, blob

F, E = C.F, C.E
CTA = "Send this to a friend with a superday coming up."
IVORY_T, GOLD_T, BURG_T = (246, 238, 220), (232, 192, 110), (226, 132, 136)
GOLD, GOLD_D, CHAMP, BURG, COPPER = (214, 170, 92), (128, 86, 22), (236, 204, 140), (128, 36, 46), (184, 108, 64)
MODEL = dict(ev=100, debt0=50, eq0=50, years=5)
PER_YEAR = MODEL["debt0"] // MODEL["years"]          # 10 coins ($10M) a year, illustrative
GX0, GY0, CELL = 110, 640, 86                          # the 10 x 10 company
CR_ = 37
PL = {"eq": (190, 478), "ev": (540, 478), "debt": (890, 478)}


def eio(x):
    return ease_io(min(1, max(0, x)))


def lerp(a, b, k):
    return a + (b - a) * k


def cell(r, c):
    return GX0 + CELL / 2 + c * CELL, GY0 + CELL / 2 + r * CELL


# ---------------------------------------------------------------- the coins (drawn once, big, then mip-mapped)
def coin_art(kind, D=256):
    s, c = surface(D, D)
    R = D / 2 - 2
    c.translate(D / 2, D / 2)
    if kind == "gold":
        rim = ((252, 228, 160), (204, 158, 74), (118, 78, 22)); field = ((246, 214, 140), (196, 150, 66)); ink = (110, 70, 16)
    elif kind == "debt":
        rim = ((232, 168, 120), (176, 104, 62), (96, 48, 24)); field = ((150, 50, 62), (82, 18, 30)); ink = (236, 178, 128)
    else:
        rim = ((240, 176, 128), (184, 108, 64), (100, 52, 24)); field = ((222, 150, 100), (160, 84, 44)); ink = (96, 44, 16)
    g = cairo.LinearGradient(-R, -R, R, R)
    for k, col in zip((0, .5, 1), rim):
        g.add_color_stop_rgba(k, *rgba(col))
    c.arc(0, 0, R, 0, 2 * math.pi); c.set_source(g); c.fill()
    c.set_line_width(R * .018)
    for k in range(120):                                             # reeded edge
        a = k / 120 * 2 * math.pi
        c.move_to(R * .9 * math.cos(a), R * .9 * math.sin(a)); c.line_to(R * .99 * math.cos(a), R * .99 * math.sin(a))
        c.set_source_rgba(*rgba(rim[2], .55)); c.stroke()
    g = cairo.RadialGradient(-R * .3, -R * .35, R * .05, 0, 0, R * .86)
    g.add_color_stop_rgba(0, *rgba(field[0])); g.add_color_stop_rgba(1, *rgba(field[1]))
    c.arc(0, 0, R * .84, 0, 2 * math.pi); c.set_source(g); c.fill()
    c.set_line_width(R * .008)
    for k in range(36):                                              # engraved rosette
        c.save(); c.rotate(k * math.pi / 36); c.scale(1, .36); c.arc(0, 0, R * .7, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*rgba(ink, .16)); c.stroke()
    for rr, lw in ((.84, .03), (.76, .012)):
        c.arc(0, 0, R * rr, 0, 2 * math.pi); c.set_source_rgba(*rgba(ink, .7)); c.set_line_width(R * lw); c.stroke()
    g = cairo.LinearGradient(-R, -R, R * .2, R * .2)                 # lamp highlight
    g.add_color_stop_rgba(0, 1, 1, 1, .32); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.arc(0, 0, R, 0, 2 * math.pi); c.set_source(g); c.fill()
    img = to_sprite(s)
    label = "$1M" if kind != "cash" else "$"
    sp = tsprite(label, "display", int(R * (.62 if kind != "cash" else 1.0)), ink, 0)
    paste(img, sp, D / 2, D / 2 + R * .02)
    return img


def mips(img):
    out = {img.shape[1]: img}
    for d in (128, 80, 48):
        out[d] = cv2.resize(img, (d, d), interpolation=cv2.INTER_AREA)
    return out


def pick(m, d):
    for k in sorted(m):
        if k >= d * 1.05:
            return m[k]
    return m[max(m)]


def frame_art():
    """The company: an engraved gold frame round the 10 x 10 field (BGRA, full frame), plus its label."""
    s, c = surface()
    x0, y0, x1, y1 = GX0 - 18, GY0 - 18, GX0 + 10 * CELL + 18, GY0 + 10 * CELL + 18
    c.rectangle(x0 + 8, y0 + 8, x1 - x0 - 16, y1 - y0 - 16); c.set_source_rgba(*rgba((8, 14, 32), .55)); c.fill()
    for ins, lw, a in ((0, 7, 1), (10, 1.4, .8), (14, .6, .5)):
        c.rectangle(x0 + ins, y0 + ins, x1 - x0 - 2 * ins, y1 - y0 - 2 * ins)
        g = cairo.LinearGradient(x0, y0, x1, y1)
        g.add_color_stop_rgba(0, *rgba((250, 222, 156), a)); g.add_color_stop_rgba(.5, *rgba((196, 148, 70), a)); g.add_color_stop_rgba(1, *rgba((120, 78, 26), a))
        c.set_source(g); c.set_line_width(lw); c.stroke()
    for (x, y) in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
        c.arc(x, y, 13, 0, 2 * math.pi); c.set_source_rgba(*rgba(GOLD)); c.fill()
        c.arc(x, y, 7, 0, 2 * math.pi); c.set_source_rgba(*rgba((60, 40, 12))); c.fill()
    return to_sprite(s)


def plaque_art(col_edge):
    w, h = 310, 138
    s, c = surface(w * 2, h * 2)
    c.scale(2, 2)
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgba(0, *rgba((30, 44, 80))); g.add_color_stop_rgba(1, *rgba((12, 20, 42)))
    c.rectangle(0, 0, w, h); c.set_source(g); c.fill()
    for ins, lw in ((4, 2.4), (10, .7)):
        c.rectangle(ins, ins, w - 2 * ins, h - 2 * ins); c.set_source_rgba(*rgba(col_edge, .95)); c.set_line_width(lw); c.stroke()
    return to_sprite(s)


# ---------------------------------------------------------------- the film
def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["lbo1"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    T = dict(sold=w("L1", "sold"), doubled=w("L1", "doubled"), fifty=w("L2", "fifty"), borrowed=w("L2", "borrowed"),
             cash=w("L2", "cash"), same=w("L3", "same"), zero=w("L3", "zero"), debt3=w("L3", "debt"), fifty3=w("L3", "fifty"),
             became=w("L3", "became"), hundred=w("L3", "hundred"))
    T["pull0"], T["pull1"] = 1.75, 3.2
    T["bought"], T["soldlbl"] = 3.1, 3.5
    T["eq"] = T["fifty"] - .05
    T["borrow0"] = T["borrowed"] - .35
    T["y0"] = T["cash"] - .85
    T["ystep"] = (T["debt3"] - .25 - .95 - T["y0"]) / (MODEL["years"] - 1)
    T["years"] = [T["y0"] + k * T["ystep"] for k in range(MODEL["years"])]
    T["mult"] = T["became"] + .05
    T["cta"] = T["hundred"] + .45
    LAUNCH, FLIGHT, WAVE = .3, .38, .32

    rng = np.random.default_rng(5)
    CASH = []                                                    # (year, k, source cell, launch time)
    for y, ty in enumerate(T["years"]):
        cells = rng.choice(100, PER_YEAR, replace=False)
        for k, ci in enumerate(cells):
            CASH.append((y, k, divmod(int(ci), 10), ty + k * LAUNCH / PER_YEAR))

    def repay_t(r, c):
        """Time debt coin (r, c) turns back to gold, or None for an equity coin."""
        if r < 5:
            return None
        y = r - 5
        arrive = T["years"][y] + LAUNCH + FLIGHT
        return arrive + c * WAVE / 10

    def borrow_t(r, c):
        return None if r < 5 else T["borrow0"] + (r - 5) * .09 + c * .035

    # one model: everything below is counted from the coins
    def repaid(t):
        return sum(1 for r in range(5, 10) for c in range(10) if t >= repay_t(r, c) + .09)

    def borrowed(t):
        return sum(1 for r in range(5, 10) for c in range(10) if t >= borrow_t(r, c) + .09)

    def debt(t):
        return borrowed(t) - repaid(t)

    def equity(t):
        return MODEL["ev"] - MODEL["debt0"] if t < T["borrow0"] else MODEL["ev"] - debt(t) - (MODEL["debt0"] - borrowed(t))

    GROUND = engraved_ground()
    G, D_, K = mips(coin_art("gold", 256)), mips(coin_art("debt", 256)), mips(coin_art("cash", 128))
    HERO = coin_art("gold", 640)
    FRAME = frame_art()
    PLQ = {"eq": plaque_art(GOLD), "ev": plaque_art(CHAMP), "debt": plaque_art((200, 80, 90))}
    SH = blob(34, 12, 150, 5)
    PLBL = {"eq": tsprite("EQUITY", "headline", 48, CHAMP, 8), "ev": tsprite("COMPANY VALUE", "headline", 44, CHAMP, 5),
            "debt": tsprite("DEBT", "headline", 48, (236, 150, 150), 8)}
    NUM = {}

    def num(key, s, col):
        if (key, s) not in NUM:
            NUM[(key, s)] = tsprite(s, "display", 116, col, 0)
        return NUM[(key, s)]

    LBL = dict(bought=tsprite("BOUGHT  $100M", "headline", 64, CHAMP, 8), sold=tsprite("SOLD  $100M", "headline", 64, CHAMP, 8),
               each=tsprite("THE COMPANY  \u00b7  EACH COIN = $1M OF VALUE", "headline", 40, (210, 202, 186), 5),
               years=[tsprite(f"Y{k + 1}", "headline", 52, CHAMP, 2) for k in range(5)],
               lenders=tsprite("REPAID FROM CASH", "headline", 34, (236, 150, 150), 4), same=tsprite("UNCHANGED", "headline", 34, CHAMP, 6))
    MULT = tsprite("2.0\u00d7", "display", 300, GOLD_T, 0)

    HERO_C = cell(2, 4)
    KEYS = [(0, HERO_C, 4.0, (540, 1180)), (T["pull0"], (HERO_C[0], HERO_C[1] + 6), 3.7, (540, 1180)),
            (T["pull1"], (540, 1000), 1.0, (540, 1000)), (T["y0"], (540, 1010), 1.025, (540, 1010)),
            (T["same"], (540, 1000), 1.0, (540, 1000)), (total, (540, 1020), 1.035, (540, 1010))]

    def cam(t):
        for (t0, f0, z0, a0), (t1, f1, z1, a1) in zip(KEYS, KEYS[1:]):
            if t <= t1:
                k = eio((t - t0) / max(1e-3, t1 - t0))
                return (lerp(f0[0], f1[0], k), lerp(f0[1], f1[1], k)), lerp(z0, z1, k), (lerp(a0[0], a1[0], k), lerp(a0[1], a1[1], k))
        return KEYS[-1][1:]

    def flip_draw(img, mA, mB, x, y, d, f, alpha=1.0, glow=1.0):
        """Draw a coin turning over: f in [0, 1], side A to side B, about its vertical axis, lifting as it turns."""
        ang = math.pi * f
        lift = math.sin(ang)
        dd = d * (1 + .18 * lift)
        sp = pick(mA if f < .5 else mB, dd)
        wx = max(2, int(sp.shape[1] * abs(math.cos(ang))))
        if wx != sp.shape[1]:
            sp = cv2.resize(sp, (wx, sp.shape[0]), interpolation=cv2.INTER_AREA)
            sp = sp.copy(); sp[..., :3] = (sp[..., :3] * (.7 + .3 * abs(math.cos(ang)))).astype(np.uint8)
        if glow != 1.0:
            sp = sp.copy(); sp[..., :3] = np.clip(sp[..., :3].astype(np.float32) * glow, 0, 255).astype(np.uint8)
        sc = dd / sp.shape[0]
        paste(img, SH, x + d * (.08 + .25 * lift), y + d * (.36 + .3 * lift), 0, d / 70 * (1 + .3 * lift), .8 / (1 + 1.5 * lift) * alpha)
        paste(img, sp, x, y - d * .12 * lift, 0, sc, alpha)

    def frame_at(t):
        (fx, fy), z, (ax, ay) = cam(t)
        S = lambda p: ((p[0] - fx) * z + ax, (p[1] - fy) * z + ay)
        M = np.float32([[z, 0, ax - fx * z], [0, z, ay - fy * z]])
        img = cv2.warpAffine(GROUND, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if z > 1.5:
            img = cv2.GaussianBlur(img, (0, 0), (z - 1.5) * 1.6)
        fr = cv2.warpAffine(FRAME, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        a = fr[..., 3:4].astype(np.float32) / 255 * min(1, max(0, (2.0 - z) / .8))
        pulse = 1 + .35 * math.exp(-((t - T["same"] - .25) / .3) ** 2)
        img = (img * (1 - a) + np.clip(fr[..., :3] * pulse, 0, 255) * a).astype(np.uint8)
        d = 2 * CR_ * z
        sweep = (t * 520) % 2600 - 600                                 # a slow light passing over the metal
        for r in range(10):
            for c in range(10):
                p = cell(r, c); x, y = S(p)
                if x < -d or x > W + d or y < -d or y > H + d:
                    continue
                glow = 1 + .22 * math.exp(-(((p[0] + p[1] * .6) - sweep) / 90) ** 2)
                if (r, c) == (2, 4) and t < T["pull1"]:                # the hero coin: dropped in spinning
                    dk = prog(t, 0, .55)
                    spin = (1 - ease_out(prog(t, 0, 1.2))) * 3.5 * math.pi
                    f = (spin / math.pi) % 1.0
                    lift = (1 - ease_out(dk))
                    flip_draw(img, {640: HERO, **G}, {640: HERO, **G}, x, y - 80 * z * lift, d * (1 + .3 * lift), f, glow=glow)
                    continue
                tb, tr = borrow_t(r, c), repay_t(r, c)
                if tb is None:
                    eqg = 1 + .25 * math.exp(-((t - T["eq"] - .2 - r * .05) / .18) ** 2)
                    flip_draw(img, G, G, x, y, d, 0, glow=glow * eqg)
                elif t < tb:
                    dim = 1 - .25 * eio(prog(t, T["eq"], .3))
                    flip_draw(img, G, G, x, y, d, 0, glow=glow * dim)
                elif t < tr:
                    f = eio(prog(t, tb, .18))
                    flip_draw(img, G, D_, x, y, d, f, glow=glow if f >= 1 else 1)
                else:
                    f = eio(prog(t, tr, .18))
                    flip_draw(img, D_, G, x, y, d, f, glow=glow * (1 + .5 * math.exp(-((t - tr - .18) / .12) ** 2)))
        # cash: copper coins rise out of the company and fly to the lenders' plaque
        tgt = S((PL["debt"][0], PL["debt"][1] + 10))
        for (y_, k, (r, c), tl_) in CASH:
            u = prog(t, tl_, FLIGHT)
            if not 0 < u < 1:
                continue
            p = S(cell(r, c))
            rise = ease_out(min(1, u / .3))
            sx, sy = p[0], p[1] - 40 * z * rise
            v = eio(max(0, (u - .25) / .75))
            x = lerp(sx, tgt[0], v); y = lerp(sy, tgt[1], v) - 220 * z * math.sin(v * math.pi)
            dd = 54 * z * (1 + .35 * math.sin(v * math.pi)) * (1 - .35 * v)
            flip_draw(img, K, K, x, y, dd, (u * 2.2) % 1.0)
        # year tags beside the debt rows
        for yk in range(5):
            ta = ease_out(prog(t, T["years"][yk], .2))
            if ta > 0:
                p = S((GX0 - 52, cell(5 + yk, 0)[1]))
                paste(img, LBL["years"][yk], p[0], p[1], 0, z / 2, ta * (1 - .5 * prog(t, T["years"][yk] + 1.0, .4)))
        # labels round the frame
        for key, tt, xx in (("bought", T["bought"], 300), ("sold", T["soldlbl"], 780)):
            k = prog(t, tt, .2)
            if k > 0:
                p = S((xx, GY0 + 10 * CELL + 58))
                paste(img, LBL[key], p[0], p[1], 0, z / 2 * (1 + .3 * (1 - ease_out(k))), min(1, k * 1.5) * (1 - prog(t, T["eq"] - .3, .3)))
        k = prog(t, T["eq"] - .1, .3)
        if k > 0:
            p = S((540, GY0 + 10 * CELL + 58)); paste(img, LBL["each"], p[0], p[1], 0, z / 2, k)
        # the plaques, counted from the coins
        pa = ease_out(prog(t, T["eq"] - .15, .35))
        if pa > 0:
            vals = {"eq": (f"${equity(t)}M", GOLD_T), "ev": ("$100M", IVORY_T), "debt": (f"${debt(t) if t >= T['borrow0'] else 50}M", BURG_T)}
            for key in ("eq", "ev", "debt"):
                ka = pa if key != "debt" else ease_out(prog(t, T["borrow0"] - .1, .3))
                ka *= 1 if key != "debt" else (1 - .45 * prog(t, T["zero"], .4))
                if ka <= 0:
                    continue
                p = S(PL[key])
                bump = 1.0
                if key == "ev":
                    bump = 1 + .06 * math.exp(-((t - T["same"] - .25) / .25) ** 2)
                paste(img, PLQ[key], p[0], p[1], 0, z / 2 * bump, ka)
                paste(img, PLBL[key], p[0], p[1] - 38 * z, 0, z / 2, ka)
                s, col = vals[key]
                paste(img, num(key, s, col), p[0], p[1] + 18 * z, 0, z / 2 * bump, ka)
            m = equity(t) / MODEL["eq0"]
            mp = S((PL["eq"][0], PL["eq"][1] + 92))
            text(img, f"{m:.1f}\u00d7 their money", "headline", int(30 * z), GOLD_T, mp[0], mp[1] - 15 * z, pa * ease_out(prog(t, T["borrow0"], .3)), anchor="c", shadow="dark")
            sa = ease_out(prog(t, T["same"], .25))
            if sa > 0:
                p = S((PL["ev"][0], PL["ev"][1] + 92)); paste(img, LBL["same"], p[0], p[1], 0, z / 2, sa)
            la = ease_out(prog(t, T["y0"], .25)) * (1 - prog(t, T["zero"], .3))
            if la > 0:
                p = S((PL["debt"][0], PL["debt"][1] + 92)); paste(img, LBL["lenders"], p[0], p[1], 0, z / 2, la)
        # the payoff: 2.0x stamped over the all-gold company
        if t >= T["mult"]:
            k = prog(t, T["mult"], .28)
            ov = img.copy()
            cv2.ellipse(ov, (540, 1040), (470, 300), 0, 0, 360, (8, 10, 22), -1, cv2.LINE_AA)
            ov = cv2.GaussianBlur(ov, (0, 0), 40)
            img = cv2.addWeighted(img, 1 - .55 * min(1, k * 1.5), ov, .55 * min(1, k * 1.5), 0)
            paste(img, MULT, 540, 1010, 0, .78 * (1 + .3 * (1 - ease_out(k))), min(1, k * 1.8))
            text(img, "$50M in.  $100M out.", "headline", 52, IVORY_T, 540, 1190, ease_out(prog(t, T["mult"] + .3, .3)), anchor="c", shadow="dark")
        img[:400] = (img[:400].astype(np.float32) * SCRIM).astype(np.uint8)
        captions(img, t)
        return img

    SCRIM = np.linspace(.5, 1, 400, dtype=np.float32)[:, None, None]

    def blk(img, s, role, size, rgb, x, y, a, width=920, lead=1.14):
        lines = wrap(s, role, size, width)
        for i, ln in enumerate(lines):
            text(img, ln, role, size, rgb, x, y + i * size * lead, a, shadow="dark")
        return y + len(lines) * size * lead

    def captions(img, t):
        if t < T["eq"] - .1:
            a = 1 - prog(t, T["eq"] - .3, .2)
            text(img, "Bought for $100M.", "display", 80, IVORY_T, 88, 110, a, shadow="dark")
            text(img, "Sold for $100M.", "display", 80, IVORY_T, 88, 200, a * ease_out(prog(t, .1, .15)), shadow="dark")
            y = blk(img, "Investors doubled their money.", "display", fit("Investors doubled their money.", "display", 80, 910), GOLD_T, 88, 290, a * ease_out(prog(t, .3, .2)), 920)
            text(img, "Hypothetical, simplified example.", "headline", 32, (206, 206, 218), 92, y + 4, a * ease_out(prog(t, .6, .3)), shadow="dark")
        elif t < T["y0"] - .1:
            a = ease_out(prog(t, T["eq"] - .1, .2)) * (1 - prog(t, T["y0"] - .3, .2))
            text(img, "$50M of their money.", "display", 80, GOLD_T, 88, 130, a, shadow="dark")
            text(img, "$50M borrowed.", "display", 80, BURG_T, 88, 226, a * ease_out(prog(t, T["borrow0"], .25)), shadow="dark")
            text(img, "The company is the same $100M either way.", "headline", 34, IVORY_T, 92, 336, a * ease_out(prog(t, T["borrowed"] + .2, .3)), shadow="dark")
        elif t < T["same"] - .1:
            a = ease_out(prog(t, T["y0"] - .1, .2)) * (1 - prog(t, T["same"] - .3, .2))
            y = blk(img, "The company's own cash pays the debt down.", "display", 70, IVORY_T, 88, 130, a, 930)
            text(img, "Illustrative: $10M a year for 5 years.", "headline", 34, (206, 206, 218), 92, y + 6, a, shadow="dark")
        elif t < T["mult"] - .1:
            a = ease_out(prog(t, T["same"] - .1, .2)) * (1 - prog(t, T["mult"] - .3, .2))
            text(img, "Same value: $100M.", "display", 80, IVORY_T, 88, 130, a, shadow="dark")
            text(img, "Zero debt.", "display", 80, BURG_T, 88, 226, a * ease_out(prog(t, T["zero"] - .1, .25)), shadow="dark")
        else:
            a = ease_out(prog(t, T["mult"] - .1, .2))
            text(img, "Their $50M became $100M.", "display", fit("Their $50M became $100M.", "display", 80, 910), GOLD_T, 88, 130, a, shadow="dark")
            text(img, "Gross, before fees and costs. Not guaranteed.", "headline", 32, (206, 206, 218), 92, 230, a, shadow="dark")
            ac = ease_out(prog(t, T["cta"], .3))
            text(img, CTA, "headline", fit(CTA, "headline", 42, 900), IVORY_T, 92, 300, ac, shadow="dark")

    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"lbo_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return dict(total=total, T={k: (round(v, 2) if isinstance(v, float) else v) for k, v in T.items() if not isinstance(v, list)},
                    years=[round(x, 2) for x in T["years"]], check=[(round(t_, 1), equity(t_), debt(t_)) for t_ in (5, 8.5, 10, 12, 13.2, 15)])

    events = [(0.0, "slide", .35), (.55, "clink", .85), (.58, "zero", .7), (T["pull0"], "rewind", .3),
              (T["bought"], "stamp", .5), (T["soldlbl"], "stamp", .5), (T["doubled"], "glow", .45),
              (T["eq"], "settle", .45)] + [(T["borrow0"] + rr * .09 + .3, "lock", .22) for rr in range(5)]
    for ty in T["years"]:
        events += [(ty, "clink", .3), (ty + LAUNCH + FLIGHT, "settle", .4)] + [(ty + LAUNCH + FLIGHT + k * .1, "lock", .14) for k in range(3)]
    events += [(T["same"] + .1, "glow", .5), (T["zero"] + .05, "stamp", .55), (T["mult"], "zero", .95), (T["mult"] + .02, "stamp", .6)]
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
    audio = F.mix(work, voice, starts, events, total, music, (T["mult"] - .25, T["mult"]))
    mixed = work / "pre_tp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(audio), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-ac", "2", "-shortest", str(mixed)], check=True)
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(mixed), "-af", "loudnorm=I=-14.5:TP=-1.8:LRA=11:print_format=json",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    d = json.loads(out[out.rindex("{"):out.rindex("}") + 1])
    ln = (f"loudnorm=I=-14.5:TP=-1.8:LRA=11:measured_I={d['input_i']}:measured_TP={d['input_tp']}:measured_LRA={d['input_lra']}:"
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
