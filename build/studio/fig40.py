"""Adobe-Figma V4.0 (21 Dec 2026): studio-figma40.mp4. The spiral of certificates.

Animation-first idea: the proposed deal is a turning sculpture. Twenty engraved $1B certificates (ten gold CASH notes,
ten blue STOCK certificates) rise one by one out of Adobe's engraved plinth and wind upward in a turning spiral toward
Figma's cartouche: the proposed $20B, climbing. The fee is not in the spiral: a gold contractual seal beside the plinth
opens like two doors and reveals the coin. Competition concerns: the spiral slows, stalls one turn short of Figma, its
last certificates hovering, unable to seat. Mutual termination: the spiral unwinds from the top, spinning faster as each
certificate winds back down into Adobe, until only empty rings remain. Then the coin rises from its seal up through
those empty rings, coming toward the camera on the near side and away on the far side, and sets into Figma's
cartouche, whose letters bounce. Script and duration as V3.9 (17.6 s).

    python3 build/studio/fig40.py [--stills json]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from dealv2 import wrap, block, show, IVORY, GOLD, MUTED, DARK
from fig35 import rgba, surface, over, to_sprite, paste, tsprite, background
from fig36 import paste_quad

F, E = C.F, C.E
CTA = "Send this to someone who thinks failed deals cost nothing."
GOLD_C, NAVY_C, IVORY_C, AMBER_C = (232, 190, 104), (16, 28, 58), (242, 234, 218), (232, 128, 30)
CX, BASE_Y, TOP_Y, R = 540, 1250, 870, 250       # spiral axis, lowest and highest certificate, radius
CW, CH = 250, 140                                  # certificate size
N = 20
FIG_Y = 700                                        # Figma's cartouche (the spiral's destination)
SEAL = (172, 1330)                                 # the contract seal, beside Adobe's plinth
COIN_R = 58


def eio(x):
    return ease_io(min(1, max(0, x)))


def guilloche(c, x, y, w, h, col, a, n=4):
    c.set_line_width(.8)
    for k in range(n):
        c.set_source_rgba(*rgba(col, a)); c.move_to(x, y + h / 2)
        for i in range(0, int(w) + 1, 4):
            c.line_to(x + i, y + h / 2 + (h / 2 - 2) * math.sin(i / 9 + k * 1.3) * math.cos(i / 31 + k))
        c.stroke()


def certificate(cash, back=False):
    s, c = surface(CW, CH)
    if back:
        top, bot, line = (60, 52, 40), (30, 26, 20), (120, 100, 70)
        if not cash:
            top, bot, line = (30, 44, 80), (14, 22, 44), (80, 100, 150)
    elif cash:
        top, bot, line = (250, 226, 160), (200, 150, 62), (120, 80, 22)
    else:
        top, bot, line = (92, 140, 230), (26, 54, 128), (200, 220, 255)
    g = cairo.LinearGradient(0, 0, CW, CH); g.add_color_stop_rgba(0, *rgba(top)); g.add_color_stop_rgba(1, *rgba(bot))
    c.rectangle(0, 0, CW, CH); c.set_source(g); c.fill()
    for inset, wd in ((7, 2), (13, .8)):
        c.rectangle(inset, inset, CW - 2 * inset, CH - 2 * inset); c.set_source_rgba(*rgba(line, .9)); c.set_line_width(wd); c.stroke()
    if not back:
        guilloche(c, 18, 18, CW - 36, 18, line, .55); guilloche(c, 18, CH - 36, CW - 36, 18, line, .55)
        c.set_line_width(.6)
        for i in range(24):
            a = i / 24 * 2 * math.pi
            c.set_source_rgba(*rgba(line, .35)); c.arc(CW / 2 + 14 * math.cos(a), CH / 2 + 14 * math.sin(a), 30, 0, 2 * math.pi); c.stroke()
    img = to_sprite(s)
    if not back:
        ink = (96, 60, 12) if cash else (236, 242, 255)
        paste(img, tsprite("$1B", "display", 50, ink, 0), CW / 2, CH / 2 + 2)
        paste(img, tsprite("CASH" if cash else "STOCK", "headline", 15, ink, 6), CW / 2, 34)
    return img


def plinth():
    w, h = 500, 150
    s, c = surface(w, h)
    c.save(); c.translate(w / 2, 46); c.scale(1, .22)
    c.arc(0, 0, 230, 0, 2 * math.pi); c.restore()
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgba(0, *rgba((52, 80, 140))); g.add_color_stop_rgba(1, *rgba((14, 24, 54)))
    c.set_source(g); c.fill()
    c.rectangle(10, 46, w - 20, 74); c.set_source(g); c.fill()
    c.save(); c.translate(w / 2, 120); c.scale(1, .22); c.arc(0, 0, 240, 0, math.pi); c.restore()
    c.set_source(g); c.fill()
    c.save(); c.translate(w / 2, 46); c.scale(1, .22); c.arc(0, 0, 230, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*rgba(GOLD_C)); c.set_line_width(3); c.stroke()
    for yy in (60, 112):
        c.move_to(14, yy); c.line_to(w - 14, yy); c.set_source_rgba(*rgba(GOLD_C, .7)); c.set_line_width(1.5); c.stroke()
    img = to_sprite(s)
    paste(img, tsprite("ADOBE", "display", 46, IVORY_C, 18), w / 2, 88)
    return img


def cartouche():
    w, h = 560, 150
    s, c = surface(w, h)
    c.save(); c.translate(w / 2, h / 2); c.scale(w / 2 - 6, h / 2 - 6); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    g = cairo.LinearGradient(0, 0, 0, h); g.add_color_stop_rgba(0, *rgba((250, 244, 230))); g.add_color_stop_rgba(1, *rgba((208, 194, 166)))
    c.set_source(g); c.fill()
    for k, wd in ((1.0, 4), (.92, 1.2)):
        c.save(); c.translate(w / 2, h / 2); c.scale((w / 2 - 6) * k, (h / 2 - 6) * k); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*rgba((176, 132, 58))); c.set_line_width(wd); c.stroke()
    return to_sprite(s)


def seal_half(left):
    r = 96
    s, c = surface(r + 6, 2 * r + 12)
    cx = r + 3 if left else 3
    c.save()
    c.rectangle(0, 0, r + 6, 2 * r + 12); c.clip()
    for i in range(32):
        a = i / 32 * 2 * math.pi
        rr = r if i % 2 == 0 else r - 9
        (c.move_to if i == 0 else c.line_to)(cx + rr * math.cos(a), r + 6 + rr * math.sin(a))
    c.close_path()
    g = cairo.RadialGradient(cx - 25, r - 20, 5, cx, r + 6, r); g.add_color_stop_rgba(0, *rgba((255, 232, 168))); g.add_color_stop_rgba(1, *rgba((170, 116, 36)))
    c.set_source(g); c.fill()
    c.arc(cx, r + 6, r - 26, 0, 2 * math.pi); c.set_source_rgba(*rgba((110, 72, 18))); c.set_line_width(2); c.stroke()
    c.restore()
    img = to_sprite(s)
    if left:
        paste(img, tsprite("\u00a7", "display", 70, (100, 64, 14), 0), cx, r + 8)
    return img


def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["figma40"]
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
    T["b0"], T["b1"] = 1.35, T["L3"] + .3                # the spiral builds (from the end of the hook)
    T["open"] = T["cond"] - .1                            # the seal opens
    T["u0"], T["u1"] = T["called"] - .05, T["called"] + 1.2   # the unwinding
    T["go"] = T["died"] - .2
    T["dock"] = T["survived"] - .05

    bg = background()
    # a large faint engraved rosette behind the spiral: the environment the deal is built in
    s, c = surface()
    for k in range(3):
        for i in range(90):
            a = i / 90 * 2 * math.pi
            c.set_source_rgba(*rgba(GOLD_C, .035)); c.set_line_width(1)
            c.arc(CX + (120 + 40 * k) * math.cos(a), 960 + (120 + 40 * k) * math.sin(a), 300 + 60 * k, 0, 2 * math.pi); c.stroke()
    bg = over(bg, s)
    CERT = [certificate(k % 2 == 0) for k in range(N)]
    BACK = [certificate(k % 2 == 0, back=True) for k in range(N)]
    PL, CART = plinth(), cartouche()
    SL, SR = seal_half(True), seal_half(False)
    FIGMA = [tsprite(ch, "display", 80, NAVY_C, 0) for ch in "FIGMA"]
    coins = [cv2.imread(str(C.BUILD / "out" / "studio-figma34" / "coin" / f"c{i:02d}.png"), cv2.IMREAD_UNCHANGED) for i in range(25)]
    STEP = (BASE_Y - TOP_Y) / (N - 1)

    def rot(t):
        """Spiral angle: steady while it builds, slowing to a stall under the concerns, spinning fast as it unwinds."""
        a = 1.1 * t
        stall = eio(prog(t, T["concerns"] - .6, 1.1))
        a -= 1.1 * stall * max(0, t - (T["concerns"] - .6)) * .9
        a += 4.5 * max(0, t - T["u0"]) ** 2 * (t > T["u0"])
        return a

    def slot(i, t):
        a = rot(t) + i * (2 * math.pi / 10) * 1.0
        y = BASE_Y - i * STEP
        return a, CX + R * math.sin(a), y + 38 * math.cos(a), math.cos(a)

    def cert_state(i, t):
        """(x, y, angle, depth, alpha, scale) or None."""
        a, x, y, z = slot(i, t)
        span = T["b1"] - T["b0"]
        t_in = T["b0"] + i * span / N
        k = ease_out(prog(t, t_in, .45))
        if k <= 0:
            return None
        if i >= N - 2:                                                # the last two hover under the concerns
            y -= 26 * eio(prog(t, T["concerns"] - .5, .5)) * (t < T["u0"])
            y += 8 * math.sin(t * 9) * eio(prog(t, T["concerns"] - .5, .5)) * (t < T["u0"])
        u = prog(t, T["u0"] + (N - 1 - i) * .045, .5)                 # unwinding: back down into Adobe
        if u > 0:
            ku = eio(u)
            y = y + (BASE_Y + 40 - y) * ku
            x = CX + (x - CX) * (1 - ku)
            if u >= 1:
                return None
            return x, y, a, z, 1 - ku ** 3, 1 - .6 * ku
        # rising out of the plinth into its place
        y = (BASE_Y + 40) + (y - BASE_Y - 40) * k
        x = CX + (x - CX) * k
        return x, y, a, z, min(1, k * 2), .55 + .45 * k

    def coin_state(t):
        if t < 1.3:                                                    # the hook: a huge coin
            k = eio(prog(t, .35, .95))
            return CX + (SEAL[0] - CX) * k, 980 + (SEAL[1] - 980) * k, COIN_R * (4.0 + (1 - 4.0) * k), 12, 1.0
        if t < T["open"]:
            return None                                               # inside the closed seal
        if t < T["go"]:
            k = ease_out(prog(t, T["open"] + .1, .5))
            return SEAL[0], SEAL[1] - 10 * k, COIN_R * (.85 + .15 * k), 12 + int(round(3 * math.sin(t * 1.7))), 1.0
        u = prog(t, T["go"], T["dock"] - T["go"])
        k = eio(u)
        # up through the empty rings: one and a half turns around the axis, near side bigger
        ang = -math.pi / 2 + k * 3 * math.pi
        rr = R * (1 - k) * min(1, u * 4)
        x0 = SEAL[0] + (CX - SEAL[0]) * min(1, u * 4)
        x = x0 + rr * math.sin(ang) * (u > .25)
        y = SEAL[1] + (FIG_Y - 128 - SEAL[1]) * k
        z = math.cos(ang) * (1 - k)
        r = COIN_R * (1 + .45 * z) * (1 + .15 * math.sin(k * math.pi))
        b = prog(t, T["dock"], .3); y -= 12 * math.sin(b * math.pi) * (b < 1)
        return x, y, r, 12 + int(round(8 * math.sin(ang))) * (u < 1), 1.0

    def frame_at(t):
        img = bg.copy()
        # Figma's cartouche at the top: the destination the deal climbs toward
        fa = ease_out(prog(t, 1.0, .5))
        paste(img, CART, CX, FIG_Y, 0, 1, fa)
        x = CX - 200
        for i, ch in enumerate(FIGMA):
            q = t - T["dock"] - i * .06
            bounce = 26 * math.sin(q / .45 * math.pi) * (1 - q / .45) if 0 < q < .45 else 0
            paste(img, ch, x + i * 100, FIG_Y - bounce + 2, 0, 1, fa)
        # the gap between the spiral's top and Figma: amber while it cannot close
        if T["concerns"] - .6 <= t < T["u0"] + .3:
            am = ease_out(prog(t, T["concerns"] - .6, .4)) * (1 - prog(t, T["u0"], .3))
            s2, c2 = surface()
            g = cairo.RadialGradient(CX, TOP_Y - 20, 5, CX, TOP_Y - 20, 260)
            g.add_color_stop_rgba(0, *rgba(AMBER_C, .45 * am)); g.add_color_stop_rgba(1, *rgba(AMBER_C, 0))
            c2.arc(CX, TOP_Y - 20, 260, 0, 2 * math.pi); c2.set_source(g); c2.fill()
            img = over(img, s2)
        # empty rings: the spiral's path once the deal has unwound (and in the hook, faintly)
        ring_a = prog(t, T["u0"] + .6, .7) if t >= T["L2"] else 0.0
        if ring_a > 0:
            s3, c3 = surface()
            c3.set_dash([6, 8]); c3.set_line_width(1.6)
            for k in range(0, N, 2):
                yy = BASE_Y - k * STEP
                lit = 0.0
                cs = coin_state(t)
                if cs is not None and T["go"] <= t:
                    lit = math.exp(-((cs[1] - yy) / 60) ** 2)
                c3.set_source_rgba(*rgba((255, 214, 120) if lit > .2 else IVORY_C, (.22 + .6 * lit) * ring_a))
                c3.save(); c3.translate(CX, yy); c3.scale(1, .15); c3.arc(0, 0, R + CW / 2 * .3, 0, 2 * math.pi); c3.restore(); c3.stroke()
            img = over(img, s3)
        # Adobe's plinth (the spiral's source)
        pa = ease_out(prog(t, .9, .5))
        paste(img, PL, CX, BASE_Y + 92, 0, 1, pa)
        # the certificates, far side first
        items = []
        for i in range(N):
            st = cert_state(i, t)
            if st is not None:
                items.append((st[3], i, st))
        for z, i, (x, y, a, zz, al, sc) in sorted(items):
            ca = math.cos(a)
            hw = CW / 2 * max(.04, abs(ca)) * sc * (1 + .12 * zz)
            hh = CH / 2 * sc * (1 + .12 * zz)
            sk = 14 * math.sin(a) * sc
            q = [(x - hw, y - hh - sk), (x + hw, y - hh + sk), (x + hw, y + hh + sk), (x - hw, y + hh - sk)]
            spr = CERT[i] if ca > 0 else BACK[i][:, ::-1]
            shade = .55 + .45 * (zz + 1) / 2
            paste_quad(img, spr, q, al * min(1, .4 + shade))
        # the contract seal beside the plinth: two halves open like doors
        if t >= 1.0 and t < T["go"] + .4:
            sa = ease_out(prog(t, 1.0, .4)) * (1 - prog(t, T["go"], .4))
            op = eio(prog(t, T["open"], .55))
            for spr, side in ((SL, -1), (SR, 1)):
                sxs = max(.05, 1 - .9 * op)
                s_ = cv2.resize(spr, (max(2, int(spr.shape[1] * sxs)), spr.shape[0]))
                xx = SEAL[0] + side * (spr.shape[1] / 2 * sxs + 60 * op)
                paste(img, s_, xx, SEAL[1], 0, 1, sa)
        # the coin
        cs = coin_state(t)
        if cs is not None:
            x, y, r, idx, al = cs
            sp = coins[max(0, min(24, idx))]
            if T["go"] <= t < T["dock"]:
                for j in range(1, 5):
                    p = coin_state(t - j * .03)
                    if p is not None:
                        paste(img, sp, p[0], p[1], 0, (p[2] * 2) / (sp.shape[0] * .74), .12 * (5 - j) / 4)
            paste(img, sp, x, y, 0, (r * 2) / (sp.shape[0] * .74), al)
        if t >= T["dock"]:
            s4, c4 = surface()
            for j in range(3):
                pr = prog(t, T["dock"] + j * .1, .9)
                if 0 < pr < 1:
                    c4.set_source_rgba(*rgba((255, 214, 120), (1 - pr) ** 1.5 * .8)); c4.set_line_width(3 - 2 * pr)
                    c4.save(); c4.translate(CX, FIG_Y - 100); c4.scale(1, .3); c4.arc(0, 0, 300 + 300 * ease_out(pr), 0, 2 * math.pi); c4.restore(); c4.stroke()
            img = over(img, s4)
        # headline field
        top = img[:500].astype(np.float32)
        a = (np.clip(1 - (np.arange(500) - 60) / 450, 0, 1) ** 1.3 * .75)[:, None, None]
        img[:500] = (top * (1 - a) + np.array((40, 20, 9), np.float32) * a).astype(np.uint8)

        def lab(s_, size, rgb, cx_, cy_, al, role="headline", tr=3):
            if al > .01:
                text(img, s_, role, size, rgb, cx_, cy_, al, anchor="c", tracking=tr, shadow=DARK)
        # scene labels (readable sizes)
        if T["bil"] - .3 <= t < T["u0"]:
            la = ease_out(prog(t, T["bil"] - .3, .3))
            la *= 1 - prog(t, T["L3"] - .2, .2)
            lab("$10B CASH  +  $10B STOCK, PROPOSED", 34, GOLD, CX, 520, la, tr=1)
        if T["open"] <= t < T["go"]:
            la = ease_out(prog(t, T["open"] + .2, .3))
            lab("$1B FEE", 36, GOLD, SEAL[0] + 10, SEAL[1] - 136, la, tr=3)
            lab("SEPARATE, CONDITIONAL", 24, IVORY, SEAL[0] + 30, SEAL[1] - 178, la, tr=2)
        if T["dock"] + .25 <= t:
            ap = ease_out(prog(t, T["dock"] + .25, .4))
            lab("$1B FEE PAID  \u00b7  20 DEC 2023", 34, GOLD, CX, FIG_Y + 110, ap, tr=2)
            lab("$20B ACQUISITION: NEVER CLOSED", 32, (214, 218, 232), CX, BASE_Y - 20, ap, tr=2)
        # narration typography
        if t < T["L2"]:
            y_ = block(img, "Adobe never bought Figma.", "display", 80, IVORY, 88, 160, 1, width=920)
            text(img, "It still paid $1 billion.", "display", 84, GOLD, 88, y_ - 4, 1, shadow=DARK)
        elif t < T["L3"]:
            a_ = show(t, T["L2"], T["L3"])
            text(img, "15 SEP 2022", "headline", 36, MUTED, 92, 166, a_, tracking=8)
            y_ = block(img, "Adobe offered about", "display", 72, IVORY, 88, 212, a_, width=940)
            text(img, "$20 billion for Figma.", "display", 80, GOLD, 88, y_ - 6, a_, shadow=DARK)
        elif t < T["L4"]:
            a_ = show(t, T["L3"], T["L4"])
            y_ = block(img, "The contract included a conditional", "display", 64, IVORY, 88, 166, a_)
            text(img, "$1 billion termination fee.", "display", fit("$1 billion termination fee.", "display", 80, 900), GOLD, 88, y_ - 6, a_, shadow=DARK)
        elif t < T["called"] - .05:
            a_ = show(t, T["L4"], T["called"] - .05)
            y_ = block(img, "Regulators raised concerns.", "display", 80, IVORY, 88, 166, a_)
            ar = a_ * ease_out(prog(t, T["concerns"] - .3, .3))
            text(img, "EU and UK competition concerns,", "headline", 38, (255, 196, 120), 92, y_ + 4, ar, shadow=DARK)
            text(img, "Nov 2023. Not a final ruling.", "headline", 38, IVORY, 92, y_ + 50, ar, shadow=DARK)
        elif t < T["L5"] - .1:
            a1 = show(t, T["called"] - .05, T["L5"] - .1)
            y_ = block(img, "The deal was called off.", "display", 80, IVORY, 88, 166, a1)
            text(img, "Mutual termination, 17 Dec 2023", "headline", 40, IVORY, 92, y_ + 8, a1, shadow=DARK)
        else:
            a_ = ease_out(prog(t, T["L5"] - .1, .2))
            y_ = block(img, "The deal died.", "display", 66, IVORY, 88, 130, a_)
            a2 = ease_out(prog(t, T["survived"] - .5, .3))
            y_ = block(img, "The payment obligation survived.", "display", 70, GOLD, 84, y_ + 2, a2, width=920)
            if t < T["survived"] - .2:
                text(img, "$1 billion paid in cash, 20 Dec 2023", "headline", 38, IVORY, 92, y_ + 6, a_, shadow=DARK)
            ac = ease_out(prog(t, T["survived"] + .05, .3))
            for i, ln in enumerate(wrap(CTA, "headline", 44, 900)):
                text(img, ln, "headline", 44, IVORY, 92, y_ + 8 + i * 52, ac, shadow=DARK)
        return img

    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"v40_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return dict(total=total, T={k: round(v, 2) for k, v in T.items()})

    span = T["b1"] - T["b0"]
    rises = [T["b0"] + i * span / N for i in range(0, N, 2)]
    unw = [T["u0"] + (N - 1 - i) * .045 for i in range(N - 1, -1, -3)]
    events = [(0.05, "glow", .5), (.4, "slide", .5), (1.25, "lock", .6)] + [(x, "paper", .45) for x in rises] + \
             [(T["b1"] + .2, "settle", .5), (T["open"], "lock", .8), (T["open"] + .25, "clink", .6),
              (T["concerns"] - .5, "rewind", .35), (T["concerns"] + .2, "stamp", .55), (T["concerns"] + .8, "stamp", .45),
              (T["u0"], "crack", .45)] + [(x, "paper", .5) for x in unw] + \
             [(T["u1"] - .2, "settle", .6), (T["go"], "rewind", .55), (T["dock"], "zero", 1.0), (T["dock"] + .02, "clink", .6)]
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
