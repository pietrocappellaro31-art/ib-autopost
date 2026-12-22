"""Adobe-Figma V7.0 (22 Dec 2026): studio-figma70.mp4. The newspaper world, engraved.

Artistic elevation of V6.0 (same concept, same script, same 17.6 s):
  * the coin rests on engraved stationery (guilloche border, watermark rosette), its reflection turning slowly;
  * the fictional newspaper has thickness, a centre crease and lit paper; its illustration is two engraved buildings
    that fold up off the page (an Art Deco tower with setbacks for Adobe, a domed rotunda with a colonnade for Figma);
  * the proposed $20B is a cantilever bridge: five truss sections unfold from each building (gold for cash, blue for
    stock) toward a centre that only a CLOSING section can join;
  * the clause is a separate slip that slides out from under the contract card with the coin on it;
  * concerns: the CLOSING section is lowered on its cables, stops above the gap, tries twice; the halves cannot join;
  * cancellation: sections fold back in, one by one, into each building; the buildings fold down into the page; the
    paper folds shut; the receipt slides out of the fold and the coin settles onto it, clear of the printed lines.

    python3 build/studio/fig70.py [--stills json]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from dealv2 import wrap
from fig35 import rgba, surface, over, to_sprite, paste, tsprite
from fig60 import stationery, receipt, card, INK, INK_T, GOLD_T

F, E = C.F, C.E
CTA = "Send this to someone who thinks failed deals cost nothing."
GOLD_C, BLUE_C = (196, 146, 52), (46, 86, 168)
COIN_R = 70
BASE = 1330                                  # where the buildings stand on the page
AX0, AX1 = 52, 312                           # Adobe tower footprint
FX0, FX1 = 770, 1030                         # Figma rotunda footprint
DECK = 1040                                  # bridge deck height
GAPC = 541                                   # centre of the gap
NSEG = 4
SEGW = ((GAPC - 22) - AX1) / NSEG            # each truss section's length


def eio(x):
    return ease_io(min(1, max(0, x)))


def blk(img, s, role, size, rgb, x, y, a, width=900, lead=1.16):
    lines = wrap(s, role, size, width)
    for i, ln in enumerate(lines):
        text(img, ln, role, size, rgb, x, y + i * size * lead, a)
    return y + len(lines) * size * lead


def rich_stationery():
    base = stationery()
    s, c = surface()
    c.set_line_width(.7)
    for k in range(3):                                               # guilloche border bands
        for side in (0, 1):
            y0 = 74 if side == 0 else H - 104
            c.move_to(70, y0 + 14)
            for x in range(70, W - 70, 3):
                c.line_to(x, y0 + 14 + 10 * math.sin(x / 13 + k * 2.1) * math.cos(x / 47 + k))
            c.set_source_rgba(*rgba(INK, .22)); c.stroke()
    for i in range(72):                                              # watermark rosette behind the coin
        a = i / 72 * 2 * math.pi
        c.arc(540 + 60 * math.cos(a), 1090 + 60 * math.sin(a), 250, 0, 2 * math.pi)
        c.set_source_rgba(*rgba(INK, .05)); c.stroke()
    return over(base, s)


def newspaper2():
    """The broadsheet with thickness, a crease and a lit surface (BGRA, full frame)."""
    s, c = surface()
    x0, y0, x1, y1 = 46, 64, 1034, 1856
    for k in range(5, 0, -1):                                        # stacked sheet edges: material thickness
        c.rectangle(x0 + k * 2, y0 + k * 3, x1 - x0, y1 - y0); c.set_source_rgba(*rgba((210, 200, 180), 1)); c.fill()
    c.set_source_rgba(0, 0, 0, .25); c.rectangle(x0 + 16, y0 + 24, x1 - x0, y1 - y0); c.fill()
    g = cairo.LinearGradient(x0, y0, x1, y1); g.add_color_stop_rgba(0, *rgba((252, 249, 241))); g.add_color_stop_rgba(1, *rgba((232, 224, 206)))
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(g); c.fill()
    g2 = cairo.LinearGradient(0, 930, 0, 990)                         # the horizontal fold crease
    g2.add_color_stop_rgba(0, 0, 0, 0, 0); g2.add_color_stop_rgba(.5, 0, 0, 0, .09); g2.add_color_stop_rgba(.52, 1, 1, 1, .25); g2.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.rectangle(x0, 930, x1 - x0, 60); c.set_source(g2); c.fill()
    for y in (232, 246):
        c.move_to(x0 + 40, y); c.line_to(x1 - 40, y); c.set_source_rgba(*rgba(INK, .85)); c.set_line_width(2.2 if y == 232 else .8); c.stroke()
    c.move_to(x0 + 40, BASE + 2); c.line_to(x1 - 40, BASE + 2); c.set_source_rgba(*rgba(INK, .6)); c.set_line_width(1.6); c.stroke()
    c.set_line_width(.7)
    for i in range(0, 960, 7):                                        # engraved ground: a hatched street
        c.move_to(x0 + 40 + i, BASE + 8); c.line_to(x0 + 46 + i, BASE + 40); c.set_source_rgba(*rgba(INK, .22)); c.stroke()
    rng = np.random.default_rng(4)
    for col in range(3):                                              # a short band of body text only
        cx0 = x0 + 54 + col * 315
        for k, y in enumerate(range(1690, 1810, 17)):
            ln = 280 - (rng.integers(30, 160) if k % 5 == 4 else 0)
            c.rectangle(cx0, y, ln, 5); c.set_source_rgba(*rgba(INK, .26)); c.fill()
    img = to_sprite(s)
    paste(img, tsprite("THE INTERVIEW GAZETTE", "display", 58, INK, 8), 540, 160)
    paste(img, tsprite("AN EDITORIAL ILLUSTRATION  \u00b7  15 SEPTEMBER 2022", "headline", 18, INK, 5), 540, 214)
    paste(img, tsprite("ILLUSTRATION, NOT A REAL FRONT PAGE", "headline", 16, INK, 4), 300, 1660)
    return img


def hatch(c, x0, y0, x1, y1, step, a, ang=.35):
    c.save(); c.rectangle(x0, y0, x1 - x0, y1 - y0); c.clip()
    c.set_line_width(.8); c.set_source_rgba(*rgba(INK, a))
    for x in np.arange(x0 - (y1 - y0), x1, step):
        c.move_to(x, y1); c.line_to(x + (y1 - y0) * ang, y0); c.stroke()
    c.restore()


def adobe_tower():
    """An engraved Art Deco tower with setbacks, fluting, a lit front face and a shaded side face (BGRA)."""
    w, h = AX1 - AX0, 790
    s, c = surface(w + 10, h)
    tiers = [(0, 250, 0), (250, 470, 26), (470, 620, 54), (620, 700, 84)]   # (from-bottom y0, y1, inset)
    side = .3
    for y0, y1, ins in tiers:
        L, R = ins, w - ins
        fw = (R - L) * (1 - side)
        top, bot = h - y1, h - y0
        g = cairo.LinearGradient(L, 0, L + fw, 0); g.add_color_stop_rgba(0, *rgba((250, 246, 236))); g.add_color_stop_rgba(1, *rgba((236, 228, 210)))
        c.rectangle(L, top, fw, bot - top); c.set_source(g); c.fill()
        c.rectangle(L + fw, top, (R - L) - fw, bot - top); c.set_source_rgba(*rgba((198, 188, 168))); c.fill()
        hatch(c, L + fw, top, R, bot, 5, .35)
        c.set_line_width(.9)
        for x in np.arange(L + 10, L + fw - 6, 15):                    # fluted pilasters with slit windows
            c.move_to(x, top + 8); c.line_to(x, bot - 6); c.set_source_rgba(*rgba(INK, .45)); c.stroke()
            for y in np.arange(top + 14, bot - 20, 22):
                lit = (int(x) * 7 + int(y) * 3) % 23 == 0
                c.rectangle(x + 3, y, 7, 12); c.set_source_rgba(*rgba((210, 160, 60) if lit else INK, .85 if lit else .55)); c.fill()
        c.rectangle(L, top, R - L, bot - top); c.set_source_rgba(*rgba(INK, .9)); c.set_line_width(1.8); c.stroke()
        c.rectangle(L - 4, top - 6, R - L + 8, 8); c.set_source_rgba(*rgba((240, 232, 214))); c.fill_preserve()   # cornice
        c.set_source_rgba(*rgba(INK, .9)); c.set_line_width(1.2); c.stroke()
    cx = w * .5
    c.move_to(cx - 26, h - 700); c.line_to(cx, h - 790 + 6); c.line_to(cx + 26, h - 700); c.close_path()  # spire
    g = cairo.LinearGradient(cx - 26, 0, cx + 26, 0); g.add_color_stop_rgba(0, *rgba((240, 200, 110))); g.add_color_stop_rgba(1, *rgba((160, 110, 30)))
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*rgba(INK)); c.set_line_width(1.2); c.stroke()
    c.new_path(); c.arc(w * .35, h - 46, 32, math.pi, 0); c.line_to(w * .35 + 32, h); c.line_to(w * .35 - 32, h); c.close_path()   # entrance
    c.set_source_rgba(*rgba((60, 44, 20))); c.fill_preserve(); c.set_source_rgba(*rgba(GOLD_C)); c.set_line_width(2); c.stroke()
    c.rectangle(0, h - 236, w * .7, 34); c.set_source_rgba(*rgba((246, 240, 226))); c.fill_preserve()
    c.set_source_rgba(*rgba(INK)); c.set_line_width(1.2); c.stroke()
    img = to_sprite(s)
    paste(img, tsprite("ADOBE", "display", 30, INK, 10), w * .35, h - 218)
    return img


def figma_rotunda():
    """An engraved domed rotunda with a colonnade on a stepped podium (BGRA)."""
    w, h = FX1 - FX0, 600
    s, c = surface(w, h)
    cx = w / 2
    for k, (ww, hh) in enumerate(((w, 22), (w - 24, 20), (w - 48, 18))):     # podium steps
        y = h - 22 * (k + 1)
        c.rectangle(cx - ww / 2, y, ww, hh); c.set_source_rgba(*rgba((240, 232, 214))); c.fill_preserve()
        c.set_source_rgba(*rgba(INK, .9)); c.set_line_width(1.2); c.stroke()
    top_col, bot_col = h - 66 - 230, h - 66
    c.rectangle(cx - (w - 60) / 2, top_col, w - 60, 230); c.set_source_rgba(*rgba((120, 106, 84))); c.fill()   # shaded cella
    n = 8
    for i in range(n):                                                # columns, shaded as cylinders
        x = cx - (w - 70) / 2 + i * (w - 70) / (n - 1)
        g = cairo.LinearGradient(x - 11, 0, x + 11, 0)
        g.add_color_stop_rgba(0, *rgba((214, 204, 184))); g.add_color_stop_rgba(.4, *rgba((252, 248, 238))); g.add_color_stop_rgba(1, *rgba((190, 178, 156)))
        c.rectangle(x - 11, top_col, 22, 230); c.set_source(g); c.fill()
        c.set_line_width(.6)
        for d in (-6, 0, 6):
            c.move_to(x + d, top_col + 4); c.line_to(x + d, bot_col - 4); c.set_source_rgba(*rgba(INK, .35)); c.stroke()
        c.rectangle(x - 14, top_col, 28, 8); c.rectangle(x - 14, bot_col - 8, 28, 8); c.set_source_rgba(*rgba((236, 228, 210))); c.fill()
    ent_y = top_col - 52                                              # entablature with the name
    c.rectangle(cx - (w - 40) / 2, ent_y, w - 40, 52); c.set_source_rgba(*rgba((246, 240, 226))); c.fill_preserve()
    c.set_source_rgba(*rgba(INK, .9)); c.set_line_width(1.4); c.stroke()
    drum_y = ent_y - 70                                               # drum with arched windows
    g = cairo.LinearGradient(cx - 100, 0, cx + 100, 0); g.add_color_stop_rgba(0, *rgba((232, 222, 202))); g.add_color_stop_rgba(.4, *rgba((250, 246, 236))); g.add_color_stop_rgba(1, *rgba((196, 184, 160)))
    c.rectangle(cx - 100, drum_y, 200, 70); c.set_source(g); c.fill_preserve(); c.set_source_rgba(*rgba(INK, .9)); c.stroke()
    for i in range(5):
        x = cx - 80 + i * 40
        c.new_path(); c.arc(x, drum_y + 26, 9, math.pi, 0); c.line_to(x + 9, drum_y + 58); c.line_to(x - 9, drum_y + 58); c.close_path()
        c.set_source_rgba(*rgba(INK, .7)); c.fill()
    c.new_path(); c.arc(cx, drum_y, 100, math.pi, 2 * math.pi); c.close_path()                # dome
    g = cairo.RadialGradient(cx - 40, drum_y - 60, 10, cx, drum_y, 110)
    g.add_color_stop_rgba(0, *rgba((252, 248, 240))); g.add_color_stop_rgba(1, *rgba((186, 172, 146)))
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*rgba(INK, .9)); c.set_line_width(1.6); c.stroke()
    c.set_line_width(.8)
    for k in range(-4, 5):                                            # dome ribs
        c.save(); c.translate(cx, drum_y); c.scale(max(.05, abs(k) / 4.6), 1)
        c.arc(0, 0, 100, math.pi, 2 * math.pi); c.restore(); c.set_source_rgba(*rgba(INK, .35)); c.stroke()
    hatch(c, cx + 10, drum_y - 100, cx + 100, drum_y, 6, .2, ang=-.2)
    c.rectangle(cx - 12, drum_y - 138, 24, 40); c.set_source_rgba(*rgba((246, 240, 226))); c.fill_preserve()   # lantern
    c.set_source_rgba(*rgba(INK)); c.stroke()
    c.move_to(cx - 8, drum_y - 138); c.line_to(cx, drum_y - 162); c.line_to(cx + 8, drum_y - 138); c.close_path()
    c.set_source_rgba(*rgba((200, 150, 60))); c.fill()
    img = to_sprite(s)
    paste(img, tsprite("FIGMA", "display", 30, INK, 10), cx, ent_y + 27)
    return img


def contract():
    """The merger agreement card (illustrative): engraved lines only; the fee clause lives on its own slip."""
    w, h = 860, 740
    s, c = surface(w, h)
    c.set_source_rgba(0, 0, 0, .25); c.rectangle(10, 16, w - 20, h - 20); c.fill()
    g = cairo.LinearGradient(0, 0, w, h); g.add_color_stop_rgba(0, *rgba((253, 250, 242))); g.add_color_stop_rgba(1, *rgba((236, 228, 210)))
    c.rectangle(0, 0, w - 20, h - 20); c.set_source(g); c.fill()
    for inset, wd in ((18, 1.6), (28, .7)):
        c.rectangle(inset, inset, w - 20 - 2 * inset, h - 20 - 2 * inset); c.set_source_rgba(*rgba(INK, .6)); c.set_line_width(wd); c.stroke()
    rng = np.random.default_rng(9)
    for k, y in enumerate(range(150, 640, 24)):
        c.rectangle(64, y, w - 170 - (rng.integers(20, 240) if k % 4 == 3 else 0), 5); c.set_source_rgba(*rgba(INK, .28)); c.fill()
    img = to_sprite(s)
    paste(img, tsprite("MERGER AGREEMENT  \u00b7  ILLUSTRATION", "headline", 22, INK, 4), (w - 20) / 2, 82)
    return img


def slip():
    """The separate clause slip that slides out from under the contract (BGRA)."""
    w, h = 580, 250
    s, c = surface(w, h)
    c.set_source_rgba(0, 0, 0, .22); c.rectangle(8, 12, w - 16, h - 16); c.fill()
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgba(0, *rgba((242, 206, 128))); g.add_color_stop_rgba(1, *rgba((186, 134, 50)))
    c.rectangle(0, 0, w - 16, h - 16); c.set_source(g); c.fill()
    c.rectangle(10, 10, w - 36, h - 36); c.set_source_rgba(*rgba((110, 72, 16), .8)); c.set_line_width(1.4); c.stroke()
    c.arc(w - 110, (h - 16) / 2, 76, 0, 2 * math.pi); c.set_source_rgba(*rgba((120, 82, 20), .55)); c.fill()
    img = to_sprite(s)
    paste(img, tsprite("\u00a7 TERMINATION FEE", "display", 30, (62, 38, 6), 1), 170, 74)
    paste(img, tsprite("$1 billion", "display", 34, (62, 38, 6), 0), 150, 124)
    paste(img, tsprite("conditional  \u00b7  separate", "headline", 20, (62, 38, 6), 2), 160, 170)
    return img


def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["figma70"]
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
    T["news"] = 1.5
    T["pop0"], T["pop1"] = 1.85, 3.2
    T["br0"], T["br1"] = 3.0, T["bil"] + .1
    T["s3a"], T["s3b"] = T["L3"] - .15, T["L4"] - .1
    T["fold0"] = T["called"] + .02
    T["page0"], T["page1"] = T["called"] + .8, T["died"] + .05
    T["rec"] = T["died"] - .15
    T["drop0"], T["dock"] = T["died"] + .4, T["survived"] - .15

    PAPER = rich_stationery()
    NEWS = newspaper2()
    TA, TF = adobe_tower(), figma_rotunda()
    CARD = contract()
    SLIP = slip()
    REC = receipt()
    coins = [cv2.imread(str(C.BUILD / "out" / "studio-figma34" / "coin" / f"c{i:02d}.png"), cv2.IMREAD_UNCHANGED) for i in range(25)]

    def fold_up(img, spr, x0, base, k):
        """A pop-up folding up off the page around its base crease: foreshortened, darker while low, with a cast shadow."""
        if k <= .01:
            return
        h, wdt = spr.shape[:2]
        ang = (1 - k) * math.pi / 2
        sh = max(2, int(h * math.cos(ang)))
        s2 = cv2.resize(spr, (wdt, sh))
        shade = .62 + .38 * k
        s2 = s2.copy(); s2[..., :3] = (s2[..., :3].astype(np.float32) * shade).astype(np.uint8)
        sd = np.zeros((90, wdt + 120, 4), np.uint8)                       # a soft contact shadow, cast to the right
        pts = np.array([[20, 10], [wdt + 10, 10], [wdt + 100, 40 + int(30 * k)], [110, 40 + int(30 * k)]], np.int32)
        cv2.fillPoly(sd, [pts], (20, 20, 20, int(70 * k)))
        sd = cv2.GaussianBlur(sd, (0, 0), 10)
        paste(img, sd, x0 + wdt / 2 + 50, base + 30)
        paste(img, s2, x0 + wdt / 2, base - sh / 2)

    def seg_angle(i, side, t):
        """Unfold angle of truss section i (0 nearest the building): 0 = deployed, pi/2 = folded against the building."""
        span = T["br1"] - T["br0"]
        k = eio(prog(t, T["br0"] + i * span * .17, span * .3))
        back = eio(prog(t, T["fold0"] + (NSEG - 1 - i) * .1, .3))           # folding back: outermost first
        return (1 - k * (1 - back)) * math.pi / 2

    def draw_bridge(c, t):
        for side in (-1, 1):
            x = AX1 if side < 0 else FX0
            y = DECK
            d = 1 if side < 0 else -1
            ink = GOLD_C if side < 0 else BLUE_C
            ox, oy = x, y
            for i in range(NSEG):
                a = seg_angle(i, side, t)
                if a >= math.pi / 2 - .01:
                    break
                ex = ox + d * SEGW * math.cos(a); ey = oy - SEGW * math.sin(a)
                th = 42
                nx, ny = math.sin(a) * d, math.cos(a)                    # the section's thickness direction
                p = [(ox, oy), (ex, ey), (ex + nx * th * d * d, ey + ny * th), (ox + nx * th, oy + ny * th)]
                c.new_path(); c.move_to(*p[0])
                for q in p[1:]:
                    c.line_to(*q)
                c.close_path(); c.set_source_rgba(*rgba(ink, .92)); c.fill_preserve()
                c.set_source_rgba(*rgba(INK, .85)); c.set_line_width(1.3); c.stroke()
                c.set_line_width(1)                                       # truss diagonals
                c.move_to(*p[0]); c.line_to(*p[2]); c.move_to(*p[1]); c.line_to(*p[3])
                c.set_source_rgba(1, 1, 1, .45); c.stroke()
                ox, oy = ex, ey
            # stay cables from the building's shoulder to the deck
            top = (AX0 + 230, BASE - 640) if side < 0 else (FX0 + 70, BASE - 470)
            c.set_line_width(.9); c.set_source_rgba(*rgba(INK, .5))
            dep = sum(1 for i in range(NSEG) if seg_angle(i, side, t) < .2)
            for i in range(dep):
                c.move_to(*top); c.line_to(x + d * SEGW * (i + 1), DECK); c.stroke()

    def closing_y(t):
        """The CLOSING section, lowered on cables toward the gap: it stops above it and cannot seat."""
        y = DECK - 360 + 300 * ease_out(prog(t, T["L4"] + .15, .9))
        for tp in (T["concerns"] - .3, T["concerns"] + .5):
            p = min(1, max(0, (t - tp) / .5))
            y += 26 * math.sin(p * math.pi)
        y -= 520 * eio(prog(t, T["fold0"] - .02, .45))
        return y

    def world(t):
        img = PAPER.copy()
        paste(img, NEWS, 540, 960)
        bk = eio(prog(t, T["pop0"], T["pop1"] - T["pop0"]))
        bdown = eio(prog(t, T["fold0"] + .55, .4))
        fold_up(img, TA, AX0, BASE, bk * (1 - bdown))
        fold_up(img, TF, FX0, BASE, eio(prog(t, T["pop0"] + .2, T["pop1"] - T["pop0"])) * (1 - bdown))
        s, c = surface()
        draw_bridge(c, t)
        if T["L4"] <= t < T["fold0"] + .5:
            y = closing_y(t)
            c.set_line_width(1.2); c.set_source_rgba(*rgba(INK, .6))
            for dx in (-14, 14):
                c.move_to(GAPC + dx, 0); c.line_to(GAPC + dx, y)
                c.stroke()
            c.rectangle(GAPC - 26, y, 52, 30); c.set_source_rgba(*rgba((158, 62, 30), .95)); c.fill_preserve()
            c.set_source_rgba(*rgba(INK)); c.set_line_width(1.3); c.stroke()
        img = over(img, s)
        ba = ease_out(prog(t, T["bil"] - .25, .35)) * (1 - prog(t, T["fold0"], .25))
        if ba > .01:
            text(img, "$20 BILLION PROPOSED", "display", 52, INK_T, 540, 1374, ba, anchor="c", tracking=3)
            text(img, "half cash  \u00b7  half stock", "headline", 36, (120, 80, 16), 540, 1440, ba, anchor="c", tracking=2)
        if T["L4"] + .5 <= t < T["fold0"]:
            la = ease_out(prog(t, T["L4"] + .6, .3))
            text(img, "CLOSING", "headline", 26, (150, 60, 30), GAPC, closing_y(t) - 40, la, anchor="c", tracking=6)
        if t < T["L4"]:
            text(img, "Adobe offers about", "display", fit("Adobe offers about", "display", 92, 920), INK_T, 92, 284, 1)
            text(img, "$20 billion for Figma", "display", fit("$20 billion for Figma", "display", 92, 920), INK_T, 92, 392, 1)
        return img

    def fold_page(pw, t):
        f = eio(prog(t, T["page0"], T["page1"] - T["page0"]))
        out = PAPER.copy()
        left, right = pw[:, :540].copy(), pw[:, 540:].copy()
        slide = eio(prog(t, T["page1"] - .3, .5))
        dx = int(-1000 * slide)
        def put(dst, src, x):
            x0 = max(0, x); x1 = min(W, x + src.shape[1])
            if x1 > x0:
                dst[:, x0:x1] = src[:, x0 - x:x1 - x]
        put(out, left, dx)
        ang = f * math.pi
        wv = int(540 * abs(math.cos(ang)))
        if wv > 2:
            if ang < math.pi / 2:
                r2 = cv2.resize(right, (wv, H)); r2 = (r2.astype(np.float32) * (1 - .35 * f)).astype(np.uint8)
                put(out, r2, 540 + dx)
            else:
                back = np.empty((H, wv, 3), np.float32)
                back[:] = np.array((222, 236, 244), np.float32) * np.linspace(.86, 1.0, wv, dtype=np.float32)[None, :, None]
                back[:64] = PAPER[:64, :wv]; back[1856:] = PAPER[1856:, :wv]
                put(out, back.astype(np.uint8), 540 - wv + dx)
        return out

    def coin_state(t):
        if t < T["news"]:
            k = min(1, t / .32)
            b = prog(t, .32, .3)
            r = COIN_R * 3.5 * (1 + .35 * (1 - k) ** 2 + .025 * math.sin(b * math.pi) * (b < 1)) * (1 - .05 * prog(t, .6, .8))
            return 540, 1090, r, 12 + int(round(5 * (1 - k) + 3 * math.sin(t * 2.4))), .35 + .65 * k
        if t < T["s3a"]:
            return None
        if t < T["s3b"]:                                              # riding on the slip
            sx, sy = slip_pos(t)
            return sx + 165, sy, COIN_R * .95, 12 + int(round(3 * math.sin(t * 1.6))), 1.0
        if t < T["drop0"]:
            return 760, 1590, COIN_R * 1.0, 12 + int(round(2 * math.sin(t * 1.3))), 1.0
        u = prog(t, T["drop0"], T["dock"] - T["drop0"]); k = eio(u)
        x = 760 + (540 - 760) * k
        y = 1590 + (900 - 1590) * k - 240 * math.sin(k * math.pi)
        r = COIN_R * (1.05 + .55 * math.sin(k * math.pi)) + (COIN_R * 1.35 - COIN_R * 1.05) * k
        b = prog(t, T["dock"], .3); y -= 12 * math.sin(b * math.pi) * (b < 1)
        return x, y, r, 12 + int(round(8 * math.sin(k * 2 * math.pi) * (u < 1))), 1.0

    def slip_pos(t):
        out_ = eio(prog(t, T["cond"] - .15, .8))                       # it slides out from under the card
        return 470 + 110 * out_, 1100 + 380 * out_

    def draw_coin(img, t, squash=0.0):
        cs = coin_state(t)
        if cs is None:
            return
        x, y, r, idx, sh = cs
        sd = np.zeros((int(r * .5) + 6, int(r * 2.3) + 6, 4), np.uint8)
        cv2.ellipse(sd, (sd.shape[1] // 2, sd.shape[0] // 2), (int(r * 1.0), int(r * .2)), 0, 0, 360, (10, 10, 10, 120), -1, cv2.LINE_AA)
        sd = cv2.GaussianBlur(sd, (0, 0), 5)
        paste(img, sd, x + r * .14, y + r * .93, 0, 1, sh)
        sp = coins[max(0, min(24, idx))]
        paste(img, sp, x, y, 0, (r * 2) / (sp.shape[0] * .74), 1.0)

    def strip(img, y0, y1, a):
        if a <= .01:
            return
        sh = img[y0 + 10:y1 + 14, 40:W - 30].astype(np.float32) * (1 - .22 * a)
        img[y0 + 10:y1 + 14, 40:W - 30] = sh.astype(np.uint8)
        reg = img[y0:y1, 30:W - 40].astype(np.float32)
        img[y0:y1, 30:W - 40] = (reg * (1 - a) + PAPER[y0:y1, 30:W - 40].astype(np.float32) * a).astype(np.uint8)

    def frame_at(t):
        if t < T["news"] + .35:                                       # 1: the coin on stationery; the paper lands
            img = PAPER.copy()
            draw_coin(img, min(t, T["news"] - .01))
            if t >= T["news"]:
                k = ease_out(prog(t, T["news"], .35))
                pw = world(t)
                yy = int(-H + H * k)
                seg = pw[max(0, -yy):, :]
                img[max(0, yy):max(0, yy) + seg.shape[0]] = seg[:H - max(0, yy)]
        elif t < T["s3a"] or T["s3b"] <= t < T["rec"] + .6:           # 2, 4, 5: the newspaper world
            pw = world(t)
            if T["L4"] - .15 <= t < T["fold0"] + .6:                  # a lower, closer look at the gap
                k = eio(prog(t, T["L4"] - .15, .6)) * (1 - eio(prog(t, T["fold0"] + .1, .5)))
                z, cy = 1 + .28 * k, 960 + (1120 - 960) * k
                M = np.float32([[z, 0, 540 - z * 540], [0, z, 960 - z * cy]])
                pw = cv2.warpAffine(pw, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            img = fold_page(pw, t) if t >= T["page0"] else pw
            if t >= T["s3b"]:
                draw_coin(img, t)
            if t >= T["rec"]:                                         # the receipt slides out of the folded paper
                k = ease_out(prog(t, T["rec"], .6))
                sq = .012 * math.exp(-max(0, t - T["dock"]) / .12) * (t >= T["dock"])
                rr = cv2.resize(REC, (REC.shape[1], int(REC.shape[0] * (1 - sq))))
                paste(img, rr, 540 - 560 * (1 - k), 1180)
                draw_coin(img, t)
        elif t < T["s3b"]:                                            # 3: the contract and its separate clause
            img = PAPER.copy()
            k_in = ease_out(prog(t, T["s3a"], .4))
            tilt = .08 * (1 - k_in)
            sx, sy = slip_pos(t)
            if t >= T["cond"] - .2:                                   # the slip, from under the card
                paste(img, SLIP, sx, sy + 640 * (1 - k_in), -.03 * eio(prog(t, T["cond"] - .15, .7)))
                draw_coin(img, t)
            paste(img, CARD, 540, 900 + 640 * (1 - k_in), tilt)
            dolly = 1 + .07 * eio(prog(t, T["s3a"] + .3, T["s3b"] - T["s3a"] - .3))
            if dolly > 1.001:
                M = np.float32([[dolly, 0, 620 - dolly * 620], [0, dolly, 1180 - dolly * 1180]])
                img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        else:
            img = PAPER.copy()
            paste(img, REC, 540, 1180)
            draw_coin(img, t)
        # captions
        if t < T["news"] + .35:
            a_ = 1 - prog(t, T["news"], .2)
            y_ = blk(img, "Adobe never bought Figma.", "display", 84, INK_T, 88, 150, a_, width=920)
            text(img, "It still paid $1 billion.", "display", 88, GOLD_T, 88, y_ - 4, a_)
        elif T["s3a"] <= t < T["s3b"]:
            a_ = ease_out(prog(t, T["s3a"] + .1, .25)) * (1 - prog(t, T["s3b"] - .2, .2))
            y_ = blk(img, "The contract included a conditional", "display", 64, INK_T, 88, 150, a_)
            text(img, "$1 billion termination fee.", "display", fit("$1 billion termination fee.", "display", 80, 900), GOLD_T, 88, y_ - 6, a_)
            text(img, "Separate from the $20B. Not yet paid.", "headline", 38, INK_T, 92, y_ + 92, a_ * ease_out(prog(t, T["cond"], .3)))
        elif T["L4"] <= t < T["fold0"] - .05:
            a_ = ease_out(prog(t, T["L4"] + .05, .25)) * (1 - prog(t, T["fold0"] - .2, .15))
            strip(img, 110, 560, a_)
            y_ = blk(img, "EU and UK regulators raised", "display", 60, INK_T, 88, 150, a_, width=960)
            y_ = blk(img, "competition concerns.", "display", 60, INK_T, 88, y_, a_, width=960)
            text(img, "Nov 2023. Not a final prohibition.", "headline", 42, (150, 60, 30), 92, y_ + 8, a_ * ease_out(prog(t, T["concerns"] - .3, .3)))
        elif T["fold0"] - .05 <= t < T["L5"] - .1:
            a_ = ease_out(prog(t, T["fold0"] - .05, .2)) * (1 - prog(t, T["L5"] - .3, .2))
            strip(img, 110, 430, a_)
            y_ = blk(img, "The deal was called off.", "display", 80, INK_T, 88, 150, a_)
            text(img, "Mutual termination, 17 Dec 2023", "headline", 42, INK_T, 92, y_ + 6, a_)
        elif t >= T["L5"] - .1:
            a_ = ease_out(prog(t, T["L5"] - .1, .2))
            if t < T["page1"] + .3:
                strip(img, 110, 300, a_ * (1 - prog(t, T["page1"], .3)))
            y_ = blk(img, "The deal died.", "display", 78, INK_T, 88, 130, a_)
            a2 = ease_out(prog(t, T["survived"] - .5, .3))
            y_ = blk(img, "The payment obligation survived.", "display", 80, GOLD_T, 84, y_ + 2, a2, width=930)
            ac = ease_out(prog(t, T["survived"] + .25, .3))
            for i, ln in enumerate(wrap(CTA, "headline", 46, 900)):
                text(img, ln, "headline", 46, INK_T, 92, y_ + 10 + i * 54, ac)
        return img

    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"v70_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return dict(total=total, T={k: round(v, 2) for k, v in T.items()})

    span = T["br1"] - T["br0"]
    unfolds = [T["br0"] + i * span * .17 + span * .15 for i in range(NSEG)]
    events = [(0.0, "slide", .35), (.32, "zero", .85), (T["news"], "paper", .9), (T["pop0"] + .2, "paper", .75), (T["pop0"] + .5, "paper", .6)] + \
             [(x, "lock", .4) for x in unfolds] + [(T["bil"] + .1, "settle", .5),
              (T["s3a"], "slide", .4), (T["cond"] - .1, "paper", .7), (T["cond"] + .45, "clink", .6),
              (T["L4"] + .2, "rewind", .35), (T["concerns"] - .3, "stamp", .5), (T["concerns"] + .5, "stamp", .45),
              (T["fold0"], "crack", .35)] + [(T["fold0"] + k * .1, "lock", .35) for k in range(NSEG)] + \
             [(T["fold0"] + .55, "paper", .8), (T["page0"], "paper", 1.0), (T["page1"] - .2, "slide", .5),
              (T["rec"], "paper", .6), (T["drop0"], "rewind", .4), (T["dock"], "zero", 1.0), (T["dock"] + .02, "clink", .7)]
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


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills")
    a = ap.parse_args()
    print(json.dumps(render(json.loads(a.stills) if a.stills else None), indent=1, default=str))
