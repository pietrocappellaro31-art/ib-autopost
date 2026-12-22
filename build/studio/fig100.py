"""Adobe-Figma V10.0 (22 Dec 2026): studio-figma100.mp4. The engraved deal machine.

Engine change (the V9 audit): earlier versions laid out documents and changed captions over them; here every narrative
beat is a change of state in ONE mechanism, and one model drives the picture, the counter and the sound:
  - two engraved gears, ADOBE and FIGMA, each turning on its own (independent companies);
  - the deal: twenty gold links ($1B each) slide out of Adobe's gear and lock one by one into an arch over to Figma;
    the counter in the arch is the number of locked links ($1B ... $20B PROPOSED); once the arch is whole Figma's gear
    turns in step with Adobe's; a latch at Figma's end waits to close (the deal never closed);
  - the fee: the coin, in its own clasp on its own cable from Adobe (separate from the arch, conditional);
  - concerns: the latch tries to close and is pushed back, three times; the machine stutters;
  - termination (signature): the latch flips open and the links unlock in reverse, sliding back into Adobe, the
    counter running down to zero; Figma's gear returns to its own pace; both gears keep turning;
  - payment: the cable pulls the clasp open, the coin rolls down its rail into Figma's ring, PAID TO FIGMA.
Everything is drawn here (no photographs); the coin is our studio coin.

    python3 build/studio/fig100.py [--stills json]
"""
import argparse, json, math, os, subprocess

import cairocffi as cairo
import cv2
import numpy as np

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS
from dealv2 import wrap
from fig35 import rgba, surface, to_sprite, paste, tsprite

F, E = C.F, C.E
CTA = "Send this to someone who thinks failed deals cost nothing."
IVORY_T, GOLD_T = (246, 238, 220), (232, 192, 110)
GOLD, GOLD_D, CHAMP, NAVY, BURG, COPPER = (214, 170, 92), (128, 86, 22), (236, 204, 140), (18, 30, 60), (128, 36, 46), (184, 108, 64)
RES = 2
GA, GF, GR = (200, 940), (880, 940), 150            # the two gears
AC, AR = (540, 940), 360                              # the arch
NL = 20                                               # $1B links
CR = (540, 1290)                                      # the coin's cradle
RING = (800, 1480)                                    # Figma's ring
COIN_R = 72


def eio(x):
    return ease_io(min(1, max(0, x)))


def lerp(a, b, k):
    return a + (b - a) * k


def arc_pt(th):
    return AC[0] + AR * math.cos(th), AC[1] - AR * math.sin(th)


def arc_ang(th):
    """Screen rotation (clockwise) of the tangent, travelling toward Figma (decreasing th)."""
    return math.atan2(math.cos(th), math.sin(th))


PHI = next(math.radians(d / 10) for d in range(900, 0, -1)
           if math.hypot(arc_pt(math.radians(d / 10))[0] - GF[0], arc_pt(math.radians(d / 10))[1] - GF[1]) < GR + 6)
TH0, TH1 = math.pi - PHI, PHI
SLOT = [TH0 - (i + .5) * (TH0 - TH1) / NL for i in range(NL)]


# ---------------------------------------------------------------- assets, drawn once
def engraved_ground():
    """Midnight navy with a guilloche engraving, a burgundy breath at the edges (BGR)."""
    s, c = surface()
    g = cairo.RadialGradient(540, 900, 60, 540, 1000, 1250)
    g.add_color_stop_rgba(0, *rgba((30, 46, 84))); g.add_color_stop_rgba(.65, *rgba((14, 22, 46))); g.add_color_stop_rgba(1, *rgba((40, 16, 26)))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    c.set_line_width(.7)
    for k in range(70):                                              # concentric guilloche waves round the machine
        r0 = 120 + k * 16
        c.new_path()
        for j in range(721):
            a = j / 720 * 2 * math.pi
            r = r0 + 5 * math.sin(a * 18 + k * .5) + 3 * math.sin(a * 7 - k)
            x, y = 540 + r * math.cos(a), 1040 + r * math.sin(a) * 1.15
            c.line_to(x, y) if j else c.move_to(x, y)
        c.set_source_rgba(*rgba(GOLD, .055 if k % 4 else .1)); c.stroke()
    img = to_sprite(s)[..., :3].copy()
    n = cv2.GaussianBlur(np.random.default_rng(2).normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.0)
    img = np.clip(img.astype(np.float32) * (1 + .05 * n[..., None]), 0, 255).astype(np.uint8)
    return img


def gear_ring():
    """The turning part of a gear: teeth, rim, spokes and engraving (BGRA, RES x)."""
    R = GR + 22
    sz = int(2 * R * RES + 8)
    s, c = surface(sz, sz)
    c.translate(sz / 2, sz / 2); c.scale(RES, RES)
    nt = 28
    c.new_path()
    for k in range(nt * 4 + 1):
        a = k / (nt * 4) * 2 * math.pi
        r = GR + 20 if (k % 4) in (1, 2) else GR + 2
        c.line_to(r * math.cos(a), r * math.sin(a))
    c.close_path()
    g = cairo.LinearGradient(-R, -R, R, R)
    g.add_color_stop_rgba(0, *rgba((250, 222, 156))); g.add_color_stop_rgba(.5, *rgba((196, 148, 70))); g.add_color_stop_rgba(1, *rgba((120, 78, 26)))
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*rgba((90, 56, 14), .9)); c.set_line_width(1); c.stroke()
    c.arc(0, 0, GR - 14, 0, 2 * math.pi); c.set_source_rgba(*rgba((16, 26, 54))); c.fill()
    c.set_line_width(.6)
    for k in range(48):                                             # engraved rosette on the face
        c.save(); c.rotate(k * math.pi / 48); c.scale(1, .38); c.arc(0, 0, GR - 26, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*rgba(GOLD, .28)); c.stroke()
    for k in range(6):                                              # spokes
        c.save(); c.rotate(k * math.pi / 3)
        c.rectangle(52, -7, GR - 66, 14); c.set_source_rgba(*rgba((210, 164, 84), .95)); c.fill()
        c.restore()
    c.arc(0, 0, GR - 14, 0, 2 * math.pi); c.set_source_rgba(*rgba(GOLD, .9)); c.set_line_width(2.5); c.stroke()
    c.arc(0, 0, GR - 22, 0, 2 * math.pi); c.set_source_rgba(*rgba(GOLD, .5)); c.set_line_width(.8); c.stroke()
    return to_sprite(s)


def gear_hub(name):
    """The still centre of a gear with the company's name (never turns, always upright)."""
    sz = 2 * 82 * RES + 8
    s, c = surface(sz, sz)
    c.translate(sz / 2, sz / 2); c.scale(RES, RES)
    g = cairo.RadialGradient(-22, -26, 6, 0, 0, 82)
    g.add_color_stop_rgba(0, *rgba((48, 70, 118))); g.add_color_stop_rgba(1, *rgba((12, 20, 42)))
    c.arc(0, 0, 80, 0, 2 * math.pi); c.set_source(g); c.fill()
    for rr, lw in ((78, 2.6), (70, .8)):
        c.arc(0, 0, rr, 0, 2 * math.pi); c.set_source_rgba(*rgba(CHAMP, .95)); c.set_line_width(lw); c.stroke()
    img = to_sprite(s)
    paste(img, tsprite(name, "display", 30 * RES, CHAMP, 2 * RES), sz / 2, sz / 2)
    return img


def gear_light():
    """Fixed lamp light over a turning gear: highlight upper left, shade lower right (BGRA overlay)."""
    R = GR + 22
    sz = int(2 * R * RES + 8)
    s, c = surface(sz, sz)
    c.translate(sz / 2, sz / 2); c.scale(RES, RES)
    g = cairo.LinearGradient(-R, -R, R, R)
    g.add_color_stop_rgba(0, 1, 1, .9, .16); g.add_color_stop_rgba(.5, 1, 1, 1, 0); g.add_color_stop_rgba(1, 0, 0, .05, .3)
    c.arc(0, 0, GR + 20, 0, 2 * math.pi); c.set_source(g); c.fill()
    return to_sprite(s)


def link_sprite():
    w, h = 40, 26
    s, c = surface(w * RES + 4, h * RES + 4)
    c.translate(2, 2); c.scale(RES, RES)
    k = 5
    c.new_path(); c.move_to(k, 0); c.line_to(w - k, 0); c.line_to(w, k); c.line_to(w, h - k); c.line_to(w - k, h); c.line_to(k, h); c.line_to(0, h - k); c.line_to(0, k); c.close_path()
    g = cairo.LinearGradient(0, 0, 0, h)
    g.add_color_stop_rgba(0, *rgba((252, 226, 160))); g.add_color_stop_rgba(.45, *rgba((214, 168, 86))); g.add_color_stop_rgba(1, *rgba((128, 84, 26)))
    c.set_source(g); c.fill_preserve(); c.set_source_rgba(*rgba((96, 60, 14))); c.set_line_width(.8); c.stroke()
    c.rectangle(6, 5, w - 12, h - 10); c.set_source_rgba(*rgba((120, 80, 22), .6)); c.set_line_width(.6); c.stroke()
    for x in (11, 20, 29):
        c.arc(x, h / 2, 2.2, 0, 2 * math.pi); c.set_source_rgba(*rgba((110, 70, 18), .7)); c.fill()
    return to_sprite(s)


def blob(rw, rh, a=150, blur=9):
    sp = np.zeros((int(rh * 2 + blur * 6), int(rw * 2 + blur * 6), 4), np.uint8)
    cv2.ellipse(sp, (sp.shape[1] // 2, sp.shape[0] // 2), (int(rw), int(rh)), 0, 0, 360, (6, 6, 12, a), -1, cv2.LINE_AA)
    return cv2.GaussianBlur(sp, (0, 0), blur)


# ---------------------------------------------------------------- the film
def render(stills=None):
    os.environ["REEL_NO_ASK"] = "1"
    film = F.FILMS["figma100"]
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    w = lambda k, wd, n=0, end=False: C.w(tl, k, wd, n, end)
    total = tl["total"]
    T = dict(paid=w("L1", "paid"), offered=w("L1", "offered"), bil=w("L1", "billion", 1, True), plus=w("L1", "plus"),
             cond=w("L1", "conditional"), fee=w("L1", "fee"), L3=tl["lines"]["L3"]["a"], concerns=w("L3", "concerns"),
             deal=w("L3", "deal"), died=w("L3", "died"), payment=w("L3", "payment"), survived=w("L3", "survived"))
    T["pull0"], T["pull1"] = 1.55, 3.1
    T["link0"] = 3.15
    T["lstep"] = (T["bil"] - .35 - T["link0"]) / (NL - 1)
    T["whole"] = T["link0"] + (NL - 1) * T["lstep"] + .3
    T["cable0"] = T["plus"] - .05
    T["tries"] = [T["L3"] + .45, T["concerns"] - .05, T["concerns"] + .6]
    T["open"] = T["deal"] - .1
    T["back0"] = T["open"] + .25
    T["bstep"] = .045
    T["empty"] = T["back0"] + (NL - 1) * T["bstep"] + .3
    T["release"] = T["empty"] + .05
    T["roll0"], T["roll1"] = T["release"] + .2, T["release"] + 1.05
    T["lit"] = T["roll1"] + .15
    T["cta"] = T["survived"] + .45
    T["link_t"] = [T["link0"] + i * T["lstep"] for i in range(NL)]
    T["back_t"] = [T["back0"] + (NL - 1 - i) * T["bstep"] for i in range(NL)]

    GROUND = engraved_ground()
    RING_SP, LIGHT = gear_ring(), gear_light()
    HUB_A, HUB_F = gear_hub("ADOBE"), gear_hub("FIGMA")
    LINK = link_sprite()
    coins = [cv2.imread(str(C.BUILD / "out" / "studio-figma34" / "coin" / f"c{i:02d}.png"), cv2.IMREAD_UNCHANGED) for i in range(25)]
    SH_GEAR, SH_COIN, SH_LINK = blob(GR + 18, GR + 18, 150, 14), blob(70, 22, 170, 8), blob(20, 10, 120, 4)
    LBL = dict(paid=tsprite("PAID TO FIGMA", "display", 36 * RES, CHAMP, 4 * RES), amt=tsprite("$1 billion in cash", "display", 30 * RES, IVORY_T, 0),
               date=tsprite("20 December 2023", "headline", 22 * RES, (210, 200, 186), 2 * RES),
               cond=tsprite("CONDITIONAL  \u00b7  IF TERMINATED", "headline", 13 * RES, CHAMP, 4 * RES),
               prop=tsprite("PROPOSED", "headline", 18 * RES, CHAMP, 8 * RES), figma=tsprite("FIGMA", "headline", 13 * RES, CHAMP, 6 * RES),
               illus=tsprite("ILLUSTRATION", "headline", 9 * RES, (200, 190, 170), 5 * RES))
    CNT = {k: tsprite(f"${k}B", "display", 92 * RES, CHAMP, 0) for k in range(0, NL + 1)}

    # one model for the deal: how many links are locked, and where each link is
    def link_pos(i, t):
        """(theta, alpha) of link i, or None when it is inside Adobe's gear."""
        ta, tb = T["link_t"][i], T["back_t"][i]
        if t < ta or t > tb + .3:
            return None
        k = eio(prog(t, ta, .32)) * (1 - eio(prog(t, tb, .3)))
        return lerp(TH0 + .05, SLOT[i], k)

    def locked(t):
        return sum(1 for i in range(NL) if T["link_t"][i] + .32 <= t < T["back_t"][i])

    tgrid = np.arange(0, total + .05, .005)

    def spd_a(t):
        stut = sum(math.exp(-((t - tt - .18) / .12) ** 2) for tt in T["tries"])
        return .55 * (1 - .75 * min(1, stut))

    def spd_f(t):
        k = eio(prog(t, T["whole"] - .1, .5)) * (1 - eio(prog(t, T["back0"] + .3, .9)))
        return lerp(.22, spd_a(t), k)

    ANG_A = np.cumsum([spd_a(t) * .005 for t in tgrid]); ANG_F = np.cumsum([spd_f(t) * .005 for t in tgrid])
    ang_a = lambda t: float(np.interp(t, tgrid, ANG_A)); ang_f = lambda t: float(np.interp(t, tgrid, ANG_F)) + .4

    def latch(t):
        """Latch angle above the closed position (rad): open, hovering, trying, flipped wide."""
        a = 1.25 - .8 * eio(prog(t, T["whole"], .5))                  # comes down once the arch is whole: waiting to close
        for tt in T["tries"]:
            p = prog(t, tt, .36)
            if 0 < p < 1:
                a -= .42 * math.sin(p * math.pi) * (1 if p < .5 else 1)
        a += 1.0 * eio(prog(t, T["open"], .3))
        return a

    def strain(t):
        return max([math.sin(math.pi * prog(t, tt, .36)) if 0 < prog(t, tt, .36) < 1 else 0 for tt in T["tries"]])

    d_roll = np.array([RING[0] - CR[0], RING[1] - CR[1]], np.float32)
    L_roll = float(np.linalg.norm(d_roll)); u_roll = d_roll / L_roll
    n_roll = np.array([-u_roll[1], u_roll[0]], np.float32)            # points down-left: the rail side

    def coin_state(t):
        """world x, y, radius, sprite index, screen rotation, lift."""
        if t < T["pull0"]:                                          # the hook: dropped in spinning, rings, settles
            d = prog(t, 0, .55)
            lift = (1 - ease_out(d)) * 1.0
            idx = 12 + int(round(12 * math.cos(t * 26) * math.exp(-t * 3.2)))
            b = prog(t, .55, .3); lift += .08 * math.sin(b * math.pi) * (b < 1)
            return CR[0], CR[1] - 60 * lift, COIN_R * (1 + .25 * lift), idx, .25 * math.sin(t * 1.3) * math.exp(-t), lift
        if t < T["roll0"]:
            ro = .04 * math.sin(t * 1.7)
            if T["cable0"] < t < T["cable0"] + 1.2:                    # tugged once when its cable arrives
                ro += .12 * math.sin(prog(t, T["cable0"] + .6, .5) * math.pi * 2) * math.exp(-max(0, t - T["cable0"] - .6) * 3)
            if T["release"] - .1 < t:
                ro += .08 * math.sin((t - T["release"]) * 20) * math.exp(-max(0, t - T["release"]) * 6)
            return CR[0], CR[1], COIN_R, 12, ro, 0.0
        k = prog(t, T["roll0"], T["roll1"] - T["roll0"])
        s = L_roll * (k ** 1.7)                                     # it accelerates down the rail
        if t > T["roll1"]:
            d = t - T["roll1"]
            s = L_roll + 14 * math.sin(d * 13) * math.exp(-d * 5)     # rocks in the ring and settles
        x, y = CR[0] + u_roll[0] * s, CR[1] + u_roll[1] * s
        return x, y, COIN_R, 12, s / L_roll * 2 * math.pi, 0.0

    KEYS = [(0, (540, 1290), 3.0, (540, 1180)), (T["pull0"], (540, 1270), 2.75, (540, 1180)),
            (T["pull1"], (540, 1010), 1.0, (540, 1010)), (T["whole"], (540, 1000), 1.04, (540, 1010)),
            (T["L3"], (600, 960), 1.08, (560, 1000)), (T["concerns"] + .9, (700, 900), 1.16, (600, 960)),
            (T["open"] + .3, (540, 1010), 1.0, (540, 1010)), (T["empty"], (560, 1060), 1.02, (540, 1040)),
            (T["roll1"] + .1, (780, 1380), 1.14, (540, 1180)), (total, (780, 1360), 1.2, (540, 1156))]

    def cam(t):
        for (t0, f0, z0, a0), (t1, f1, z1, a1) in zip(KEYS, KEYS[1:]):
            if t <= t1:
                k = eio((t - t0) / max(1e-3, t1 - t0))
                return (lerp(f0[0], f1[0], k), lerp(f0[1], f1[1], k)), lerp(z0, z1, k), (lerp(a0[0], a1[0], k), lerp(a0[1], a1[1], k))
        return KEYS[-1][1:]

    def frame_at(t):
        (fx, fy), z, (ax, ay) = cam(t)
        S = lambda p: ((p[0] - fx) * z + ax, (p[1] - fy) * z + ay)
        M = np.float32([[z, 0, ax - fx * z], [0, z, ay - fy * z]])
        img = cv2.warpAffine(GROUND, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if z > 1.6:                                                 # shallow focus in the macro
            img = cv2.GaussianBlur(img, (0, 0), (z - 1.6) * 2.2)
        sv = z / RES
        # --- vector parts in world space: rail, strut, ring, cable, clasp, latch
        s, c = surface()
        c.translate(ax - fx * z, ay - fy * z); c.scale(z, z)
        p0 = np.array(CR) + n_roll * (COIN_R + 4) - u_roll * 60; p1 = np.array(RING) + n_roll * (COIN_R + 4) - u_roll * 40
        for off, col, lw in ((3, (60, 40, 14), 9), (0, GOLD, 6), (-2, CHAMP, 1.5)):          # the rail
            c.move_to(*(p0 + n_roll * off)); c.line_to(*(p1 + n_roll * off)); c.set_source_rgba(*rgba(col, .95)); c.set_line_width(lw); c.stroke()
        for k in range(8):                                          # rail sleepers
            q = p0 + (p1 - p0) * (k + .5) / 8
            c.move_to(*(q + n_roll * 2)); c.line_to(*(q + n_roll * 14)); c.set_source_rgba(*rgba(GOLD_D, .8)); c.set_line_width(3); c.stroke()
        c.move_to(GF[0] - 20, GF[1] + GR + 10); c.line_to(RING[0] + 30, RING[1] - 104)  # Figma's strut down to its ring
        c.set_source_rgba(*rgba(GOLD_D, .9)); c.set_line_width(10); c.stroke()
        c.move_to(GF[0] - 20, GF[1] + GR + 10); c.line_to(RING[0] + 30, RING[1] - 104); c.set_source_rgba(*rgba(CHAMP, .6)); c.set_line_width(2); c.stroke()
        lit = ease_out(prog(t, T["lit"], .4))
        g = cairo.RadialGradient(RING[0] - 20, RING[1] - 26, 10, RING[0], RING[1], 104)
        g.add_color_stop_rgba(0, *rgba((40, 58, 100))); g.add_color_stop_rgba(1, *rgba((10, 18, 38)))
        c.arc(*RING, 100, 0, 2 * math.pi); c.set_source(g); c.fill()
        for rr, lw, a in ((100, 7, 1), (88, 1.2, .8)):
            c.arc(*RING, rr, 0, 2 * math.pi); c.set_source_rgba(*rgba(GOLD, a)); c.set_line_width(lw); c.stroke()
        if lit > 0:
            for rr, a in ((118, .18), (132, .1), (146, .05)):
                c.arc(*RING, rr, 0, 2 * math.pi); c.set_source_rgba(*rgba(CHAMP, a * lit)); c.set_line_width(10); c.stroke()
        ck = eio(prog(t, T["cable0"], .8))                          # Adobe's separate cable down to the clasp
        if ck > 0:
            taut = eio(prog(t, T["empty"] - .1, .2))
            P0 = (GA[0] + GR * .62, GA[1] + GR * .8); P3 = (CR[0], CR[1] - COIN_R - 16)
            sag = 120 * (1 - taut)
            P1 = (P0[0] + 60, P0[1] + 120 + sag); P2 = (P3[0] - 140, P3[1] + sag * .3)
            pts = []
            for j in range(41):
                u = j / 40 * ck
                b = [(1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3]
                pts.append((b[0] * P0[0] + b[1] * P1[0] + b[2] * P2[0] + b[3] * P3[0], b[0] * P0[1] + b[1] * P1[1] + b[2] * P2[1] + b[3] * P3[1]))
            for lw, col, a in ((6, (70, 46, 14), .9), (3.2, GOLD, 1), (1, CHAMP, .8)):
                c.move_to(*pts[0])
                for p in pts[1:]:
                    c.line_to(*p)
                c.set_source_rgba(*rgba(col, a)); c.set_line_width(lw); c.stroke()
        th = latch(t)                                              # the latch at Figma's end of the arch
        piv = arc_pt(TH1 - .01)
        base = arc_ang(TH1) + math.pi                               # pointing back along the arch when closed
        st = strain(t)
        ang = base + th
        c.save(); c.translate(*piv); c.rotate(ang)
        c.rectangle(0, -7, 78, 14); c.set_source_rgba(*rgba(lerp_col(GOLD, BURG, st * .9), 1)); c.fill()
        c.move_to(78, -7); c.line_to(92, 4); c.line_to(78, 7); c.close_path(); c.fill()
        c.restore()
        c.arc(*piv, 11, 0, 2 * math.pi); c.set_source_rgba(*rgba(CHAMP)); c.fill()
        buf = to_sprite(s)
        a = buf[..., 3:4].astype(np.float32) / 255
        img = (img * (1 - a) + buf[..., :3] * a).astype(np.uint8)
        # --- the arch: links (behind the gears, so they come out of Adobe's)
        for i in range(NL):
            th_i = link_pos(i, t)
            if th_i is None:
                continue
            p = arc_pt(th_i); ps = S(p)
            jit = 1.8 * strain(t) * math.sin(t * 60 + i)
            flash = 1 + .35 * math.exp(-((t - T["link_t"][i] - .32) / .06) ** 2) if t < T["back0"] else 1
            paste(img, SH_LINK, ps[0] + 6 * z, ps[1] + 10 * z, arc_ang(th_i), z)
            sp = LINK if flash < 1.02 else np.dstack([np.clip(LINK[..., :3] * flash, 0, 255).astype(np.uint8), LINK[..., 3]])
            paste(img, sp, ps[0] + jit, ps[1], arc_ang(th_i), sv)
        # --- gears
        for (gc, hub, ang_g) in ((GA, HUB_A, ang_a(t)), (GF, HUB_F, ang_f(t))):
            ps = S(gc)
            paste(img, SH_GEAR, ps[0] + 14 * z, ps[1] + 22 * z, 0, z)
            paste(img, RING_SP, ps[0], ps[1], ang_g, sv)
            paste(img, LIGHT, ps[0], ps[1], 0, sv)
            paste(img, hub, ps[0], ps[1], 0, sv)
        # --- the counter inside the arch: the number of locked links
        n = locked(t)
        ca = ease_out(prog(t, T["link0"] + .2, .3)) * (1 - prog(t, T["empty"] + .05, .3))
        if ca > 0:
            ps = S((540, 830))
            paste(img, CNT[n], ps[0], ps[1], 0, sv, ca)
            pp = S((540, 912))
            paste(img, LBL["prop"], pp[0], pp[1], 0, sv, ca * ease_out(prog(t, T["whole"] - .2, .3)))
        # --- the coin, its clasp and its label
        x, y, r, idx, ro, lift = coin_state(t)
        cs = S((x, y)); rs = r * z
        paste(img, SH_COIN, cs[0] + rs * (.1 + .4 * lift), cs[1] + rs * (.95 + .8 * lift), 0, rs / 70 * (1 + .4 * lift), .9 / (1 + 2 * lift))
        sp = coins[max(0, min(24, idx))]
        paste(img, sp, cs[0], cs[1], ro, (rs * 2) / (sp.shape[0] * .74))
        jaw = eio(prog(t, T["release"], .25))
        s2, c2 = surface()
        c2.translate(ax - fx * z, ay - fy * z); c2.scale(z, z)
        for side in (-1, 1):                                        # the clasp's two jaws
            c2.save(); c2.translate(CR[0], CR[1] - COIN_R - 14); c2.rotate(side * .9 * jaw)
            c2.translate(-CR[0], -(CR[1] - COIN_R - 14))
            a0, a1 = ((-math.pi / 2 - .05, -math.pi / 2 + .95) if side > 0 else (-math.pi / 2 - .95, -math.pi / 2 + .05))
            c2.arc(CR[0], CR[1], COIN_R + 10, a0, a1); c2.set_source_rgba(*rgba(GOLD, .95)); c2.set_line_width(7); c2.stroke()
            c2.arc(CR[0], CR[1], COIN_R + 10, a0, a1); c2.set_source_rgba(*rgba(CHAMP, .7)); c2.set_line_width(1.5); c2.stroke()
            c2.restore()
        c2.arc(CR[0], CR[1] - COIN_R - 14, 7, 0, 2 * math.pi); c2.set_source_rgba(*rgba(CHAMP)); c2.fill()
        if t < T["pull0"] + .1:
            c2.new_path()
        buf = to_sprite(s2)
        if t >= T["pull0"] - .2:
            a = buf[..., 3:4].astype(np.float32) / 255 * min(1, prog(t, T["pull0"] - .2, .3))
            img = (img * (1 - a) + buf[..., :3] * a).astype(np.uint8)
        la = ease_out(prog(t, T["cable0"] + .4, .3)) * (1 - prog(t, T["roll0"], .3))
        if la > 0:
            p = S((CR[0] - 185, CR[1] + COIN_R + 30))
            paste(img, LBL["cond"], p[0], p[1], 0, sv, la)
        fa = ease_out(prog(t, T["pull1"] - .3, .4))
        if fa > 0:
            p = S((RING[0], RING[1] + 124)); paste(img, LBL["figma"], p[0], p[1], 0, sv, fa * (1 - prog(t, T["lit"], .2)))
        if t >= T["lit"]:                                           # the payment, engraved under the ring
            for i, (key, dy, dt) in enumerate((("paid", 136, 0), ("amt", 186, .22), ("date", 228, .44))):
                k = prog(t, T["lit"] + dt, .25)
                if k > 0:
                    p = S((RING[0], RING[1] + dy))
                    paste(img, LBL[key], p[0], p[1], 0, sv * (1 + .2 * (1 - ease_out(k))), min(1, k * 1.5))
            p = S((RING[0], RING[1] + 262)); paste(img, LBL["illus"], p[0], p[1], 0, sv, prog(t, T["lit"] + .5, .3))
        # --- a scrim under the captions, then the captions
        img[:560] = (img[:560].astype(np.float32) * SCRIM).astype(np.uint8)
        captions(img, t)
        return img

    def lerp_col(a, b, k):
        return tuple(int(lerp(x, y, k)) for x, y in zip(a, b))

    globals()["lerp_col"] = lerp_col
    SCRIM = np.linspace(.42, 1, 560, dtype=np.float32)[:, None, None]

    def blk(img, s, role, size, rgb, x, y, a, width=920, lead=1.16):
        lines = wrap(s, role, size, width)
        for i, ln in enumerate(lines):
            text(img, ln, role, size, rgb, x, y + i * size * lead, a, shadow="dark")
        return y + len(lines) * size * lead

    def captions(img, t):
        if t < T["offered"] - .45:                                  # the whole contradiction, on screen from frame one
            a = 1 - prog(t, T["offered"] - .65, .2)
            y = blk(img, "Adobe never bought Figma.", "display", 84, IVORY_T, 88, 140, a)
            text(img, "It still paid $1 billion.", "display", 92, GOLD_T, 88, y - 2, a * ease_out(prog(t, .2, .2)), shadow="dark")
        elif t < T["plus"] - .05:
            a = ease_out(prog(t, T["offered"] - .45, .25)) * (1 - prog(t, T["plus"] - .25, .2))
            y = blk(img, "Adobe offered about", "display", 72, IVORY_T, 88, 140, a)
            text(img, "$20 billion for Figma.", "display", 82, GOLD_T, 88, y - 4, a, shadow="dark")
            text(img, "Proposed 15 Sep 2022. About half cash, half stock.", "headline", 34, IVORY_T, 92, y + 92, a * ease_out(prog(t, T["offered"] + .3, .3)), shadow="dark")
        elif t < T["L3"] - .05:
            a = ease_out(prog(t, T["plus"] - .05, .25)) * (1 - prog(t, T["L3"] - .25, .2))
            y = blk(img, "Plus a separate, conditional", "display", 66, IVORY_T, 88, 140, a)
            fs = fit("$1 billion termination fee.", "display", 82, 900)
            text(img, "$1 billion termination fee.", "display", fs, GOLD_T, 88, y - 4, a, shadow="dark")
            text(img, "Not part of the $20B. Not paid at signing.", "headline", 36, IVORY_T, 92, y + fs + 6, a * ease_out(prog(t, T["cond"] + .3, .3)), shadow="dark")
        elif t < T["open"] + .05:
            a = ease_out(prog(t, T["L3"], .25)) * (1 - prog(t, T["open"] - .15, .15))
            y = blk(img, "EU and UK regulators raised", "display", 64, IVORY_T, 88, 140, a, 960)
            y = blk(img, "competition concerns.", "display", 64, IVORY_T, 88, y, a, 960)
            text(img, "Nov 2023. Not a final prohibition.", "headline", 38, (240, 176, 146), 92, y + 6, a * ease_out(prog(t, T["concerns"] - .2, .3)), shadow="dark")
        else:
            a = ease_out(prog(t, T["open"], .2))
            text(img, "The deal died.", "display", 88, IVORY_T, 88, 132, a, shadow="dark")
            sub = ease_out(prog(t, T["died"], .25)) * (1 - prog(t, T["survived"] - .5, .2))
            blk(img, "Called off by mutual termination, 17 Dec 2023. Both companies stayed independent.", "headline", 36, IVORY_T, 92, 246, sub, 880)
            a2 = ease_out(prog(t, T["survived"] - .35, .3))
            fs = fit("The payment obligation survived.", "display", 82, 910)
            text(img, "The payment obligation survived.", "display", fs, GOLD_T, 86, 240, a2, shadow="dark")
            ac = ease_out(prog(t, T["cta"], .3))
            for i, ln in enumerate(wrap(CTA, "headline", 42, 900)):
                text(img, ln, "headline", 42, IVORY_T, 92, 240 + fs * 1.25 + i * 52, ac, shadow="dark")

    if stills:
        for name, t in stills.items():
            cv2.imwrite(str(work / f"v100_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 90])
        return dict(total=total, T={k: (round(v, 2) if isinstance(v, float) else v) for k, v in T.items() if not isinstance(v, list)})

    events = [(0.0, "zero", .8), (.5, "clink", .8), (.62, "settle", .4), (T["pull0"], "slide", .4)]
    events += [(tt + .3, "lock", .16) for tt in T["link_t"]] + [(T["whole"], "stamp", .55)]
    events += [(T["cable0"], "slide", .3), (T["cable0"] + .75, "clink", .45)]
    events += [(tt + .16, "lock", .5) for tt in T["tries"]]
    events += [(T["open"], "crack", .55), (T["back0"], "rewind", .5)] + [(tt, "lock", .1) for tt in T["back_t"]]
    events += [(T["release"], "clink", .6), (T["roll0"], "slide", .5), (T["roll1"], "zero", .9), (T["roll1"] + .01, "clink", .8),
               (T["lit"], "glow", .6), (T["lit"] + .02, "stamp", .45)]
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
    audio = F.mix(work, voice, starts, events, total, music, (T["open"], T["open"] + .55))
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


def lerp_col(a, b, k):
    return tuple(int(a_ + (b_ - a_) * k) for a_, b_ in zip(a, b))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills")
    a = ap.parse_args()
    print(json.dumps(render(json.loads(a.stills) if a.stills else None), indent=1, default=str))
