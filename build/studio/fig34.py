"""Adobe-Figma V3.4 (21 Dec 2026): studio-figma34.mp4, a reconstruction as stylized editorial animation.

Why: three 3D revisions kept the same weaknesses (primitive company models, a demo-like stage, generic barriers).
V3.4 keeps the one asset that worked, the $1B coin (rendered from the 3D model as transparent sprites by coin.html),
and redraws everything else as engraved editorial artwork in navy, ivory and gold:
  ADOBE / FIGMA : two engraved corporate seals (names cut into the rims; Figma's seal has an empty socket).
  PROPOSED $20B : a monumental arch of 20 interlocking tiles (10 cash gold, 10 stock blue), drawn translucent: proposed.
  CLOSING       : a keystone that must drop into the arch's crown slot for the deal to close.
  REVIEW        : two amber brackets (European Commission, UK CMA) slide across the slot: the keystone cannot lock.
  FEE           : a separate engraved gold line under the arch; the coin waits in a clasp marked with a section sign.
  CLIMAX        : called off -> keystone withdrawn, tiles slide back into Adobe leaving a dashed ghost (cancelled);
                  the clasp opens, the coin accelerates along its line and rises into the socket of Figma's seal.
Every position is in screen pixels at zoom 1; a 2D camera (zoom/pan) frames the opening and the climax.

    python3 build/studio/fig34.py [--stills json]
"""
import argparse, json, math, os, re, subprocess, time

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from dealv2 import wrap, block, show, DATA, IVORY, GOLD, MUTED, AMBER, DARK
from dealv3 import SAFE_B

F, E = C.F, C.E
CTA = "Send this to someone who thinks failed deals cost nothing."
A_C, F_C, SEAL_R = (232, 1050), (848, 1050), 118
ARC_C, R1, R2, GAP = (540, 1020), 300, 384, math.radians(8.5)
LINE_Y, X0, X1, COIN_R, SOCKET_R = 1310, 120, 960, 62, 78
COIN_HOME = 240
NAVY_BGR = (40, 20, 9)


def eio(x):
    return ease_io(min(1, max(0, x)))


def ein(x):
    x = min(1, max(0, x)); return x ** 2.3


def bgr(rgb, a=1.0):
    return (rgb[2] / 255, rgb[1] / 255, rgb[0] / 255, a)    # cairo wants (r,g,b,a) in 0..1 on a BGRA surface? no: see note


def rgba(rgb, a=1.0):
    return (rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)


def surface():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    return s, cairo.Context(s)


def to_np(s):
    """cairo ARGB32 (premultiplied, BGRA in memory) -> float32 BGR + alpha."""
    buf = np.ndarray((H, W, 4), np.uint8, s.get_data()).copy()
    return buf[..., :3].astype(np.float32), buf[..., 3:4].astype(np.float32) / 255


def over(base, s):
    col, a = to_np(s)
    return (base.astype(np.float32) * (1 - a) + col).astype(np.uint8)    # premultiplied over


def sprite_bgra(txt, role, size, rgb, tracking=0):
    return E.text_sprite(txt, role, size, rgb, tracking)     # engine takes RGB and returns BGRA


def paste(dst, src, cx, cy, ang=0.0, scale=1.0, alpha=1.0):
    """Alpha-composite a BGRA sprite onto a BGR or BGRA image, centred at (cx,cy), rotated (radians, cw on screen)."""
    h, w = src.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), -math.degrees(ang), scale)
    M[0, 2] += cx - w / 2; M[1, 2] += cy - h / 2
    warped = cv2.warpAffine(src, M, (dst.shape[1], dst.shape[0]), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    a = warped[..., 3:4].astype(np.float32) / 255 * alpha
    if dst.shape[2] == 4:
        out = dst.astype(np.float32)
        out[..., :3] = out[..., :3] * (1 - a) + warped[..., :3] * a
        out[..., 3:4] = np.maximum(out[..., 3:4], a * 255)
        dst[:] = out.astype(np.uint8)
    else:
        dst[:] = (dst.astype(np.float32) * (1 - a) + warped[..., :3].astype(np.float32) * a).astype(np.uint8)


def arc_text(img, txt, cx, cy, r, mid_ang, size, rgb, role="display", spread=1.0, bottom=False):
    """Letters set on a circle (top arc reads left to right; bottom arc too)."""
    letters = [sprite_bgra(ch, role, size, rgb) if ch != " " else None for ch in txt]
    widths = [(l.shape[1] * .62 if l is not None else size * .45) for l in letters]
    total = sum(widths) * spread
    ang = mid_ang - (total / 2) / r * (-1 if bottom else 1)
    for l, wdt in zip(letters, widths):
        step = wdt * spread / r
        a = ang + (step / 2) * (-1 if bottom else 1)
        if l is not None:
            x, y = cx + r * math.cos(a), cy + r * math.sin(a)
            rot = a + math.pi / 2 if not bottom else a - math.pi / 2
            paste(img, l, x, y, rot)
        ang += step * (-1 if bottom else 1)


def build_static():
    """Background and the two seals, drawn once."""
    # background: navy gradient, a faint engraved rosette behind the arch, paper grain, vignette
    bg = np.zeros((H, W, 3), np.float32)
    yy = np.linspace(0, 1, H)[:, None]
    top, bot = np.array([52, 26, 12], np.float32), np.array([26, 12, 5], np.float32)
    bg[:] = (top * (1 - yy) + bot * yy)[:, None, :]
    s, cx = surface()
    cx.set_line_width(1.1)
    for i in range(140):
        a = i / 140 * 2 * math.pi
        cx.set_source_rgba(*rgba((214, 170, 90), .055))
        cx.arc(ARC_C[0] + 190 * math.cos(a), ARC_C[1] - 60 + 190 * math.sin(a), 330, 0, 2 * math.pi); cx.stroke()
    cx.set_source_rgba(*rgba((214, 170, 90), .12)); cx.set_line_width(1.5)
    for r in (560, 600):
        cx.arc(ARC_C[0], ARC_C[1] - 60, r, 0, 2 * math.pi); cx.stroke()
    bg = over(bg.astype(np.uint8), s).astype(np.float32)
    rng = np.random.default_rng(3)
    bg += rng.normal(0, 2.2, (H, W, 1)).astype(np.float32)
    Y, X = np.mgrid[0:H, 0:W]
    v = 1 - .55 * np.clip(((X - W / 2) / (W * .75)) ** 2 + ((Y - H * .55) / (H * .62)) ** 2, 0, 1)
    bg = np.clip(bg * v[..., None], 0, 255).astype(np.uint8)

    def seal(fill_a, fill_b, rim, guil, name, role_rgb, sub, socket):
        size = SEAL_R * 2 + 40
        s = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size); c = cairo.Context(s)
        m = size / 2
        g = cairo.RadialGradient(m - 30, m - 40, 10, m, m, SEAL_R)
        g.add_color_stop_rgba(0, *rgba(fill_a)); g.add_color_stop_rgba(1, *rgba(fill_b))
        c.arc(m, m, SEAL_R, 0, 2 * math.pi); c.set_source(g); c.fill()
        c.set_source_rgba(0, 0, 0, .35); c.set_line_width(6); c.arc(m, m + 3, SEAL_R - 1, 0, 2 * math.pi); c.stroke()
        for r, w in ((SEAL_R - 3, 5), (SEAL_R - 12, 1.5), (SEAL_R - 58, 1.5), (SEAL_R - 63, 4)):
            c.set_source_rgba(*rgba(rim)); c.set_line_width(w); c.arc(m, m, r, 0, 2 * math.pi); c.stroke()
        c.set_line_width(.9)
        inner = SEAL_R - 66
        for i in range(72):
            a = i / 72 * 2 * math.pi
            c.set_source_rgba(*rgba(guil, .45))
            if socket:      # petals for Figma
                c.save(); c.translate(m, m); c.rotate(a); c.scale(1, .42); c.arc(inner * .55, 0, inner * .45, 0, 2 * math.pi); c.restore(); c.stroke()
            else:           # interlaced circles for Adobe
                c.arc(m + inner * .42 * math.cos(a), m + inner * .42 * math.sin(a), inner * .55, 0, 2 * math.pi); c.stroke()
        if socket:
            g2 = cairo.RadialGradient(m, m - 10, 5, m, m, SOCKET_R)
            g2.add_color_stop_rgba(0, *rgba((22, 34, 62))); g2.add_color_stop_rgba(1, *rgba((10, 16, 32)))
            c.arc(m, m, SOCKET_R, 0, 2 * math.pi); c.set_source(g2); c.fill()
            c.set_source_rgba(*rgba((214, 170, 90))); c.set_line_width(3); c.arc(m, m, SOCKET_R, 0, 2 * math.pi); c.stroke()
        else:
            c.set_source_rgba(*rgba((214, 170, 90))); c.set_line_width(2.5)
            for k in range(8):
                a = k / 8 * 2 * math.pi + math.pi / 8
                (c.move_to if k == 0 else c.line_to)(m + 22 * math.cos(a), m + 22 * math.sin(a))
            c.close_path(); c.stroke()
        img = np.ndarray((size, size, 4), np.uint8, s.get_data()).copy()       # BGRA premultiplied
        a = img[..., 3:4].astype(np.float32) / 255
        img[..., :3] = np.where(a > 0, img[..., :3].astype(np.float32) / np.maximum(a, 1e-3), 0).clip(0, 255).astype(np.uint8)
        arc_text(img, name, m, m, SEAL_R - 35, -math.pi / 2, 40, role_rgb, spread=1.25)
        arc_text(img, sub, m, m, SEAL_R - 35, math.pi / 2, 20, (214, 170, 90), role="headline", spread=1.5, bottom=True)
        return img
    adobe = seal((34, 58, 108), (14, 28, 60), (214, 170, 90), (214, 170, 90), "ADOBE", (244, 238, 226), "THE BUYER", False)
    figma = seal((246, 240, 226), (214, 202, 176), (170, 130, 60), (150, 110, 50), "FIGMA", (24, 38, 70), "THE SELLER", True)
    return bg, adobe, figma


def tile_poly(c, th_a, th_b, r1, r2, ox=0.0, oy=0.0, cx=ARC_C[0], cy=ARC_C[1]):
    c.new_path()
    c.arc(cx + ox, cy + oy, r2, -th_a, -th_b) if th_a > th_b else c.arc_negative(cx + ox, cy + oy, r2, -th_a, -th_b)
    c.arc_negative(cx + ox, cy + oy, r1, -th_b, -th_a) if th_a > th_b else c.arc(cx + ox, cy + oy, r1, -th_b, -th_a)
    c.close_path()


def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["figma34"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "timeline.json", "w"), indent=1)
    L = tl["lines"]
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    T = dict(L2=L["L2"]["a"] - .05, agreed=w("L2", "agreed"), bil=w("L2", "billion", end=True),
             L3=L["L3"]["a"] - .05, cond=w("L3", "conditional"), fee=w("L3", "fee"),
             L4=L["L4"]["a"] - .05, concerns=w("L4", "concerns"), called=w("L4", "called"), due=w("L4", "due"),
             L5=L["L5"]["a"] - .05, survived=w("L5", "survived"))
    T["go"] = T["due"] - .55                    # the coin starts
    T["arrive"] = T["go"] + 1.35                # reaches Figma's end of the line
    T["dock"] = T["arrive"] + .55               # rises into the socket
    OPEN_DOCK = 1.9

    bg, adobe_img, figma_img = build_static()
    small = np.zeros((H // 4, W // 4, 3), np.uint8)
    cv2.circle(small, (F_C[0] // 4, F_C[1] // 4), (SEAL_R + 40) // 4, (90, 190, 255), -1, cv2.LINE_AA)
    GLOW = cv2.resize(cv2.GaussianBlur(small, (0, 0), 10), (W, H), interpolation=cv2.INTER_LINEAR)
    coins = [cv2.imread(str(work / "coin" / f"c{i:02d}.png"), cv2.IMREAD_UNCHANGED) for i in range(25)]
    per, span = 10, math.pi / 2 - GAP
    tiles = []
    for i in range(20):
        left, k = i < per, i % per
        a0 = math.pi - k / per * span if left else k / per * span
        a1 = math.pi - (k + 1) / per * span if left else (k + 1) / per * span
        tiles.append(dict(left=left, k=k, a0=a0, a1=a1, cash=left, order=k * 2 + (0 if left else 1)))
    SECT = sprite_bgra("\u00a7", "display", 40, (240, 200, 120))
    tile_label = {True: sprite_bgra("$1B", "headline", 24, (120, 88, 30)), False: sprite_bgra("$1B", "headline", 22, (220, 232, 255))}

    def coin_state(t):
        """(x, y, r, yaw_index, clasp_closed, clasp_open, trail) for the coin at time t."""
        if T["L2"] - .75 <= t < T["L2"] + .55:      # rewind: the coin goes back to where the story starts
            k = eio(prog(t, T["L2"] - .75, 1.3))
            x = F_C[0] + (COIN_HOME - F_C[0]) * k
            y = F_C[1] + ((LINE_Y - COIN_R) - F_C[1]) * k - 120 * math.sin(k * math.pi)
            r = (SOCKET_R - 4) + (COIN_R - (SOCKET_R - 4)) * k
            return x, y, r, 12 - int(round(8 * math.sin(k * math.pi))), 0, 0, 0
        if t < T["L2"]:
            k = eio(prog(t, 0, 1.3)); x = 330 + (F_C[0] - 330) * k
            up = eio(prog(t, 1.3, OPEN_DOCK - 1.3))
            y = (LINE_Y - COIN_R) + (F_C[1] - (LINE_Y - COIN_R)) * up
            r = COIN_R + (SOCKET_R - 4 - COIN_R) * up
            return x, y, r, 12 - int(8 * (1 - k) * k * 4), 0, 1, (1 - up) * prog(t, .05, .2)
        closed = ease_out(prog(t, T["cond"] - .15, .35))
        opened = ease_out(prog(t, T["go"] - .25, .3))
        mv = prog(t, T["go"], T["arrive"] - T["go"])
        # accelerate hard, then brake into Figma's end
        xe = (mv / .75) ** 2.3 * .72 if mv < .75 else .72 + .28 * ease_out((mv - .75) / .25)
        x = COIN_HOME + (F_C[0] - COIN_HOME) * xe
        up = eio(prog(t, T["arrive"], T["dock"] - T["arrive"]))
        y = (LINE_Y - COIN_R) + (F_C[1] - (LINE_Y - COIN_R)) * up
        r = COIN_R + (SOCKET_R - 4 - COIN_R) * up
        vel = (mv > 0) * (1 - up) * min(1, mv * 3)
        idx = 12 + int(round(10 * vel)) if mv > 0 and up < 1 else 12 + int(round(4 * math.sin(t * 1.7)))
        return x, y, r, idx, closed, opened, vel

    def cam(t):
        """2D camera: (zoom, centre_x, centre_y)."""
        if t < T["L2"]:
            x, y, r, *_ = coin_state(t)
            return 1.0, 540, 1080
        if T["go"] - .1 <= t < T["dock"] + 1.0:          # ride with the payment, then let the whole picture back in
            x, y, *_ = coin_state(t)
            kin = eio(prog(t, T["go"] - .1, .5)); kout = eio(prog(t, T["dock"] + .1, .9))
            k = kin * (1 - kout)
            return 1 + .22 * k, 540 + (x - 540) * k * .45, 1080 + (y - 1080) * k * .7
        if t > T["L5"]:                                   # slow settle into the final picture
            k = eio(prog(t, T["dock"] + 1.0, total - T["dock"] - 1.0))
            return 1 + .035 * k, 540 + 30 * k, 1080 + 20 * k
        return 1.0, 540, 1080

    def frame_at(t):
        img = bg.copy()
        s, c = surface()
        flash = 0.0
        # ---- the fee line (always there in the cold open; drawn in during the flashback)
        draw_line = 1.0 if t < T["L2"] else ease_out(prog(t, T["agreed"] - .3, 1.4))
        lit = 1.0 if t < T["L2"] else (.35 + .65 * prog(t, T["go"] - .3, .4))
        x_end = X0 + (X1 - X0) * draw_line
        for dy, wdt in ((-5, 2.5), (5, 2.5)):
            c.set_source_rgba(*rgba((214, 170, 90), .55 + .45 * lit)); c.set_line_width(wdt)
            c.move_to(X0, LINE_Y + dy); c.line_to(x_end, LINE_Y + dy); c.stroke()
        c.set_line_width(1)
        route = prog(t, T["cond"] + .3, T["fee"] + .6 - T["cond"]) if t >= T["L2"] else 0   # the conditional route lights up
        route_off = prog(t, T["L4"], .8)
        for xx in range(X0 + 20, int(x_end), 26):
            lit_ = route > 0 and xx < COIN_HOME + (X1 - COIN_HOME) * ease_io(route) and xx > COIN_HOME
            if lit_ and route_off < 1:
                c.set_line_width(3); c.set_source_rgba(*rgba((255, 226, 150), .9 * (1 - route_off)))
                c.move_to(xx, LINE_Y - 9); c.line_to(xx, LINE_Y + 9); c.stroke(); c.set_line_width(1)
            c.set_source_rgba(*rgba((214, 170, 90), .35)); c.move_to(xx, LINE_Y - 2); c.line_to(xx, LINE_Y + 2); c.stroke()
        if t >= T["L2"]:
            for t0_ in (T["fee"] - .3, T["concerns"] + .1):          # the route of the conditional payment, previewed
                pg = prog(t, t0_, 1.1)
                if 0 < pg < 1:
                    gx = X0 + (X1 - X0) * ease_io(pg)
                    g = cairo.RadialGradient(gx, LINE_Y, 0, gx, LINE_Y, 70)
                    g.add_color_stop_rgba(0, *rgba((255, 236, 170), .85 * math.sin(pg * math.pi))); g.add_color_stop_rgba(1, *rgba((255, 214, 120), 0))
                    c.set_source(g); c.rectangle(gx - 70, LINE_Y - 70, 140, 140); c.fill()
        # ---- the arch: proposed tiles, assembled out of Adobe; ghost outline once cancelled
        build = prog(t, T["agreed"] - .15, max(1.6, T["bil"] - T["agreed"] + .5)) if t >= T["L2"] else 0
        retract = prog(t, T["called"] + .1, 1.8) if t >= T["L2"] else 1
        ghost = (1.0 if t < T["L2"] else prog(t, T["called"] + .3, 1.6)) * (1 - (prog(t, T["L2"] - .3, .3) if t < T["L2"] else 0))
        if t < T["L2"]:
            ghost = 1 - prog(t, T["L2"] - .7, .6)
        else:
            ghost = prog(t, T["called"] + .3, 1.6)
        for tl_ in tiles:
            tl_.pop("_draw", None)
            if ghost > 0:
                c.set_dash([7, 7]); c.set_line_width(1.6); c.set_source_rgba(*rgba((236, 228, 210), .32 * ghost))
                tile_poly(c, tl_["a0"], tl_["a1"], R1, R2); c.stroke(); c.set_dash([])
            ka = ease_out(min(1, max(0, build * 24 / 4 - tl_["order"] / 4)))
            kr = eio(min(1, max(0, retract * 25 / 5 - (19 - tl_["order"]) / 5)))
            if ka <= 0.01 or kr >= .99:
                continue
            mid = (tl_["a0"] + tl_["a1"]) / 2
            hx, hy = ARC_C[0] + (R1 + R2) / 2 * math.cos(mid), ARC_C[1] - (R1 + R2) / 2 * math.sin(mid)
            if kr > 0:      # slide back down the arch and into Adobe
                p = kr; ox, oy = (A_C[0] - hx) * p, (A_C[1] - 40 - hy) * p; sc = 1 - .6 * p; al = 1 - p ** 3
            else:           # fly out of Adobe on an arc and click into place
                p = 1 - ka; ox, oy = (A_C[0] - hx) * p, (A_C[1] - 60 - hy) * p - 260 * p * (1 - p); sc = 1 - .5 * p; al = min(1, ka * 2)
            c.save(); c.translate(hx + ox, hy + oy); c.scale(sc, sc); c.translate(-hx, -hy)
            tile_poly(c, tl_["a0"], tl_["a1"], R1 + 3, R2 - 3)
            if tl_["cash"]:
                g = cairo.LinearGradient(hx - 40, hy - 40, hx + 40, hy + 40)
                g.add_color_stop_rgba(0, *rgba((250, 222, 150), .72 * al)); g.add_color_stop_rgba(1, *rgba((200, 150, 60), .62 * al))
                c.set_source(g); c.fill_preserve(); c.set_source_rgba(*rgba((255, 232, 170), al)); c.set_line_width(2); c.stroke()
            else:
                g = cairo.LinearGradient(hx - 40, hy - 40, hx + 40, hy + 40)
                g.add_color_stop_rgba(0, *rgba((96, 150, 245), .62 * al)); g.add_color_stop_rgba(1, *rgba((38, 74, 160), .62 * al))
                c.set_source(g); c.fill_preserve(); c.set_source_rgba(*rgba((170, 205, 255), al)); c.set_line_width(2); c.stroke()
            sweep = (math.sin(t * 2.2 - tl_["k"] * .55 + (0 if tl_["left"] else 1.3)) + 1) / 2
            tile_poly(c, tl_["a0"], tl_["a1"], R1 + 3, R2 - 3)
            c.set_source_rgba(1, 1, 1, .3 * sweep ** 6 * al); c.fill()
            tile_poly(c, tl_["a0"] - .01 if tl_["left"] else tl_["a0"] + .01, tl_["a1"] + .01 if tl_["left"] else tl_["a1"] - .01, R1 + 12, R2 - 12)
            c.set_source_rgba(1, 1, 1, .22 * al); c.set_line_width(1); c.stroke()
            c.restore()
            tl_["_draw"] = (hx + ox, hy + oy, sc, al, mid)
        # ---- keystone (closing) and the review brackets
        key_y = None
        if t >= T["L4"] and t < T["called"] + 1.2:
            drop = ease_out(prog(t, T["L4"] + .1, 1.0))
            b_in, b_out = ease_out(prog(t, T["concerns"] - .45, .5)), eio(prog(t, T["called"] + .05, .5))
            bracket = b_in * (1 - b_out)
            stop = ARC_C[1] - R2 - 88                                   # resting on the brackets
            target = ARC_C[1] - (R1 + R2) / 2 if bracket < .05 and t < T["concerns"] - .45 else stop
            key_y = (ARC_C[1] - R2 - 330) + (stop - (ARC_C[1] - R2 - 330)) * drop
            if t >= T["concerns"] - .2:
                key_y += 10 * math.sin(min(1, (t - T["concerns"] + .2) / .35) * math.pi) * (1 - prog(t, T["concerns"] + .2, .3))
            for tp_ in (T["concerns"] + .45, T["concerns"] + 1.05):
                key_y += 14 * math.sin(min(1, max(0, (t - tp_) / .3)) * math.pi)
            away = eio(prog(t, T["called"] - .05, .7))
            key_y -= 260 * away
            ka = 1 - away
            # brackets
            for side in (-1, 1):
                bx = ARC_C[0] + side * (6 + 260 * (1 - bracket))
                by = ARC_C[1] - R2 - 16
                al_ = min(1, b_in * 3) * (1 - b_out)
                x0_ = bx - 150 if side < 0 else bx
                g = cairo.LinearGradient(0, by - 14, 0, by + 14)
                g.add_color_stop_rgba(0, *rgba((255, 196, 96), al_)); g.add_color_stop_rgba(1, *rgba((196, 110, 24), al_))
                c.new_path(); c.rectangle(x0_, by - 14, 150, 28); c.set_source(g); c.fill()
                c.set_source_rgba(*rgba((255, 226, 170), al_)); c.set_line_width(2); c.rectangle(x0_, by - 14, 150, 28); c.stroke()
                for j in range(5):      # engraved hatching on the bracket
                    xx_ = x0_ + 18 + j * 28
                    c.set_source_rgba(*rgba((120, 60, 10), .6 * al_)); c.set_line_width(2)
                    c.move_to(xx_, by + 10); c.line_to(xx_ + 12, by - 10); c.stroke()
            # keystone
            kx = ARC_C[0]; kh = 96
            c.new_path(); c.move_to(kx - 66, key_y - kh / 2); c.line_to(kx + 66, key_y - kh / 2); c.line_to(kx + 42, key_y + kh / 2); c.line_to(kx - 42, key_y + kh / 2); c.close_path()
            g = cairo.LinearGradient(kx, key_y - 40, kx, key_y + 40); g.add_color_stop_rgba(0, *rgba((250, 246, 236), ka)); g.add_color_stop_rgba(1, *rgba((214, 204, 184), ka))
            c.set_source(g); c.fill_preserve(); c.set_source_rgba(*rgba((214, 170, 90), ka)); c.set_line_width(2.5); c.stroke()
        # ---- arrival: engraved rings radiate from the socket (also in the cold open)
        t_dock = OPEN_DOCK if t < T["L2"] else T["dock"]
        for j in range(4):
            pr = prog(t, t_dock + j * .12, 1.1)
            if 0 < pr < 1:
                c.set_source_rgba(*rgba((255, 214, 120), (1 - pr) ** 1.5 * .8)); c.set_line_width(3 - 2 * pr)
                c.arc(F_C[0], F_C[1], SOCKET_R + 10 + 260 * ease_out(pr), 0, 2 * math.pi); c.stroke()
        if t >= T["L2"] and t > T["dock"]:
            gl_ = ease_out(prog(t, T["dock"], .6))
            g = cairo.LinearGradient(X0, 0, X1, 0)
            g.add_color_stop_rgba(0, *rgba((255, 214, 120), .0)); g.add_color_stop_rgba(.5, *rgba((255, 214, 120), .35 * gl_)); g.add_color_stop_rgba(1, *rgba((255, 214, 120), .6 * gl_))
            c.set_source(g); c.rectangle(X0, LINE_Y - 7, X1 - X0, 14); c.fill()
        x, y, r, yaw, closed, opened, trail = coin_state(t)
        # trail behind the moving payment
        if trail > .02:
            g = cairo.LinearGradient(x - 260, 0, x, 0); g.add_color_stop_rgba(0, *rgba((255, 200, 90), 0)); g.add_color_stop_rgba(1, *rgba((255, 214, 120), .5 * trail))
            c.set_source(g); c.rectangle(x - 260, LINE_Y - 9, 260, 18); c.fill()
        img = over(img, s)
        for tl_ in tiles:
            if "_draw" in tl_ and tl_["_draw"][3] > .2:
                hx_, hy_, sc_, al_, mid_ = tl_["_draw"]
                paste(img, tile_label[tl_["cash"]], hx_, hy_, (-mid_ + math.pi) if tl_["left"] else -mid_, sc_, al_ * .9)
        # ---- seals
        glow = 0.0
        if t < T["L2"]:
            glow = prog(t, OPEN_DOCK, .25) * (1 - prog(t, OPEN_DOCK + .25, 1.0))
        else:
            glow = prog(t, T["dock"], .2) * (1 - prog(t, T["dock"] + .2, 1.4)) * 1.0 + .25 * prog(t, T["dock"] + .5, .8)
        if glow > 0:
            img = cv2.addWeighted(img, 1, GLOW, .55 * glow, 0)
        paste(img, adobe_img, *A_C)
        paste(img, figma_img, *F_C)
        # ---- the coin
        sp = coins[max(0, min(24, yaw))]
        paste(img, sp, x, y, 0, (r * 2.0) / (sp.shape[0] * .74))
        if t >= T["L2"] and closed > 0 and opened < 1:      # the contractual clasp: two jaws hold the coin
            s2, c2 = surface()
            al_ = closed * (1 - opened)
            rr = r * 1.22 + 14 + 40 * opened
            for side in (-1, 1):
                a_mid = math.pi if side < 0 else 0.0
                sw = .25 + .55 * closed
                for wdt, col in ((15, (16, 26, 50)), (10, (236, 196, 110)), (3, (255, 240, 200))):
                    c2.new_path(); c2.set_line_width(wdt); c2.set_source_rgba(*rgba(col, al_))
                    c2.arc(x, y, rr, a_mid - sw, a_mid + sw); c2.stroke()
            img = over(img, s2)
            paste(img, SECT, x + rr + 30, y, 0, 1, al_)
        # ---- 2D camera
        z, cxx, cyy = cam(t)
        if abs(z - 1) > 1e-3 or abs(cxx - 540) > .5 or abs(cyy - 1080) > .5:
            M = np.float32([[z, 0, 540 - z * cxx], [0, z, 1080 - z * cyy]])
            img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        # ---- soft navy field behind the top text
        top = img[:720].astype(np.float32)
        a = (np.clip(1 - (np.arange(720) - 80) / 640, 0, 1) ** 1.4 * .55)[:, None, None]
        img[:720] = (top * (1 - a) + np.array(NAVY_BGR, np.float32) * a).astype(np.uint8)
        # ---- in-scene labels (unscaled: only at zoom 1)
        def lab(s_, size, rgb, cx_, cy_, al, role="headline", tr=3):
            if al > .01:
                text(img, s_, role, size, rgb, cx_, cy_, al, anchor="c", tracking=tr, shadow=DARK)
        zoomed = abs(z - 1) > .05
        if not zoomed and t >= T["L2"]:
            ab = ease_out(prog(build, .97, .03)) * (1 - prog(t, T["called"], .3))
            lab("PROPOSED", 30, IVORY, 540, 850, ab)
            lab("20 \u00d7 $1B", 64, GOLD, 540, 892, ab, role="display", tr=0)
            lab("half cash \u00b7 half stock", 32, IVORY, 540, 972, ab, tr=1)
            af = ease_out(prog(t, T["cond"] - .1, .3)) * (1 - prog(t, T["go"] - .3, .3))
            lab("\u00a7 CONDITIONAL TERMINATION FEE", 30, GOLD, 590, LINE_Y + 40, af, tr=2)
            if key_y is not None:
                ar = ease_out(prog(t, T["concerns"] - .3, .3)) * (1 - prog(t, T["called"] - .05, .3))
                lab("EUROPEAN COMMISSION", 26, AMBER, 262, ARC_C[1] - R2 - 64, ar, tr=2)
                lab("UK CMA", 26, AMBER, 818, ARC_C[1] - R2 - 64, ar, tr=2)
                lab("CLOSING", 26, (70, 56, 30), ARC_C[0], key_y - 4, ar * (1 - prog(t, T["called"] - .05, .3)) + (1 - ar) * (key_y > 0) * .0, tr=2)
            ag = ease_out(prog(t, T["called"] + 1.2, .5))
            lab("$20B ACQUISITION", 30, (200, 205, 220), 540, 862, ag, tr=2)
            lab("CANCELLED", 60, (230, 232, 240), 540, 902, ag, role="display", tr=1)
            ap = ease_out(prog(t, T["dock"] + .1, .4))
            lab("$1B FEE \u00b7 PAID", 34, GOLD, 760, LINE_Y + 40, ap, tr=2)
            lab("20 DEC 2023", 26, IVORY, 760, LINE_Y + 82, ap, tr=2)
        if t < T["L2"]:
            lab("NEVER CLOSED", 30, (200, 205, 220), 540, 890, ease_out(prog(t, 1.6, .4)) * (1 - prog(t, T["L2"] - .3, .3)), tr=3)
        # ---- primary typography (the narration)
        if t < T["L2"]:
            text(img, "Adobe paid $1 billion", "display", fit("Adobe paid $1 billion", "display", 116, 880), IVORY, 88, 236, 1, shadow=DARK)
            text(img, "for a company it never bought.", "emphasis", 68, IVORY, 92, 382, 1, shadow=DARK)
        elif t < T["L3"]:
            a_ = show(t, T["L2"], T["L3"])
            text(img, "15 SEP 2022", "headline", 34, MUTED, 92, 222, a_, tracking=8)
            y_ = block(img, "Adobe agrees to buy Figma", "display", 64, IVORY, 88, 268, a_, width=940)
            text(img, "for about $20 billion.", "display", 78, GOLD, 88, y_ - 6, a_, shadow=DARK)
        elif t < T["L4"]:
            a_ = show(t, T["L3"], T["L4"])
            y_ = block(img, "The contract included a conditional", "display", 72, IVORY, 88, 236, a_)
            text(img, "$1 billion termination fee.", "display", fit("$1 billion termination fee.", "display", 80, 900), GOLD, 88, y_ - 6, a_, shadow=DARK)
        elif t < T["called"] - .05:
            a_ = show(t, T["L4"], T["called"] - .05)
            y_ = block(img, "Regulators raised concerns.", "display", 84, IVORY, 88, 240, a_)
            text(img, "Nov 2023: concerns, not a final ruling", "headline", 38, IVORY, 92, y_ + 16,
                 a_ * ease_out(prog(t, T["concerns"] - .3, .3)), shadow=DARK)
        elif t < T["L5"] - .1:
            a1 = show(t, T["called"] - .05, T["due"] - .4)
            y_ = block(img, "The deal was called off.", "display", 84, IVORY, 88, 240, a1)
            text(img, "mutual termination agreement, 17 Dec 2023", "headline", 36, MUTED, 92, y_ + 14, a1, shadow=DARK)
            a2 = show(t, T["due"] - .4, T["L5"] - .1)
            y_ = block(img, "The fee came due.", "display", 96, GOLD, 84, 240, a2)
            text(img, "$1 billion paid in cash, 20 Dec 2023", "headline", 40, IVORY, 92, y_ + 14, a2, shadow=DARK)
        else:
            a_ = ease_out(prog(t, T["L5"] - .1, .2))
            y_ = block(img, "The deal died.", "display", 76, IVORY, 88, 226, a_)
            a2 = ease_out(prog(t, T["survived"] - .5, .3))
            y_ = block(img, "The payment obligation survived.", "display", 92, GOLD, 84, y_ + 2, a2, width=900)
            ac = ease_out(prog(t, T["survived"] - .1, .3))
            for i, ln in enumerate(wrap(CTA, "headline", 42, 820)):
                text(img, ln, "headline", 42, IVORY, 92, y_ + 18 + i * 52, ac, shadow=DARK)
        return img

    bt = [T["agreed"] - .15 + i * max(1.6, T["bil"] - T["agreed"] + .5) / 7 for i in range(7)]
    events = [(.05, "slide", .8), (1.3, "clink", .35), (OPEN_DOCK, "zero", .8)] + [(x, "clink", .28) for x in bt] + \
             [(bt[-1] + .3, "settle", .5), (T["fee"] - .15, "lock", .9), (T["L4"] + .9, "settle", .35),
              (T["concerns"] - .4, "type", .5), (T["concerns"] - .2, "glow", .6),
              (T["called"] + .05, "crack", .5), (T["called"] + .3, "dissolve", .7), (T["called"] + .8, "clink", .25), (T["called"] + 1.3, "clink", .25),
              (T["go"] - .25, "lock", .8), (T["go"], "slide", 1.0), (T["arrive"], "clink", .5), (T["dock"], "zero", 1.0)]
    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"v34_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 92])
        return dict(total=total, T={k: round(v, 2) for k, v in T.items()})
    n = int(round(total * FPS))
    vid = work / "video.mp4"
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                            "-i", "-", "-c:v", "libx264", "-preset", "medium", "-b:v", "12M", "-maxrate", "14M", "-bufsize", "24M",
                            "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(vid)],
                           stdin=subprocess.PIPE)
    clock = time.time()
    for i in range(n):
        enc.stdin.write(frame_at(i / FPS).tobytes())
        if i % 150 == 0:
            print(f"frame {i}/{n} {time.time() - clock:.0f}s", flush=True)
    enc.stdin.close(); enc.wait()
    music = dict(film["music"])
    libj = json.load(open(C.BUILD / "music_library" / "library.json"))
    tr = next(x for x in libj["tracks"] if x["id"] == music["id"])
    music["file"] = str(C.BUILD / "music_library" / "audio" / tr["file"])
    audio = F.mix(work, voice, starts, events, total, music, (T["called"] + .05, T["called"] + .8))
    final = work / f"{film['slug']}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(audio), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-shortest", str(final)], check=True)
    res = F.check(final, work, film, tl)
    json.dump(res, open(work / "checks.json", "w"), indent=1)
    return dict(final=str(final), total=total, checks={k: (v["ok"], v["detail"][:120]) for k, v in res.items()})


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills")
    a = ap.parse_args()
    print(json.dumps(render(json.loads(a.stills) if a.stills else None), indent=1, default=str))
