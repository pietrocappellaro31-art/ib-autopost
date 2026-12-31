"""The six people hooks in 3D (31 Dec 2026, Pietro: "animations needs to be in 3d"). Words, voice, timing and rotation are
hooks.py's, unchanged; this file builds what stands behind the words. Each function gets a studio3d context, the time and the
Hook (h.at("word") is when a word is said). World units are frame pixels, y down, z towards the viewer."""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from studio3d import film3d as S3

IVORY, GREY, INK = "#F4F4F0", "#96A2B4", "#0C1018"
GOLD, CORAL, MINT, SKY = "#FFC648", "#FF6054", "#70E0B0", "#78BAFF"
WARM = "#FFE2A0"
TAU = 2 * math.pi


def eio(x):
    x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def eo(x): return 1 - (1 - min(1, max(0, x))) ** 3
def pr(t, a, d): return min(1, max(0, (t - a) / d))
def back(x, s=1.9):
    x = min(1, max(0, x)) - 1; return 1 + (s + 1) * x ** 3 + s * x ** 2
def mix(a, b, k): return a + (b - a) * k
def mixc(a, b, k):
    A, B = [[int(q.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)] for q in (a, b)]
    return "#" + "".join(f"{int(round(mix(u, v, k))):02x}" for u, v in zip(A, B))


def person(c, x, y, h, coat="#3B4A66", z=0., step=None, bag=False, back_view=True, hair="#1C1A22", skin="#D9B99C", hands=None, bow=0., turn=0., sit=False, a=1.):
    """The candidate: a clay figure, feet at (x, y), h tall. step: walking phase. hands: two (x, y, z) targets in body units."""
    with c.at(x, y, z, turn=turn):
        c.scale(h, h, h); trouser = "#232838"
        if not sit:
            for s in (-1, 1):
                q = 0 if step is None else math.sin(step + (0 if s > 0 else math.pi)); up = 0 if step is None else max(0, math.cos(step + (0 if s > 0 else math.pi)))
                hip, knee, foot = (s * .048, -.44, 0), (s * .052, -.235 - .02 * up, -.02 - .07 * q * (1 if back_view else -1) + .05 * up), (s * .055, -.03 - .05 * up, -.12 * q)
                c.cone(hip, knee, .046, .038, trouser); c.ball(knee[0], knee[1], .038, trouser, z=knee[2]); c.cone(knee, foot, .038, .028, trouser)
                c._op("ball", "#0D0F16", mt="gloss", sc=[.034, .024, .058], at=[foot[0], foot[1] + .008, foot[2] + (-.02 if back_view else .02)])
        c._op("lathe", coat, s=[[0, -.40], [.105, -.402], [.108, -.46], [.104, -.56], [.122, -.70], [.112, -.765], [.055, -.80], [0, -.805]], sc=[1, 1, .68])
        for s in (-1, 1):
            hd = hands[0 if s < 0 else 1] if hands else (s * .155, -.42, (.05 if step is None else -.09 * math.sin(step + (0 if s < 0 else math.pi))))
            sh = (s * .118, -.735, 0); m = [(sh[i] + hd[i]) / 2 for i in range(3)]; L = .35; d = math.dist(sh, hd); k = math.sqrt(max(0, (L / 2) ** 2 - d * d / 4))
            el = (m[0] + s * k * .8, m[1] + k * .35, m[2] + .02)
            c.ball(sh[0], sh[1], .042, coat); c.cone(sh, el, .039, .032, coat); c.ball(el[0], el[1], .032, coat, z=el[2]); c.cone(el, hd, .032, .025, coat); c.ball(hd[0], hd[1], .030, skin, z=hd[2])
        c.cone((0, -.79, 0), (0, -.85, 0), .036, .033, skin)
        c.save(); c.translate(0, -.80); c.tilt(bow); c.translate(0, .80)
        c.ball(0, -.905, .088, skin); c._op("ball", hair, sc=[.096, .094, .094], at=[0, -.925, .012 if back_view else -.022])
        for s in (-1, 1): c.ball(s * .089, -.895, .017, skin)
        c.restore()
        if bag:
            z0 = .115 if back_view else -.075
            c.box(0, -.605, .20, .26, "#C8553A", d=.075, r=.05, bevel=.018, z=z0); c.box(0, -.555, .145, .10, "#A8422B", d=.03, r=.03, bevel=.01, z=z0 + .02); c.rod((-.03, -.745, z0 - .03), (.03, -.745, z0 - .03), .010, "#8E3421")
    return


def tower(c, x, y, w, h, d, col, win, seed=0, z=0., cols=7, rows=16, on=lambda i, j: True, dim="#24324E"):
    c.box(x, y - h / 2, w, h, col, d=d, r=5, z=z)
    ww, wh = w * .80 / cols, (h - 250) / rows
    for i in range(rows):
        for j in range(cols):
            lit = on(i, j); X = x - w * .40 + (j + .5) * ww; Y = y - h + 34 + (i + .5) * wh
            c.box(X, Y, ww * .66, wh * .60, win if lit else dim, d=5, r=2, z=z + 2.5, bevel=1, em=.95 if lit else 0, ns=1)


# ---------------------------------------------------------------- 1. walking up to the tower
def goldman(c, t, h):
    kd = eio(pr(t, h.at("goldman") - .1, .9)); F = 1500
    for i, (bx, bw, bh, z) in enumerate(((-150, 300, 900, -900), (130, 210, 640, -760), (900, 260, 760, -800), (1190, 320, 1000, -950), (700, 200, 560, -1100))):
        tower(c, bx, F, bw, bh, 220, "#1B2740", WARM, z=z, cols=4, rows=max(4, bh // 90), on=lambda i_, j, s=i: h.win[(i_ + s * 5) % 40][j % 9] > .80, dim="#17213A")
    tower(c, 490, F, 560, 850, 420, "#33507F", GOLD, z=-420, cols=9, rows=11, on=lambda i, j: h.win[i][j] > .40 or t * 1.1 > h.win[i][j] * 3, dim="#2A3D62")
    for s in (-1, 1):
        c.box(490 + s * 150, F - 125, 44, 250, "#D9D3C4", d=60, r=5, z=-360)
        with c.at(490 + s * 118, F - 112, -398, turn=s * 1.45 * kd): c.box(-s * 58, 0, 114, 216, "#1C2A48", d=14, r=4); c.ball(-s * 104, 6, 7, GOLD, z=9, mt="metal")
    c.box(490, F - 262, 400, 34, "#E9E3D4", d=110, r=5, z=-330)
    c.box(490, F - 112, 236, 222, "#FFDFA0", d=6, r=3, z=-414, em=1.0)
    c.glow(490, F - 130, 330 + 260 * kd, GOLD, .20 + .55 * kd, z=-330)
    c.save(); c.translate(490, F - 1); c.dz(-390); c.tilt(math.pi / 2)                       # light spilling over the pavement
    c.sheet([(-118, 0), (118, 0), (330, 760), (-330, 760)], [(GOLD, .30 + .55 * kd), (GOLD, .30 + .55 * kd), (GOLD, 0), (GOLD, 0)]); c.restore()
    k = eio(pr(t, 0, h.hk)); person(c, 490, F, 430, z=mix(330, 60, k), step=t * 7, bag=True)
    return dict(floor=F, eye=(540 + 190 * math.cos(.5 + t * .55), 1010 - 60 * t, 2300), bg="#0B1428", floor_col="#0E1A33", glow=("#5A86D0", 490, 1050, 1000))


# ---------------------------------------------------------------- 2. five real seconds: a stopwatch
def clock(c, t, h):
    el = t - h.t5; left = 5 - max(0, el); done = el >= 5; cx, cy, r = 490, 1178, 222
    beat = max(0, 1 - 5 * (max(0, el) % 1)) if 0 <= el < 5 else 0
    c.glow(cx, cy, 600 + 60 * beat, CORAL, .30 + .22 * beat, z=-260)
    with c.at(cx, cy, 0, sc=1 + .015 * beat, turn=.30 * math.sin(t * .9), tilt=.05 * math.sin(t * 1.3)):
        c.disc(0, 0, r + 42, "#E9B64A", d=110, bevel=16, mt="metal", z=-18); c.ring(0, 0, r + 26, 15, "#FFD98A", z=-14, mt="metal"); c.disc(0, 0, r + 14, "#1C0C12", d=20, z=-8)
        c.box(0, -r - 72, 66, 70, "#E9B64A", d=60, r=10, z=-40, mt="metal"); c.box(0, -r - 112 + 12 * beat, 104, 36, "#FFD98A", d=80, r=10, z=-30, mt="metal")
        for s in (-1, 1):
            with c.at(s * (r + 42) * .72, -(r + 42) * .74, -40, rot=s * .78): c.box(0, -10, 44, 46, "#E9B64A", d=46, r=8, mt="metal")
        for i in range(60):
            q = TAU * i / 60; big = i % 5 == 0; r0 = r - (30 if big else 18)
            c.rod((r0 * math.cos(q), r0 * math.sin(q), -4), ((r - 8) * math.cos(q), (r - 8) * math.sin(q), -4), 3.4 if big else 1.6, IVORY, ns=1)
        if left > 0 and not done:                                                            # the time left, a glowing tube that burns down
            n = max(1, int(60 * left / 5)); col = mixc(CORAL, GOLD, left / 5)
            pts = [((r - 52) * math.cos(-math.pi / 2 + TAU * left / 5 * i / n), (r - 52) * math.sin(-math.pi / 2 + TAU * left / 5 * i / n), 6) for i in range(n + 1)]
            for p, q in zip(pts, pts[1:]): c.rod(p, q, 11, col, em=.9, ns=1)
        if not done:
            z = 1 + .10 * beat; c.text(str(max(0, math.ceil(left - 1e-6))), 0, 86 * z, 250 * z, IVORY, font=SERIF, d=26, heavy=.02, em=.35, z=2)
        else:                                                                                # the obvious answer, crossed out by two bars that slam in
            k = eo(pr(el, 5.18, .22)); c.text(h.trap, 0, 48, min(150, 330 / max(.1, _w(h.trap))), IVORY, font=SERIF, d=22, heavy=.02, em=.3)
            for j, (x0, y0, x1, y1) in enumerate(((-165, -125, 165, 125), (165, -125, -165, 125))):
                kk = min(1, max(0, k * 2 - j))
                if kk > 0: c.rod((x0, y0, 40), (x0 + (x1 - x0) * kk, y0 + (y1 - y0) * kk, 40), 15, CORAL, em=.35, mt="gloss")
    return dict(floor=1520, eye=(540 + 260 * math.sin(t * .55 - .8), 760, 2300), bg="#22090F", floor_col="#1E080D", glow=("#C04A48", 490, 1080, 900))


# ---------------------------------------------------------------- 3. the night before
def night(c, t, h):
    kt = pr(t, h.at("tomorrow") - .1, .3); F = 1720; D = 1450
    c.box(540, 700, 2400, 2100, "#232C52", d=30, r=2, z=-560)                                 # wall and window
    c.box(315, 850, 372, 432, "#5A6CA6", d=40, r=8, z=-520); c.box(315, 850, 330, 390, "#1B2A5C", d=10, r=4, z=-514, em=.5)
    c.ball(395, 740, 40, "#F2EFD8", z=-500, em=.9); c.glow(395, 740, 170, "#F2EFD8", .5, z=-505)
    for i, (bx, bh) in enumerate(((185, 120), (245, 180), (310, 100), (370, 150), (440, 205))):
        c.box(bx, 1044 - bh / 2, 58, bh, "#0D1430", d=8, r=2, z=-500)
        for r in range(int(bh / 34)):
            if h.win[i][r] > .4: c.box(bx - 10 + 20 * (r % 2), 1044 - bh + 20 + r * 34, 10, 13, GOLD, d=3, r=1, z=-497, bevel=.5, em=.8, ns=1)
    c.box(315, 850, 10, 390, "#5A6CA6", d=20, r=3, z=-494); c.box(315, 850, 330, 10, "#5A6CA6", d=20, r=3, z=-494); c.box(315, 1060, 420, 24, "#7485BE", d=90, r=6, z=-460)
    with c.at(712, 800, -470, rot=.02 * math.sin(t * 1.4)):                                   # calendar: the ring lands on "tomorrow"
        c.box(0, 0, 290, 310, "#F2F0E8", d=22, r=14); c.box(0, -122, 290, 66, CORAL, d=26, r=14, z=3)
        for s in (-1, 1): c.ring(s * 80, -158, 15, 5, "#D9D7DE", mt="metal", z=0)
        for i in range(12):
            gx, gy = -105 + (i % 4) * 70, -50 + (i // 4) * 68
            c.disc(gx, gy, 10, "#8C93A8" if i < 7 else INK, d=5, z=4)
            if i < 6: c.rod((gx - 15, gy + 15, 9), (gx + 15, gy - 15, 9), 3, CORAL)
        if kt > 0: c.ring(35, 18, 32 * (1 + .8 * (1 - eo(kt))), 6, CORAL, z=12, em=.5)
    c.box(490, D + 22, 1500, 44, "#6B4F3E", d=620, r=8, z=190)                                 # desk
    c.box(490, D - 6, 470, 14, "#5D6A92", d=300, r=10, z=20)
    with c.at(490, D - 14, -270, tilt=.16):
        c.box(0, -160, 470, 310, "#39456E", d=16, r=14); c.box(0, -160, 438, 276, "#A9CCFF", d=6, r=6, z=2, em=.95)
        for i in range(6):
            y = -280 + (i * 46 - t * 60) % 236; w = 150 + 170 * h.win[i][2]; c.box(-190 + w / 2, y, w, 13, "#2A4C94", d=3, r=5, z=4, ns=1)
    c.glow(490, D - 180, 620, SKY, .30, z=-120)
    for X, r in ((170, -.16), (815, .14)):
        for j in range(5):
            with c.at(X + j * 4, D - 4 - j * 7, 60, turn=r + .05 * j): c.box(0, 0, 200, 6, "#E9E7F0" if j % 2 else "#CFCDD9", d=250, r=2, z=120, bevel=1)
    c.cone((845, D, -40), (845, D - 84, -40), 34, 42, "#D8553F", mt="gloss")
    d = 34 * eio(kt)                                                                            # you, head sinking into your hands
    with c.at(490, F + 200 + d * .6, 330): person(c, 0, 0, 900, coat="#38508C", hands=[(-.085, -.80, -.09), (.085, -.80, -.09)], bow=-.35 * eio(kt), sit=True)
    return dict(floor=F + 200, eye=(540 + 210 * math.sin(t * .6 - .6), 820, 2300), bg="#0C1230", floor_col="#141B3A", glow=("#4C6FC0", 490, 1100, 900), light=dict(key=1.7, rim=2.8))


# ---------------------------------------------------------------- 4. the email: a phone, a stamp
def rejection(c, t, h):
    kr, km = eo(pr(t, h.at("rejected") - .05, .25)), eio(pr(t, h.at("might") - .1, .5)); F = 1580
    sh = 9 * math.sin(t * 60) * (1 - pr(t, h.at("rejected"), .4)) * (kr > 0)
    c.glow(490, 1050, 760, CORAL, .16 + .30 * kr, z=-300)
    with c.at(490 + sh, 1060, 0, turn=.26 * math.sin(t * .8 - .7), rot=.02 * math.sin(t * .9), tilt=-.04):
        c.box(0, 0, 600, 910, "#2A2E3C", d=58, r=70, bevel=12, mt="gloss"); c.box(0, 0, 552, 862, "#F3F3F7", d=8, r=48, z=2, em=.30); c.box(0, -396, 150, 28, "#12141C", d=6, r=14, z=5)
        c.disc(-206, -310, 38, "#7B86A8", d=8, z=6); c.ball(-206, -320, 13, "#F3F3F7", z=10); c.box(-206, -294, 40, 18, "#F3F3F7", d=8, r=9, z=12)
        tx = lambda s, x, y, z, col=INK, **k: c.text(s, x, y, z, col, anchor="l", font=SERIF, heavy=.018, d=4, z=4, **k)
        tx("Recruiting", -150, -308, 44); tx("Your application", -150, -262, 36, "#5E6474"); c.box(0, -226, 500, 3, "#C9CBD6", d=3, r=1, z=4)
        tx("Unfortunately,", -236, -146, 66, CORAL if kr > .5 else INK); tx("we won't be", -236, -82, 48); tx("moving forward.", -236, -26, 48)
        for w, y in ((440, 34), (380, 72), (470, 150), (300, 188)): c.box(-236 + w / 2, y, w, 15, "#B4B8C8", d=4, r=7, z=4)
        if km > 0: c.box(-248 + 250 * km, 169, 500 * km, 92, GOLD, d=5, r=12, z=6, a=.62, ns=1)     # the line that cost it
        if kr > 0:
            with c.at(10, 300, mix(520, 34, kr), rot=-.16, tilt=.25 * (1 - kr)):
                c.box(0, 0, 500, 146, "#FFF4F2", d=34, r=18); c.frame(0, 0, 476, 122, CORAL, lw=12, d=12, r=14, z=6); c.text("REJECTED", 0, 31, 88, CORAL, font="sans600", d=12, z=3)
    return dict(floor=F, eye=(540 + 170 * math.sin(t * .7 - .5), 800, 2300), bg="#22090F", floor_col="#200A10", glow=("#A83C44", 490, 1000, 950))


# ---------------------------------------------------------------- 5. the other door
def nontarget(c, t, h):
    kc, ko, F = eio(pr(t, h.at("target") - .1, .5)), eio(pr(t, h.at("then") - .05, .8)), 1440; lit = 1 - .8 * kc; S = "#8FB4B4"
    c.box(300, F - 14, 560, 28, "#6F9898", d=260, r=4, z=-150); c.box(300, F - 38, 520, 22, "#7FA6A6", d=210, r=4, z=-170)      # the campus gate
    for x in (92, 168, 432, 508): c.cone((x, F - 48, -230), (x, F - 470, -230), 27, 22, S); c.box(x, F - 476, 66, 20, "#A9CACA", d=66, r=4, z=-197); c.box(x, F - 56, 66, 18, "#A9CACA", d=66, r=4, z=-197)
    c.box(300, F - 510, 540, 52, "#A9CACA", d=190, r=5, z=-170); c.shape([["M", 10, F - 540], ["L", 300, F - 680], ["L", 590, F - 540]], S, d=170, bevel=5, z=-175)
    c.text("TARGET", 300, F - 492, 46, CORAL if kc > .5 else INK, font="sans600", d=8, z=-168, em=.6 if kc > .5 else 0)
    c.box(300, F - 220, 210, 350, mixc("#142628", "#FFE2A0", lit), d=8, r=3, z=-300, em=round(.9 * lit, 2)); c.glow(300, F - 230, 420, GOLD, .55 * lit, z=-240)
    for i in range(4):                                                                             # the others walk in
        u = .92 - i * .27 + t * .13
        if u < 1 and kc < .9: person(c, 300 - 200 * (1 - u) + 40 * math.sin(i * 2.), F, 330, coat=("#5E8C8C", "#7A9FA6", "#55767E", "#8FAAA2")[i], z=mix(330, -200, u), step=t * 7 + i, back_view=True)
    for q in (-1, 1):                                                                              # iron gates swing shut
        with c.at(300 + q * 128, F - 225, -140, turn=q * 1.45 * (1 - kc)):
            for b in range(5): c.rod((-q * (8 + b * 27), -185 - 8 * b, 0), (-q * (8 + b * 27), 205, 0), 5, mixc("#2A4A4C", CORAL, kc), em=.35 * kc, mt="gloss")
            for y in (-120, 60, 190): c.rod((0, y, 0), (-q * 122, y, 0), 5.5, mixc("#2A4A4C", CORAL, kc), em=.35 * kc, mt="gloss")
    X = 760; c.box(X, F - 200, 250, 400, "#2F5A5E", d=70, r=6, z=-250); c.box(X, F - 180, 190, 350, mixc("#143034", "#FFE8B0", ko), d=8, r=3, z=-246, em=round(ko, 2))       # your door
    with c.at(X - 95, F - 180, -240, turn=-1.35 * ko): c.box(95, 0, 188, 348, "#4C8488", d=16, r=5); c.ball(166, 8, 9, GOLD, z=12, mt="metal"); c.box(95, -80, 130, 120, "#3D7074", d=6, r=5, z=3); c.box(95, 80, 130, 130, "#3D7074", d=6, r=5, z=3)
    c.glow(X, F - 200, 220 + 380 * ko, GOLD, .75 * ko, z=-190)
    c.save(); c.translate(X, F - 1); c.dz(-235); c.tilt(math.pi / 2); c.sheet([(-92, 0), (92, 0), (170, 700), (-330, 700)], [(GOLD, .8 * ko), (GOLD, .8 * ko), (GOLD, 0), (GOLD, 0)]); c.restore()
    k = eio(pr(t, h.at("then"), 1.2)); x = 560 + 130 * k; person(c, x, F, 420, coat="#3F6FB0", z=mix(230, 60, k), step=t * 7 if ko > 0 else None, bag=True)
    y = F - 420 * 1.12
    with c.at(x, y, mix(230, 60, k)): c.box(0, 0, 138, 64, INK, d=24, r=30); c.frame(0, 0, 132, 58, GOLD, lw=5, d=8, r=28, z=3, em=.4); c.text("YOU", 0, 15, 44, GOLD, d=5, z=2, em=.4)
    return dict(floor=F, eye=(540 + 200 * math.sin(t * .55 - .6), 900, 2300), bg="#0A1E22", floor_col="#10292D", glow=("#3F8A8C", 480, 1000, 900))


# ---------------------------------------------------------------- 6. the offer, locked
def salary(c, t, h):
    import random
    ks, kp, F = eo(pr(t, h.at("salary") - .1, .35)), back(pr(t, h.at("prove") - .06, .24)), 1580; r = random.Random(3)
    c.glow(490, 1060, 760, GOLD if kp < .3 else CORAL, .22 + .14 * ks, z=-420)
    for i in range(30):                                                                            # notes raining round the letter
        x, sp, ph, z = r.uniform(-160, 1180), r.uniform(240, 460), r.uniform(0, 1500), r.choice((-330, -240, 210, 270) if i % 5 == 0 else (-360, -280, -200))
        if z > 0 and 120 < x < 880: x = -40 if x < 490 else 1040
        with c.at(x + 26 * math.sin(t * 2 + i), 560 + (ph + sp * t) % 1420 - 200, z, rot=.6 * math.sin(t * 1.7 + i * 1.3), turn=t * 2.2 + i, tilt=t * 1.6 + i * .7):
            c.box(0, 0, 130, 62, "#4FB588", d=5, r=4, bevel=1.5); c.disc(0, 0, 17, "#C9F2DE", d=8, z=1.5, bevel=1)
    with c.at(490, 1070, 0, turn=.22 * math.sin(t * 1.0 - .8), rot=.018 * math.sin(t * 1.5)):
        for j in range(3): c.box(j * 5, j * 5, 640, 850, "#F7F4EA" if j == 0 else "#DAD6C8", d=8, r=8, z=-j * 10)
        c.box(0, -418, 640, 18, GOLD, d=12, r=4, z=3, mt="metal")
        tx = lambda s, y, z, col=INK, x=-260, an="l", **k: c.text(s, x, y, z, col, anchor=an, font=SERIF, heavy=.02, z=3, **k)
        tx("OFFER", -308, 88, d=8); tx("Analyst, investment banking", -250, 38, "#464A54", d=3)
        for w, y in ((420, -200), (500, -166), (460, 200), (500, 238), (300, 276)): c.box(-260 + w / 2, y, w, 14, "#BDBAAE", d=4, r=6, z=2)
        c.box(0, 12, 556, 256, "#14523A", d=26, r=18, z=16); c.frame(0, 12, 540, 240, GOLD, lw=8, d=10, r=16, z=20, mt="metal"); c.save(); c.dz(18); tx("Salary + bonus", -48, 50, IVORY, 0, "m", d=5)
        if kp <= .3:                                                                               # reels that never settle: no invented salary
            for i in range(6):
                X = -205 + i * 74 + (22 if i > 2 else 0); c.box(X, 66, 64, 104, "#0B2E21", d=8, r=8, z=2)
                v = t * (9 + 1.3 * i) + i * .37; c.text(str(int(v) * 7 % 10), X, 74 + 22 * (v % 1), 74, "#C99A32", font=SERIF, d=4, z=4, heavy=.02, em=.2)
        else: tx("$ ? ? ?", 112, 118, GOLD, 0, "m", d=14, em=.35)
        c.restore()
        if kp > 0:                                                                                 # the padlock drops on "prove"
            with c.at(0, 322 - 300 * (1 - min(1, kp)), mix(360, 120, min(1, kp)), sc=.8 + .25 * kp, rot=.10 * math.sin(t * 9) * (1 - pr(t, h.at("prove") + .1, .7))):
                for s in (-1, 1): c.rod((s * 68, -10, -40), (s * 68, -84, -40), 17, "#D9DDE8", mt="metal")
                for i in range(12):
                    a, b = math.pi * (1 + i / 12), math.pi * (1 + (i + 1) / 12); c.rod((68 * math.cos(a), -84 + 68 * math.sin(a), -40), (68 * math.cos(b), -84 + 68 * math.sin(b), -40), 17, "#D9DDE8", mt="metal")
                c.box(0, 62, 240, 190, CORAL, d=90, r=28, bevel=10, mt="gloss"); c.disc(0, 40, 26, INK, d=10, z=3); c.box(0, 86, 20, 66, INK, d=10, r=8, z=3)
    return dict(floor=F, eye=(540 + 170 * math.sin(t * .8 - .4), 800, 2300), bg="#0A2119", floor_col="#0E2A20", glow=("#C09A40", 490, 1060, 950))


SERIF = "serif700"


def _w(s):
    from studio3d.stage import text_width
    return text_width(s, 1, SERIF)


def shot(kind, t, h):
    """One picture of the hook, without its big flat words."""
    from studio3d.stage import Ctx, finish
    c = Ctx(); o = globals()[kind](c, t, h); col, x, y, r = o["glow"]; c.glow(x, y, r, col, .30, z=-880)
    img = S3.stage().frame(c, eye=o["eye"], light=o.get("light"), bg=o["bg"], floor=o["floor_col"], floor_y=o["floor"], mirror=.38)
    return finish(img, .4, .30)
