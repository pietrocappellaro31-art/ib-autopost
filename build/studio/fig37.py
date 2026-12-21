"""Adobe-Figma V3.6 (21 Dec 2026): studio-figma36.mp4. The living merger agreement.

Animation-first idea: the merger agreement is a book. It opens and its pages fan out; each page turns into a $1B
certificate as it turns (gold CASH to the left, blue STOCK to the right): twenty pages, the proposed $20B, standing
open. The fee provision is the book's gold ribbon marker: it rolls itself up into the $1B coin, which goes to Adobe's
signature. A CLOSING seal comes down to bind the book; two amber review stamps (European Commission, UK CMA:
concerns) land on the pages and the seal cannot press. Mutual termination: the pages turn back one by one, the
certificates become plain paper again, the book shuts. The coin survives, lifts off Adobe's signature, sweeps toward
the camera in front of the closed agreement and lands on Figma's signature.
Opening = the ending: a close-up of the coin on Figma's signature, pulling back to the closed, terminated agreement.
The illustrated book is an artwork, not the original agreement (no quotation of its text).

    python3 build/studio/fig36.py [--stills json]
"""
import argparse, json, math, os, subprocess, time

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from dealv2 import wrap, block, show, IVORY, GOLD, MUTED, DARK
from fig35 import rgba, surface, over, to_sprite, paste, tsprite, background, chamfer

F, E = C.F, C.E
CTA = "Send this to someone who thinks failed deals cost nothing."
SP_X, BK_TOP, BK_BOT, PW = 540, 600, 1210, 450      # spine x, book top/bottom, page width
PH = BK_BOT - BK_TOP
SIG_Y = 1318                                          # signature lines
AX, FX = 262, 818                                     # Adobe and Figma signature centres
COIN_R = 62
COIN_SEAT = lambda x: (x, SIG_Y - 76)
GOLD_C, NAVY_C, IVORY_C, AMBER_C = (232, 190, 104), (16, 28, 58), (242, 234, 218), (232, 128, 30)


def eio(x):
    return ease_io(min(1, max(0, x)))


def paste_quad(dst, src, quad, alpha=1.0):
    """Warp a BGRA sprite onto a quad (tl, tr, br, bl) in screen space, touching only its box."""
    if alpha <= .005:
        return
    q = np.float32(quad)
    x0, y0 = np.floor(q.min(0)).astype(int); x1, y1 = np.ceil(q.max(0)).astype(int)
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(dst.shape[1], x1), min(dst.shape[0], y1)
    if x1 - x0 < 2 or y1 - y0 < 2:
        return
    h, w = src.shape[:2]
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), q - np.float32([x0, y0]))
    wp = cv2.warpPerspective(src, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    a = wp[..., 3:4].astype(np.float32) / 255 * alpha
    roi = dst[y0:y1, x0:x1].astype(np.float32)
    dst[y0:y1, x0:x1] = (roi * (1 - a) + wp[..., :3].astype(np.float32) * a).astype(np.uint8)


def page_quad(phi, lift=0.0, sx=SP_X, g=0.0, dy=0.0):
    """A page hinged on the spine, turned by phi (0 = lying open to the right, pi = to the left).
    The outer edge comes toward the viewer as the page stands up, so it grows taller."""
    c, s = math.cos(phi), math.sin(phi)
    pw = PW * (1 + .14 * g)
    ox = sx + pw * c
    d = (.13 + .05 * g) * PH * s
    top, bot = BK_TOP - lift - 34 * g + dy, BK_BOT - lift + dy
    if c >= 0:      # right of the spine: sprite left edge on the spine
        return [(sx, top), (ox, top - d), (ox, bot + d), (sx, bot)]
    return [(ox, top - d), (sx, top), (sx, bot), (ox, bot + d)]


# ---------------------------------------------------------------- artwork
def guilloche(c, x, y, w, h, col, a, n=5):
    c.set_line_width(.8)
    for k in range(n):
        c.set_source_rgba(*rgba(col, a))
        c.move_to(x, y + h / 2)
        for i in range(0, int(w) + 1, 4):
            c.line_to(x + i, y + h / 2 + (h / 2 - 2) * math.sin(i / 11 + k * 1.3) * math.cos(i / 37 + k))
        c.stroke()


def certificate(cash, k):
    w, h = PW, PH
    s, c = surface(w, h)
    if cash:
        top, bot, ink, line = (250, 226, 160), (206, 156, 66), (96, 60, 12), (130, 86, 24)
    else:
        top, bot, ink, line = (86, 132, 222), (24, 50, 120), (236, 242, 255), (200, 220, 255)
    g = cairo.LinearGradient(0, 0, w, h); g.add_color_stop_rgba(0, *rgba(top)); g.add_color_stop_rgba(1, *rgba(bot))
    c.rectangle(0, 0, w, h); c.set_source(g); c.fill()
    for inset, wd in ((14, 2.5), (24, 1)):
        c.rectangle(inset, inset, w - 2 * inset, h - 2 * inset); c.set_source_rgba(*rgba(line, .9)); c.set_line_width(wd); c.stroke()
    for yy in (34, h - 64):
        guilloche(c, 34, yy, w - 68, 30, line, .55)
    c.set_line_width(.7)
    for i in range(36):                                   # rosette behind the denomination
        a = i / 36 * 2 * math.pi
        c.set_source_rgba(*rgba(line, .35)); c.arc(w / 2 + 46 * math.cos(a), h / 2 + 10 + 46 * math.sin(a), 92, 0, 2 * math.pi); c.stroke()
    img = to_sprite(s)
    paste(img, tsprite("CASH" if cash else "STOCK", "headline", 34, ink, 12), w / 2, 112)
    paste(img, tsprite("$1B", "display", 132, ink, 0), w / 2, h / 2 + 10)
    paste(img, tsprite("PROPOSED CONSIDERATION", "headline", 18, ink, 4), w / 2, h - 118)
    paste(img, tsprite(f"No. {k:02d} of 20", "headline", 16, ink, 3), w / 2, h - 92)
    return img


def plain_page(k):
    w, h = PW, PH
    s, c = surface(w, h)
    g = cairo.LinearGradient(0, 0, w, 0); g.add_color_stop_rgba(0, *rgba((236, 228, 210))); g.add_color_stop_rgba(1, *rgba((250, 246, 236)))
    c.rectangle(0, 0, w, h); c.set_source(g); c.fill()
    rng = np.random.default_rng(k)
    for i, ly in enumerate(range(70, h - 50, 22)):
        ln = w - 110 - (rng.integers(40, 200) if i % 5 == 4 else rng.integers(0, 20))
        c.rectangle(55, ly, ln, 4); c.set_source_rgba(*rgba((110, 100, 86), .3)); c.fill()
    c.rectangle(0, 0, w, h); c.set_source_rgba(*rgba((176, 132, 58), .5)); c.set_line_width(2); c.stroke()
    img = to_sprite(s)
    paste(img, tsprite(f"{k + 1}", "headline", 16, (130, 110, 80), 2), w / 2, h - 26)
    return img


def cover(front):
    w, h = PW, PH
    s, c = surface(w, h)
    g = cairo.LinearGradient(0, 0, w, h); g.add_color_stop_rgba(0, *rgba((40, 64, 120))); g.add_color_stop_rgba(1, *rgba((10, 20, 46)))
    c.rectangle(0, 0, w, h); c.set_source(g); c.fill()
    for inset, wd in ((18, 3), (30, 1)):
        c.rectangle(inset, inset, w - 2 * inset, h - 2 * inset); c.set_source_rgba(*rgba(GOLD_C)); c.set_line_width(wd); c.stroke()
    if front:
        c.set_line_width(.8)
        for i in range(48):
            a = i / 48 * 2 * math.pi
            c.set_source_rgba(*rgba(GOLD_C, .22)); c.arc(w / 2 + 40 * math.cos(a), 330 + 40 * math.sin(a), 80, 0, 2 * math.pi); c.stroke()
    img = to_sprite(s)
    if front:
        paste(img, tsprite("AGREEMENT", "display", 46, IVORY_C, 6), w / 2, 112)
        paste(img, tsprite("AND PLAN OF MERGER", "headline", 22, GOLD_C, 6), w / 2, 160)
        paste(img, tsprite("ADOBE  \u00b7  FIGMA", "headline", 26, IVORY_C, 8), w / 2, 330)
        paste(img, tsprite("15 SEP 2022", "headline", 20, GOLD_C, 6), w / 2, 480)
    return img


def band():
    s, c = surface(PW + 60, 96)
    c.rectangle(0, 0, PW + 60, 96); c.set_source_rgba(*rgba((246, 238, 222))); c.fill()
    c.rectangle(6, 6, PW + 48, 84); c.set_source_rgba(*rgba((150, 40, 30))); c.set_line_width(2.5); c.stroke()
    img = to_sprite(s)
    paste(img, tsprite("TERMINATED", "display", 40, (150, 40, 30), 6), img.shape[1] / 2, 40)
    paste(img, tsprite("BY MUTUAL AGREEMENT  \u00b7  17 DEC 2023", "headline", 16, (120, 40, 30), 3), img.shape[1] / 2, 74)
    return img


def stamp(lines):
    w, h = 420, 150
    s, c = surface(w, h)
    for inset, wd in ((6, 6), (16, 2)):
        c.rectangle(inset, inset, w - 2 * inset, h - 2 * inset); c.set_source_rgba(*rgba(AMBER_C)); c.set_line_width(wd); c.stroke()
    img = to_sprite(s)
    paste(img, tsprite(lines[0], "display", 40, AMBER_C, 4), w / 2, 60)
    paste(img, tsprite(lines[1], "headline", 22, AMBER_C, 4), w / 2, 106)
    rng = np.random.default_rng(len(lines[0]))                     # worn ink
    m = (rng.random((h, w)) > .12).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), 1.2)
    img[..., 3] = (img[..., 3] * np.clip(m * 1.2, 0, 1)).astype(np.uint8)
    return img


def seal():
    r = 100
    s, c = surface(2 * r + 20, 2 * r + 20); m = r + 10
    for i in range(28):
        a = i / 28 * 2 * math.pi
        rr = r if i % 2 == 0 else r - 8
        (c.move_to if i == 0 else c.line_to)(m + rr * math.cos(a), m + rr * math.sin(a))
    c.close_path()
    g = cairo.RadialGradient(m - 20, m - 20, 5, m, m, r); g.add_color_stop_rgba(0, *rgba((255, 232, 168))); g.add_color_stop_rgba(1, *rgba((176, 122, 40)))
    c.set_source(g); c.fill()
    c.arc(m, m, r - 22, 0, 2 * math.pi); c.set_source_rgba(*rgba((120, 80, 20))); c.set_line_width(2); c.stroke()
    img = to_sprite(s)
    paste(img, tsprite("CLOSING", "headline", 26, (90, 56, 12), 3), m, m)
    return img


def signature_path(seed, x0, x1, y):
    rng = np.random.default_rng(seed)
    pts = []
    n = 220
    for i in range(n):
        u = i / (n - 1)
        x = x0 + (x1 - x0) * u + 10 * math.sin(u * 31 + seed)
        yy = y - 14 - 22 * math.sin(u * 19 + seed) * math.exp(-((u - .3) / .5) ** 2) - 10 * math.sin(u * 57) * (u < .7)
        pts.append((x, yy))
    return pts


def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["figma37"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    L = tl["lines"]
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    T = dict(paid=w("L1", "paid"), L2=L["L2"]["a"] - .05, agreed=w("L2", "agreed"), bil=w("L2", "billion", end=True),
             L3=L["L3"]["a"] - .05, cond=w("L3", "conditional"), fee=w("L3", "fee"),
             L4=L["L4"]["a"] - .05, concerns=w("L4", "concerns"), called=w("L4", "called"), due=w("L4", "due"),
             L5=L["L5"]["a"] - .05, survived=w("L5", "survived"))
    T["open"] = T["L2"] - .35                      # the cover swings open
    T["fan0"], T["fan1"] = T["L2"] + .1, max(T["bil"] + .2, T["L2"] + 2.2)
    T["rib0"] = T["L3"] + .1                       # the ribbon marker shows
    T["roll0"], T["roll1"] = T["cond"] + .05, T["cond"] + 1.0   # the ribbon rolls into the coin
    T["toA0"], T["toA1"] = T["roll1"], T["fee"] + .2           # the coin goes to Adobe's signature
    T["seal0"] = T["L4"] + .05
    T["back0"], T["back1"] = T["called"] + .15, T["called"] + 1.35     # pages turn back
    T["shut"] = T["back1"] + .05
    T["go"] = max(T["shut"] + .2, T["due"] - .45)
    T["dock"] = T["go"] + 1.05
    T["rew0"], T["rew1"] = 1.75, T["L2"] - .2       # the story rewinds: the coin goes back into the agreement
    T["grow0"], T["grow1"] = T["fan1"] - .5, T["fan1"] + .6

    bg = background()
    CERT = [certificate(k < 10, k + 1) for k in range(20)]
    PAGE = [plain_page(k) for k in range(20)]
    COVF, COVB, BAND, SEAL = cover(True), cover(False), band(), seal()
    REG1 = tsprite("EUROPEAN COMMISSION  \u00b7  UK CMA", "headline", 26, (255, 196, 120), 3)
    REG2 = tsprite("COMPETITION CONCERNS", "headline", 22, (255, 220, 170), 5)
    ST_EC = stamp(("CONCERNS", "EUROPEAN COMMISSION"))
    ST_CMA = stamp(("CONCERNS", "UK CMA"))
    coins = [cv2.imread(str(C.BUILD / "out" / "studio-figma34" / "coin" / f"c{i:02d}.png"), cv2.IMREAD_UNCHANGED) for i in range(25)]
    SIG = {"A": signature_path(3, AX - 120, AX + 120, SIG_Y), "F": signature_path(8, FX - 120, FX + 120, SIG_Y)}
    NAME = {"A": tsprite("ADOBE", "display", 64, IVORY_C, 10), "F": tsprite("FIGMA", "display", 64, IVORY_C, 10)}
    RECEIPT = tsprite("$1B PAID  \u00b7  20 DEC 2023", "headline", 24, GOLD_C, 3)
    ROLE = {"A": tsprite("BUYER", "headline", 18, GOLD_C, 6), "F": tsprite("SELLER", "headline", 18, GOLD_C, 6)}
    # page targets in the open fan: stock pages (10..19) to the right, cash pages (0..9) to the left
    target = {}
    for k in range(20):
        if k < 10:
            target[k] = math.pi - .16 - k * (1.25 / 9)
        else:
            target[k] = .16 + (19 - k) * (1.25 / 9)
    turn_order = sorted(range(20), key=lambda k: -target[k])          # farthest left turns first

    def grow(t):
        return eio(prog(t, T["grow0"], T["grow1"] - T["grow0"])) * (1 - eio(prog(t, T["back0"] - .1, .9)))

    def attempt(t):
        """The two halves try to fold together to close the deal; competition concerns push them back open."""
        if not (T["L4"] <= t < T["called"] + .6):
            return 0.0
        a = .62 * eio(prog(t, T["L4"] + .1, T["concerns"] - .55 - T["L4"]))
        for tp in (T["concerns"] - .45, T["concerns"] + .55):
            a -= .34 * ease_out(prog(t, tp, .22)) * (1 - eio(prog(t, tp + .3, .45)))
        a *= 1 - eio(prog(t, T["called"] - .05, .55))
        return max(0.0, a)

    def phi_of(k, t):
        if t < T["L2"]:
            return 0.0
        i = turn_order.index(k)
        n0 = T["fan0"] + i * (T["fan1"] - T["fan0"] - .6) / 19
        p = eio(prog(t, n0, .6))
        ph = target[k] * p
        j = 19 - i                                                    # turning back: right-most first
        b0 = T["back0"] + j * (T["back1"] - T["back0"] - .4) / 19
        pb = eio(prog(t, b0, .4))
        ph = ph * (1 - pb)
        at = attempt(t)
        if at > 0 and ph > 1e-3:
            ph = ph + (math.pi / 2 - ph) * at
        return ph

    def cover_phi(t):
        if t < T["L2"] - .4:
            return 0.0
        return (math.pi - .06) * eio(prog(t, T["open"], .7)) * (1 - eio(prog(t, T["shut"] - .35, .5)))

    def coin_at(t):
        """(x, y, radius, sprite index)."""
        fx, fy = COIN_SEAT(FX)
        if t < T["rew0"]:                                             # cold open: resting on Figma's signature
            return fx, fy, COIN_R, 12 + int(round(3 * math.sin(t * 2.0)))
        if t < T["rew1"]:                                             # rewind: back into the agreement it came from
            k = eio(prog(t, T["rew0"], T["rew1"] - T["rew0"]))
            bx, by = 540, 905
            return fx + (bx - fx) * k, fy + (by - fy) * k - 180 * math.sin(k * math.pi), COIN_R * (1 - .85 * k ** 1.5), 12 - int(round(8 * math.sin(k * math.pi)))
        if t < T["roll1"]:
            return None
        if t < T["go"]:
            k = eio(prog(t, T["toA0"], T["toA1"] - T["toA0"]))
            sx, sy = SP_X, BK_BOT - 30
            ax, ay = COIN_SEAT(AX)
            x = sx + (ax - sx) * k; y = sy + (ay - sy) * k - 60 * math.sin(k * math.pi)
            return x, y, COIN_R, 12 + int(round(3 * math.sin(t * 1.7)))
        u = prog(t, T["go"], T["dock"] - T["go"])
        k = eio(u)
        ax, ay = COIN_SEAT(AX)
        x = ax + (fx - ax) * k
        y = ay + (fy - ay) * k - 560 * math.sin(k * math.pi)
        r = COIN_R * (1 + 1.55 * math.sin(k * math.pi) ** 1.3)       # it sweeps toward the camera
        b = prog(t, T["dock"], .3); y -= 14 * math.sin(b * math.pi) * (b < 1)
        idx = 12 + int(round(10 * math.sin(k * math.pi * 2) * (u < 1)))
        return x, y, r, idx

    def cam(t):
        if t < T["rew0"]:
            fx, fy = COIN_SEAT(FX)
            k = eio(prog(t, .15, 1.45))
            z = 2.7 + (1 - 2.7) * k
            return z, fx + (540 - fx) * k, fy + (960 - fy) * k
        if T["go"] - .15 <= t:                                       # ride with the payment, then settle on the new picture
            x, y, r, _ = coin_at(min(t, T["dock"]))
            kin = eio(prog(t, T["go"] - .15, .4)); kout = eio(prog(t, T["dock"] + .1, 1.0))
            k = kin * (1 - kout)
            zf, xf, yf = 1.0, 560, 1000
            z = 1 + .3 * k + (zf - 1) * kout
            return z, 540 + (x - 540) * k * .7 + (xf - 540) * kout, 960 + (y - 960) * k * .6 + (yf - 960) * kout
        if False:
            kin, kout = eio(prog(t, T["rib0"], .7)), eio(prog(t, T["toA1"] - .2, .7))
            k = kin * (1 - kout)
            cx = 540 + (430 - 540) * eio(prog(t, T["toA0"], T["toA1"] - T["toA0"]))
            return 1 + .32 * k, 540 + (cx - 540) * k, 960 + (1200 - 960) * k
        drift = .012 * math.sin(t * 2 * math.pi / 7)
        return 1.0 + drift, 540, 960 + 5 * math.sin(t * 2 * math.pi / 9)

    def book_dy(t):
        return 520 * (1 - ease_out(prog(t, .05, 1.15))) if t < 2 else 0.0

    def spx(t):
        return 540 - (PW / 2) * (1 - min(1, cover_phi(t) / 1.2))

    def world(t):
        img = bg.copy()
        sx_ = spx(t); dy_ = book_dy(t); g_ = grow(t)
        # --- signatures: names, gold lines, ink drawn in when the deal is agreed
        s, c = surface()
        for key, x in (("A", AX), ("F", FX)):
            lit = 0.0
            if key == "F":
                lit = (1.0 if t < T["L2"] - .3 else 0.0) + ease_out(prog(t, T["dock"], .5))
            c.set_source_rgba(*rgba(GOLD_C, .7 + .3 * min(1, lit))); c.set_line_width(2 + 2 * min(1, lit))
            c.move_to(x - 150, SIG_Y); c.line_to(x + 150, SIG_Y); c.stroke()
            ink = 1.0 if t < T["L2"] else eio(prog(t, T["agreed"] - .1, .9))
            pts = SIG[key][:max(2, int(len(SIG[key]) * ink))]
            if ink > 0:
                c.set_source_rgba(*rgba((236, 228, 210), .85)); c.set_line_width(2.4)
                c.move_to(*pts[0])
                for p in pts[1:]:
                    c.line_to(*p)
                c.stroke()
        # landing rings on Figma's line
        t_d = None if T["L2"] - .3 <= t < T["dock"] else (T["dock"] if t >= T["dock"] else None)
        if t_d is not None:
            for j in range(4):
                pr = prog(t, t_d + j * .09, 1.0)
                if 0 < pr < 1:
                    c.set_source_rgba(*rgba((255, 214, 120), (1 - pr) ** 1.6 * .9)); c.set_line_width(3.4 - 2.6 * pr)
                    c.save(); c.translate(FX, SIG_Y - 10); c.scale(1, .3); c.arc(0, 0, 80 + 420 * ease_out(pr), 0, 2 * math.pi); c.restore(); c.stroke()
        img = over(img, s)
        rec = 1.0 if t < T["L2"] - .3 else ease_out(prog(t, T["dock"] + .3, .4))
        for key, x in (("A", AX), ("F", FX)):
            paste(img, NAME[key], x, SIG_Y + 46)
            if key == "F" and rec > 0:
                paste(img, ROLE[key], x, SIG_Y + 92, 0, 1, 1 - rec)
                paste(img, RECEIPT, x, SIG_Y + 92, 0, 1, rec)
            else:
                paste(img, ROLE[key], x, SIG_Y + 92)
        # --- the book: back cover, body page, the twenty turning pages, the front cover
        layers = []
        layers.append((-1.0, "body"))
        for k in range(20):
            layers.append((math.sin(phi_of(k, t)), k))
        cp = cover_phi(t)
        layers.append((math.sin(cp) - .001 if cp > 1e-3 else 9.0, "cover"))
        # pages lying on the right (phi near 0) sit under the closed cover; draw by depth
        shadow = surface()
        for depth, key in sorted(layers, key=lambda x: x[0]):
            if key == "body":
                paste_quad(img, PAGE[19], page_quad(0.0, sx=sx_, dy=dy_))
                continue
            if key == "cover":
                ph = cp
                spr = COVF if math.cos(ph) >= 0 else COVB
                q = page_quad(ph, sx=sx_, dy=dy_)
                if abs(math.cos(ph)) > .02:
                    paste_quad(img, spr if math.cos(ph) >= 0 else spr[:, ::-1], q)
                continue
            ph = phi_of(key, t)
            if ph < 1e-3:
                continue                                              # still lying in the closed stack
            c_ = math.cos(ph)
            if abs(c_) < .02:
                continue
            # the page becomes a certificate as it turns: the colour sweeps across from the spine
            m = min(1, max(0, (math.sin(ph) * 1.6 if t < T["back0"] else (ph / target[key]) * 1.2)))
            base = PAGE[key]; cert = CERT[key]
            mix = base.copy()
            cols = int(PW * m)
            if cols > 0:                                              # the sweep starts at the spine side
                if c_ >= 0:
                    mix[:, :cols] = cert[:, :cols]
                else:
                    mix[:, PW - cols:] = cert[:, PW - cols:]
            spr = mix
            paste_quad(img, spr, page_quad(ph, sx=sx_, g=g_))
        # --- the gold ribbon marker (the fee provision) hanging from the spine; it rolls itself up into the coin
        if T["rib0"] <= t < T["roll1"] + .05:
            out = ease_out(prog(t, T["rib0"], .5))
            roll = eio(prog(t, T["roll0"], T["roll1"] - T["roll0"]))
            s2, c2 = surface()
            top = BK_BOT - 30
            full = 250 * out
            bot = top + full * (1 - roll)
            RW = 30
            g = cairo.LinearGradient(SP_X - RW, 0, SP_X + RW, 0)
            g.add_color_stop_rgba(0, *rgba((176, 122, 40))); g.add_color_stop_rgba(.5, *rgba((255, 230, 160))); g.add_color_stop_rgba(1, *rgba((176, 122, 40)))
            c2.new_path(); c2.move_to(SP_X - RW, top); c2.line_to(SP_X + RW, top); c2.line_to(SP_X + RW, bot)
            if roll < .05:
                c2.line_to(SP_X, bot - RW); c2.line_to(SP_X - RW, bot)
            else:
                c2.line_to(SP_X - RW, bot)
            c2.close_path(); c2.set_source(g); c2.fill()
            if roll > 0:                                              # the rolled-up part: a growing disc
                rr = RW + (COIN_R * 1.2 - RW) * roll
                g2 = cairo.RadialGradient(SP_X - rr * .3, bot - rr * .3, 2, SP_X, bot, rr)
                g2.add_color_stop_rgba(0, *rgba((255, 236, 176))); g2.add_color_stop_rgba(1, *rgba((190, 136, 48)))
                c2.arc(SP_X, bot, rr, 0, 2 * math.pi); c2.set_source(g2); c2.fill()
                c2.set_source_rgba(*rgba((140, 96, 30))); c2.set_line_width(2)
                for j in range(int(6 * roll)):
                    c2.arc(SP_X, bot, rr * (j + 1) / 7, 0, 2 * math.pi); c2.stroke()
            img = over(img, s2)
            la = out * (1 - prog(t, T["roll0"], .3))
            if la > .02:
                paste(img, tsprite("\u00a7 TERMINATION FEE", "headline", 26, (100, 64, 14), 2), SP_X, top + 130, -math.pi / 2, 1, la)
        # --- the closing seal and the review stamps
        if T["seal0"] <= t < T["called"] + .8:
            down = ease_out(prog(t, T["seal0"], .8))
            stop = BK_TOP - 55
            sy = (BK_TOP - 420) + (stop - (BK_TOP - 420)) * down
            for tp in (T["concerns"] + .4, T["concerns"] + 1.0):          # it tries to press, twice; the stamps hold it
                sy += 22 * math.sin(min(1, max(0, (t - tp) / .3)) * math.pi)
            sy -= 520 * eio(prog(t, T["called"] + .05, .6))
            paste(img, SEAL, SP_X, sy, 0, .7, 1 - prog(t, T["called"] + .3, .4))
            rg = ease_out(prog(t, T["concerns"] - .5, .3)) * (1 - prog(t, T["called"] - .05, .45))
            for tp in (T["concerns"] - .45, T["concerns"] + .55):        # a pulse each time the halves are pushed back
                rg += .6 * math.exp(-((t - tp - .08) / .12) ** 2)
            if rg > .01:
                s5, c5 = surface()
                gg = cairo.LinearGradient(SP_X - 120, 0, SP_X + 120, 0)
                gg.add_color_stop_rgba(0, *rgba(AMBER_C, 0)); gg.add_color_stop_rgba(.5, *rgba(AMBER_C, .55 * min(1, rg))); gg.add_color_stop_rgba(1, *rgba(AMBER_C, 0))
                c5.rectangle(SP_X - 120, BK_TOP - 40, 240, BK_BOT - BK_TOP + 80); c5.set_source(gg); c5.fill()
                img = over(img, s5)
                la = ease_out(prog(t, T["concerns"] - .3, .3)) * (1 - prog(t, T["called"] - .05, .4))

        # --- the terminated band across the closed cover (the end state, also the opening)
        if t < T["L2"]:
            pe = eio(prog(t, T["rew0"] + .2, .9))
            paste(img, BAND, sx_ + PW / 2 + 380 * pe, (BK_TOP + BK_BOT) / 2 + 40 + dy_ - 260 * pe, -.06 + .9 * pe, 1, (1 - pe ** 3) * ease_out(prog(t, .7, .35)))
        elif t >= T["shut"] + .1:
            ba = ease_out(prog(t, T["shut"] + .1, .25))
            paste(img, BAND, sx_ + PW / 2, (BK_TOP + BK_BOT) / 2 + 40 - 120 * (1 - ba), -.06, 1.25 - .25 * ba, ba)
        return img

    small = np.zeros((H // 4, W // 4, 3), np.uint8)
    cv2.ellipse(small, (FX // 4, (SIG_Y - 40) // 4), (70, 34), 0, 0, 360, (90, 190, 255), -1, cv2.LINE_AA)
    GLOW = cv2.resize(cv2.GaussianBlur(small, (0, 0), 8), (W, H))
    warm = np.zeros((H // 8, W // 8, 3), np.uint8)
    cv2.circle(warm, (FX // 8, (SIG_Y - 80) // 8), 120, (60, 150, 230), -1, cv2.LINE_AA)
    WARM = cv2.resize(cv2.GaussianBlur(warm, (0, 0), 30), (W, H))

    def frame_at(t):
        img = world(t)
        z, cxw, cyw = cam(t)
        if abs(z - 1) > 1e-3 or abs(cyw - 960) > .5 or abs(cxw - 540) > .5:
            M = np.float32([[z, 0, 540 - z * cxw], [0, z, 960 - z * cyw]])
            img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        gl = (1 - prog(t, .2, 1.6)) * .6 if t < T["L2"] else (prog(t, T["dock"], .15) * (1 - .6 * prog(t, T["dock"] + .2, 1.2)))
        if gl > 0:
            M2 = np.float32([[z, 0, 540 - z * cxw], [0, z, 960 - z * cyw]])
            img = cv2.addWeighted(img, 1, cv2.warpAffine(GLOW, M2, (W, H)), .7 * gl, 0)
        wash = math.exp(-max(0, t - T["dock"]) / .5) * (t >= T["dock"]) * .38 + .06 * (t >= T["dock"])
        if wash > .005:
            img = cv2.addWeighted(img, 1, WARM, wash, 0)
        co = coin_at(t)
        if co is not None:
            x, y, r, idx = co
            sx, sy = 540 + z * (x - cxw), 960 + z * (y - cyw)
            sp = coins[max(0, min(24, idx))]
            if T["go"] <= t < T["dock"]:                                 # a soft trail of light behind the sweep
                for j in range(1, 5):
                    xp, yp, rp, _ = coin_at(t - j * .03)
                    paste(img, sp, 540 + z * (xp - cxw), 960 + z * (yp - cyw), 0, (rp * 2 * z) / (sp.shape[0] * .74), .12 * (5 - j) / 4)
            paste(img, sp, sx, sy, 0, (r * 2.0 * z) / (sp.shape[0] * .74))
            if T["toA0"] <= t < T["go"]:                                 # held at Adobe's signature by a gold clasp
                cl = ease_out(prog(t, T["toA1"] - .25, .3)) * (1 - ease_out(prog(t, T["go"] - .25, .25)))
                if cl > .02:
                    s4, c4 = surface()
                    rr = (r * 1.22 + 14) * z
                    for side in (-1, 1):
                        a_mid = math.pi if side < 0 else 0.0
                        for wd, col in ((15, (16, 26, 50)), (10, (236, 196, 110)), (3, (255, 240, 200))):
                            c4.new_path(); c4.set_line_width(wd * z); c4.set_source_rgba(*rgba(col, cl)); c4.arc(sx, sy, rr, a_mid - .8, a_mid + .8); c4.stroke()
                    img = over(img, s4)
        # headline field
        top = img[:640].astype(np.float32)
        strong = min(1, max(0, (z - 1.05) / .4))
        a = (np.clip(1 - (np.arange(640) - 60) / 580, 0, 1) ** (1.4 - .9 * strong) * (.62 + .33 * strong))[:, None, None]
        img[:640] = (top * (1 - a) + np.array((40, 20, 9), np.float32) * a).astype(np.uint8)

        def lab(s_, size, rgb, cx_, cy_, al, role="headline", tr=3):
            if al > .01:
                text(img, s_, role, size, rgb, cx_, cy_, al, anchor="c", tracking=tr, shadow=DARK)
        wide = abs(z - 1) < .05
        if wide and T["L2"] <= t < T["L3"]:
            fa = prog(t, T["bil"] - .1, .4) * (1 - prog(t, T["L3"] - .3, .3))
            lab("20 \u00d7 $1B PROPOSED", 34, GOLD, 540, 1236, fa, tr=2)
        if t < T["L2"]:
            fa = 1.0
            y_ = block(img, "Adobe never bought Figma.", "display", 80, IVORY, 88, 190, fa, width=920)
            text(img, "It still paid $1 billion.", "display", 84, GOLD, 88, y_ - 4, fa, shadow=DARK)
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
            y_ = block(img, "Regulators raised concerns.", "display", 82, IVORY, 88, 200, a_)
            ar = a_ * ease_out(prog(t, T["concerns"] - .3, .3))
            text(img, "European Commission and UK CMA, Nov 2023", "headline", 34, (255, 196, 120), 92, y_ + 10, ar, shadow=DARK)
            text(img, "competition concerns, not a final ruling", "headline", 34, IVORY, 92, y_ + 52, ar, shadow=DARK)
        elif t < T["L5"] - .1:
            a1 = show(t, T["called"] - .05, T["due"] - .4)
            y_ = block(img, "The deal was called off.", "display", 82, IVORY, 88, 200, a1)
            text(img, "mutual termination agreement, 17 Dec 2023", "headline", 34, MUTED, 92, y_ + 12, a1, shadow=DARK)
            a2 = show(t, T["due"] - .4, T["L5"] - .1)
            y_ = block(img, "The fee came due.", "display", 96, GOLD, 84, 200, a2)
            text(img, "$1 billion paid in cash, 20 Dec 2023", "headline", 38, IVORY, 92, y_ + 12, a2, shadow=DARK)
        else:
            a_ = ease_out(prog(t, T["L5"] - .1, .2))
            y_ = block(img, "The deal died.", "display", 66, IVORY, 88, 150, a_)
            a2 = ease_out(prog(t, T["survived"] - .5, .3))
            y_ = block(img, "The payment obligation survived.", "display", 72, GOLD, 84, y_ + 2, a2, width=920)
            ac = ease_out(prog(t, T["survived"] - .1, .3))
            for i, ln in enumerate(wrap(CTA, "headline", 46, 900)):
                text(img, ln, "headline", 46, IVORY, 92, y_ + 14 + i * 56, ac, shadow=DARK)
        return img

    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"v37_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return dict(total=total, T={k: round(v, 2) for k, v in T.items()})

    flips = [T["fan0"] + i * (T["fan1"] - T["fan0"] - .6) / 19 for i in range(0, 20, 2)]
    backs = [T["back0"] + j * (T["back1"] - T["back0"] - .4) / 19 for j in range(0, 20, 2)]
    events = [(0.05, "glow", .5), (.15, "slide", .5), (1.1, "settle", .6), (T["rew0"] + .2, "paper", .6), (T["rew0"], "rewind", .5), (T["rew1"] - .1, "clink", .4),
              (T["open"], "paper", .8), (T["grow0"], "rewind", .35)] + [(x, "paper", .45) for x in flips] + \
             [(T["fan1"], "settle", .5), (T["rib0"], "slide", .4), (T["roll0"], "rewind", .45), (T["roll1"] - .05, "clink", .8),
              (T["toA1"] - .2, "lock", .9), (T["seal0"] + .6, "settle", .5),
              (T["L4"] + .2, "paper", .5), (T["concerns"] - .45, "stamp", .9), (T["concerns"] - .4, "paper", .6), (T["concerns"] + .55, "stamp", .8), (T["concerns"] + .6, "paper", .6),
              (T["called"] + .05, "crack", .3)] + [(x, "paper", .5) for x in backs] + \
             [(T["shut"], "settle", .8), (T["go"] - .2, "lock", .8), (T["go"] + .1, "rewind", .6), (T["dock"], "zero", 1.0), (T["dock"] + .02, "clink", .6)]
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
