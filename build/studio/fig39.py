"""Adobe-Figma V3.9 (21 Dec 2026): studio-figma39.mp4. Kinetic type: the $20B that comes apart.

Animation-first idea: the deal IS the number. A monumental engraved "$20B" in layered paper-cut type (left half gold for
cash, right half blue for stock) assembles layer by layer. Its last layer, the gold CLOSING foil, has to settle into
register to complete it; under the competition concerns it hovers out of register and cannot. On termination the
number is sliced into vertical strips that fall away, alternately up and down, until nothing is left. The $1B is never
part of the number: it flips out of the contract's section sign below it, and after the number is gone it crosses from
ADOBE to FIGMA, whose letters bounce when it lands. Scenes: contradiction / the number / the clause / the jam /
the slicing / the payment. Script cut to ~16 s of narration (the 20.9 s timing architecture is gone).

    python3 build/studio/fig39.py [--stills json]
"""
import argparse, json, math, os, subprocess, time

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
NUM_C = (540, 840)               # centre of the number
COIN_R = 60
CLAUSE_Y = 1290


def eio(x):
    return ease_io(min(1, max(0, x)))


def ein(x):
    x = min(1, max(0, x)); return x * x * x


def engraved_number():
    """The $20B as layered paper-cut type: (back layers BGRA, face BGRA, foil BGRA, mask)."""
    sp = E.text_sprite("$20B", "display", 400, (255, 255, 255), 0)
    a = sp[..., 3].astype(np.float32) / 255
    pad = 40
    a = np.pad(a, pad)
    h, w = a.shape
    xs = np.linspace(0, 1, w)[None, :]
    ys = np.linspace(0, 1, h)[:, None]
    split = (xs > .5).astype(np.float32)
    gold = np.stack([60 + 40 * (1 - ys) + 0 * xs, 150 + 60 * (1 - ys) + 0 * xs, 214 + 40 * (1 - ys) + 0 * xs], -1)       # BGR
    blue = np.stack([210 + 30 * (1 - ys) + 0 * xs, 120 + 30 * (1 - ys) + 0 * xs, 40 + 30 * (1 - ys) + 0 * xs], -1)
    col = gold * (1 - split[..., None]) + blue * split[..., None]
    # engraved guilloche lines across the face
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    lines = .5 + .5 * np.sin((yy + 9 * np.sin(xx / 23)) / 3.2)
    col = col * (.82 + .18 * lines[..., None])
    # bevel: light from the top left
    sh = np.roll(np.roll(a, 3, 0), 3, 1); hi = np.roll(np.roll(a, -3, 0), -3, 1)
    col = col + 70 * np.clip(a - sh, 0, 1)[..., None] - 60 * np.clip(a - hi, 0, 1)[..., None]
    face = np.dstack([np.clip(col, 0, 255), a * 255]).astype(np.uint8)
    backs = []
    for k, shade in ((3, 22), (2, 34), (1, 48)):                  # the paper layers behind, darker with depth
        m = cv2.dilate(a, np.ones((3, 3), np.uint8), iterations=k)
        backs.append(np.dstack([np.full((h, w), shade * 1.6), np.full((h, w), shade * 1.1), np.full((h, w), shade * .55), m * 255]).astype(np.uint8))
    # the gold CLOSING foil: a thin inline of the glyphs
    er = cv2.erode(a, np.ones((3, 3), np.uint8), iterations=7)
    ring = np.clip(a - er, 0, 1)
    inner = cv2.erode(a, np.ones((3, 3), np.uint8), iterations=10)
    foil_a = np.clip(cv2.erode(a, np.ones((3, 3), np.uint8), iterations=8) - cv2.erode(a, np.ones((3, 3), np.uint8), iterations=12), 0, 1)
    foil = np.dstack([np.full((h, w), 150), np.full((h, w), 225), np.full((h, w), 255), foil_a * 255]).astype(np.uint8)
    return backs, face, foil, a


def wordmark(name, size, rgb, tracking):
    return E.text_sprite(name, "display", size, rgb, tracking)


def section_sign():
    return E.text_sprite("\u00a7", "display", 170, (255, 220, 140), 0)


def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["figma39"]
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
    T["build0"], T["build1"] = T["L2"] - .4, T["bil"] - .25
    T["flip"] = T["cond"] + .05                                     # the section sign turns into the coin
    T["cut0"], T["cut1"] = T["called"] + .02, T["called"] + 1.25    # the slicing
    T["toA"] = T["cut1"] - .35                                      # the coin rises to Adobe's mark
    T["go"] = T["died"] + .1
    T["dock"] = T["survived"] - .05

    bg = background()
    BACKS, FACE, FOIL, MASK = engraved_number()
    NH, NW = FACE.shape[:2]
    SECT = section_sign()
    ADOBE = wordmark("ADOBE", 92, IVORY_C, 22)
    FIGMA = [wordmark(ch, 170, (246, 238, 220), 0) for ch in "FIGMA"]
    coins = [cv2.imread(str(C.BUILD / "out" / "studio-figma34" / "coin" / f"c{i:02d}.png"), cv2.IMREAD_UNCHANGED) for i in range(25)]
    # the outline of the number (the deal that never closed)
    edge = cv2.Canny((MASK * 255).astype(np.uint8), 50, 150)
    dash = (np.add.outer(np.arange(NH), np.arange(NW)) // 9) % 2 == 0
    GHOST = np.dstack([np.full((NH, NW), 220), np.full((NH, NW), 228), np.full((NH, NW), 240), (edge > 0) * dash * 255]).astype(np.uint8)
    GHOST[..., 3] = cv2.dilate(GHOST[..., 3], np.ones((2, 2), np.uint8))
    STRIPS = 26
    sw = NW // STRIPS
    # a cream plinth for Figma's wordmark (an ivory cartouche of cut paper)
    fw = sum(s.shape[1] for s in FIGMA) - 40
    FIG_Y = 1330
    fig_x0 = 540 - fw / 2

    def coin_state(t):
        """(x, y, r, idx, alpha)."""
        if 2.3 <= t < T["L2"] - .2:                                  # rewind: back to the contract it came from
            k = eio(prog(t, 2.3, T["L2"] - .2 - 2.3))
            y0 = FIG_Y - 150
            return 540, y0 + (CLAUSE_Y - y0) * k - 140 * math.sin(k * math.pi), COIN_R * (1 - .5 * k), 12, max(0.0, 1 - k ** 1.4 * 1.15)
        if t < T["L2"] - .2:                                         # cold open: resting on Figma's wordmark
            k = eio(prog(t, .1, 1.5))
            r = COIN_R * (3.4 + (1 - 3.4) * k)
            y = (980 + (FIG_Y - 150 - 980) * k)
            return 540, y, r, 12 + int(round(3 * math.sin(t * 2))), 1.0
        if t < T["flip"]:
            return None
        if t < T["toA"]:
            fl = prog(t, T["flip"], .35)                             # second half of the flip
            r = COIN_R
            return 540, CLAUSE_Y, r, 12, 1.0, max(.02, fl)
        ax, ay = 540, 735
        k = eio(prog(t, T["toA"], .55))
        x, y = 540, CLAUSE_Y + (ay - CLAUSE_Y) * k
        r = COIN_R * (1 + .5 * k)
        if t >= T["go"]:
            u = prog(t, T["go"], T["dock"] - T["go"]); kk = u ** 1.8
            y = ay + (FIG_Y - 128 - ay) * kk
            r = COIN_R * 1.5 * (1 - kk) + COIN_R * 1.25 * kk
            b = prog(t, T["dock"], .3); y -= 16 * math.sin(b * math.pi) * (b < 1)
            return x, y, r, 12 + int(round(9 * math.sin(u * 3 * math.pi) * (u < 1))), 1.0
        return x, y, r, 12 + int(round(3 * math.sin(t * 1.7))), 1.0

    def cam(t):
        if t < T["L2"] - .2:
            return 1.0, 540, 960
        if t < T["L3"]:                                             # close on the number as it assembles
            k = eio(prog(t, T["L2"] - .2, .8)) * (1 - eio(prog(t, T["L3"] - .4, .6)))
            return 1 + .12 * k, 540, 960 + (NUM_C[1] - 960) * k * .5
        return 1 + .01 * math.sin(t * 2 * math.pi / 7), 540, 960

    def number_layers(img, t, ghost_only=False):
        """Draw the number: backs rise in, face settles, foil tries to register; at the end, slicing."""
        cx, cy = NUM_C
        if t < T["L2"]:
            ga = ease_out(prog(t, 1.2, .5)) * (1 - prog(t, T["L2"] - .3, .3))
            paste(img, GHOST, cx, cy, 0, 1, .55 * ga)
            return
        if ghost_only:
            return
        build = prog(t, T["build0"], T["build1"] - T["build0"])
        cut = prog(t, T["cut0"], T["cut1"] - T["cut0"])
        layers = []
        for i, bk in enumerate(BACKS):                               # paper layers rise from below, one after another
            k = ease_out(min(1, max(0, build * 4 - i)))
            layers.append((bk, 260 * (1 - k) + (3 - i) * 9, k))
        kf = ease_out(min(1, max(0, build * 4 - 3)))
        layers.append((FACE, 260 * (1 - kf), kf))
        # the gold CLOSING foil: drops toward register at the concerns, holds out of register
        foil = None
        if t >= T["L4"]:
            fd = ease_out(prog(t, T["L4"] + .1, .6))
            off = -240 * (1 - fd) - 26 * fd
            for tp in (T["concerns"] - .2, T["concerns"] + .55):
                off += 14 * math.sin(min(1, max(0, (t - tp) / .3)) * math.pi)
            off -= 400 * eio(prog(t, T["called"] - .1, .5))
            foil = (FOIL, off, (1 - prog(t, T["called"], .4)) * fd, .035 * fd)
        if cut <= 0:
            for spr, dy, al in layers:
                if al > .01:
                    paste(img, spr, cx, cy + dy, 0, 1, min(1, al * 1.4))
            if foil is not None:
                spr, dy, al, ang = foil
                paste(img, spr, cx + 10, cy + dy, -ang, 1, al)
            return
        # the slicing: composite once, then let the strips fall away
        comp = np.zeros((NH, NW, 4), np.uint8)
        for spr, dy, al in layers:
            a = spr[..., 3:4].astype(np.float32) / 255
            comp[..., :3] = (comp[..., :3] * (1 - a) + spr[..., :3] * a).astype(np.uint8)
            comp[..., 3] = np.maximum(comp[..., 3], spr[..., 3])
        for j in range(STRIPS):
            mid = abs(j - (STRIPS - 1) / 2) / (STRIPS / 2)
            d = .06 + .5 * (1 - mid)                                 # from the middle outward
            p = ein((cut - d * .55) / .5)
            if p >= 1:
                continue
            strip = comp[:, j * sw:(j + 1) * sw]
            up = -1 if j % 2 == 0 else 1
            x = cx - NW / 2 + (j + .5) * sw + (j - STRIPS / 2) * 6 * p
            y = cy + up * 1500 * p
            paste(img, strip, x, y, up * .5 * p * (1 if j < STRIPS / 2 else -1), 1, 1 - p ** 4)

    def frame_at(t):
        img = bg.copy()
        z, cxw, cyw = cam(t)
        # the number
        number_layers(img, t)
        # amber light at the jam: where the foil would register
        if T["concerns"] - .5 <= t < T["called"] + .2:
            am = ease_out(prog(t, T["concerns"] - .5, .3)) * (1 - prog(t, T["called"] - .1, .3))
            for tp in (T["concerns"] - .2, T["concerns"] + .55):
                am += .6 * math.exp(-((t - tp - .1) / .12) ** 2)
            glow = np.zeros_like(img)
            m = (cv2.resize(MASK, None, fx=.25, fy=.25) * 255).astype(np.uint8)
            g = np.zeros((H // 4, W // 4), np.uint8)
            y0 = int((NUM_C[1] - NH / 2) / 4); x0 = int((NUM_C[0] - NW / 2) / 4)
            g[y0:y0 + m.shape[0], max(0, x0):max(0, x0) + m.shape[1]] = m[:, :g.shape[1] - max(0, x0)]
            g = cv2.GaussianBlur(cv2.dilate(g, np.ones((3, 3), np.uint8)), (0, 0), 4)
            glow = cv2.resize(cv2.merge([g * 0, (g * .45).astype(np.uint8), g]), (W, H))
            img = cv2.addWeighted(img, 1, glow, .3 * min(1.2, am), 0)
        # the contract clause and its section sign, under the number
        if T["L3"] - .2 <= t < T["toA"] + .5:
            ca = ease_out(prog(t, T["L3"] - .2, .4)) * (1 - prog(t, T["toA"], .4))
            s, c = surface()
            c.set_source_rgba(*rgba(GOLD_C, .85 * ca)); c.set_line_width(2)
            for dy in (-100, 100):
                c.move_to(180, CLAUSE_Y + dy); c.line_to(900, CLAUSE_Y + dy); c.stroke()
            img = over(img, s)
            cl = ease_out(prog(t, T["cond"] + .5, T["fee"] - T["cond"] - .3)) * (1 - prog(t, T["toA"] - .3, .3))
            if cl > 0:                                               # the clause closes around the coin: conditional
                s5, c5 = surface()
                for side in (-1, 1):
                    xx = 540 + side * (360 - 250 * cl)
                    c5.set_source_rgba(*rgba(GOLD_C, .9 * ca)); c5.set_line_width(6)
                    c5.move_to(xx, CLAUSE_Y - 70); c5.line_to(xx - side * 24, CLAUSE_Y - 70); c5.move_to(xx, CLAUSE_Y - 70); c5.line_to(xx, CLAUSE_Y + 70)
                    c5.line_to(xx - side * 24, CLAUSE_Y + 70); c5.stroke()
                img = over(img, s5)
            fl = prog(t, T["flip"] - .35, .35)
            if fl < 1:                                               # the section sign turns edge-on...
                paste_flip(img, SECT, 540, CLAUSE_Y, 1 - fl, ca)
        # Adobe's mark (where the obligation sits) and Figma's (where it lands)
        if t >= T["cut1"] - .5:
            aa = ease_out(prog(t, T["cut1"] - .5, .4))
            paste(img, ADOBE, 540, 630, 0, 1, aa * (.55 if t > T["dock"] else 1))
        fa = (1 - eio(prog(t, 2.6, 1.0))) if t < T["L2"] - .2 else ease_out(prog(t, T["go"] - .3, .5))
        if t < T["L2"] - .2 or t >= T["go"] - .3:
            x = fig_x0
            for i, ch in enumerate(FIGMA):                            # letters jump when the coin lands
                bounce = 0.0
                for td in ((T["dock"],) if t >= T["L2"] else (1.5,)):
                    q = t - td - i * .06
                    if 0 < q < .5:
                        bounce = 38 * math.sin(q / .5 * math.pi) * (1 - q / .5)
                rise = 300 * (1 - fa)
                paste(img, ch, x + ch.shape[1] / 2 - 8, FIG_Y - bounce + rise, 0, 1, fa)
                x += ch.shape[1] - 10
            s2, c2 = surface()
            c2.set_source_rgba(*rgba(GOLD_C, fa)); c2.set_line_width(3)
            c2.move_to(140, FIG_Y + 92 + 300 * (1 - fa)); c2.line_to(940, FIG_Y + 92 + 300 * (1 - fa)); c2.stroke()
            img = over(img, s2)
        # landing light
        td = 1.5 if t < T["L2"] else T["dock"]
        if t >= td and (t < T["L2"] or t >= T["dock"]):
            k = prog(t, td, 1.0)
            s3, c3 = surface()
            for j in range(3):
                pr = prog(t, td + j * .1, .9)
                if 0 < pr < 1:
                    c3.set_source_rgba(*rgba((255, 214, 120), (1 - pr) ** 1.5 * .8)); c3.set_line_width(3 - 2 * pr)
                    c3.save(); c3.translate(540, FIG_Y - 120); c3.scale(1, .3); c3.arc(0, 0, 90 + 460 * ease_out(pr), 0, 2 * math.pi); c3.restore(); c3.stroke()
            img = over(img, s3)
        # the coin
        cs = coin_state(t)
        if cs is not None:
            x, y, r, idx, al, *fl = cs
            sx_scale = fl[0] if fl else 1.0
            sp = coins[max(0, min(24, idx))]
            sc = (r * 2.0) / (sp.shape[0] * .74)
            if sx_scale < 1:
                sp2 = cv2.resize(sp, (max(2, int(sp.shape[1] * sx_scale)), sp.shape[0]))
                paste(img, sp2, x, y, 0, sc, al)
            else:
                if T["go"] <= t < T["dock"]:
                    for j in range(1, 5):
                        xp, yp, rp, *_ = coin_state(t - j * .03)
                        paste(img, sp, xp, yp, 0, (rp * 2) / (sp.shape[0] * .74), .12 * (5 - j) / 4)
                paste(img, sp, x, y, 0, sc, al)
        # camera
        if abs(z - 1) > 1e-3 or abs(cyw - 960) > .5:
            M = np.float32([[z, 0, 540 - z * cxw], [0, z, 960 - z * cyw]])
            img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        # headline field
        top = img[:520].astype(np.float32)
        a = (np.clip(1 - (np.arange(520) - 60) / 470, 0, 1) ** 1.4 * .7)[:, None, None]
        img[:520] = (top * (1 - a) + np.array((40, 20, 9), np.float32) * a).astype(np.uint8)

        def lab(s_, size, rgb, cx_, cy_, al, role="headline", tr=3):
            if al > .01:
                text(img, s_, role, size, rgb, cx_, cy_, al, anchor="c", tracking=tr, shadow=DARK)
        # labels in the scenes
        if T["L2"] <= t < T["cut0"]:
            la = ease_out(prog(t, T["bil"] - .3, .3)) * (1 - prog(t, T["cut0"] - .2, .2))
            lab("CASH", 30, GOLD, NUM_C[0] - 240, NUM_C[1] + NH / 2 - 64, la, tr=8)
            lab("STOCK", 30, (150, 190, 255), NUM_C[0] + 240, NUM_C[1] + NH / 2 - 64, la, tr=8)
            lab("PROPOSED", 28, IVORY, NUM_C[0], NUM_C[1] - NH / 2 + 8, la * (1 - prog(t, T["L4"], .2)), tr=10)
        if T["L3"] <= t < T["toA"]:
            la = ease_out(prog(t, T["cond"], .3)) * (1 - prog(t, T["toA"] - .2, .2))
            lab("SEPARATE  \u00b7  CONDITIONAL", 26, GOLD, 540, CLAUSE_Y + 126, la, tr=4)
        if T["L4"] <= t < T["called"]:
            la = ease_out(prog(t, T["L4"] + .5, .3)) * (1 - prog(t, T["called"] - .1, .1))
            lab("CLOSING", 28, (255, 220, 140), NUM_C[0], NUM_C[1] - NH / 2 + 8, la, tr=10)
        if t >= T["dock"] + .25:
            ap = ease_out(prog(t, T["dock"] + .25, .4))
            lab("$1B FEE PAID  \u00b7  20 DEC 2023", 30, GOLD, 540, FIG_Y + 132, ap, tr=2)
        if t >= T["dock"] + .1:
            gg = ease_out(prog(t, T["dock"] + .1, .6))
            paste(img, GHOST, NUM_C[0], 860, 0, .55, .5 * gg)
            lab("NEVER CLOSED", 26, (210, 214, 228), NUM_C[0], 1062, gg, tr=6)
        # narration typography
        if t < T["L2"]:
            y_ = block(img, "Adobe never bought Figma.", "display", 80, IVORY, 88, 170, 1, width=920)
            text(img, "It still paid $1 billion.", "display", 84, GOLD, 88, y_ - 4, 1, shadow=DARK)
        elif t < T["L3"]:
            a_ = show(t, T["L2"], T["L3"])
            text(img, "15 SEP 2022", "headline", 32, MUTED, 92, 176, a_, tracking=8)
            y_ = block(img, "Adobe offered about", "display", 72, IVORY, 88, 220, a_, width=940)
            text(img, "$20 billion for Figma.", "display", 80, GOLD, 88, y_ - 6, a_, shadow=DARK)
        elif t < T["L4"]:
            a_ = show(t, T["L3"], T["L4"])
            y_ = block(img, "The contract included a conditional", "display", 64, IVORY, 88, 176, a_)
            text(img, "$1 billion termination fee.", "display", fit("$1 billion termination fee.", "display", 80, 900), GOLD, 88, y_ - 6, a_, shadow=DARK)
        elif t < T["called"] - .05:
            a_ = show(t, T["L4"], T["called"] - .05)
            y_ = block(img, "Regulators raised concerns.", "display", 80, IVORY, 88, 176, a_)
            ar = a_ * ease_out(prog(t, T["concerns"] - .3, .3))
            text(img, "European Commission and UK CMA, Nov 2023", "headline", 32, (255, 196, 120), 92, y_ + 6, ar, shadow=DARK)
            text(img, "competition concerns, not a final ruling", "headline", 32, IVORY, 92, y_ + 46, ar, shadow=DARK)
        elif t < T["L5"] - .1:
            a1 = show(t, T["called"] - .05, T["L5"] - .1)
            y_ = block(img, "The deal was called off.", "display", 80, IVORY, 88, 176, a1)
            text(img, "mutual termination agreement, 17 Dec 2023", "headline", 32, MUTED, 92, y_ + 10, a1, shadow=DARK)
        else:
            a_ = ease_out(prog(t, T["L5"] - .1, .2))
            y_ = block(img, "The deal died.", "display", 70, IVORY, 88, 150, a_)
            a2 = ease_out(prog(t, T["survived"] - .5, .3))
            y_ = block(img, "The payment obligation survived.", "display", 74, GOLD, 84, y_ + 2, a2, width=920)
            if t < T["dock"] + .2:
                text(img, "$1 billion paid in cash, 20 Dec 2023", "headline", 32, IVORY, 92, y_ + 8, a_ * (1 - a2), shadow=DARK)
            ac = ease_out(prog(t, T["survived"] + .05, .3))
            for i, ln in enumerate(wrap(CTA, "headline", 46, 900)):
                text(img, ln, "headline", 46, IVORY, 92, y_ + 14 + i * 56, ac, shadow=DARK)
        return img

    def paste_flip(img, spr, x, y, sx, al):
        if sx <= .02:
            return
        s2 = cv2.resize(spr, (max(2, int(spr.shape[1] * sx)), spr.shape[0]))
        paste(img, s2, x, y, 0, 1, al)

    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"v39_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return dict(total=total, T={k: round(v, 2) for k, v in T.items()})

    builds = [T["build0"] + (T["build1"] - T["build0"]) * i / 4 for i in range(4)]
    slices = [T["cut0"] + (T["cut1"] - T["cut0"]) * i / 9 for i in range(9)]
    events = [(0.05, "glow", .5), (.1, "settle", .5), (1.45, "zero", .7), (T["L2"] - .4, "dissolve", .45)] + \
             [(x, "paper", .7) for x in builds] + [(T["bil"] + .1, "settle", .6),
              (T["flip"] - .3, "paper", .5), (T["flip"], "clink", .8), (T["fee"] - .05, "lock", .7),
              (T["L4"] + .5, "settle", .4), (T["concerns"] - .2, "stamp", .7), (T["concerns"] + .55, "stamp", .6),
              (T["called"], "crack", .5)] + [(x, "paper", .55) for x in slices] + \
             [(T["toA"], "rewind", .5), (T["go"], "slide", .8), (T["dock"], "zero", 1.0), (T["dock"] + .02, "clink", .6)]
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
