"""Adobe-Figma V3.8 (21 Dec 2026): studio-figma38.mp4. The zipper.

Animation-first idea: a deal is a zipper. Adobe's world (navy, engraved) and Figma's world (ivory) slide in from the
two sides of the screen. Twenty engraved $1B teeth (gold CASH on Adobe's tape, blue STOCK on the other) mesh as a gold
slider runs down between them: the proposed $20B, closing. The slider is the separate part: it carries the $1B coin,
the conditional termination fee. Competition concerns: the slider jams two teeth short of the end; it strains twice,
the last teeth spring apart, the worlds pull against each other. Mutual termination: the zipper unzips from the bottom
up in one wave, every tooth snapping back into its tape, the two worlds drawing apart; the slider housing splits and
falls away and only the coin is left. It goes to Adobe's edge, then crosses the empty gap toward the camera and sets
into Figma's world, which lights up. Opening = that final state, in close-up.
Illustrative metaphor only: no tooth is an issued security, no document is quoted.

    python3 build/studio/fig38.py [--stills json]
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
CX, Z0, PITCH, NT = 540, 590, 40, 20          # zipper centre line, first tooth y, tooth pitch, teeth
ZEND = Z0 + PITCH * (NT - 1)                  # 1322
REACH = 110                                    # how far a tape edge sits from the centre line
TW, TH = 196, 38                              # tooth size
GOLD_C, NAVY_C, IVORY_C, AMBER_C = (232, 190, 104), (16, 28, 58), (242, 234, 218), (232, 128, 30)
COIN_R = 58
FINAL_S = 96


def eio(x):
    return ease_io(min(1, max(0, x)))


def panel(left):
    """A company's world: an engraved full-height panel (drawn once, masked per frame)."""
    s, c = surface()
    if left:
        g = cairo.LinearGradient(0, 0, W, H); g.add_color_stop_rgba(0, *rgba((46, 72, 132))); g.add_color_stop_rgba(1, *rgba((10, 20, 46)))
        ink = GOLD_C
    else:
        g = cairo.LinearGradient(W, 0, 0, H); g.add_color_stop_rgba(0, *rgba((250, 244, 230))); g.add_color_stop_rgba(1, *rgba((204, 188, 158)))
        ink = (150, 108, 44)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_line_width(.9)
    for i in range(70):                        # guilloche, security-print style
        c.set_source_rgba(*rgba(ink, .16))
        x0 = -60 + i * 18
        c.move_to(x0, 0)
        for y in range(0, H + 1, 10):
            c.line_to(x0 + 22 * math.sin(y / 70 + i * .5) + 9 * math.sin(y / 17 + i), y)
        c.stroke()
    cxr = 230 if left else W - 230
    for k in range(5):                         # an engraved rosette in each world
        c.set_source_rgba(*rgba(ink, .28)); c.set_line_width(1.2)
        for i in range(40):
            a = i / 40 * 2 * math.pi
            c.arc(cxr + 30 * math.cos(a), 1120 + 30 * math.sin(a), 70 + k * 6, 0, 2 * math.pi); c.stroke()
    img = to_sprite(s)
    name = tsprite("ADOBE" if left else "FIGMA", "display", 108, IVORY_C if left else NAVY_C, 18)
    role = tsprite("THE BUYER" if left else "THE SELLER", "headline", 26, ink, 8)
    x = 92 if left else W - 92
    paste(img, name, x, 790, -math.pi / 2 if left else math.pi / 2)
    paste(img, role, x + (62 if left else -62), 790, -math.pi / 2 if left else math.pi / 2)
    return img[..., :3].copy()


def tooth(cash, k):
    s, c = surface(TW + 10, TH + 10); x, y = 5, 5
    if cash:
        top, bot, line, ink = (255, 228, 156), (190, 136, 48), (120, 80, 24), (96, 60, 12)
    else:
        top, bot, line, ink = (100, 146, 236), (28, 56, 132), (200, 220, 255), (236, 242, 255)
    r = TH / 2
    c.new_path(); c.move_to(x, y); c.line_to(x + TW - r, y); c.arc(x + TW - r, y + r, r, -math.pi / 2, math.pi / 2); c.line_to(x, y + TH); c.close_path()
    g = cairo.LinearGradient(0, y, 0, y + TH); g.add_color_stop_rgba(0, *rgba(top)); g.add_color_stop_rgba(1, *rgba(bot))
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*rgba(line)); c.set_line_width(1.5); c.stroke()
    c.move_to(x + 6, y + 5); c.line_to(x + TW - r, y + 5); c.set_source_rgba(1, 1, 1, .4); c.set_line_width(1.2); c.stroke()
    img = to_sprite(s)
    paste(img, tsprite(("CASH $1B" if cash else "STOCK $1B"), "headline", 21, ink, 2), img.shape[1] / 2 - 4, img.shape[0] / 2 + 1)
    return img


def housing():
    w, h = 210, 168
    s, c = surface(w, h)
    c.new_path(); c.move_to(20, 0); c.line_to(w - 20, 0); c.line_to(w, 40); c.line_to(w - 34, h); c.line_to(34, h); c.line_to(0, 40); c.close_path()
    g = cairo.LinearGradient(0, 0, w, h); g.add_color_stop_rgba(0, *rgba((255, 232, 168))); g.add_color_stop_rgba(.5, *rgba((214, 160, 66))); g.add_color_stop_rgba(1, *rgba((140, 94, 28)))
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*rgba((100, 64, 16))); c.set_line_width(2.5); c.stroke()
    c.arc(w / 2, h / 2 + 4, 66, 0, 2 * math.pi); c.set_source_rgba(*rgba((14, 22, 44))); c.fill()       # the window
    c.arc(w / 2, h / 2 + 4, 66, 0, 2 * math.pi); c.set_source_rgba(*rgba((255, 236, 180))); c.set_line_width(3); c.stroke()
    return to_sprite(s)


def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["figma38"]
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
    T["rew0"], T["rew1"] = 1.55, T["L2"] - .1
    T["zip0"], T["zip1"] = T["agreed"] - .1, T["bil"] + .5            # slider runs down, teeth mesh
    T["unz0"], T["unz1"] = T["called"] + .1, T["called"] + .95       # the unzip wave
    T["part1"] = T["called"] + 1.5                                    # the worlds have drawn apart
    T["toA"] = T["due"] - .35                                         # the coin goes to Adobe's edge
    T["go"] = max(T["part1"] + .1, T["due"] + .45)
    T["dock"] = T["go"] + 1.0

    bg = background()
    PL, PR = panel(True), panel(False)
    TEETH = [tooth(k % 2 == 0, k) for k in range(NT)]
    HOUS = housing()
    coins = [cv2.imread(str(C.BUILD / "out" / "studio-figma34" / "coin" / f"c{i:02d}.png"), cv2.IMREAD_UNCHANGED) for i in range(25)]
    STUCK = ZEND - PITCH * 1.6                       # where the slider jams

    def sep(t):
        """How far each world sits from the centre beyond its tape edge."""
        if t < T["L2"]:
            return FINAL_S + 260 * eio(prog(t, T["rew0"] + .2, T["rew1"] - T["rew0"]))
        a = 356 * (1 - eio(prog(t, T["L2"], T["zip0"] + .3 - T["L2"])))
        a += 12 * strain(t)
        return a + FINAL_S * eio(prog(t, T["unz1"] - .2, T["part1"] - T["unz1"] + .2))

    def strain(t):
        v = 0.0
        for tp in (T["concerns"] - .45, T["concerns"] + .55):
            v += math.sin(min(1, max(0, (t - tp) / .35)) * math.pi)
        return v

    def slider_y(t):
        if t < T["zip0"]:
            return Z0 - 90
        y = (Z0 - 90) + (STUCK - 60 - (Z0 - 90)) * eio(prog(t, T["zip0"], T["zip1"] - T["zip0"]))
        y += 60 * eio(prog(t, T["L4"] + .1, T["concerns"] - .5 - T["L4"]))           # creeps to the jam
        y += 16 * strain(t) * (t < T["called"])
        return y

    def unzip_front(t):
        """Teeth below this y are open; during the unzip it runs from the bottom to the top."""
        if t < T["L2"]:
            return -1e9
        if t < T["unz0"]:
            return slider_y(t)
        return slider_y(T["unz0"]) - (slider_y(T["unz0"]) - Z0 + 60) * ease_out(prog(t, T["unz0"], T["unz1"] - T["unz0"]))

    def gap(y, t):
        """Half-opening at height y: zero above the slider (closed), widening below it, like a real zipper."""
        if t < T["L2"]:
            return 1.0
        f = unzip_front(t)
        if t >= T["unz0"]:
            return min(1.0, max(0.0, (y - f) / 90)) * (1 - eio(prog(t, T["part1"] - .5, .9)))
        if t < T["zip0"]:
            return 1.0
        jam = .55 * strain(t) if y > STUCK - 4 else 0.0
        return min(1.0, max(0.0, (y - f) / 200)) + jam * .25

    def coin_state(t):
        """(x, y, r, idx, visible)."""
        s = sep(t)
        fx = CX + REACH + s + 150
        if t < T["rew0"]:
            return fx, 1010, COIN_R, 12 + int(round(3 * math.sin(t * 2))), True
        if t < T["rew1"]:                                            # rewind: back into the slider
            k = eio(prog(t, T["rew0"], T["rew1"] - T["rew0"]))
            tx, ty = CX, Z0 - 90
            return fx + (tx - fx) * k, 1010 + (ty - 1010) * k - 160 * math.sin(k * math.pi), COIN_R * (1 - .1 * k), 12, True
        if t < T["unz0"] + .3:
            return CX, slider_y(t) + 4, COIN_R * .86, 12 + int(round(2 * math.sin(t * 1.6))), True
        # free of the housing: it rises a little into the light, then goes to Adobe's edge, then across to Figma
        y0 = slider_y(T["unz0"]) + 4
        k1 = eio(prog(t, T["unz0"] + .3, .6))
        x, y, r = CX, y0 + (960 - y0) * k1, COIN_R * (.86 + .34 * k1)
        ax = CX - REACH - s - 110
        k2 = eio(prog(t, T["toA"], .55))
        x, y = x + (ax - x) * k2, y + (980 - y) * k2
        if t >= T["go"]:
            u = prog(t, T["go"], T["dock"] - T["go"]); k = eio(u)
            fx2 = CX + REACH + s + 150
            x = ax + (fx2 - ax) * k
            y = 980 + (1010 - 980) * k - 300 * math.sin(k * math.pi)
            r = COIN_R * 1.2 * (1 + .9 * math.sin(k * math.pi)) + (COIN_R - COIN_R * 1.2) * k
            b = prog(t, T["dock"], .3); y -= 12 * math.sin(b * math.pi) * (b < 1)
            return x, y, r, 12 + int(round(10 * math.sin(k * 2 * math.pi) * (u < 1))), True
        return x, y, r, 12 + int(round(3 * math.sin(t * 1.7))), True

    def cam(t):
        if t < T["rew0"]:
            fx, fy, *_ = coin_state(t)
            k = eio(prog(t, .12, 1.35))
            z = 2.5 + (1 - 2.5) * k
            return z, fx + (540 - fx) * k, fy + (960 - fy) * k
        if False:
            kin, kout = eio(prog(t, T["L3"], .6)), eio(prog(t, T["L4"] - .5, .6))
            k = kin * (1 - kout)
            y = slider_y(t)
            return 1 + .45 * k, 540, 960 + (y + 120 - 960) * k
        if T["go"] - .15 <= t:
            x, y, *_ = coin_state(min(t, T["dock"]))
            kin, kout = eio(prog(t, T["go"] - .15, .35)), eio(prog(t, T["dock"] + .1, .9))
            k = kin * (1 - kout)
            return 1 + .22 * k, 540 + (x - 540) * .5 * k, 960 + (y - 960) * .4 * k
        return 1 + .012 * math.sin(t * 2 * math.pi / 7), 540, 960

    Y = np.arange(H, dtype=np.float32)
    TOPFADE = np.clip((Y - 480) / 120, 0, 1).astype(np.float32)          # the worlds start below the headline

    def world(t):
        img = bg.copy()
        s = sep(t)
        # the empty space between the worlds after the unzip: the outline of the deal that never closed
        ghost = (1.0 if t < T["L2"] - .3 else 0.0) * (1 - prog(t, T["rew0"], .5)) + prog(t, T["part1"] - .3, .8) * (t >= T["L2"])
        sg, cg = surface()
        if ghost > 0:
            cg.set_dash([6, 7]); cg.set_line_width(1.4); cg.set_source_rgba(*rgba(IVORY_C, .28 * ghost))
            for k in range(NT):
                yk = Z0 + k * PITCH
                xl = CX - TW / 2 + 30 if k % 2 == 0 else CX + TW / 2 - 30
                cg.rectangle(xl - TW / 2 * .7, yk - TH / 2, TW * .7, TH)
            cg.stroke(); cg.set_dash([])
        img = over(img, sg)
        # the two worlds, each masked by its tape edge (which bows open below the slider)
        gaps = np.array([gap(y, t) for y in range(0, H, 8)], np.float32)
        gaps = np.interp(Y, np.arange(0, H, 8, dtype=np.float32), gaps)
        open_w = 140 * gaps                                           # extra opening of the tapes below the front
        left_edge = (CX - REACH - s - open_w).astype(np.int32)
        right_edge = (CX + REACH + s + open_w).astype(np.int32)
        xs = np.arange(W)[None, :]
        mL = (xs < left_edge[:, None]); mR = (xs >= right_edge[:, None])
        shiftL, shiftR = int(-s + FINAL_S), int(s - FINAL_S)
        PLs = np.roll(PL, shiftL, axis=1); PRs = np.roll(PR, shiftR, axis=1)
        pm = (mL | mR).astype(np.float32) * TOPFADE[:, None]
        pimg = np.where(mL[..., None], PLs, PRs)
        img = (img.astype(np.float32) * (1 - pm[..., None]) + pimg.astype(np.float32) * pm[..., None]).astype(np.uint8)
        # tape edges: a gold bead along each
        s2, c2 = surface()
        for edge in (left_edge, right_edge):
            c2.set_source_rgba(*rgba(GOLD_C, .9)); c2.set_line_width(3)
            c2.move_to(edge[500], 500)
            for y in range(500, H, 12):
                c2.line_to(edge[y], y)
            c2.stroke()
        # Figma lights up where the payment set
        img = over(img, s2)
        # the teeth: each sits on its tape; meshed it reaches across the centre line
        if t >= T["L2"]:
            for k in range(NT):
                yk = Z0 + k * PITCH
                left = k % 2 == 0
                g_ = gaps[int(min(H - 1, yk))]
                retract = 0.0
                if t >= T["unz0"]:                                    # snapping back into the tape
                    retract = eio(prog(t, T["unz0"] + (NT - 1 - k) * (T["unz1"] - T["unz0"]) / NT + .1, .45))
                base = (left_edge[int(yk)] + TW / 2 - 18) if left else (right_edge[int(yk)] - TW / 2 + 18)
                mesh = 1 - min(1, g_)
                reach = 44 * mesh
                x = base + (reach if left else -reach) - (1 if left else -1) * (TW * .9) * retract
                ang = (-.18 if left else .18) * retract
                paste(img, TEETH[k], x, yk, ang, 1, 1 - retract ** 3)
        # the slider housing; it splits and falls away at the unzip
        if T["L2"] - .2 <= t < T["unz0"] + 1.2:
            hy = slider_y(t) + 4
            ha = ease_out(prog(t, T["L2"] - .2, .4))
            br = eio(prog(t, T["unz0"] + .05, 1.0))
            if br <= 0:
                paste(img, HOUS, CX, hy, 0, 1, ha)
            else:
                half = HOUS.shape[1] // 2
                Lh, Rh = HOUS.copy(), HOUS.copy()
                Lh[:, half:] = 0; Rh[:, :half] = 0
                paste(img, Lh, CX - 160 * br, hy + 520 * br ** 2, -.9 * br, 1, 1 - br)
                paste(img, Rh, CX + 160 * br, hy + 520 * br ** 2, .9 * br, 1, 1 - br)
        if T["L3"] <= t < T["L4"] + .3:
            sp_ = ease_out(prog(t, T["cond"] - .3, .4)) * (1 - prog(t, T["L4"], .3))
            if sp_ > 0:
                s4, c4 = surface()
                gg = cairo.RadialGradient(CX, slider_y(t), 10, CX, slider_y(t), 210)
                gg.add_color_stop_rgba(0, *rgba((255, 220, 140), .45 * sp_)); gg.add_color_stop_rgba(1, *rgba((255, 220, 140), 0))
                c4.arc(CX, slider_y(t), 210, 0, 2 * math.pi); c4.set_source(gg); c4.fill()
                img = over(img, s4)
        # the jam: the slider strains against the last teeth (amber where they will not mesh)
        if T["concerns"] - .6 <= t < T["called"] + .3:
            st = strain(t) + .35 * ease_out(prog(t, T["concerns"] - .55, .3))
            s3, c3 = surface()
            gg = cairo.RadialGradient(CX, STUCK + 40, 5, CX, STUCK + 40, 170)
            gg.add_color_stop_rgba(0, *rgba(AMBER_C, .55 * min(1, st) * (1 - prog(t, T["called"], .3)))); gg.add_color_stop_rgba(1, *rgba(AMBER_C, 0))
            c3.arc(CX, STUCK + 40, 170, 0, 2 * math.pi); c3.set_source(gg); c3.fill()
            img = over(img, s3)
        return img

    warm = np.zeros((H // 8, W // 8, 3), np.uint8)
    cv2.circle(warm, (856 // 8, 1010 // 8), 70, (60, 150, 230), -1, cv2.LINE_AA)
    WARM = cv2.resize(cv2.GaussianBlur(warm, (0, 0), 18), (W, H))

    def frame_at(t):
        img = world(t)
        z, cxw, cyw = cam(t)
        if abs(z - 1) > 1e-3 or abs(cyw - 960) > .5 or abs(cxw - 540) > .5:
            M = np.float32([[z, 0, 540 - z * cxw], [0, z, 960 - z * cyw]])
            img = cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        wash = (1.0 if t < T["rew0"] else 0.0) * .2 + ((t >= T["dock"]) * (.55 * math.exp(-(t - T["dock"]) / .6) + .22))
        if wash > .005:
            M = np.float32([[z, 0, 540 - z * cxw], [0, z, 960 - z * cyw]])
            img = cv2.addWeighted(img, 1, cv2.warpAffine(WARM, M, (W, H)), wash, 0)
        x, y, r, idx, vis = coin_state(t)
        if vis:
            sx, sy = 540 + z * (x - cxw), 960 + z * (y - cyw)
            sp = coins[max(0, min(24, idx))]
            if T["go"] <= t < T["dock"]:
                for j in range(1, 5):
                    xp, yp, rp, *_ = coin_state(t - j * .03)
                    paste(img, sp, 540 + z * (xp - cxw), 960 + z * (yp - cyw), 0, (rp * 2 * z) / (sp.shape[0] * .74), .12 * (5 - j) / 4)
            paste(img, sp, sx, sy, 0, (r * 2.0 * z) / (sp.shape[0] * .74))
        # headline field
        top = img[:640].astype(np.float32)
        strong = min(1, max(0, (z - 1.05) / .4))
        a = (np.clip(1 - (np.arange(640) - 60) / 580, 0, 1) ** (1.4 - .9 * strong) * (.66 + .3 * strong))[:, None, None]
        img[:640] = (top * (1 - a) + np.array((40, 20, 9), np.float32) * a).astype(np.uint8)

        def lab(s_, size, rgb, cx_, cy_, al, role="headline", tr=3):
            if al > .01:
                text(img, s_, role, size, rgb, cx_, cy_, al, anchor="c", tracking=tr, shadow=DARK)
        wide = abs(z - 1) < .05
        if wide and T["zip1"] - .3 <= t < T["L3"] + .2:
            fa = prog(t, T["zip1"] - .3, .3) * (1 - prog(t, T["L3"], .2))
            lab("20 \u00d7 $1B  PROPOSED", 34, GOLD, 540, 1420, fa, tr=2)
        if T["L3"] + .5 <= t < T["L4"] - .3:
            fa = ease_out(prog(t, T["cond"] - .2, .3)) * (1 - prog(t, T["L4"] - .6, .3))
            sx_, sy_ = 540, 960 + z * (slider_y(t) + 4 - cyw)
            lab("\u00a7 CONDITIONAL FEE", 34, GOLD, sx_, sy_ + 128 * z, fa, tr=2)
            lab("separate from the $20B", 28, IVORY, sx_, sy_ + 128 * z + 42, fa, tr=1)
        if wide and t >= T["part1"] and t < T["go"]:
            ga = ease_out(prog(t, T["part1"], .4))
            lab("$20B ACQUISITION", 26, (205, 210, 225), 540, 1060, ga, tr=2)
            lab("NEVER CLOSED", 40, (232, 234, 242), 540, 1098, ga, role="display", tr=1)
        if t >= T["dock"] + .3:
            ap = ease_out(prog(t, T["dock"] + .3, .4))
            x, y, r, *_ = coin_state(t)
            sx, sy = 540 + z * (x - cxw), 960 + z * (y - cyw)
            lab("$1B FEE PAID", 30, NAVY_C, 876, sy + 104, ap, tr=2)
            lab("20 DEC 2023", 24, (110, 70, 16), 876, sy + 140, ap, tr=2)
            lab("$20B ACQUISITION", 26, (205, 210, 225), 540, 1060, ap, tr=2)
            lab("NEVER CLOSED", 40, (232, 234, 242), 540, 1098, ap, role="display", tr=1)
        # narration typography
        if t < T["L2"]:
            y_ = block(img, "Adobe never bought Figma.", "display", 80, IVORY, 88, 190, 1, width=920)
            text(img, "It still paid $1 billion.", "display", 84, GOLD, 88, y_ - 4, 1, shadow=DARK)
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
            cv2.imwrite(str(work / f"v38_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return dict(total=total, T={k: round(v, 2) for k, v in T.items()})

    zips = [T["zip0"] + (T["zip1"] - T["zip0"]) * i / 10 for i in range(10)]
    unz = [T["unz0"] + (T["unz1"] - T["unz0"]) * i / 10 for i in range(10)]
    events = [(0.05, "glow", .5), (.12, "slide", .45), (T["rew0"], "rewind", .55), (T["rew1"] - .1, "clink", .45),
              (T["L2"], "slide", .7)] + [(x, "clink", .3) for x in zips] + \
             [(T["zip1"], "settle", .5), (T["L3"] + .1, "glow", .4), (T["cond"] - .2, "lock", .7),
              (T["L4"] + .3, "settle", .4), (T["concerns"] - .45, "stamp", .8), (T["concerns"] - .4, "clink", .4),
              (T["concerns"] + .55, "stamp", .7), (T["concerns"] + .6, "clink", .4),
              (T["called"] + .05, "crack", .55)] + [(x, "shard", .2) for x in unz] + \
             [(T["unz0"] + .1, "rewind", .6), (T["part1"] - .3, "settle", .6), (T["toA"], "slide", .4),
              (T["go"] - .05, "lock", .6), (T["go"] + .05, "rewind", .55), (T["dock"], "zero", 1.0), (T["dock"] + .02, "clink", .6)]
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
