"""Adobe-Figma V9.0 (22 Dec 2026): studio-figma90.mp4. Two objects on an executive desk.

The whole film is the relationship between the proposed agreement (two ivory leaves, ADOBE and FIGMA, tied by a gold
"$20 BILLION PROPOSED" band and seal) and the gold $1B coin, which rests on a separate clause card.
  Act I   the coin on the clause card (macro); pull back; the two leaves slide together and the band binds them;
          the coin lifts, the clause card's cover folds open (conditional termination fee) and the coin settles into it.
  Act II  tension at the seal (regulators' concerns); then the seal splits, the band halves slide away with the $20B,
          each leaf turns over to its own closed cover and moves aside, intact. The clause card and coin remain.
  Act III a confirmation slip slides out from under Figma's cover; the coin travels onto it; the payment is stamped.
All documents are editorial illustrations (labelled). No buildings, no bridge, no skyline, no newspaper.

    python3 build/studio/fig90.py [--stills json]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from dealv2 import wrap
from fig35 import rgba, surface, to_sprite, paste, tsprite
from fig36 import paste_quad

F, E = C.F, C.E
CTA = "Send this to someone who thinks failed deals cost nothing."
IVORY_T, GOLD_T, INK = (246, 238, 220), (232, 192, 110), (22, 34, 66)
GOLD, GOLD_D, NAVY = (214, 170, 92), (128, 86, 22), (18, 30, 60)
RES = 2
LW, LH = 400, 560                       # a leaf
LA, LF, LY = (330, 880), (750, 880), 880
CW, CHh = 560, 300                      # the clause card
CARD0 = (540, 1430)
REC = (140, 0)                          # recess offset from the card centre
SW, SH = 520, 300                       # the payment slip
SLIP1 = (770, 1200)
SLS = .9
COIN_R = 72
rng = np.random.default_rng(9)


def eio(x):
    return ease_io(min(1, max(0, x)))


def lerp(a, b, k):
    return a + (b - a) * k


def blk(img, s, role, size, rgb, x, y, a, width=900, lead=1.16):
    for i, ln in enumerate(wrap(s, role, size, width)):
        text(img, ln, role, size, rgb, x, y + i * size * lead, a, shadow="dark")
    return y + len(wrap(s, role, size, width)) * size * lead


def texture(img, amt=.07, sigma=1.2, seed=1):
    r = np.random.default_rng(seed)
    n = cv2.GaussianBlur(r.normal(0, 1, img.shape[:2]).astype(np.float32), (0, 0), sigma)
    n = n / (n.std() + 1e-6)
    img[..., :3] = np.clip(img[..., :3].astype(np.float32) * (1 + amt * n[..., None]), 0, 255).astype(np.uint8)
    return img


def put(dst, s, x, y, anchor="c"):
    """Paste a text sprite into a sprite at local (x, y) (top-left if anchor l, centre if c)."""
    if anchor == "l":
        x += s.shape[1] / 2
    paste(dst, s, x, y)


# ---------------------------------------------------------------- the few assets, drawn once at 2x
def paper(w, h, seed):
    s, c = surface(w * RES, h * RES)
    c.scale(RES, RES)
    g = cairo.LinearGradient(0, 0, w, h)
    g.add_color_stop_rgba(0, *rgba((254, 251, 243))); g.add_color_stop_rgba(1, *rgba((236, 226, 206)))
    c.rectangle(0, 0, w, h); c.set_source(g); c.fill()
    return s, c


def rosette(c, cx, cy, r, n=40, col=GOLD, a=.55):
    c.set_line_width(.5)
    for k in range(n):
        c.save(); c.translate(cx, cy); c.rotate(k * math.pi / n); c.scale(1, .34)
        c.arc(0, 0, r, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*rgba(col, a)); c.stroke()


def leaf_front(name, role):
    s, c = paper(LW, LH, 1)
    for ins, lw in ((14, 1.6), (22, .6)):
        c.rectangle(ins, ins, LW - 2 * ins, LH - 2 * ins); c.set_source_rgba(*rgba(GOLD_D, .8)); c.set_line_width(lw); c.stroke()
    rosette(c, LW / 2, 118, 62)
    c.arc(LW / 2, 118, 24, 0, 2 * math.pi); c.set_source_rgba(*rgba(GOLD_D, .7)); c.set_line_width(1); c.stroke()
    for k, y in enumerate((392, 414, 436, 470, 492)):
        c.rectangle(52, y, (LW - 104) * (.62 if k in (2, 4) else 1), 4); c.set_source_rgba(*rgba(INK, .2)); c.fill()
    img = texture(to_sprite(s), .05, 1.0, len(name))
    put(img, tsprite(name, "display", 46 * RES, INK, 10 * RES), LW, 222 * RES)
    put(img, tsprite(role, "headline", 13 * RES, GOLD_D, 6 * RES), LW, 268 * RES)
    put(img, tsprite("PROPOSED AGREEMENT", "headline", 12 * RES, INK, 5 * RES), LW, 318 * RES)
    put(img, tsprite("EDITORIAL ILLUSTRATION", "headline", 9 * RES, INK, 5 * RES), LW, 530 * RES)
    return img


def leaf_back(name):
    s, c = surface(LW * RES, LH * RES)
    c.scale(RES, RES)
    g = cairo.RadialGradient(LW * .35, LH * .3, 20, LW * .5, LH * .5, LH * .8)
    g.add_color_stop_rgba(0, *rgba((40, 58, 98))); g.add_color_stop_rgba(1, *rgba((14, 22, 46)))
    c.rectangle(0, 0, LW, LH); c.set_source(g); c.fill()
    for ins, lw in ((16, 2), (26, .8)):
        c.rectangle(ins, ins, LW - 2 * ins, LH - 2 * ins); c.set_source_rgba(*rgba(GOLD, .85)); c.set_line_width(lw); c.stroke()
    for x, y in ((26, 26), (LW - 26, 26), (26, LH - 26), (LW - 26, LH - 26)):
        c.arc(x, y, 6, 0, 2 * math.pi); c.set_source_rgba(*rgba(GOLD, .9)); c.fill()
    rosette(c, LW / 2, LH / 2 - 70, 48, 30, GOLD, .45)
    img = texture(to_sprite(s), .1, .8, 7)
    put(img, tsprite(name, "display", 50 * RES, (236, 200, 128), 12 * RES), LW, (LH / 2 + 40) * RES)
    put(img, tsprite("INDEPENDENT", "headline", 12 * RES, (236, 200, 128), 7 * RES), LW, (LH / 2 + 92) * RES)
    return img


def card_body():
    s, c = paper(CW, CHh, 3)
    c.rectangle(0, 0, 18, CHh); c.set_source_rgba(*rgba(GOLD)); c.fill()
    for ins, lw in ((10, 1.4), (17, .6)):
        c.rectangle(ins + 14, ins, CW - 2 * ins - 14, CHh - 2 * ins); c.set_source_rgba(*rgba(GOLD_D, .8)); c.set_line_width(lw); c.stroke()
    rx, ry = CW / 2 + REC[0], CHh / 2 + REC[1]                         # the embossed recess the coin sits in
    g = cairo.RadialGradient(rx - 10, ry - 12, 10, rx, ry, 86)
    g.add_color_stop_rgba(0, *rgba((214, 204, 182))); g.add_color_stop_rgba(.85, *rgba((226, 216, 196))); g.add_color_stop_rgba(1, *rgba((170, 156, 128)))
    c.arc(rx, ry, 84, 0, 2 * math.pi); c.set_source(g); c.fill()
    c.arc(rx, ry, 84, 0, 2 * math.pi); c.set_source_rgba(*rgba(GOLD_D, .7)); c.set_line_width(1.2); c.stroke()
    rosette(c, rx, ry, 70, 24, GOLD_D, .18)
    img = texture(to_sprite(s), .05, 1.0, 3)
    put(img, tsprite("\u00a7 TERMINATION FEE", "headline", 17 * RES, INK, 3 * RES), 46 * RES, 66 * RES, "l")
    put(img, tsprite("$1 billion", "display", 52 * RES, GOLD_D, 0), 46 * RES, 138 * RES, "l")
    put(img, tsprite("Conditional.", "headline", 20 * RES, INK, 1 * RES), 46 * RES, 198 * RES, "l")
    put(img, tsprite("Separate from the $20B.", "headline", 17 * RES, INK, 0), 46 * RES, 230 * RES, "l")
    put(img, tsprite("EDITORIAL ILLUSTRATION", "headline", 8 * RES, INK, 4 * RES), 46 * RES, 270 * RES, "l")
    return img


def card_cover():
    s, c = surface(CW * RES, CHh * RES)
    c.scale(RES, RES)
    g = cairo.LinearGradient(0, 0, CW, CHh); g.add_color_stop_rgba(0, *rgba((36, 52, 92))); g.add_color_stop_rgba(1, *rgba((14, 22, 46)))
    c.rectangle(0, 0, CW, CHh); c.set_source(g); c.fill()
    for ins, lw in ((10, 1.8), (18, .7)):
        c.rectangle(ins, ins, CW - 2 * ins, CHh - 2 * ins); c.set_source_rgba(*rgba(GOLD, .85)); c.set_line_width(lw); c.stroke()
    rosette(c, CW / 2 + REC[0], CHh / 2, 92, 36, GOLD, .3)
    img = texture(to_sprite(s), .09, .8, 11)
    put(img, tsprite("\u00a7", "display", 120 * RES, (236, 200, 128), 0), 120 * RES, (CHh / 2 + 4) * RES)
    put(img, tsprite("CLAUSE", "headline", 12 * RES, (236, 200, 128), 8 * RES), 120 * RES, (CHh / 2 + 88) * RES)
    return img


def card_cover_back():
    s, c = paper(CW, CHh, 4)
    c.rectangle(10, 10, CW - 20, CHh - 20); c.set_source_rgba(*rgba(GOLD_D, .5)); c.set_line_width(.8); c.stroke()
    rosette(c, CW / 2, CHh / 2, 80, 30, GOLD_D, .14)
    return texture(to_sprite(s), .05, 1.0, 4)


def slip():
    s, c = paper(SW, SH, 5)
    for ins, lw in ((12, 1.6), (20, .6)):
        c.rectangle(ins, ins, SW - 2 * ins, SH - 2 * ins); c.set_source_rgba(*rgba(INK, .6)); c.set_line_width(lw); c.stroke()
    rosette(c, SW - 90, 76, 40, 28, INK, .25)
    img = texture(to_sprite(s), .05, 1.0, 5)
    put(img, tsprite("PAYMENT CONFIRMATION  \u00b7  ILLUSTRATION", "headline", 11 * RES, INK, 4 * RES), 34 * RES, 46 * RES, "l")
    put(img, tsprite("FIGMA", "display", 20 * RES, INK, 6 * RES), (SW - 90) * RES, 76 * RES)
    return img


def desk():
    """Navy leather inlaid in a walnut desk, lamp light from the upper left (BGR, world = frame)."""
    r = np.random.default_rng(3)
    img = np.empty((H, W, 3), np.float32); img[:] = (58, 30, 15)
    grain = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.6) * 7
    blot = cv2.GaussianBlur(r.normal(0, 1, (H // 8, W // 8)).astype(np.float32), (0, 0), 3)
    img += grain[..., None] + cv2.resize(blot, (W, H))[..., None] * 6
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    walnut = (yy > 1730) | (xx < 34) | (xx > W - 34) | (yy < 34)              # the wooden frame around the inlay
    wn = np.sin((yy * .9 + 40 * cv2.resize(blot, (W, H)) + xx * .04) * .09) * .5 + .5
    wood = np.stack([22 + 16 * wn, 44 + 26 * wn, 74 + 40 * wn], -1)
    img[walnut] = wood[walnut] + grain[walnut][:, None] * .6
    img = np.clip(img, 0, 255).astype(np.uint8)
    s, c = surface()
    c.rectangle(34, 34, W - 68, 1730 - 34); c.set_source_rgba(*rgba(GOLD, .55)); c.set_line_width(2); c.stroke()
    c.rectangle(44, 44, W - 88, 1730 - 54); c.set_source_rgba(*rgba(GOLD, .25)); c.set_line_width(1); c.stroke()
    c.rectangle(0, 1730, W, 3); c.set_source_rgba(*rgba((250, 220, 160), .35)); c.fill()      # the lit edge of the wood
    buf = np.ndarray((H, W, 4), np.uint8, s.get_data())
    a = buf[..., 3:4].astype(np.float32) / 255
    return (img * (1 - a) + buf[..., :3]).astype(np.uint8)


def light_map():
    """Lamp pool from the upper left, warm, with a vignette (uint8 multiply map, 255 = unchanged)."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.hypot((xx - 300) / 900, (yy - 700) / 1300)
    k = np.clip(1.18 - .62 * d, .45, 1.12)
    m = np.stack([k * .96, k * 1.0, k * 1.06], -1)                  # BGR: a touch warmer in the light
    return np.clip(m * 228, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- the film
def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["figma90"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    T = dict(paid=w("L1", "paid"), offered=w("L1", "offered"), bil=w("L1", "billion", 1, True), plus=w("L1", "plus"),
             cond=w("L1", "conditional"), fee=w("L1", "fee"), L3=tl["lines"]["L3"]["a"], concerns=w("L3", "concerns"),
             deal=w("L3", "deal"), died=w("L3", "died"), payment=w("L3", "payment"), survived=w("L3", "survived"))
    T["pull"] = 2.95                                 # pull back from the macro
    T["in0"] = 3.0                                   # leaves slide in
    T["band0"], T["seal"] = T["offered"] - .1, T["bil"] + .1
    T["lift"] = T["plus"] - .1
    T["flap0"] = T["plus"] + .1
    T["land"] = T["plus"] + .85
    T["glint"] = T["fee"] - .5
    T["strain"] = T["L3"] + .4
    T["split"] = T["deal"] - .1                      # the signature: the seal splits, the band leaves, the leaves turn
    T["turn"] = T["split"] + .3
    T["aside"] = T["split"] + .55
    T["slip"] = T["payment"] - .1
    T["hop"] = T["payment"] + .55
    T["dock"] = T["hop"] + .65
    T["st"] = [T["dock"] + .05, T["dock"] + .3, T["dock"] + .55]
    T["cta"] = T["survived"] + .45

    DESK, LIGHT = desk(), light_map()
    AF, AB = leaf_front("ADOBE", "PROPOSED BUYER"), leaf_back("ADOBE")
    FF, FB = leaf_front("FIGMA", "PROPOSED TARGET"), leaf_back("FIGMA")
    CB, CC, CCB, SL = card_body(), card_cover(), card_cover_back(), slip()
    BAND_L = tsprite("$20 BILLION", "display", 30 * RES, (40, 26, 6), 3 * RES)
    BAND_R = tsprite("PROPOSED", "display", 30 * RES, (40, 26, 6), 5 * RES)
    STAMPS = [tsprite("PAID TO FIGMA", "display", 40 * RES, INK, 3 * RES), tsprite("$1 billion in cash", "display", 32 * RES, GOLD_D, 0),
              tsprite("December 20, 2023", "headline", 28 * RES, INK, 1 * RES)]
    coins = [cv2.imread(str(C.BUILD / "out" / "studio-figma34" / "coin" / f"c{i:02d}.png"), cv2.IMREAD_UNCHANGED) for i in range(25)]
    csd = np.zeros((120, 260, 4), np.uint8)
    cv2.ellipse(csd, (130, 60), (100, 30), 0, 0, 360, (8, 8, 12, 170), -1, cv2.LINE_AA)
    csd = cv2.GaussianBlur(csd, (0, 0), 9)

    # camera keyframes: (time, focus, zoom, anchor)
    KEYS = [(0, (660, 1430), 2.35, (540, 1180)), (T["pull"] - .1, (662, 1430), 2.2, (540, 1180)),
            (T["pull"] + 1.0, (540, 1100), 1.0, (540, 1100)), (T["plus"], (540, 1120), 1.02, (540, 1100)),
            (T["L3"], (540, 1200), 1.05, (540, 1140)), (T["strain"] + .3, (540, 1150), 1.05, (540, 1120)),
            (T["split"], (540, 960), 1.07, (540, 1040)), (T["aside"] + .6, (540, 1100), 1.0, (540, 1100)),
            (T["dock"], (540, 1060), 1.02, (540, 1080)), (total, (550, 1080), 1.05, (550, 1100))]

    def cam(t):
        for (t0, f0, z0, a0), (t1, f1, z1, a1) in zip(KEYS, KEYS[1:]):
            if t <= t1:
                k = eio((t - t0) / max(1e-3, t1 - t0))
                return (lerp(f0[0], f1[0], k), lerp(f0[1], f1[1], k)), lerp(z0, z1, k), (lerp(a0[0], a1[0], k), lerp(a0[1], a1[1], k))
        _, f, z, a = KEYS[-1]
        return f, z, a

    def S(p, cm):
        (fx, fy), z, (ax, ay) = cm
        return ((p[0] - fx) * z + ax, (p[1] - fy) * z + ay)

    # --- world state of each object
    def leaf_state(side, t):
        """centre, scale, flip angle (0 face up, pi turned over), rotation."""
        home = LA if side < 0 else LF
        k = eio(prog(t, T["in0"] + (0 if side < 0 else .12), 1.1))
        x = lerp(home[0] + side * 760, home[0], k); y = lerp(home[1] + (-40 if side < 0 else 40), home[1], k)
        rot = side * .12 * (1 - k)
        g = 16 * eio(prog(t, T["strain"], T["concerns"] - T["strain"] + .5)) * (1 - prog(t, T["split"], .15))
        tr = 2.5 * math.sin(t * 38) * (prog(t, T["concerns"] - .3, .3) - prog(t, T["split"], .1)) * (T["concerns"] - .3 <= t < T["split"] + .1)
        x += side * (g + tr)
        flip = math.pi * eio(prog(t, T["turn"], .6))
        a = eio(prog(t, T["aside"], .75))
        tgt = (210, 860) if side < 0 else (870, 860)
        x, y = lerp(x, tgt[0], a), lerp(y, tgt[1], a)
        sc = lerp(1, .6, a)
        rot += side * -.05 * a
        lift = math.sin(flip) * .8 + .25 * (1 - k)
        return (x, y), sc, flip, rot, lift

    def card_state(t):
        a = eio(prog(t, T["aside"] + .3, .7))
        return (lerp(CARD0[0], 270, a), lerp(CARD0[1], 1190, a)), lerp(1, .62, a)

    def flap_angle(t):
        return math.pi * eio(prog(t, T["flap0"], .7))

    def slip_state(t):
        k = eio(prog(t, T["slip"], .7))
        return (lerp(870, SLIP1[0], k), lerp(940, SLIP1[1], k)), lerp(.5, SLS, k), -.04 * (1 - k)

    def coin_state(t):
        """world x, y, radius, sprite index, lift."""
        (cx, cy), cs = card_state(t)
        rx, ry = cx + REC[0] * cs, cy + REC[1] * cs
        if t < T["lift"]:
            wob = 3 * math.sin(t * 2.2)
            return rx, ry, COIN_R, 12 + int(round(3 * math.sin(t * 1.9))), 0.0
        if t < T["hop"]:
            up = math.sin(math.pi * prog(t, T["lift"], T["land"] - T["lift"]))
            b = prog(t, T["land"], .35); bounce = .12 * math.sin(b * math.pi) * (b < 1)
            spin = 12 + int(round(7 * math.sin(prog(t, T["lift"], T["land"] - T["lift"]) * 2 * math.pi)))
            if t > T["land"]:
                spin = 12 + int(round(3 * math.sin((t - T["land"]) * 9) * math.exp(-(t - T["land"]) * 4)))
            return rx, ry - 90 * up * cs, COIN_R * cs * (1 + .14 * up), spin, up + bounce
        k = eio(prog(t, T["hop"], T["dock"] - T["hop"])); arc = math.sin(k * math.pi)
        tx, ty = SLIP1[0] + (440 - SW / 2) * SLS, SLIP1[1] + (230 - SH / 2) * SLS
        x, y = lerp(rx, tx, k), lerp(ry, ty, k) - 260 * arc
        r = lerp(COIN_R * cs, COIN_R * SLS, k) * (1 + .2 * arc)
        idx = 12 + int(round(11 * math.sin(k * 2 * math.pi) * (1 - k)))
        lift = arc
        if t > T["dock"]:
            d = t - T["dock"]
            idx = 12 + int(round(4 * math.sin(d * 11) * math.exp(-d * 4)))
            y -= 12 * math.sin(min(1, d / .25) * math.pi) * (d < .25)
        return x, y, r, idx, lift

    def quad(cen, w_, h_, sc, rot, flip=0.0, persp=.12, cm=None):
        """Screen quad (tl, tr, br, bl) of a sheet: turned about its vertical axis by flip, rotated, scaled."""
        cf = abs(math.cos(flip)); sf = math.sin(flip)
        hw = w_ / 2 * sc * cf
        hl = h_ / 2 * sc * (1 + persp * sf); hr = h_ / 2 * sc * (1 - persp * sf)
        if math.cos(flip) < 0:
            hl, hr = hr, hl
        pts = [(-hw, -hl), (hw, -hr), (hw, hr), (-hw, hl)]
        cr, sr = math.cos(rot), math.sin(rot)
        return [S((cen[0] + px * cr - py * sr, cen[1] + px * sr + py * cr), cm) for px, py in pts]

    def flap_quad(cen, sc, ang, cm):
        """The clause cover, hinged on the card's bottom edge; ang 0 closed, pi lying open below the card."""
        x0, x1 = cen[0] - CW / 2 * sc, cen[0] + CW / 2 * sc
        yb = cen[1] + CHh / 2 * sc
        yt = yb - CHh * sc * math.cos(ang)
        grow = 1 + .14 * math.sin(ang)
        cx = cen[0]
        tl, tr = (cx - (cx - x0) * grow, yt), (cx + (x1 - cx) * grow, yt)
        pts = [tl, tr, (x1, yb), (x0, yb)] if math.cos(ang) >= 0 else [(x0, yb), (x1, yb), tr, tl]
        return [S(p, cm) for p in pts]

    def shadow_poly(sh, q, lift, cm):
        off = np.float32([10 + 26 * lift, 16 + 34 * lift])
        pts = (np.float32(q) + off) / 4
        cv2.fillPoly(sh, [pts.astype(np.int32)], .55 / (1 + .9 * lift), cv2.LINE_AA)

    def draw_band(img, t, cm):
        """The gold band and seal binding the two leaves: unrolls from the seal; strains; splits and slides away."""
        k = eio(prog(t, T["band0"], T["seal"] - T["band0"]))
        if k <= 0:
            return
        (al, _, _, _, _), (fl, _, _, _, _) = leaf_state(-1, t), leaf_state(1, t)
        seam = (al[0] + fl[0]) / 2
        out = eio(prog(t, T["split"] + .1, .55))                     # the halves slide away
        strain = eio(prog(t, T["strain"], .8)) * (1 - prog(t, T["split"], .1))
        s, c = surface()
        (fx, fy), z, (ax, ay) = cm
        c.translate(ax - fx * z, ay - fy * z); c.scale(z, z)
        hh = 32
        for side in (-1, 1):
            inner = seam + side * 8 * strain
            reach = 410 * k
            dx = side * 820 * out
            x0, x1 = inner + dx, inner + side * reach + dx
            neck = hh * (1 - .35 * strain)
            c.new_path()
            c.move_to(x0, LY - neck); c.line_to(x1, LY - hh); c.line_to(x1 - side * 14, LY); c.line_to(x1, LY + hh); c.line_to(x0, LY + neck); c.close_path()
            g = cairo.LinearGradient(0, LY - hh, 0, LY + hh)
            g.add_color_stop_rgba(0, *rgba((246, 214, 140))); g.add_color_stop_rgba(.45, *rgba((214, 168, 84))); g.add_color_stop_rgba(1, *rgba((150, 104, 34)))
            c.set_source(g); c.fill_preserve(); c.set_source_rgba(*rgba((110, 72, 14), .8)); c.set_line_width(1); c.stroke()
            c.move_to(x0, LY - neck + 6); c.line_to(x1, LY - hh + 6); c.set_source_rgba(1, 1, 1, .25); c.set_line_width(1); c.stroke()
        for side in (-1, 1):                                         # the seal, in two halves that part
            sx = seam + side * (30 * eio(prog(t, T["split"], .25)) + 820 * out)
            rot = side * .9 * eio(prog(t, T["split"], .4)) + .03 * math.sin(t * 30) * strain
            sk = ease_out(prog(t, T["seal"] - .12, .25))
            if sk <= 0:
                continue
            r = 58 * (1 + .25 * (1 - sk))
            c.save(); c.translate(sx, LY); c.rotate(rot)
            a0, a1 = (math.pi / 2, 3 * math.pi / 2) if side < 0 else (-math.pi / 2, math.pi / 2)
            c.move_to(0, 0); c.arc(0, 0, r, a0, a1); c.close_path()
            g = cairo.RadialGradient(-12, -14, 6, 0, 0, r); g.add_color_stop_rgba(0, *rgba((44, 64, 110))); g.add_color_stop_rgba(1, *rgba((12, 20, 42)))
            c.set_source(g); c.fill()
            for rr, lw in ((r - 6, 2), (r - 14, .8)):
                c.arc(0, 0, rr, a0, a1); c.set_source_rgba(*rgba(GOLD, .9)); c.set_line_width(lw); c.stroke()
            c.restore()
        buf = to_sprite(s)
        a = buf[..., 3:4].astype(np.float32) / 255
        img[:] = (img * (1 - a) + buf[..., :3] * a).astype(np.uint8)
        ta = ease_out(prog(t, T["seal"] - .3, .3))
        for side, sp in ((-1, BAND_L), (1, BAND_R)):
            cxw = seam + side * (210 * k + 820 * out)
            p = S((cxw, LY), cm)
            paste(img, sp, p[0], p[1], 0, z / RES, ta)
        if T["seal"] - .12 < t < T["split"] + .3:                    # the cross on the closed seal
            p = S((seam, LY), cm)
            text(img, "\u00d7", "display", int(50 * z), (236, 200, 128), p[0], p[1] - 34 * z, 1 - prog(t, T["split"], .1), anchor="c")

    def frame_at(t):
        cm = cam(t)
        (fx, fy), z, (ax, ay) = cm
        M = np.float32([[z, 0, ax - fx * z], [0, z, ay - fy * z]])
        img = cv2.warpAffine(DESK, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        sh = np.zeros((H // 4, W // 4), np.float32)
        items = []
        # leaves / covers
        for side, (fr, bk) in ((-1, (AF, AB)), (1, (FF, FB))):
            if t < T["in0"] - .05:
                continue
            cen, sc, fl, rot, lift = leaf_state(side, t)
            q = quad(cen, LW, LH, sc, rot, fl, cm=cm)
            shadow_poly(sh, q, lift, cm)
            items.append(("q", fr if math.cos(fl) >= 0 else bk, q, 1.0))
        (ccx, ccy), cs = card_state(t)
        qb = quad((ccx, ccy), CW, CHh, cs, 0, cm=cm)
        fa = flap_angle(t)
        qf = flap_quad((ccx, ccy), cs, fa, cm)
        shadow_poly(sh, qb, 0, cm)
        if fa > math.pi / 2:
            shadow_poly(sh, qf, 0, cm)
        if t >= T["slip"]:
            sc_, ss, sr = slip_state(t)
            qs = quad(sc_, SW, SH, ss, sr, cm=cm)
            shadow_poly(sh, qs, .3 * (1 - prog(t, T["slip"], .7)), cm)
        sh = cv2.GaussianBlur(sh, (0, 0), 4)
        shf = cv2.resize(sh, (W, H))[..., None]
        img = (img * (1 - np.clip(shf, 0, .75))).astype(np.uint8)
        if t >= T["slip"]:
            paste_quad(img, SL, qs)
            for i, (sp, ts) in enumerate(zip(STAMPS, T["st"])):            # the payment, stamped line by line
                if t >= ts:
                    k = prog(t, ts, .14)
                    lx = SLIP1[0] + (32 - SW / 2) * SLS; ly = SLIP1[1] + ((112, 176, 230)[i] - SH / 2) * SLS
                    p = S((lx + sp.shape[1] / RES / 2 * SLS, ly), cm)
                    paste(img, sp, p[0], p[1], 0, z * SLS / RES * (1 + .25 * (1 - ease_out(k))), min(1, k * 1.6))
        for kind, sp, q, a in items:
            paste_quad(img, sp, q, a)
        draw_band(img, t, cm)
        paste_quad(img, CB, qb)
        if T["glint"] < t < T["glint"] + .7:                               # a light sweep across the clause
            g = prog(t, T["glint"], .7)
            xs = int(lerp(qb[0][0] - 200, qb[1][0] + 200, g))
            ov = img.copy()
            pts = np.int32([[xs, qb[0][1]], [xs + 70, qb[0][1]], [xs - 60, qb[3][1]], [xs - 130, qb[3][1]]])
            cv2.fillPoly(ov, [pts], (236, 246, 255), cv2.LINE_AA)
            x0, x1 = int(qb[0][0]), int(qb[1][0]); y0, y1 = int(qb[0][1]), int(qb[3][1])
            img[y0:y1, x0:x1] = cv2.addWeighted(img[y0:y1, x0:x1], .8, ov[y0:y1, x0:x1], .2, 0)
        paste_quad(img, CC if math.cos(fa) >= 0 else CCB, qf)
        # the coin, its shadow first
        x, y, r, idx, lift = coin_state(t)
        sx, sy = S((x, y), cm); rs = r * z
        paste(img, csd, sx + rs * (.18 + .5 * lift), sy + rs * (.22 + .9 * lift), 0, rs / 100 * (1 + .3 * lift), .85 / (1 + 1.5 * lift))
        sp = coins[max(0, min(24, idx))]
        paste(img, sp, sx, sy, 0, (rs * 2) / (sp.shape[0] * .74))
        img = cv2.multiply(img, LIGHT, scale=1 / 228)
        captions(img, t)
        return img

    def captions(img, t):
        if t < T["pull"] + .35:
            a = 1 - prog(t, T["pull"] + .1, .25)
            y = blk(img, "Adobe never bought Figma.", "display", 84, IVORY_T, 88, 150, a, 920)
            text(img, "It still paid $1 billion.", "display", 88, GOLD_T, 88, y - 4, a * ease_out(prog(t, T["paid"] - .15, .25)), shadow="dark")
        elif t < T["plus"] - .05:
            a = ease_out(prog(t, T["pull"] + .4, .3)) * (1 - prog(t, T["plus"] - .25, .2))
            text(img, "15 SEP 2022  \u00b7  PROPOSED", "headline", 34, (206, 206, 218), 92, 150, a, tracking=6, shadow="dark")
            y = blk(img, "Adobe offered about", "display", 74, IVORY_T, 88, 196, a, 940)
            text(img, "$20 billion for Figma.", "display", 82, GOLD_T, 88, y - 6, a * ease_out(prog(t, T["offered"] + .2, .3)), shadow="dark")
            text(img, "About half cash, half stock.", "headline", 38, IVORY_T, 92, y + 96, a * ease_out(prog(t, T["bil"], .3)), shadow="dark")
        elif t < T["L3"] - .05:
            a = ease_out(prog(t, T["plus"] - .05, .25)) * (1 - prog(t, T["L3"] - .25, .2))
            y = blk(img, "The contract included a conditional", "display", 64, IVORY_T, 88, 150, a, 920)
            fs = fit("$1 billion termination fee.", "display", 82, 900)
            text(img, "$1 billion termination fee.", "display", fs, GOLD_T, 88, y - 4, a, shadow="dark")
            text(img, "Separate from the $20B. Not paid at signing.", "headline", 38, IVORY_T, 92, y + fs + 8, a * ease_out(prog(t, T["cond"] + .3, .3)), shadow="dark")
        elif t < T["split"] + .05:
            a = ease_out(prog(t, T["L3"], .25)) * (1 - prog(t, T["split"] - .15, .15))
            y = blk(img, "EU and UK regulators raised", "display", 64, IVORY_T, 88, 150, a, 960)
            y = blk(img, "competition concerns.", "display", 64, IVORY_T, 88, y, a, 960)
            text(img, "Nov 2023. Not a final prohibition.", "headline", 40, (240, 176, 146), 92, y + 8, a * ease_out(prog(t, T["concerns"] - .2, .3)), shadow="dark")
        else:
            a = ease_out(prog(t, T["split"], .2))
            text(img, "The deal died.", "display", 84, IVORY_T, 88, 140, a, shadow="dark")
            sub = ease_out(prog(t, T["died"], .25)) * (1 - prog(t, T["survived"] - .5, .2))
            blk(img, "Called off by mutual termination, 17 Dec 2023. Both companies stayed independent.", "headline", 36, IVORY_T, 92, 250, sub, 880)
            a2 = ease_out(prog(t, T["survived"] - .35, .3))
            fs = fit("The payment obligation survived.", "display", 80, 910)
            text(img, "The payment obligation survived.", "display", fs, GOLD_T, 86, 244, a2, shadow="dark")
            ac = ease_out(prog(t, T["cta"], .3))
            for i, ln in enumerate(wrap(CTA, "headline", 44, 900)):
                text(img, ln, "headline", 44, IVORY_T, 92, 244 + fs * 1.25 + i * 54, ac, shadow="dark")

    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"v90_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return dict(total=total, T={k: (round(v, 2) if isinstance(v, float) else v) for k, v in T.items()})

    events = [(0.0, "zero", .7), (.15, "settle", .35), (T["in0"], "paper", .8), (T["in0"] + .15, "paper", .6), (T["in0"] + 1.05, "settle", .45),
              (T["band0"], "paper", .45), (T["seal"] - .1, "stamp", .8), (T["lift"], "clink", .45), (T["flap0"], "paper", .85),
              (T["land"], "clink", .7), (T["glint"], "glow", .45), (T["strain"], "lock", .35), (T["concerns"], "lock", .4),
              (T["split"], "crack", .6), (T["split"] + .1, "slide", .6), (T["turn"], "paper", .9), (T["turn"] + .2, "paper", .6),
              (T["aside"] + .7, "settle", .45), (T["slip"], "slide", .45), (T["hop"], "rewind", .35), (T["dock"], "zero", .9),
              (T["dock"] + .01, "clink", .8)] + [(ts, "stamp", .6) for ts in T["st"]]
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
    audio = F.mix(work, voice, starts, events, total, music, (T["split"], T["split"] + .55))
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
