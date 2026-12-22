"""Adobe-Figma V8.0 (22 Dec 2026): studio-figma80.mp4. The unfinished bridge, at dusk.

An original illustrated city (fictional editorial districts, not real headquarters), no newspaper frame:
  1 macro: the coin on engraved stationery on a navy leather desk; the sheet slides away and the city is behind it.
  2 two districts face each other across a river at dusk: Adobe's (an engraved Art Deco tower and its skyline) and
    Figma's (a domed rotunda and its skyline). Two pylons rise out of the water; a cable-stayed deck is built out from
    each bank, section by section, each section stayed by a cable as it lands: champagne gold from Adobe (cash), muted
    blue from Figma (stock). The proposed $20B. The middle stays open.
  3 macro: a folded contract opens on the desk; inside, a gold-foil clause, and the coin rising out of its recess:
    a separate, conditional obligation. It lifts out of frame.
  4 the coin comes down onto Adobe's quay. The two tips reach for each other and stop short; the cables slacken; the
    rhythm of construction stops.
  5 termination: the stays let go one by one, the sections fold back into the banks, the pylons sink into the river.
    Both districts stay lit and standing; only the connection is gone.
  6 the coin crosses the river (its reflection under it), lands on Figma's quay, and a payment card unfolds.
  7 the conclusion.
Script and duration as V3.9.

    python3 build/studio/fig80.py [--stills json]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from dealv2 import wrap
from fig35 import rgba, surface, over, to_sprite, paste, tsprite
import fig70
from fig70 import rich_stationery

F, E = C.F, C.E
CTA = "Send this to someone who thinks failed deals cost nothing."
IVORY_T, GOLD_T, INK = (246, 238, 220), (232, 192, 110), (22, 34, 66)
CHAMP, MBLUE, COPPER = (222, 186, 120), (96, 126, 176), (176, 96, 70)
COIN_R = 64
GROUND = 1250                      # the quays / waterline
DECK = 1118                        # bridge deck height
BANK_L, BANK_R = 312, 768          # where the quays end over the water
P_L, P_R = 418, 662                # pylons
GAPC = 540
NSEG = 3
SEG = ((GAPC - 20) - BANK_L) / NSEG


def eio(x):
    return ease_io(min(1, max(0, x)))


def blk(img, s, role, size, rgb, x, y, a, width=900, lead=1.16, shadow=None):
    lines = wrap(s, role, size, width)
    for i, ln in enumerate(lines):
        text(img, ln, role, size, rgb, x, y + i * size * lead, a, shadow=shadow)
    return y + len(lines) * size * lead


def skyline(rng, x0, x1, base, hmin, hmax, col, light_a, seed_lights):
    """A layer of engraved buildings: varied roofs, fluting, a few lit windows (BGRA full frame)."""
    s, c = surface()
    x = x0
    while x < x1:
        w = rng.integers(46, 104); h = rng.integers(hmin, hmax)
        top = base - h
        roof = rng.integers(0, 4)
        c.new_path(); c.move_to(x, base); c.line_to(x, top + 18)
        if roof == 0:
            c.line_to(x + w / 2, top - 30); c.line_to(x + w, top + 18)
        elif roof == 1:
            c.line_to(x + 10, top + 18); c.line_to(x + 10, top); c.line_to(x + w - 10, top); c.line_to(x + w - 10, top + 18); c.line_to(x + w, top + 18)
        elif roof == 2:
            c.curve_to(x, top - 16, x + w, top - 16, x + w, top + 18)
        else:
            c.line_to(x + w, top + 18)
        c.line_to(x + w, base); c.close_path()
        c.set_source_rgba(*rgba(col)); c.fill_preserve()
        c.set_source_rgba(*rgba(tuple(min(255, v + 30) for v in col), .9)); c.set_line_width(1); c.stroke()
        c.set_line_width(.7)
        for fx in np.arange(x + 6, x + w - 4, 9):
            c.move_to(fx, top + 24); c.line_to(fx, base); c.set_source_rgba(*rgba(tuple(min(255, v + 18) for v in col), .6)); c.stroke()
        for fy in np.arange(top + 30, base - 10, 16):
            for fx in np.arange(x + 8, x + w - 8, 12):
                if rng.random() < seed_lights:
                    c.rectangle(fx, fy, 5, 8); c.set_source_rgba(*rgba(CHAMP, light_a)); c.fill()
        if roof == 0 and rng.random() < .5:
            c.move_to(x + w / 2, top - 30); c.line_to(x + w / 2, top - 70); c.set_source_rgba(*rgba(col)); c.set_line_width(2); c.stroke()
        x += w + rng.integers(-8, 10)
    return to_sprite(s)


def city_base():
    """Sky, haze, both districts' skylines and quays, and the river (BGR)."""
    Y = np.linspace(0, 1, H)[:, None]
    top, hor = np.array([40, 18, 8], np.float32), np.array([78, 70, 104], np.float32)     # BGR: navy to dusky copper
    sky = top * (1 - np.clip(Y / .62, 0, 1)) ** 1.0 + hor * np.clip(Y / .62, 0, 1)
    img = np.empty((H, W, 3), np.float32); img[:] = sky[:, None, :]
    g = np.zeros((H, W), np.float32); cv2.circle(g, (560, 1120), 380, 1, -1); g = cv2.GaussianBlur(g, (0, 0), 160)
    img += g[..., None] * np.array([40, 70, 120], np.float32)                                   # warm glow low on the horizon
    img = np.clip(img, 0, 255).astype(np.uint8)
    rng = np.random.default_rng(21)
    far_l = skyline(rng, -20, 360, GROUND - 10, 180, 360, (84, 86, 120), .35, .05)
    far_r = skyline(rng, 720, 1100, GROUND - 10, 160, 330, (84, 86, 120), .35, .05)
    near_l = skyline(rng, -30, 330, GROUND, 120, 300, (50, 52, 86), .8, .12)
    near_r = skyline(rng, 750, 1100, GROUND, 110, 260, (50, 52, 86), .8, .12)
    for layer in (far_l, far_r):
        paste(img, layer, 540, 960, 0, 1, .75)
    for layer in (near_l, near_r):
        paste(img, layer, 540, 960)
    s, c = surface()
    for x0, x1 in ((0, BANK_L), (BANK_R, W)):                                                   # the quays
        c.rectangle(x0, GROUND, x1 - x0, 26); c.set_source_rgba(*rgba((60, 58, 84))); c.fill()
        c.rectangle(x0, GROUND, x1 - x0, 4); c.set_source_rgba(*rgba(CHAMP, .8)); c.fill()
        for x in range(x0, x1, 14):
            c.move_to(x, GROUND + 6); c.line_to(x, GROUND + 26); c.set_source_rgba(*rgba((30, 30, 50), .7)); c.set_line_width(1); c.stroke()
    img = over(img, s)
    water = np.empty((H - GROUND - 26, W, 3), np.float32)
    yy = np.linspace(0, 1, water.shape[0])[:, None]
    water[:] = (np.array([60, 34, 18], np.float32) * (1 - yy) + np.array([30, 14, 6], np.float32) * yy)[:, None, :]
    img[GROUND + 26:] = water.astype(np.uint8)
    return img


def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["figma80"]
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
    T["city"] = 1.4                                   # the stationery slides away
    T["py0"], T["py1"] = 1.6, 2.7                     # pylons rise
    T["dk0"], T["dk1"] = 2.6, T["bil"]                # deck sections land
    T["s3a"], T["s3b"] = T["L3"] - .1, T["L4"] - .05  # the contract on the desk
    T["reach"] = T["L4"] + .2                         # the tips reach for each other
    T["d0"] = T["called"] + .05                       # dismantling
    T["go"], T["dock"] = T["died"] - .1, T["died"] + 1.0
    T["card"] = T["dock"] + .05

    fig70.AX0, fig70.AX1, fig70.FX0, fig70.FX1 = 0, 250, 0, 250
    TA, TF = fig70.adobe_tower(), fig70.figma_rotunda()
    BASE = city_base()
    DESK = desk()
    STAT = rich_stationery()
    DOC_L, DOC_R, DOC_IN = contract_panels()
    CARD = pay_card()
    coins = [cv2.imread(str(C.BUILD / "out" / "studio-figma34" / "coin" / f"c{i:02d}.png"), cv2.IMREAD_UNCHANGED) for i in range(25)]

    def seg_k(i, side, t):
        """Deployment of deck section i (0 at the bank): 0 folded up against the quay, 1 landed."""
        span = T["dk1"] - T["dk0"]
        k = eio(prog(t, T["dk0"] + i * span * .17, span * .26)) if i < NSEG - 1 else eio(prog(t, T["reach"], .9))
        if i == NSEG - 1:
            k *= .82                                                  # the last section never quite lands
            for tp in (T["concerns"] - .3, T["concerns"] + .5):
                p = min(1, max(0, (t - tp) / .45))
                k += .06 * math.sin(p * math.pi)
        back = eio(prog(t, T["d0"] + .25 + (NSEG - 1 - i) * .12, .35))
        return max(0.0, k * (1 - back))

    def pylon_h(t):
        k = eio(prog(t, T["py0"], T["py1"] - T["py0"]))
        sink = eio(prog(t, T["d0"] + .9, .6))
        return k, sink

    def slack(t):
        return eio(prog(t, T["concerns"] - .4, .6)) * (1 - prog(t, T["d0"], .2))

    def draw_bridge(c, t):
        k, sink = pylon_h(t)
        tops = {}
        for side, px in ((-1, P_L), (1, P_R)):                       # pylons out of the water
            hgt = 390 * k
            if hgt < 2:
                continue
            y_top = GROUND - hgt + 390 * sink
            tops[side] = (px, y_top)
            c.save(); c.rectangle(0, 0, W, GROUND + 26); c.clip()
            c.new_path(); c.move_to(px - 22, GROUND + 26 + 390 * sink); c.line_to(px - 8, y_top); c.line_to(px + 8, y_top); c.line_to(px + 22, GROUND + 26 + 390 * sink); c.close_path()
            g = cairo.LinearGradient(px - 22, 0, px + 22, 0); g.add_color_stop_rgba(0, *rgba((200, 190, 170))); g.add_color_stop_rgba(.4, *rgba((246, 240, 226))); g.add_color_stop_rgba(1, *rgba((150, 140, 124)))
            c.set_source(g); c.fill_preserve(); c.set_source_rgba(*rgba(INK, .8)); c.set_line_width(1.2); c.stroke()
            c.rectangle(px - 10, y_top - 14, 20, 16); c.set_source_rgba(*rgba(CHAMP)); c.fill()
            c.restore()
            if sink > 0:                                              # ripples where it goes under
                for j in range(3):
                    pr = prog(t, T["d0"] + .9 + j * .15, .9)
                    if 0 < pr < 1:
                        c.save(); c.translate(px, GROUND + 34); c.scale(1, .18); c.arc(0, 0, 30 + 110 * pr, 0, 2 * math.pi); c.restore()
                        c.set_source_rgba(*rgba(CHAMP, .5 * (1 - pr))); c.set_line_width(1.5); c.stroke()
        for side in (-1, 1):
            ink = CHAMP if side < 0 else MBLUE
            x = BANK_L if side < 0 else BANK_R
            d = 1 if side < 0 else -1
            for i in range(NSEG):
                kk = seg_k(i, side, t)
                if kk <= .01:
                    break
                ang = (1 - kk) * math.pi / 2                          # hinged at its inner end, folding down into place
                ex = x + d * SEG * math.cos(ang); ey = DECK - SEG * math.sin(ang)
                th = 30
                nx, ny = -math.sin(ang) * d * 0, 1
                p = [(x, DECK), (ex, ey), (ex, ey + th), (x, DECK + th)]
                c.new_path(); c.move_to(*p[0])
                for q in p[1:]:
                    c.line_to(*q)
                c.close_path(); c.set_source_rgba(*rgba(ink)); c.fill_preserve(); c.set_source_rgba(*rgba(INK, .7)); c.set_line_width(1); c.stroke()
                c.set_line_width(1.2)                                 # truss web under the deck
                for u0, u1 in ((0, .5), (.5, 1)):
                    ax, ay = x + (ex - x) * u0, DECK + th + (ey - DECK) * u0
                    bx, by = x + (ex - x) * u1, DECK + th + (ey - DECK) * u1
                    mx, my = (ax + bx) / 2 - 14 * math.sin(ang) * d, (ay + by) / 2 + 16 * math.cos(ang)
                    c.move_to(ax, ay); c.line_to(mx, my); c.line_to(bx, by); c.set_source_rgba(*rgba(INK, .55)); c.stroke()
                c.set_line_width(.8)                                  # railing: top rail and balusters
                c.move_to(x, DECK - 10); c.line_to(ex, ey - 10); c.set_source_rgba(*rgba((250, 244, 230), .8)); c.stroke()
                for u in np.linspace(.1, .9, 5):
                    bx, by = x + (ex - x) * u, DECK + (ey - DECK) * u
                    c.move_to(bx, by); c.line_to(bx, by - 10); c.stroke()
                if side in tops and kk > .8:                          # its stay cable, once it has landed
                    px, py = tops[side]
                    sl = slack(t) * (1.0 if i >= NSEG - 2 else .3)
                    mx, my = (px + ex) / 2, (py + ey) / 2 + 40 * sl
                    c.move_to(px, py); c.curve_to(mx, my, mx, my, ex, ey)
                    c.set_source_rgba(*rgba((240, 230, 210), .75)); c.set_line_width(1.1); c.stroke()
                x, _ = ex, ey

    def coin_state(t):
        if t < T["city"] + .4:                                        # 1: on the desk
            k = min(1, t / .3)
            b = prog(t, .3, .3)
            r = COIN_R * 3.4 * (1 + .3 * (1 - k) ** 2 + .025 * math.sin(b * math.pi) * (b < 1))
            yy = 1080                                                  # it leaves with the sheet (the sheet moves)
            return 540, yy + 150, r, 12 + int(round(4 * math.sin(t * 2.6) * (1 - .5 * k))), .35 + .65 * k
        if T["s3a"] <= t < T["s3b"]:                                  # 3: rising out of the clause, then up and away
            rise = eio(prog(t, T["cond"], .6))
            up = eio(prog(t, T["s3b"] - .45, .4))
            return 736, 1060 - 20 * rise - 1100 * up + 8 * math.sin(t * 2.2), COIN_R * (.4 + .7 * rise), 12 - int(round(8 * (1 - rise))) + int(round(5 * math.sin(t * 2.8) * rise)), 1.0
        if T["s3b"] <= t < T["go"]:                                   # 4-5: down onto Adobe's quay
            k = ease_out(prog(t, T["s3b"], .5))
            return 260, -100 + (GROUND - 46 + 100) * k, COIN_R * .9, 12 + int(round(2 * math.sin(t * 1.5))), 1.0
        u = prog(t, T["go"], T["dock"] - T["go"]); k = eio(u)         # 6: across the river
        x = 260 + (840 - 260) * k
        y = (GROUND - 46) - 360 * math.sin(k * math.pi)
        r = COIN_R * .9 * (1 + .55 * math.sin(k * math.pi))
        b = prog(t, T["dock"], .3); y -= 10 * math.sin(b * math.pi) * (b < 1)
        return x, y, r, 12 + int(round(9 * math.sin(k * 2 * math.pi) * (u < 1))), 1.0

    def draw_coin(img, t, reflect=False):
        cs = coin_state(t)
        if cs is None:
            return
        x, y, r, idx, sh = cs
        sp = coins[max(0, min(24, idx))]
        sc = (r * 2) / (sp.shape[0] * .74)
        if reflect and y < GROUND and BANK_L < x < BANK_R:            # its reflection on the river
            ry = 2 * (GROUND + 26) - y
            refl = sp[::-1].copy(); refl[..., 3] = (refl[..., 3] * .3).astype(np.uint8)
            paste(img, refl, x, ry, 0, sc * .95)
        if not reflect or y > GROUND - 60 or True:
            sd = np.zeros((int(r * .5) + 6, int(r * 2.3) + 6, 4), np.uint8)
            cv2.ellipse(sd, (sd.shape[1] // 2, sd.shape[0] // 2), (int(r), int(r * .2)), 0, 0, 360, (10, 10, 10, 120), -1, cv2.LINE_AA)
            sd = cv2.GaussianBlur(sd, (0, 0), 5)
            if y > GROUND - 120 or not reflect:
                paste(img, sd, x + r * .14, (y + r * .93) if not reflect else GROUND - 6, 0, 1, sh)
        paste(img, sp, x, y, 0, sc, 1.0)

    def city(t):
        img = BASE.copy()
        # the two landmark buildings in front of their skylines
        paste(img, TA, 40 + TA.shape[1] / 2, GROUND - TA.shape[0] / 2)
        paste(img, TF, W - 30 - TF.shape[1] / 2, GROUND - TF.shape[0] / 2)
        s, c = surface()
        draw_bridge(c, t)
        img = over(img, s)
        # river reflections of everything above the waterline
        band = img[GROUND - 400:GROUND][::-1]
        band = cv2.GaussianBlur(band, (0, 0), sigmaX=2, sigmaY=5)
        ry0 = GROUND + 26
        hh = min(band.shape[0], H - ry0)
        img[ry0:ry0 + hh] = cv2.addWeighted(img[ry0:ry0 + hh], .72, band[:hh], .28, 0)
        off = int(t * 14) % 22
        for yy in range(ry0 + 8 + off, H, 22):                          # shimmer lines drift toward us
            x0 = int(60 + 40 * math.sin(yy * .05 + t))
            cv2.line(img, (x0, yy), (W - x0, yy), (78, 66, 54), 1, cv2.LINE_AA)
        z = 1 + .025 * math.sin(t * .45)                               # slow breathing dolly, names never cropped
        M = cv2.getRotationMatrix2D((540, 1150), 0, z); M[0, 2] += 6 * math.sin(t * .6)
        return cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REFLECT)

    def frame_at(t):
        if t < T["city"] + .5:                                        # 1: desk, then the sheet slides away
            img = city(t) if t >= T["city"] else None
            top = DESK.copy()
            stat = STAT_on_desk(top)
            draw_coin(stat, min(t, T["city"] + .45))
            if t < T["city"]:
                img = stat
            else:
                k = eio(prog(t, T["city"], .5))
                dy = int(H * k)
                img[:H - dy] = stat[dy:] if dy < H else img[:0]
                img2 = city(t); img2[:H - dy] = stat[dy:]
                img = img2
        elif T["s3a"] <= t < T["s3b"]:                                # 3: the contract on the desk
            img = DESK.copy()
            k_in = ease_out(prog(t, T["s3a"], .35))
            op = eio(prog(t, T["cond"] - .4, .6))                      # the right panel opens like a door
            cx, cy = 540, 1060 + 600 * (1 - k_in)
            paste(img, DOC_L, cx - DOC_L.shape[1] / 2 + 4, cy)
            paste(img, DOC_IN, cx + DOC_IN.shape[1] / 2 - 4, cy)
            draw_coin(img, t)
            wv = max(2, int(DOC_R.shape[1] * abs(math.cos(op * math.pi))))
            if op < .5:
                rp = cv2.resize(DOC_R, (wv, DOC_R.shape[0])); rp[..., :3] = (rp[..., :3] * (1 - .3 * op)).astype(np.uint8)
                paste(img, rp, cx + wv / 2, cy)
            else:
                back = np.zeros((DOC_R.shape[0], wv, 4), np.uint8); back[..., :3] = (196, 212, 226); back[..., 3] = 255
                paste(img, back, cx - wv / 2 - DOC_L.shape[1] * 0, cy, 0, 1, 1) if False else None
            z = 1 + .09 * eio(prog(t, T["s3a"], T["s3b"] - T["s3a"]))      # slow push-in on the clause
            M = cv2.getRotationMatrix2D((700, 1060), .6 * math.sin(t * .9), z)
            img = cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        else:                                                         # 2, 4, 5, 6, 7: the city
            img = city(t)
            if t >= T["s3b"]:
                draw_coin(img, t, reflect=True)
            if t >= T["card"]:                                        # the payment card unfolds over the river
                k = eio(prog(t, T["card"], .5))
                hh = max(2, int(CARD.shape[0] * k))
                cd = cv2.resize(CARD, (CARD.shape[1], hh))
                paste(img, cd, 520, 900)
        # labels in the city
        if T["dk1"] - .4 <= t < T["s3a"]:
            la = ease_out(prog(t, T["dk1"] - .4, .3))
            text(img, "$20 BILLION PROPOSED", "display", 40, IVORY_T, 560, 560, la, anchor="c", tracking=2, shadow="dark")
            text(img, "half cash  \u00b7  half stock", "headline", 32, GOLD_T, 560, 612, la, anchor="c", tracking=2, shadow="dark")
        # captions
        if t < T["city"] + .5:
            a_ = 1 - prog(t, T["city"], .25)
            y_ = blk(img, "Adobe never bought Figma.", "display", 84, IVORY_T, 88, 150, a_, width=920, shadow="dark")
            text(img, "It still paid $1 billion.", "display", 88, GOLD_T, 88, y_ - 4, a_, shadow="dark")
        elif t < T["s3a"]:
            a_ = ease_out(prog(t, T["city"] + .3, .3))
            text(img, "15 SEP 2022", "headline", 36, (200, 200, 214), 92, 156, a_, tracking=8, shadow="dark")
            y_ = blk(img, "Adobe offered about", "display", 72, IVORY_T, 88, 202, a_, width=940, shadow="dark")
            text(img, "$20 billion for Figma.", "display", 80, GOLD_T, 88, y_ - 6, a_, shadow="dark")
        elif t < T["s3b"]:
            a_ = ease_out(prog(t, T["s3a"] + .1, .25)) * (1 - prog(t, T["s3b"] - .2, .2))
            y_ = blk(img, "The contract included a conditional", "display", 64, IVORY_T, 88, 150, a_, shadow="dark")
            text(img, "$1 billion termination fee.", "display", fit("$1 billion termination fee.", "display", 80, 900), GOLD_T, 88, y_ - 6, a_, shadow="dark")
            text(img, "Separate from the $20B. Not yet paid.", "headline", 38, IVORY_T, 92, y_ + 92, a_ * ease_out(prog(t, T["cond"], .3)), shadow="dark")
        elif t < T["called"] - .05:
            a_ = ease_out(prog(t, T["s3b"] + .05, .25)) * (1 - prog(t, T["called"] - .2, .15))
            y_ = blk(img, "EU and UK regulators raised", "display", 60, IVORY_T, 88, 150, a_, width=960, shadow="dark")
            y_ = blk(img, "competition concerns.", "display", 60, IVORY_T, 88, y_, a_, width=960, shadow="dark")
            text(img, "Nov 2023. Not a final prohibition.", "headline", 42, (240, 170, 140), 92, y_ + 8, a_ * ease_out(prog(t, T["concerns"] - .3, .3)), shadow="dark")
        elif t < T["L5"] - .1:
            a_ = ease_out(prog(t, T["called"] - .05, .2)) * (1 - prog(t, T["L5"] - .3, .2))
            y_ = blk(img, "The deal was called off.", "display", 80, IVORY_T, 88, 150, a_, shadow="dark")
            blk(img, "Mutual termination, 17 Dec 2023. Both companies stayed independent.", "headline", 36, IVORY_T, 92, y_ + 6, a_, width=880, shadow="dark")
        else:
            a_ = ease_out(prog(t, T["L5"] - .1, .2))
            y_ = blk(img, "The deal died.", "display", 76, IVORY_T, 88, 130, a_, shadow="dark")
            a2 = ease_out(prog(t, T["survived"] - .5, .3))
            fs = fit("The payment obligation survived.", "display", 78, 910)
            text(img, "The payment obligation survived.", "display", fs, GOLD_T, 86, y_ + 2, a2, shadow="dark"); y_ += fs * 1.2
            ac = ease_out(prog(t, T["survived"] + .25, .3))
            for i, ln in enumerate(wrap(CTA, "headline", 44, 900)):
                text(img, ln, "headline", 44, IVORY_T, 92, y_ + 10 + i * 52, ac, shadow="dark")
        return img

    def STAT_on_desk(top):
        """The engraved stationery sheet lying on the desk (macro)."""
        out = top.copy()
        sh = np.zeros((1500, 900, 4), np.uint8); sh[..., 3] = 90; sh = cv2.GaussianBlur(sh, (0, 0), 18)
        paste(out, sh, 560, 1270)
        crop = STAT[300:1800, 90:990]
        a = np.zeros((crop.shape[0], crop.shape[1], 4), np.uint8); a[..., :3] = crop; a[..., 3] = 255
        paste(out, a, 540, 1250, -.03)
        return out

    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"v80_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return dict(total=total, T={k: round(v, 2) for k, v in T.items()})

    span = T["dk1"] - T["dk0"]
    lands = [T["dk0"] + i * span * .17 + span * .22 for i in range(NSEG - 1)]
    events = [(0.0, "slide", .3), (.3, "zero", .85), (T["city"], "paper", .9), (T["py0"] + .1, "rewind", .45), (T["py1"] - .1, "settle", .5)] + \
             [(x, "lock", .5) for x in lands] + [(T["bil"] + .05, "settle", .4),
              (T["s3a"], "paper", .6), (T["cond"] - .4, "paper", .8), (T["cond"] + .1, "clink", .6), (T["s3b"] - .4, "rewind", .35),
              (T["s3b"] + .45, "clink", .5), (T["reach"] + .6, "lock", .45), (T["concerns"] - .3, "stamp", .45), (T["concerns"] + .5, "stamp", .4),
              (T["d0"], "crack", .4)] + [(T["d0"] + .25 + k * .12, "shard", .3) for k in range(NSEG)] + \
             [(T["d0"] + .9, "dissolve", .55), (T["go"], "rewind", .5), (T["dock"], "zero", 1.0), (T["dock"] + .02, "clink", .6), (T["card"], "paper", .6)]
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


def desk():
    """A navy leather desk with a warm lamp pool (BGR)."""
    rng = np.random.default_rng(3)
    img = np.empty((H, W, 3), np.float32); img[:] = (52, 28, 14)
    grain = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 2.5) * 6
    img += grain[..., None]
    g = np.zeros((H, W), np.float32); cv2.circle(g, (420, 760), 700, 1, -1); g = cv2.GaussianBlur(g, (0, 0), 260)
    img = img * (.55 + .75 * g[..., None]) + g[..., None] * np.array([10, 30, 50], np.float32)
    s, c = surface()
    c.rectangle(40, 40, W - 80, H - 80); c.set_source_rgba(*rgba(CHAMP, .35)); c.set_line_width(2); c.stroke()     # tooled border
    out = over(np.clip(img, 0, 255).astype(np.uint8), s)
    return out


def contract_panels():
    """The folded contract (illustrative): left panel, right (closing) panel, and the inside right with the clause."""
    w, h = 400, 760
    def panel(kind):
        s, c = surface(w, h)
        g = cairo.LinearGradient(0, 0, w, h); g.add_color_stop_rgba(0, *rgba((253, 250, 242))); g.add_color_stop_rgba(1, *rgba((230, 222, 204)))
        c.rectangle(0, 0, w, h); c.set_source(g); c.fill()
        c.rectangle(16, 16, w - 32, h - 32); c.set_source_rgba(*rgba(INK, .55)); c.set_line_width(1.2); c.stroke()
        if kind == "left":
            rng = np.random.default_rng(2)
            for k, y in enumerate(range(150, 700, 26)):
                c.rectangle(44, y, w - 100 - (rng.integers(20, 160) if k % 4 == 3 else 0), 5); c.set_source_rgba(*rgba(INK, .26)); c.fill()
        elif kind == "inside":
            gg = cairo.LinearGradient(0, 200, 0, 640); gg.add_color_stop_rgba(0, *rgba((240, 204, 126))); gg.add_color_stop_rgba(1, *rgba((182, 128, 44)))
            c.rectangle(36, 200, w - 72, 440); c.set_source(gg); c.fill()
            c.arc(w / 2 + 0, 330 + 50, 86, 0, 2 * math.pi); c.set_source_rgba(*rgba((110, 74, 18), .55)); c.fill()
        img = to_sprite(s)
        if kind == "left":
            paste(img, tsprite("MERGER AGREEMENT", "headline", 22, INK, 4), w / 2, 70)
            paste(img, tsprite("ILLUSTRATION", "headline", 16, INK, 6), w / 2, 102)
        elif kind == "right":
            paste(img, tsprite("ADOBE  \u00b7  FIGMA", "display", 34, INK, 6), w / 2, 300)
            paste(img, tsprite("15 SEP 2022", "headline", 20, INK, 6), w / 2, 350)
        else:
            paste(img, tsprite("\u00a7 TERMINATION FEE", "display", 30, (62, 38, 6), 1), w / 2, 250)
            paste(img, tsprite("$1 billion", "display", 36, (62, 38, 6), 0), w / 2, 520)
            paste(img, tsprite("conditional  \u00b7  separate", "headline", 20, (62, 38, 6), 2), w / 2, 580)
        return img
    return panel("left"), panel("right"), panel("inside")


def pay_card():
    w, h = 560, 280
    s, c = surface(w, h)
    c.set_source_rgba(0, 0, 0, .35); c.rectangle(10, 14, w - 20, h - 20); c.fill()
    c.rectangle(0, 0, w - 20, h - 20); c.set_source_rgba(*rgba((252, 248, 238))); c.fill()
    for inset, wd in ((12, 1.6), (20, .7)):
        c.rectangle(inset, inset, w - 20 - 2 * inset, h - 20 - 2 * inset); c.set_source_rgba(*rgba(INK, .6)); c.set_line_width(wd); c.stroke()
    img = to_sprite(s)
    cx = (w - 20) / 2
    paste(img, tsprite("PAYMENT  \u00b7  ILLUSTRATION", "headline", 16, INK, 6), cx, 42)
    paste(img, tsprite("PAID TO FIGMA", "display", 44, INK, 4), cx, 100)
    paste(img, tsprite("$1 billion in cash", "display", 38, (130, 86, 16), 0), cx, 156)
    paste(img, tsprite("20 December 2023", "headline", 28, INK, 2), cx, 208)
    return img


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills")
    a = ap.parse_args()
    print(json.dumps(render(json.loads(a.stills) if a.stills else None), indent=1, default=str))
