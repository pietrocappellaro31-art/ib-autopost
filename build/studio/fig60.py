"""Adobe-Figma V6.0 (22 Dec 2026): studio-figma60.mp4. The newspaper that becomes a paper world.

Seven compositions on warm ivory stationery, all paper:
  1 macro: the $1B coin drops onto engraved stationery (the hook).
  2 a fictional financial newspaper (an editorial illustration, not a historical page) lands over it; its engraved
    illustration pops up off the page: Adobe's tower and Figma's building, then a paper bridge of ten panels unfolds
    between them, five gold-inked (cash) and five blue-inked (stock): the proposed $20B. The centre panel, CLOSING, waits.
  3 macro: a contract card's flap opens; under it, embossed in gold foil, the separate conditional $1B fee: the coin.
  4 closer on the bridge: the CLOSING panel tries to stand up, twice, and stops part way. The structure cannot finish.
  5 the reversal: the bridge panels fold back flat from the middle out, the buildings fold down into the page, and the
    page folds shut and slides away. The coin, set aside in the foreground, is untouched.
  6 an illustrated receipt slides in; the coin drops onto it: paid to Figma, $1 billion in cash, 20 December 2023.
  7 the conclusion over the receipt.
Script and duration as V3.9.

    python3 build/studio/fig60.py [--stills json]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from dealv2 import wrap
from fig35 import rgba, surface, over, to_sprite, paste, tsprite

F, E = C.F, C.E
CTA = "Send this to someone who thinks failed deals cost nothing."
INK = (22, 34, 66)                 # midnight-blue ink (RGB)
GOLD_C, BLUE_C, IVORY_C = (200, 150, 60), (50, 90, 170), (246, 240, 226)
INK_T, GOLD_T = (22, 34, 66), (176, 122, 30)       # text colours on paper
COIN_R = 70
BASE = 1290                        # the page's horizon line (where pop-ups stand)
BR_TOP = 1010                      # bridge deck height
TOWER_A = (130, 320)               # Adobe tower x-range
TOWER_F = (760, 950)               # Figma building x-range
NPAN = 11
PAN_X0, PAN_X1 = 318, 762


def eio(x):
    return ease_io(min(1, max(0, x)))


def blk(img, s, role, size, rgb, x, y, a, width=900, lead=1.16):
    lines = wrap(s, role, size, width)
    for i, ln in enumerate(lines):
        text(img, ln, role, size, rgb, x, y + i * size * lead, a)
    return y + len(lines) * size * lead


def stationery():
    """Warm ivory paper with fibres, an engraved border and soft directional light."""
    rng = np.random.default_rng(11)
    base = np.empty((H, W, 3), np.float32); base[:] = (214, 232, 242)               # BGR ivory
    fib = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.2) * 5
    streak = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), sigmaX=9, sigmaY=1) * 4
    base += (fib + streak)[..., None]
    Y, X = np.mgrid[0:H, 0:W]
    light = 1.04 - .16 * np.clip(((X - 300) / 1100) ** 2 + ((Y - 400) / 1700) ** 2, 0, 1.5)
    base = np.clip(base * light[..., None], 0, 255).astype(np.uint8)
    s, c = surface()
    for inset, wd in ((34, 2), (46, .8)):
        c.rectangle(inset, inset, W - 2 * inset, H - 2 * inset); c.set_source_rgba(*rgba(INK, .35)); c.set_line_width(wd); c.stroke()
    c.set_line_width(.6)
    for i in range(0, W, 7):                                                     # faint engraved hairlines
        c.move_to(i, 60); c.line_to(i + 40, H - 60); c.set_source_rgba(*rgba(INK, .025)); c.stroke()
    return over(base, s)


def newspaper():
    """The fictional broadsheet (static parts). Returned BGRA at full frame size."""
    s, c = surface()
    x0, y0, x1, y1 = 50, 70, 1030, 1850
    c.set_source_rgba(0, 0, 0, .28); c.rectangle(x0 + 10, y0 + 18, x1 - x0, y1 - y0); c.fill()
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgba(0, *rgba((250, 247, 238))); g.add_color_stop_rgba(1, *rgba((236, 230, 214)))
    c.rectangle(x0, y0, x1 - x0, y1 - y0); c.set_source(g); c.fill()
    for y in (238, 252):
        c.move_to(x0 + 40, y); c.line_to(x1 - 40, y); c.set_source_rgba(*rgba(INK, .8)); c.set_line_width(2 if y == 238 else .8); c.stroke()
    rng = np.random.default_rng(4)
    for col in range(3):                                                         # body text columns at the foot
        cx0 = x0 + 50 + col * 315
        for k, y in enumerate(range(1420, 1810, 17)):
            ln = 280 - (rng.integers(30, 160) if k % 7 == 6 else 0)
            c.rectangle(cx0, y, ln, 5); c.set_source_rgba(*rgba(INK, .28)); c.fill()
    c.move_to(x0 + 40, BASE); c.line_to(x1 - 40, BASE); c.set_source_rgba(*rgba(INK, .55)); c.set_line_width(1.5); c.stroke()
    for i in range(0, 980, 9):                                                   # engraved ground under the illustration
        c.move_to(x0 + 40 + i, BASE + 6); c.line_to(x0 + 50 + i, BASE + 30); c.set_source_rgba(*rgba(INK, .2)); c.set_line_width(.7); c.stroke()
    img = to_sprite(s)
    paste(img, tsprite("THE INTERVIEW GAZETTE", "display", 58, INK, 8), 540, 165)
    paste(img, tsprite("AN EDITORIAL ILLUSTRATION  \u00b7  15 SEPTEMBER 2022", "headline", 18, INK, 5), 540, 222)
    return img


def engraved_building(w, h, roof, name, ink):
    """An engraved paper building (BGRA), base at the bottom of the sprite."""
    s, c = surface(w, h)
    c.new_path()
    if roof == "spire":
        c.move_to(0, h); c.line_to(0, 140); c.line_to(w * .5, 0); c.line_to(w, 140); c.line_to(w, h); c.close_path()
    else:
        c.move_to(0, h); c.line_to(0, 90); c.curve_to(0, -20, w, -20, w, 90); c.line_to(w, h); c.close_path()
    c.set_source_rgba(*rgba((250, 246, 234))); c.fill_preserve()
    c.set_source_rgba(*rgba(ink)); c.set_line_width(3); c.stroke_preserve()
    c.save(); c.clip()
    c.set_line_width(.9)
    for i in range(-h, w, 8):                                                    # diagonal hatching on the shaded side
        c.move_to(w * .55 + i * .2, 0); c.line_to(w * .55 + i * .2 + h * .3, h)
        c.set_source_rgba(*rgba(ink, .18)); c.stroke()
    for fy in range(170, h - 40, 46):                                            # windows
        for fx in range(22, w - 20, 38):
            c.rectangle(fx, fy, 16, 26); c.set_source_rgba(*rgba(ink, .55)); c.fill()
    c.restore()
    img = to_sprite(s)
    paste(img, tsprite(name, "display", 40, ink, 8), w / 2, h - 52)
    return img


def bridge_panel(i):
    """One bay of a paper viaduct: deck and an arch, inked gold (cash) or blue (stock); the centre bay is CLOSING."""
    w, h = (PAN_X1 - PAN_X0) / NPAN, BASE - BR_TOP
    key = i == NPAN // 2
    ink = (150, 60, 30) if key else (GOLD_C if i < NPAN // 2 else BLUE_C)
    s, c = surface(int(w) + 2, int(h))
    c.new_path(); c.rectangle(0, 0, w, h)
    c.new_sub_path(); c.arc_negative(w / 2, h, w * .36, 0, math.pi)                              # the arch opening
    c.line_to(w / 2 - w * .36, 60); c.arc(w / 2, 60, w * .36, math.pi, 2 * math.pi); c.close_path()
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    c.set_source_rgba(*rgba(ink, .92)); c.fill_preserve()
    c.set_source_rgba(*rgba(INK, .8)); c.set_line_width(1.2); c.stroke()
    c.set_line_width(.7)
    for k in range(0, int(h), 7):
        c.move_to(0, k); c.line_to(w, k + 5); c.set_source_rgba(1, 1, 1, .18); c.stroke()
    c.rectangle(0, 0, w, 30); c.set_source_rgba(1, 1, 1, .22); c.fill()
    return to_sprite(s)


def card():
    """The contract card (illustrative), its flap, and its gold-foil recess."""
    w, h = 860, 760
    s, c = surface(w, h)
    c.set_source_rgba(0, 0, 0, .25); c.rectangle(10, 16, w - 20, h - 20); c.fill()
    c.rectangle(0, 0, w - 20, h - 20); c.set_source_rgba(*rgba((252, 249, 240))); c.fill()
    c.rectangle(18, 18, w - 56, h - 56); c.set_source_rgba(*rgba(INK, .6)); c.set_line_width(1.4); c.stroke()
    rng = np.random.default_rng(9)
    for k, y in enumerate(range(150, 330, 22)):
        c.rectangle(60, y, w - 160 - (rng.integers(20, 200) if k % 4 == 3 else 0), 5); c.set_source_rgba(*rgba(INK, .3)); c.fill()
    g = cairo.LinearGradient(0, 380, 0, 660); g.add_color_stop_rgba(0, *rgba((236, 200, 120))); g.add_color_stop_rgba(1, *rgba((184, 132, 48)))
    c.rectangle(60, 380, w - 140, 280); c.set_source(g); c.fill()
    c.arc(w / 2 - 10 + 200, 520, 96, 0, 2 * math.pi); c.set_source_rgba(*rgba((120, 82, 20), .6)); c.fill()
    img = to_sprite(s)
    paste(img, tsprite("MERGER AGREEMENT  \u00b7  ILLUSTRATION", "headline", 22, INK, 4), (w - 20) / 2, 80)
    paste(img, tsprite("\u00a7 TERMINATION FEE", "display", 44, (70, 44, 8), 2), 290, 470)
    paste(img, tsprite("$1 billion", "display", 40, (70, 44, 8), 0), 250, 530)
    paste(img, tsprite("conditional, separate", "headline", 24, (70, 44, 8), 2), 250, 584)
    flap = np.zeros((300, w - 140, 4), np.uint8)
    sf, cf = surface(w - 140, 300)
    gg = cairo.LinearGradient(0, 0, 0, 300); gg.add_color_stop_rgba(0, *rgba((246, 240, 226))); gg.add_color_stop_rgba(1, *rgba((228, 220, 200)))
    cf.rectangle(0, 0, w - 140, 300); cf.set_source(gg); cf.fill()
    cf.rectangle(0, 0, w - 140, 300); cf.set_source_rgba(*rgba(INK, .5)); cf.set_line_width(1.5); cf.stroke()
    flap = to_sprite(sf)
    paste(flap, tsprite("lift", "headline", 20, INK, 6), (w - 140) / 2, 150)
    return img, flap


def receipt():
    w, h = 820, 980
    s, c = surface(w, h)
    c.set_source_rgba(0, 0, 0, .25); c.rectangle(12, 18, w - 24, h - 24); c.fill()
    c.rectangle(0, 0, w - 24, h - 24); c.set_source_rgba(*rgba((252, 249, 240))); c.fill()
    for inset, wd in ((20, 2), (30, .8)):
        c.rectangle(inset, inset, w - 24 - 2 * inset, h - 24 - 2 * inset); c.set_source_rgba(*rgba(INK, .55)); c.set_line_width(wd); c.stroke()
    for y in (430, 760):
        c.move_to(70, y); c.line_to(w - 94, y); c.set_source_rgba(*rgba(INK, .4)); c.set_line_width(1); c.set_dash([6, 6]); c.stroke(); c.set_dash([])
    img = to_sprite(s)
    cx = (w - 24) / 2
    paste(img, tsprite("RECEIPT  \u00b7  ILLUSTRATION", "headline", 22, INK, 6), cx, 76)
    paste(img, tsprite("PAID TO  FIGMA", "display", 54, INK, 4), cx, 500)
    paste(img, tsprite("$1 billion in cash", "display", 50, (120, 80, 16), 0), cx, 580)
    paste(img, tsprite("20 December 2023", "headline", 34, INK, 2), cx, 650)
    paste(img, tsprite("termination fee", "headline", 26, INK, 4), cx, 708)
    paste(img, tsprite("Merger terminated 17 Dec 2023. Never closed.", "headline", 24, INK, 1), cx, 820)
    return img


def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["figma60"]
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
    T["news"] = 1.45                                   # the newspaper lands
    T["pop0"], T["pop1"] = 1.9, 3.3                    # the buildings stand up
    T["br0"], T["br1"] = 3.3, T["bil"] + .1  # the bridge unfolds
    T["s3a"], T["s3b"] = T["L3"] - .15, T["L4"] - .15  # the contract card scene
    T["fold0"] = T["called"] + .05                     # the reversal starts
    T["page0"], T["page1"] = T["called"] + .75, T["died"] + .05
    T["rec"] = T["died"] - .1                          # the receipt slides in
    T["drop0"], T["dock"] = T["died"] + .4, T["survived"] - .15

    PAPER = stationery()
    NEWS = newspaper()
    BA = engraved_building(TOWER_A[1] - TOWER_A[0], 520, "spire", "ADOBE", INK)
    BF = engraved_building(TOWER_F[1] - TOWER_F[0], 420, "dome", "FIGMA", (40, 58, 96))
    PAN = [bridge_panel(i) for i in range(NPAN)]
    CARD, FLAP = card()
    REC = receipt()
    coins = [cv2.imread(str(C.BUILD / "out" / "studio-figma34" / "coin" / f"c{i:02d}.png"), cv2.IMREAD_UNCHANGED) for i in range(25)]
    KEY = NPAN // 2                                    # the closing panel sits in the middle; it is the last to stand

    def popup(img, spr, cx, base, k, alpha=1.0):
        """A paper pop-up standing up from the page: vertical scale with a cast shadow on the page."""
        if k <= .01:
            return
        h, wdt = spr.shape[:2]
        sh = max(2, int(h * k))
        s2 = cv2.resize(spr, (wdt, sh))
        sd = np.zeros((max(2, int(h * (1 - k) * .25 + 6)), wdt + 40, 4), np.uint8)
        sd[..., 3] = int(70 * min(1, k * 2) * alpha)
        sd[..., :3] = 20
        paste(img, sd, cx + 26, base + sd.shape[0] / 2, 0, 1, 1)
        paste(img, s2, cx, base - sh / 2, 0, 1, alpha)

    def panel_k(i, t):
        if i == KEY:
            k = .0
            if t >= T["L4"]:                                           # it tries, twice, and stops part way
                k = .38 * ease_out(prog(t, T["L4"] + .2, .5))
                for tp in (T["concerns"] - .35, T["concerns"] + .45):
                    p = min(1, max(0, (t - tp) / .55))
                    k += .2 * math.sin(p * math.pi)
            return k * (1 - eio(prog(t, T["fold0"], .3)))
        order = abs(i - KEY + .5)                                       # from the towers inward
        span = T["br1"] - T["br0"]
        k = ease_out(prog(t, T["br0"] + (5 - order) / 5 * span * .7, .45))
        back = eio(prog(t, T["fold0"] + order * .06, .3))              # folding back: middle first
        return k * (1 - back)

    def page_world(t):
        """The newspaper with its pop-up illustration, as a BGR image over the stationery."""
        img = PAPER.copy()
        paste(img, NEWS, 540, 960)
        bk = eio(prog(t, T["pop0"], T["pop1"] - T["pop0"]))
        bdown = eio(prog(t, T["fold0"] + .4, .35))
        popup(img, BA, sum(TOWER_A) / 2, BASE, bk * (1 - bdown))
        popup(img, BF, sum(TOWER_F) / 2, BASE, ease_out(prog(t, T["pop0"] + .25, T["pop1"] - T["pop0"])) * (1 - bdown))
        pw = (PAN_X1 - PAN_X0) / NPAN
        for i in range(NPAN):
            k = panel_k(i, t)
            popup(img, PAN[i], PAN_X0 + (i + .5) * pw, BASE, k)
        # the printed banner over the bridge: the proposed deal
        ba = ease_out(prog(t, T["bil"] - .2, .35)) * (1 - prog(t, T["fold0"], .25))
        if ba > .01:
            text(img, "$20B PROPOSED", "display", 46, INK_T, 540, 900, ba, anchor="c", tracking=4)
            text(img, "half cash  \u00b7  half stock", "headline", 32, INK_T, 540, 956, ba, anchor="c", tracking=2)
        if T["L4"] + .3 <= t < T["fold0"]:
            la = ease_out(prog(t, T["L4"] + .4, .3)) * (1 - prog(t, T["fold0"] - .1, .1))
            text(img, "CLOSING", "headline", 26, (150, 60, 30), 540, BASE + 34, la, anchor="c", tracking=6)
        # the headline, printed in the paper
        if t < T["fold0"]:
            if t < T["L4"]:
                text(img, "Adobe offers about", "display", fit("Adobe offers about", "display", 92, 920), INK_T, 92, 290, 1)
                text(img, "$20 billion for Figma", "display", fit("$20 billion for Figma", "display", 92, 920), INK_T, 92, 398, 1)
        return img

    def fold_page(img_world, t):
        """The page folds shut (right half over left) and slides away, revealing the stationery."""
        f = eio(prog(t, T["page0"], T["page1"] - T["page0"]))
        out = PAPER.copy()
        left = img_world[:, :540].copy()
        right = img_world[:, 540:].copy()
        slide = eio(prog(t, T["page1"] - .25, .55))
        dx = int(-900 * slide)
        def put(dst, src, x):
            x0 = max(0, x); x1 = min(W, x + src.shape[1])
            if x1 > x0:
                dst[:, x0:x1] = src[:, x0 - x:x1 - x]
        put(out, left, dx)
        ang = f * math.pi
        wv = int(540 * abs(math.cos(ang)))
        if wv > 2:
            if ang < math.pi / 2:
                r2 = cv2.resize(right, (wv, H))
                r2 = (r2.astype(np.float32) * (1 - .35 * f)).astype(np.uint8)
                put(out, r2, 540 + dx)
            else:
                back = np.empty((H, wv, 3), np.float32)
                gx = np.linspace(.86, 1.0, wv, dtype=np.float32)[None, :, None]       # the back of the page, lit from the fold
                back[:] = np.array((222, 236, 244), np.float32) * gx
                back[:70] = PAPER[:70, :wv]; back[1850:] = PAPER[1850:, :wv]
                back = back.astype(np.uint8)
                put(out, back, 540 - wv + dx)
        return out

    def coin_state(t):
        if t < T["news"]:                                                # the hook: dropping onto the stationery
            k = min(1, t / .32)
            y = 1090
            b = prog(t, .32, .3)
            r = COIN_R * 3.5 * (1 + .35 * (1 - k) ** 2 + .025 * math.sin(b * math.pi) * (b < 1)) * (1 - .05 * prog(t, .6, .8))
            return 540, y, r, 12 + int(round(5 * (1 - k))), 1.0, .35 + .65 * k
        if t < T["s3a"]:
            return None                                                  # under the newspaper
        if t < T["s3b"]:                                                 # in the card's recess
            return 540 + 190, 1140, COIN_R * 1.4, 12 + int(round(3 * math.sin(t * 1.6))), 1.0, 1.0
        if t < T["drop0"]:                                               # set aside in the foreground
            k = eio(prog(t, T["s3b"], .5))
            return 800, 1420, COIN_R * (1.1 + .1 * k), 12, 1.0, 1.0
        u = prog(t, T["drop0"], T["dock"] - T["drop0"])                  # onto the receipt
        k = eio(u)
        x = 800 + (540 - 800) * k
        y = 1420 + (980 - 1420) * k - 260 * math.sin(k * math.pi)
        r = COIN_R * (1.2 + .6 * math.sin(k * math.pi)) + (COIN_R * 1.7 - COIN_R * 1.2) * k
        b = prog(t, T["dock"], .3); y -= 14 * math.sin(b * math.pi) * (b < 1)
        return x, y, r, 12 + int(round(8 * math.sin(k * 2 * math.pi) * (u < 1))), 1.0, 1.0

    def draw_coin(img, t, z=1.0, cx=540, cy=960):
        cs = coin_state(t)
        if cs is None:
            return
        x, y, r, idx, al, sh = cs
        sx, sy, rr = 540 + z * (x - cx), 960 + z * (y - cy), r * z
        sd = np.zeros((int(rr * .5) + 4, int(rr * 2.2) + 4, 4), np.uint8)
        cv2.ellipse(sd, (sd.shape[1] // 2, sd.shape[0] // 2), (int(rr * 1.0), int(rr * .2)), 0, 0, 360, (10, 10, 10, 110), -1, cv2.LINE_AA)
        sd = cv2.GaussianBlur(sd, (0, 0), 6)
        paste(img, sd, sx + rr * .12, sy + rr * .92, 0, 1, sh)
        sp = coins[max(0, min(24, idx))]
        paste(img, sp, sx, sy, 0, (rr * 2) / (sp.shape[0] * .74), al)

    def strip(img, y0, y1, a):
        """A slip of stationery laid over the page for captions (paper on paper, with a soft shadow)."""
        if a <= .01:
            return
        sh = img[y0 + 10:y1 + 14, 40:W - 30].astype(np.float32) * (1 - .25 * a)
        img[y0 + 10:y1 + 14, 40:W - 30] = sh.astype(np.uint8)
        reg = img[y0:y1, 30:W - 40].astype(np.float32)
        img[y0:y1, 30:W - 40] = (reg * (1 - a) + PAPER[y0:y1, 30:W - 40].astype(np.float32) * a).astype(np.uint8)

    def frame_at(t):
        # ---------------- scene 1: the macro hook on stationery
        if t < T["news"] + .35:
            img = PAPER.copy()
            draw_coin(img, min(t, T["news"] - .01))
            if t >= T["news"]:                                           # the newspaper lands over it, from the top
                k = ease_out(prog(t, T["news"], .35))
                pw = page_world(t)
                yy = int(-H + H * k)
                if yy > -H:
                    seg = pw[max(0, -yy):, :]
                    img[max(0, yy):max(0, yy) + seg.shape[0]] = seg[:H - max(0, yy)]
        # ---------------- scenes 2, 4, 5: the newspaper world
        elif t < T["s3a"] or T["s3b"] <= t < T["rec"] + .6:
            pw = page_world(t)
            z, cx, cy = 1.0, 540, 960
            if T["L4"] - .15 <= t < T["fold0"] + .6:                    # closer on the unfinished centre
                k = eio(prog(t, T["L4"] - .15, .6)) * (1 - eio(prog(t, T["fold0"] + .1, .5)))
                z, cx, cy = 1 + .3 * k, 540, 960 + (1100 - 960) * k
                M = np.float32([[z, 0, 540 - z * cx], [0, z, 960 - z * cy]])
                pw = cv2.warpAffine(pw, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            img = fold_page(pw, t) if t >= T["page0"] else pw
            if t >= T["s3b"]:
                draw_coin(img, t)
            if t >= T["rec"]:                                            # the receipt slides up into frame
                k = ease_out(prog(t, T["rec"], .6))
                paste(img, REC, 540, 1180 + 900 * (1 - k))
                draw_coin(img, t)
        # ---------------- scene 3: the contract card, macro
        elif t < T["s3b"]:
            img = PAPER.copy()
            k_in = ease_out(prog(t, T["s3a"], .4))
            cx_, cy_ = 540, 1060 + 700 * (1 - k_in)
            paste(img, CARD, cx_, cy_)
            draw_coin(img, t)
            dolly = 1 + .08 * eio(prog(t, T["s3a"] + .3, T["s3b"] - T["s3a"] - .3))     # a slow push in on the clause
            if dolly > 1.001:
                M = np.float32([[dolly, 0, 540 - dolly * 600], [0, dolly, 960 - dolly * 1060 + 100 * (dolly - 1)]])
                M[1, 2] = 1060 - dolly * 1060
                M[0, 2] = 600 - dolly * 600
                img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            op = eio(prog(t, T["cond"] - .2, .6))                        # the flap lifts away from the foil
            fh = max(2, int(FLAP.shape[0] * (1 - op)))
            fl = cv2.resize(FLAP, (FLAP.shape[1], fh))
            fy = cy_ - CARD.shape[0] / 2 + 380 + fh / 2 - 10
            if op < .98:
                paste(img, fl, cx_ - 10, fy, 0, 1, 1)
        # ---------------- scenes 6 and 7: the receipt
        else:
            img = PAPER.copy()
            paste(img, REC, 540, 1180)
            draw_coin(img, t)
        # ---------------- narration typography (only where the page does not print it)
        if t < T["news"] + .35:
            a_ = 1 - prog(t, T["news"], .2)
            y_ = blk(img, "Adobe never bought Figma.", "display", 84, INK_T, 88, 150, a_, width=920)
            text(img, "It still paid $1 billion.", "display", 88, GOLD_T, 88, y_ - 4, a_)
        elif T["s3a"] <= t < T["s3b"]:
            a_ = ease_out(prog(t, T["s3a"] + .1, .25)) * (1 - prog(t, T["s3b"] - .2, .2))
            y_ = blk(img, "The contract included a conditional", "display", 64, INK_T, 88, 150, a_)
            text(img, "$1 billion termination fee.", "display", fit("$1 billion termination fee.", "display", 80, 900), GOLD_T, 88, y_ - 6, a_)
            text(img, "separate from the $20B, not yet paid", "headline", 36, INK_T, 92, y_ + 92, a_)
        elif T["L4"] <= t < T["fold0"] - .05:
            a_ = ease_out(prog(t, T["L4"] + .05, .25)) * (1 - prog(t, T["fold0"] - .2, .15))
            strip(img, 110, 560, a_)
            y_ = blk(img, "EU and UK regulators raised", "display", 60, INK_T, 88, 150, a_, width=960)
            y_ = blk(img, "competition concerns.", "display", 60, INK_T, 88, y_, a_, width=960)
            text(img, "Nov 2023. Not a final ruling.", "headline", 42, (150, 60, 30), 92, y_ + 8, a_ * ease_out(prog(t, T["concerns"] - .3, .3)))
        elif T["fold0"] - .05 <= t < T["L5"] - .1:
            a_ = ease_out(prog(t, T["fold0"] - .05, .2)) * (1 - prog(t, T["L5"] - .3, .2))
            strip(img, 110, 430, a_)
            y_ = blk(img, "The deal was called off.", "display", 80, INK_T, 88, 150, a_)
            text(img, "Mutual termination, 17 Dec 2023", "headline", 42, INK_T, 92, y_ + 6, a_)
        elif t >= T["L5"] - .1:
            a_ = ease_out(prog(t, T["L5"] - .1, .2))
            if t < T["page1"] + .3:
                strip(img, 110, 300, a_ * (1 - prog(t, T["page1"], .3)))
            y_ = blk(img, "The deal died.", "display", 76, INK_T, 88, 130, a_)
            a2 = ease_out(prog(t, T["survived"] - .5, .3))
            y_ = blk(img, "The payment obligation survived.", "display", 78, GOLD_T, 84, y_ + 2, a2, width=920)
            ac = ease_out(prog(t, T["survived"] + .25, .3))
            for i, ln in enumerate(wrap(CTA, "headline", 44, 900)):
                text(img, ln, "headline", 44, INK_T, 92, y_ + 10 + i * 52, ac)
        return img

    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"v60_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return dict(total=total, T={k: round(v, 2) for k, v in T.items()})

    span = T["br1"] - T["br0"]
    rises = [T["br0"] + (5 - o) / 5 * span * .7 for o in (.5, 1.5, 2.5, 3.5, 4.5)]
    events = [(0.0, "slide", .35), (.32, "zero", .85), (T["news"], "paper", .9), (T["pop0"], "paper", .7), (T["pop0"] + .3, "paper", .6)] + \
             [(x, "paper", .5) for x in rises] + [(T["bil"] + .1, "settle", .5),
              (T["s3a"], "slide", .4), (T["cond"] - .2, "paper", .7), (T["cond"] + .25, "clink", .6),
              (T["L4"] + .2, "paper", .45), (T["concerns"] - .35, "stamp", .55), (T["concerns"] + .45, "stamp", .5),
              (T["fold0"], "paper", .8), (T["fold0"] + .3, "paper", .7), (T["fold0"] + .6, "settle", .6), (T["page0"], "paper", 1.0), (T["page1"], "slide", .5),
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
