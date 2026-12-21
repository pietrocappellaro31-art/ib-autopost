"""Adobe-Figma V3.5 (21 Dec 2026): studio-figma35.mp4. A vertical, evolving 2.5D editorial animation.

Animation-first idea: money falls. Adobe sits at the top of the canvas, Figma at the bottom. The proposed $20B is a
monumental double column of 20 units (gold cash ingots left, blue stock certificates right) hung from Adobe toward
Figma; the last connection (two CLOSING bolts) must seat into Figma. The contract's fee clause peels off the merger
agreement and becomes a separate golden chute between the columns, with the $1B coin clasped at its top.
Regulators' concerns: two amber clamps (European Commission, UK CMA) hold the closing gap open; the bolts cannot seat.
Mutual termination: the columns dismantle row by row back into Adobe; the chute survives; the clasp opens and the
coin falls the full height, accelerating, into Figma's socket.
Opening: a huge close-up of the coin landing in Figma's socket, then the pull back reveals the deal that never closed.

    python3 build/studio/fig35.py [--stills json]
"""
import argparse, json, math, os, subprocess, time

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from dealv2 import wrap, block, show, IVORY, GOLD, MUTED, AMBER, DARK

F, E = C.F, C.E
CTA = "Send this to someone who thinks failed deals cost nothing."
AD = (540, 572)            # Adobe plaque centre
FG = (540, 1380)           # Figma cartouche centre (the socket)
TOP_Y, ROW_H, ROWS = 672, 48, 10
COL_L, COL_R, UNIT_W = 318, 762, 270
STACK_BOT = TOP_Y + ROWS * ROW_H          # 1206
GAP_Y = (STACK_BOT + FG[1] - 70) / 2      # the closing gap
CHUTE_TOP, CHUTE_BOT = 660, FG[1]
COIN_R, SOCKET_R, SLOT_Y = 62, 74, 722
GOLD_C, NAVY_C, IVORY_C = (232, 190, 104), (16, 28, 58), (242, 234, 218)


def eio(x):
    return ease_io(min(1, max(0, x)))


def rgba(rgb, a=1.0):
    return (rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)


def surface(w=W, h=H):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    return s, cairo.Context(s)


def over(base, s):
    buf = np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data())
    a = buf[..., 3:4].astype(np.float32) / 255
    return (base.astype(np.float32) * (1 - a) + buf[..., :3]).astype(np.uint8)


def to_sprite(s):
    """cairo surface -> unpremultiplied BGRA sprite."""
    img = np.ndarray((s.get_height(), s.get_width(), 4), np.uint8, s.get_data()).copy()
    a = img[..., 3:4].astype(np.float32) / 255
    img[..., :3] = np.where(a > 0, img[..., :3] / np.maximum(a, 1e-3), 0).clip(0, 255).astype(np.uint8)
    return img


def tsprite(txt, role, size, rgb, tracking=0):
    return E.text_sprite(txt, role, size, rgb, tracking)


def paste(dst, src, cx, cy, ang=0.0, scale=1.0, alpha=1.0):
    """Blend a BGRA sprite centred at (cx,cy), rotated ang (rad, clockwise) and scaled, touching only its box."""
    if alpha <= .005 or scale <= .01:
        return
    h, w = src.shape[:2]
    rad = .5 * math.hypot(w, h) * scale + 2
    x0, y0 = int(max(0, cx - rad)), int(max(0, cy - rad))
    x1, y1 = int(min(dst.shape[1], cx + rad)), int(min(dst.shape[0], cy + rad))
    if x1 <= x0 or y1 <= y0:
        return
    M = cv2.getRotationMatrix2D((w / 2, h / 2), -math.degrees(ang), scale)
    M[0, 2] += cx - w / 2 - x0; M[1, 2] += cy - h / 2 - y0
    wp = cv2.warpAffine(src, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    a = wp[..., 3:4].astype(np.float32) / 255 * alpha
    roi = dst[y0:y1, x0:x1].astype(np.float32)
    roi[..., :3] = roi[..., :3] * (1 - a) + wp[..., :3].astype(np.float32) * a
    if dst.shape[2] == 4:
        roi[..., 3:4] = np.maximum(roi[..., 3:4], a * 255)
    dst[y0:y1, x0:x1] = roi.astype(np.uint8)


# ---------------------------------------------------------------- artwork drawn once
def chamfer(c, x, y, w, h, k):
    c.new_path(); c.move_to(x + k, y); c.line_to(x + w - k, y); c.line_to(x + w, y + k); c.line_to(x + w, y + h - k)
    c.line_to(x + w - k, y + h); c.line_to(x + k, y + h); c.line_to(x, y + h - k); c.line_to(x, y + k); c.close_path()


def background():
    yy = np.linspace(0, 1, H)[:, None]
    top, bot = np.array([50, 26, 12], np.float32), np.array([24, 12, 6], np.float32)
    bg = np.empty((H, W, 3), np.float32); bg[:] = (top * (1 - yy) + bot * yy)[:, None, :]
    s, c = surface()
    for i in range(46):                            # security-print guilloche bands, very faint
        x0 = -40 + i * 26
        c.set_source_rgba(*rgba((214, 170, 90), .045)); c.set_line_width(1)
        c.move_to(x0, 0)
        for y in range(0, H + 1, 12):
            c.line_to(x0 + 18 * math.sin(y / 90 + i * .4) + 10 * math.sin(y / 23), y)
        c.stroke()
    bg = over(bg.astype(np.uint8), s).astype(np.float32)
    bg += np.random.default_rng(5).normal(0, 2.0, (H, W, 1)).astype(np.float32)
    Y, X = np.mgrid[0:H, 0:W]
    v = 1 - .6 * np.clip(((X - W / 2) / (W * .72)) ** 2 + ((Y - H * .52) / (H * .6)) ** 2, 0, 1)
    return np.clip(bg * v[..., None], 0, 255).astype(np.uint8)


def adobe_plaque():
    w, h = 720, 176
    s, c = surface(w + 40, h + 40); x, y = 20, 20
    c.set_source_rgba(0, 0, 0, .45); chamfer(c, x + 4, y + 10, w, h, 34); c.fill()
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, *rgba((44, 70, 128))); g.add_color_stop_rgba(1, *rgba((12, 24, 54)))
    chamfer(c, x, y, w, h, 34); c.set_source(g); c.fill()
    for inset, wd in ((4, 5), (14, 1.5)):
        chamfer(c, x + inset, y + inset, w - 2 * inset, h - 2 * inset, 34 - inset * .6)
        c.set_source_rgba(*rgba(GOLD_C)); c.set_line_width(wd); c.stroke()
    c.set_line_width(.8)
    for i in range(60):                            # engraved sunburst under the name
        a = math.pi + i / 59 * math.pi
        c.set_source_rgba(*rgba(GOLD_C, .18)); c.move_to(x + w / 2, y + h + 30)
        c.line_to(x + w / 2 + 420 * math.cos(a), y + h + 30 + 420 * math.sin(a)); c.stroke()
    chamfer(c, x + 14, y + 14, w - 28, h - 28, 26); c.set_operator(cairo.OPERATOR_DEST_IN); c.set_source_rgba(0, 0, 0, 1)
    c.set_operator(cairo.OPERATOR_OVER)
    img = to_sprite(s)
    paste(img, tsprite("ADOBE", "display", 92, IVORY_C, 16), img.shape[1] / 2, 86)
    paste(img, tsprite("THE BUYER", "headline", 24, GOLD_C, 8), img.shape[1] / 2, 160)
    return img


def figma_cartouche():
    w, h = 780, 214
    s, c = surface(w + 40, h + 40); cx, cy = w / 2 + 20, h / 2 + 20
    c.save(); c.translate(cx + 3, cy + 10); c.scale(w / 2, h / 2); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0, 0, 0, .45); c.fill()
    c.save(); c.translate(cx, cy); c.scale(w / 2, h / 2); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    g = cairo.LinearGradient(0, cy - h / 2, 0, cy + h / 2); g.add_color_stop_rgba(0, *rgba((250, 244, 230))); g.add_color_stop_rgba(1, *rgba((206, 192, 164)))
    c.set_source(g); c.fill()
    for k, wd in ((1.0, 5), (.93, 1.5)):
        c.save(); c.translate(cx, cy); c.scale(w / 2 * k, h / 2 * k); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*rgba((176, 132, 58))); c.set_line_width(wd); c.stroke()
    c.set_line_width(.9)
    for i in range(48):                            # petal engraving around the socket
        a = i / 48 * 2 * math.pi
        c.save(); c.translate(cx, cy); c.rotate(a); c.scale(1, .35); c.arc(SOCKET_R + 26, 0, 26, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*rgba((150, 110, 50), .35)); c.stroke()
    g2 = cairo.RadialGradient(cx, cy - 12, 4, cx, cy, SOCKET_R)
    g2.add_color_stop_rgba(0, *rgba((26, 40, 76))); g2.add_color_stop_rgba(1, *rgba((8, 14, 30)))
    c.arc(cx, cy, SOCKET_R, 0, 2 * math.pi); c.set_source(g2); c.fill()
    c.arc(cx, cy, SOCKET_R, 0, 2 * math.pi); c.set_source_rgba(*rgba((200, 150, 64))); c.set_line_width(4); c.stroke()
    img = to_sprite(s)
    paste(img, tsprite("FIGMA", "display", 70, NAVY_C, 10), cx - 245, cy - 4)
    paste(img, tsprite("THE SELLER", "headline", 24, (150, 108, 44), 6), cx + 250, cy)
    return img


def unit(cash):
    w, h = UNIT_W, ROW_H - 6
    s, c = surface(w + 8, h + 8); x, y = 4, 4
    if cash:                                        # a cast ingot seen from the front: bevelled top facet
        g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, *rgba((255, 230, 160))); g.add_color_stop_rgba(.45, *rgba((226, 176, 84)))
        g.add_color_stop_rgba(1, *rgba((150, 102, 34)))
        c.new_path(); c.move_to(x + 12, y); c.line_to(x + w - 12, y); c.line_to(x + w, y + h); c.line_to(x, y + h); c.close_path()
        c.set_source(g); c.fill_preserve(); c.set_source_rgba(*rgba((120, 80, 24))); c.set_line_width(1.5); c.stroke()
        c.move_to(x + 16, y + 6); c.line_to(x + w - 16, y + 6); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(1.5); c.stroke()
        lab = tsprite("CASH  $1B", "headline", 22, (104, 66, 16), 3)
    else:                                           # a share certificate: blue guilloche border
        g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, *rgba((84, 132, 226))); g.add_color_stop_rgba(1, *rgba((30, 60, 138)))
        c.rectangle(x, y, w, h); c.set_source(g); c.fill()
        c.rectangle(x + 4, y + 4, w - 8, h - 8); c.set_source_rgba(*rgba((200, 220, 255), .8)); c.set_line_width(1.2); c.stroke()
        c.set_line_width(.7)
        for k in range(0, w - 8, 6):
            c.move_to(x + 4 + k, y + 4); c.line_to(x + 7 + k, y + 8); c.set_source_rgba(*rgba((200, 220, 255), .5)); c.stroke()
        lab = tsprite("STOCK  $1B", "headline", 22, (236, 242, 255), 3)
    img = to_sprite(s)
    paste(img, lab, img.shape[1] / 2, img.shape[0] / 2 + 2)
    return img


def contract_page():
    w, h = 640, 500
    s, c = surface(w + 30, h + 30); x, y = 15, 15
    c.set_source_rgba(0, 0, 0, .5); c.rectangle(x + 6, y + 12, w, h); c.fill()
    g = cairo.LinearGradient(0, y, 0, y + h); g.add_color_stop_rgba(0, *rgba((250, 246, 236))); g.add_color_stop_rgba(1, *rgba((226, 216, 196)))
    c.rectangle(x, y, w, h); c.set_source(g); c.fill()
    c.rectangle(x + 16, y + 16, w - 32, h - 32); c.set_source_rgba(*rgba((176, 132, 58))); c.set_line_width(1.5); c.stroke()
    rng = np.random.default_rng(2)
    for i, ly in enumerate(range(150, h - 40, 26)):
        if 266 <= ly <= 318:
            continue
        ln = w - 120 - (rng.integers(0, 160) if i % 4 == 3 else 0)
        c.rectangle(x + 60, y + ly, ln, 5); c.set_source_rgba(*rgba((120, 110, 96), .35)); c.fill()
    img = to_sprite(s)
    paste(img, tsprite("AGREEMENT AND PLAN OF MERGER", "headline", 24, NAVY_C, 4), img.shape[1] / 2, 72)
    paste(img, tsprite("ADOBE  \u00b7  FIGMA  \u00b7  15 SEP 2022", "headline", 18, (150, 108, 44), 4), img.shape[1] / 2, 108)
    return img


CLAUSE_TXT = "\u00a7 REVERSE TERMINATION FEE  $1B"


def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["figma35"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    L = tl["lines"]
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    T = dict(L2=L["L2"]["a"] - .05, agreed=w("L2", "agreed"), bil=w("L2", "billion", end=True),
             L3=L["L3"]["a"] - .05, cond=w("L3", "conditional"), fee=w("L3", "fee"),
             L4=L["L4"]["a"] - .05, concerns=w("L4", "concerns"), called=w("L4", "called"), due=w("L4", "due"),
             L5=L["L5"]["a"] - .05, survived=w("L5", "survived"))
    T["dis0"], T["dis1"] = T["called"] + .1, T["called"] + 1.25          # dismantle
    T["go"] = max(T["dis1"] - .15, T["due"] - .5)                         # the clasp opens, the coin falls
    T["dock"] = T["go"] + .78
    OPEN_DOCK = .62

    bg = background()
    ADO, FIG, CASH, STOCK, PAGE = adobe_plaque(), figma_cartouche(), unit(True), unit(False), contract_page()
    CLAUSE = tsprite(CLAUSE_TXT, "headline", 24, (110, 70, 16), 2)
    LBL = {k: tsprite(*v) for k, v in dict(
        ec=("EUROPEAN COMMISSION", "headline", 19, (70, 34, 4), 1), cma=("UK CMA", "headline", 21, (70, 34, 4), 3),
        clos=("CLOSING", "headline", 20, NAVY_C, 2), fee=("\u00a7 CONDITIONAL FEE", "headline", 22, GOLD_C, 2)).items()}
    coins = [cv2.imread(str(C.BUILD / "out" / "studio-figma34" / "coin" / f"c{i:02d}.png"), cv2.IMREAD_UNCHANGED) for i in range(25)]
    units = []
    for r in range(ROWS):
        for side in (0, 1):
            units.append(dict(r=r, cash=side == 0, x=COL_L if side == 0 else COL_R, y=TOP_Y + r * ROW_H + ROW_H / 2,
                              order=r * 2 + side))
    n_units = len(units)

    def coin_at(t):
        """(x, y, r, sprite index, motion) in world coordinates."""
        if t < T["L2"] - .7:                       # cold open: the coin lands in Figma
            k = min(1, t / OPEN_DOCK)
            y = 1060 + (FG[1] - 1060) * k ** 2
            b = prog(t, OPEN_DOCK, .3); y -= 14 * math.sin(b * math.pi) * (b < 1)
            return FG[0], y, SOCKET_R - 2, 12, (1 - k) if k < 1 else 0
        if t < T["L2"] + .7:                       # rewind: back up to where the story starts, the slot under Adobe
            k = eio(prog(t, T["L2"] - .7, 1.4))
            return FG[0], FG[1] + (SLOT_Y - FG[1]) * k, (SOCKET_R - 2) + (COIN_R - SOCKET_R + 2) * k, 12, 0
        if t < T["go"]:
            return 540, SLOT_Y, COIN_R, 12 + int(round(4 * math.sin(t * 1.6))), 0
        ft = t - T["go"]; dur = T["dock"] - T["go"]
        k = min(1, (ft / dur) ** 2)
        y = SLOT_Y + (FG[1] - SLOT_Y) * k
        r = COIN_R + (SOCKET_R - 2 - COIN_R) * k
        b = prog(t, T["dock"], .35); y -= 18 * math.sin(b * math.pi) * (b < 1)
        return 540, y, r, 12, (2 * ft / dur) * (k < 1)

    def cam(t):
        """(zoom, world x, world y) mapped to the screen centre (540, 960)."""
        if t < T["L2"] - .7:
            x, y, *_ = coin_at(t)
            k = eio(prog(t, .9, 1.9))
            z = 3.1 + (1 - 3.1) * k
            return z, 540, (y - 120 / 3.1) + (980 - (y - 120 / 3.1)) * k
        if T["go"] - .2 <= t:
            x, y, *_ = coin_at(min(t, T["dock"]))
            kin = eio(prog(t, T["go"] - .2, .45)); kout = eio(prog(t, T["dock"] + .15, 1.0))
            k = kin * (1 - kout)
            zf, yf = .9, 905                                                 # the final picture
            z = 1.0 + .45 * k + (zf - 1.0) * kout
            yy = 980 + (y - 980) * k + (yf - 980) * kout
            return z, 540, yy
        return 1.0 + .018 * math.sin(t * 2 * math.pi / 7), 540, 980 + 6 * math.sin(t * 2 * math.pi / 9)

    def world(t):
        img = bg.copy()
        s, c = surface()
        # --- ghost outline of the deal: in the cold open, and after it is called off
        ghost = (1 - prog(t, T["L2"] - .6, .5)) if t < T["L2"] else prog(t, T["called"] + .4, 1.2)
        if ghost > 0:
            c.set_dash([8, 8]); c.set_line_width(1.6); c.set_source_rgba(*rgba(IVORY_C, .3 * ghost))
            for u in units:
                c.rectangle(u["x"] - UNIT_W / 2, u["y"] - ROW_H / 2 + 3, UNIT_W, ROW_H - 6)
            c.stroke(); c.set_dash([])
        # --- the fee chute: born from the clause, survives everything
        chute = 1.0 if t < T["L2"] - .4 else 0.0
        if t >= T["L2"]:
            chute = 1.0 if t >= T["cond"] + 1.75 else 0.0
        lit = 1.0 if t < T["L2"] else (.45 + .55 * prog(t, T["dis1"] - .4, .4))
        if chute > 0:
            yb = CHUTE_TOP + (CHUTE_BOT - CHUTE_TOP) * chute
            for dx in (-48, 48):
                g = cairo.LinearGradient(540 + dx - 5, 0, 540 + dx + 5, 0)
                g.add_color_stop_rgba(0, *rgba((150, 104, 36), lit)); g.add_color_stop_rgba(.5, *rgba((255, 230, 160), lit)); g.add_color_stop_rgba(1, *rgba((150, 104, 36), lit))
                c.rectangle(540 + dx - 5, CHUTE_TOP, 10, yb - CHUTE_TOP); c.set_source(g); c.fill()
            for yy in np.arange(CHUTE_TOP + 20, yb, 34):        # rungs
                c.set_source_rgba(*rgba(GOLD_C, .35 * lit)); c.set_line_width(1.5); c.move_to(540 - 43, yy); c.line_to(540 + 43, yy); c.stroke()
            if t >= T["dock"] or t < T["L2"]:                      # the route the money took, glowing
                gl = 1.0 if t < T["L2"] else ease_out(prog(t, T["dock"], .5))
                g = cairo.LinearGradient(0, CHUTE_TOP, 0, CHUTE_BOT)
                g.add_color_stop_rgba(0, *rgba((255, 214, 120), .05 * gl)); g.add_color_stop_rgba(1, *rgba((255, 214, 120), .35 * gl))
                c.rectangle(540 - 43, CHUTE_TOP, 86, CHUTE_BOT - CHUTE_TOP); c.set_source(g); c.fill()
        # falling-coin streak
        x, y, r, idx, mot = coin_at(t)
        if mot > .05:
            g = cairo.LinearGradient(0, y - 330 * min(1, mot), 0, y)
            g.add_color_stop_rgba(0, *rgba((255, 214, 120), 0)); g.add_color_stop_rgba(1, *rgba((255, 224, 150), .55))
            c.rectangle(x - r * .9, y - 330 * min(1, mot), r * 1.8, 330 * min(1, mot)); c.set_source(g); c.fill()
        # impact rings at Figma
        t_d = OPEN_DOCK if t < T["L2"] else T["dock"]
        for j in range(4):
            pr = prog(t, t_d + j * .1, 1.0)
            if 0 < pr < 1:
                c.set_source_rgba(*rgba((255, 214, 120), (1 - pr) ** 1.6 * .85)); c.set_line_width(3.2 - 2.4 * pr)
                c.save(); c.translate(*FG); c.scale(1, .42); c.arc(0, 0, SOCKET_R + 30 + 420 * ease_out(pr), 0, 2 * math.pi); c.restore(); c.stroke()
        img = over(img, s)
        # Figma glow after a landing
        gl = (prog(t, t_d, .15) * (1 - prog(t, t_d + .15, 1.2))) + (.35 * prog(t, T["dock"], .8) if t >= T["L2"] else 0)
        if gl > 0:
            img = cv2.addWeighted(img, 1, GLOW, .6 * gl, 0)
        paste(img, FIG, *FG)
        # --- closing bolts and the review clamps in the gap above Figma
        if T["L2"] <= t < T["called"] + 1.0:
            bolt_a = ease_out(prog(t, T["bil"] - .1, .4)) * (1 - eio(prog(t, T["called"], .6)))
            drop = ease_out(prog(t, T["L4"] + .05, .7))
            clamp_in, clamp_out = ease_out(prog(t, T["concerns"] - .5, .5)), eio(prog(t, T["called"] - .05, .5))
            clamp = clamp_in * (1 - clamp_out)
            seat = FG[1] - 92                                        # where a bolt would lock
            stop = GAP_Y - 40                                        # held on the clamps
            by = STACK_BOT - 40 + (stop - STACK_BOT + 40) * drop
            if False:
                by = stop
            for tp in (T["concerns"] + .35, T["concerns"] + .95):    # it tries to seat, twice
                by += 16 * math.sin(min(1, max(0, (t - tp) / .3)) * math.pi)
            by -= 300 * eio(prog(t, T["called"], .7))
            s2, c2 = surface()
            for bx in (412, 668):
                c2.rectangle(bx - 14, STACK_BOT, 28, by - STACK_BOT); c2.set_source_rgba(*rgba((190, 182, 164), .8 * bolt_a)); c2.fill()
                chamfer(c2, bx - 50, by - 8, 100, 44, 10)
                g = cairo.LinearGradient(0, by, 0, by + 40); g.add_color_stop_rgba(0, *rgba((250, 246, 236), bolt_a)); g.add_color_stop_rgba(1, *rgba((200, 190, 170), bolt_a))
                c2.set_source(g); c2.fill_preserve(); c2.set_source_rgba(*rgba(GOLD_C, bolt_a)); c2.set_line_width(2); c2.stroke()
                c2.rectangle(bx - 22, seat, 44, 12); c2.set_source_rgba(*rgba((120, 90, 40), .5 * bolt_a)); c2.fill()   # the empty receivers
            if clamp > 0:
                for side in (-1, 1):
                    cx0 = 540 + side * (175 + 420 * (1 - clamp))
                    al = min(1, clamp_in * 3) * (1 - clamp_out)
                    g = cairo.LinearGradient(0, GAP_Y + 4, 0, GAP_Y + 34)
                    g.add_color_stop_rgba(0, *rgba((255, 196, 96), al)); g.add_color_stop_rgba(1, *rgba((190, 104, 20), al))
                    x0 = cx0 - 160 if side < 0 else cx0 - 120
                    c2.rectangle(x0, GAP_Y + 4, 280, 32); c2.set_source(g); c2.fill()
                    c2.set_source_rgba(*rgba((255, 226, 170), al)); c2.set_line_width(2); c2.rectangle(x0, GAP_Y + 4, 280, 30); c2.stroke()
            img = over(img, s2)
            for bx in (412, 668):
                paste(img, LBL["clos"], bx, by + 14, 0, 1, bolt_a)
            if clamp > .05:
                al = min(1, clamp_in * 3) * (1 - clamp_out)
                paste(img, LBL["ec"], 540 - 175 - 420 * (1 - clamp) - 20, GAP_Y + 20, 0, 1, al)
                paste(img, LBL["cma"], 540 + 175 + 420 * (1 - clamp) + 20, GAP_Y + 20, 0, 1, al)
        # --- the twenty units: out of Adobe, down into the columns; at the end, back up a row at a time
        if T["L2"] <= t:
            bdur = max(1.8, T["bil"] - T["agreed"] + .55)
            build = prog(t, T["agreed"] - .2, bdur)
            for u in units:
                ka = ease_out(min(1, max(0, build * (n_units + 5) / 6 - u["order"] / 6)))
                kr = eio(min(1, max(0, (t - T["dis0"] - (ROWS - 1 - u["r"]) * .07 - (u["cash"] == False) * .03) / .55)))
                if ka <= .01 or kr >= .99:
                    continue
                spr = CASH if u["cash"] else STOCK
                if kr > 0:                       # out sideways, then up into Adobe, turning edge-on
                    side = -1 if u["cash"] else 1
                    p1, p2 = min(1, kr / .35), max(0, (kr - .35) / .65)
                    xx = u["x"] + side * 90 * ease_out(p1) + (AD[0] - u["x"] - side * 90) * eio(p2)
                    yy = u["y"] + (AD[1] - u["y"]) * eio(p2)
                    paste(img, spr, xx, yy, side * .5 * p2, 1 - .55 * p2, 1 - p2 ** 2)
                else:                            # drop out of Adobe on a curve and click into place
                    p = 1 - ka
                    side = -1 if u["cash"] else 1
                    xx = u["x"] + (AD[0] - u["x"]) * p + side * 140 * math.sin(p * math.pi)
                    yy = u["y"] + (AD[1] - u["y"]) * p
                    paste(img, spr, xx, yy, side * .35 * p, 1 - .4 * p, min(1, ka * 2.5))
        # --- the merger agreement and its clause
        if T["L3"] - .2 <= t < T["cond"] + 2.1:
            pin = ease_out(prog(t, T["L3"] - .2, .6)); pout = eio(prog(t, T["cond"] + 1.3, .7))
            py = 1060 + 900 * (1 - pin) + 900 * pout
            pal = 1 - pout * .3
            paste(img, PAGE, 540, py, -.03 * (1 - pin) + .05 * pout, 1, pal)
            hl = ease_out(prog(t, T["cond"] - .2, .35))
            peel = eio(prog(t, T["cond"] + .5, 1.3))
            cy0 = py - PAGE.shape[0] / 2 + 15 + 292
            s3, c3 = surface()
            if hl > 0 and peel < 1:              # the clause, highlighted, lifting off the page
                p1, p2 = min(1, peel / .4), max(0, (peel - .4) / .6)        # narrow to the chute's width, then stretch
                ww = 600 + (96 - 600) * eio(p1); hh = 44 + (CHUTE_BOT - CHUTE_TOP - 44) * eio(p2)
                yc = cy0 + ((CHUTE_TOP + CHUTE_BOT) / 2 - cy0) * eio(p2)
                xx, yy = 540 - ww / 2, yc - hh / 2
                g = cairo.LinearGradient(xx, 0, xx + ww, 0)
                g.add_color_stop_rgba(0, *rgba((236, 190, 96), hl)); g.add_color_stop_rgba(.5, *rgba((255, 232, 168), hl)); g.add_color_stop_rgba(1, *rgba((236, 190, 96), hl))
                c3.rectangle(xx, yy, ww, hh); c3.set_source(g); c3.fill()
                img = over(img, s3)
                if peel < .35:
                    paste(img, CLAUSE, 540, cy0, 0, 1 - peel, hl * (1 - peel / .35))
        zc = cam(t)[0]
        paste(img, ADO, *AD, 0, 1, 1 - .92 * min(1, max(0, (zc - 1.04) / .18)))   # out of focus while the camera is in close
        return img, (x, y, r, idx, mot)

    def frame_at(t):
        img, (x, y, r, idx, mot) = world(t)
        z, cxw, cyw = cam(t)
        M = np.float32([[z, 0, 540 - z * cxw], [0, z, 960 - z * cyw]])
        if abs(z - 1) > 1e-3 or abs(cyw - 960) > .5 or abs(cxw - 540) > .5:
            img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        sx, sy = 540 + z * (x - cxw), 960 + z * (y - cyw)
        # the coin, drawn at screen resolution, with its contractual clasp
        sp = coins[max(0, min(24, idx))]
        paste(img, sp, sx, sy, 0, (r * 2.0 * z) / (sp.shape[0] * .74))
        if T["L2"] <= t:
            closed = ease_out(prog(t, T["fee"] - .15, .35)); opened = ease_out(prog(t, T["go"] - .3, .3))
            al = closed * (1 - opened)
            if al > .02:
                s4, c4 = surface()
                rr = (r * 1.22 + 14 + 40 * opened) * z
                for side in (-1, 1):
                    a_mid = math.pi if side < 0 else 0.0
                    sw = .25 + .6 * closed
                    for wd, col in ((15, (16, 26, 50)), (10, (236, 196, 110)), (3, (255, 240, 200))):
                        c4.new_path(); c4.set_line_width(wd * z); c4.set_source_rgba(*rgba(col, al)); c4.arc(sx, sy, rr, a_mid - sw, a_mid + sw); c4.stroke()
                img = over(img, s4)
        # soft navy field behind the headline
        top = img[:700].astype(np.float32)
        strong = min(1, max(0, (z - 1.03) / .25))                         # zoomed shots: keep the headline clean
        a = (np.clip(1 - (np.arange(700) - 60) / 640, 0, 1) ** (1.5 - .9 * strong) * (.6 + .32 * strong))[:, None, None]
        img[:700] = (top * (1 - a) + np.array((40, 20, 9), np.float32) * a).astype(np.uint8)

        def lab(s_, size, rgb, cx_, cy_, al, role="headline", tr=3):
            if al > .01:
                text(img, s_, role, size, rgb, cx_, cy_, al, anchor="c", tracking=tr, shadow=DARK)
        wide = abs(z - 1) < .05
        if wide and T["L2"] <= t:
            build_done = prog(t, T["bil"] + .1, .35) * (1 - prog(t, T["L3"] - .3, .3))
            lab("PROPOSED", 26, IVORY, 540, 1252, build_done)
            lab("20 \u00d7 $1B  \u00b7  half cash, half stock", 30, GOLD, 540, 1288, build_done, tr=1)
            fl = ease_out(prog(t, T["fee"], .4)) * (1 - prog(t, T["go"] - .3, .3))
            if fl > .01:
                paste(img, LBL["fee"], 540, (SLOT_Y + FG[1]) / 2 - 20, -math.pi / 2, 1, fl)
            ag = ease_out(prog(t, T["called"] + 1.0, .5))
            lab("$20B ACQUISITION", 26, (200, 205, 220), COL_L, 942, ag if t < T["go"] - .2 else 0, tr=2)
            lab("CANCELLED", 44, (232, 234, 242), COL_L, 978, ag if t < T["go"] - .2 else 0, role="display", tr=1)
        if t >= T["dock"] + .5:                   # final tags, in the final framing
            ap = ease_out(prog(t, T["dock"] + .5, .4))
            def wpt(wx, wy):
                return 540 + z * (wx - cxw), 960 + z * (wy - cyw)
            lx, ly = wpt(COL_L, 960)
            lab("$20B ACQUISITION", 26, (200, 205, 220), lx, ly - 18, ap, tr=2)
            lab("CANCELLED", 44, (232, 234, 242), lx, ly + 18, ap, role="display", tr=1)
            rx, ry = wpt(COL_R, 960)
            lab("$1B FEE", 26, GOLD, rx, ry - 18, ap, tr=2)
            lab("PAID", 44, GOLD, rx, ry + 18, ap, role="display", tr=1)
            lab("20 DEC 2023", 22, IVORY, rx, ry + 68, ap, tr=2)
        # narration typography
        if t < T["L2"]:
            text(img, "Adobe paid $1 billion", "display", fit("Adobe paid $1 billion", "display", 112, 900), IVORY, 88, 200, 1, shadow=DARK)
            text(img, "for a company it never bought.", "emphasis", 66, IVORY, 92, 340, 1, shadow=DARK)
            lab("NEVER CLOSED", 28, (210, 214, 228), COL_L, 960, ease_out(prog(t, 2.0, .4)) * (1 - prog(t, T["L2"] - .6, .3)) * wide, tr=3)
        elif t < T["L3"]:
            a_ = show(t, T["L2"], T["L3"])
            text(img, "15 SEP 2022", "headline", 32, MUTED, 92, 196, a_, tracking=8)
            y_ = block(img, "Adobe agrees to buy Figma", "display", 64, IVORY, 88, 240, a_, width=940)
            text(img, "for about $20 billion.", "display", 78, GOLD, 88, y_ - 6, a_, shadow=DARK)
        elif t < T["L4"]:
            a_ = show(t, T["L3"], T["L4"])
            y_ = block(img, "The contract included a conditional", "display", 68, IVORY, 88, 200, a_)
            text(img, "$1 billion termination fee.", "display", fit("$1 billion termination fee.", "display", 80, 900), GOLD, 88, y_ - 6, a_, shadow=DARK)
        elif t < T["called"] - .05:
            a_ = show(t, T["L4"], T["called"] - .05)
            y_ = block(img, "Regulators raised concerns.", "display", 82, IVORY, 88, 210, a_)
            text(img, "Nov 2023: concerns, not a final ruling", "headline", 36, IVORY, 92, y_ + 12, a_ * ease_out(prog(t, T["concerns"] - .3, .3)), shadow=DARK)
        elif t < T["L5"] - .1:
            a1 = show(t, T["called"] - .05, T["due"] - .4)
            y_ = block(img, "The deal was called off.", "display", 82, IVORY, 88, 210, a1)
            text(img, "mutual termination agreement, 17 Dec 2023", "headline", 34, MUTED, 92, y_ + 12, a1, shadow=DARK)
            a2 = show(t, T["due"] - .4, T["L5"] - .1)
            y_ = block(img, "The fee came due.", "display", 96, GOLD, 84, 210, a2)
            text(img, "$1 billion paid in cash, 20 Dec 2023", "headline", 38, IVORY, 92, y_ + 12, a2, shadow=DARK)
        else:
            a_ = ease_out(prog(t, T["L5"] - .1, .2))
            y_ = block(img, "The deal died.", "display", 70, IVORY, 88, 170, a_)
            a2 = ease_out(prog(t, T["survived"] - .5, .3))
            y_ = block(img, "The payment obligation survived.", "display", 78, GOLD, 84, y_ + 2, a2, width=900)
            ac = ease_out(prog(t, T["survived"] - .1, .3))
            for i, ln in enumerate(wrap(CTA, "headline", 40, 860)):
                text(img, ln, "headline", 40, IVORY, 92, y_ + 14 + i * 50, ac, shadow=DARK)
        return img

    small = np.zeros((H // 4, W // 4, 3), np.uint8)
    cv2.ellipse(small, (FG[0] // 4, FG[1] // 4), (100, 40), 0, 0, 360, (90, 190, 255), -1, cv2.LINE_AA)
    GLOW = cv2.resize(cv2.GaussianBlur(small, (0, 0), 9), (W, H))

    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"v35_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return dict(total=total, T={k: round(v, 2) for k, v in T.items()})

    bdur = max(1.8, T["bil"] - T["agreed"] + .55)
    drops = [T["agreed"] - .2 + bdur * (i + 3) / (n_units + 5) for i in range(0, n_units, 3)]
    events = [(0.02, "slide", .7), (OPEN_DOCK, "zero", 1.0), (T["L2"] - .6, "dissolve", .4)] + [(x, "clink", .3) for x in drops] + \
             [(T["bil"] + .1, "settle", .5), (T["L3"] - .15, "slide", .35), (T["cond"] - .2, "light", .5), (T["cond"] + .5, "dissolve", .45),
              (T["fee"] - .15, "lock", .9), (T["L4"] + .6, "settle", .45), (T["concerns"] - .45, "type", .55), (T["concerns"] - .05, "lock", .5),
              (T["concerns"] + .4, "clink", .35), (T["concerns"] + 1.0, "clink", .35),
              (T["called"] + .02, "crack", .45)] + [(T["dis0"] + i * .14, "shard", .22) for i in range(8)] + \
             [(T["go"] - .3, "lock", .8), (T["go"], "slide", 1.0), (T["dock"], "zero", 1.0), (T["dock"] + .05, "glow", .6)]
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
    audio = F.mix(work, voice, starts, events, total, music, (T["called"] + .05, T["called"] + .7))
    mixed = work / "pre_tp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(audio), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-ac", "2", "-shortest", str(mixed)], check=True)
    # two-pass loudness normalisation with a true-peak ceiling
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
