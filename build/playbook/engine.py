"""Playbook Reels (29 Dec 2026): the trial format Pietro chose from two example Reels. A dark, near-monochrome drawn
world, one lit narrator (the Dealmaker) who confesses how a finance trick works, a camera that travels from set to set,
captions that light up word by word, and a turn at the end that tells the viewer what to ask.

The format is borrowed; characters, sets, words, colours and sound are our own (vector drawings in cairo, brand red).
Episodes: build/playbook/ep_<slug>.py. Standard: docs/production/playbook-standard.md.
"""
import functools, io, math, pathlib, sys
import cairocffi as cairo
import cv2
import numpy as np
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(REPO / "build"))
W, H, FPS = 1080, 1920, 30
GY = 1290                                   # ground line; captions sit under it
DROP = 66                                   # the whole set sits this much lower on the frame (ground at GY + DROP)
STAGE = 1240                                # world distance between two sets


def hx(s, a=1.0):
    s = s.lstrip("#")
    return tuple(int(s[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (a,)


INK, LINE, WHITE = "#0A0A0C", "#D9D7DE", "#FFFFFF"
RED, DRED = "#FF4A1C", "#5A1607"             # the Dealmaker: brand red, lifted so it glows on ink
TEAL = "#5EC8B4"
G1, G2, G3, G4, G5 = "#15151A", "#1F1F27", "#30303B", "#55555F", "#8C8A96"


# ------------------------------------------------------------------ easing
def cl(x, a=0., b=1.): return max(a, min(b, x))
def pr(t, a, d): return cl((t - a) / d)
def eo(p): return 1 - (1 - cl(p)) ** 3
def eio(p):
    p = cl(p)
    return 4 * p ** 3 if p < .5 else 1 - (-2 * p + 2) ** 3 / 2
def back(p, s=1.9):
    p = cl(p) - 1
    return 1 + (s + 1) * p ** 3 + s * p * p
def mix(a, b, p):
    if isinstance(a, (tuple, list)):
        return tuple(mix(x, y, p) for x, y in zip(a, b))
    return a + (b - a) * p
def keys(t, ks, d=.32):
    """ks: [(time, value), ...]; eases to each value over d seconds from its time."""
    v = ks[0][1]
    for tk, vk in ks[1:]:
        if t <= tk:
            break
        v = mix(v, vk, eio(pr(t, tk, d)))
    return v
def step(t, ks):
    v = ks[0][1]
    for tk, vk in ks[1:]:
        if t >= tk:
            v = vk
    return v


# ------------------------------------------------------------------ type (glyph outlines)
class Face:
    def __init__(self, path):
        f = TTFont(str(path))
        self.gs, self.cmap = f.getGlyphSet(), f.getBestCmap()
        self.upm, self.cache = f["head"].unitsPerEm, {}

    def glyph(self, ch):
        if ch not in self.cache:
            n = self.cmap.get(ord(ch))
            if n is None:
                raise KeyError(f"no glyph for {ch!r}")
            p = DecomposingRecordingPen(self.gs)
            self.gs[n].draw(p)
            self.cache[ch] = (p.value, self.gs[n].width)
        return self.cache[ch]

    def width(self, s, size, track=0):
        return sum(self.glyph(c)[1] for c in s) * size / self.upm + track * max(0, len(s) - 1)

    def path(self, c, s, x, y, size, track=0):
        k = size / self.upm
        for ch in s:
            ops, adv = self.glyph(ch)
            cur = (0, 0)
            P = lambda q: (x + q[0] * k, y - q[1] * k)
            for op, a in ops:
                if op == "moveTo":
                    cur = a[0]; c.move_to(*P(cur))
                elif op == "lineTo":
                    cur = a[0]; c.line_to(*P(cur))
                elif op == "curveTo":
                    c.curve_to(*P(a[0]), *P(a[1]), *P(a[2])); cur = a[2]
                elif op == "qCurveTo":
                    pts = list(a)
                    for i in range(len(pts) - 1):
                        q = pts[i]
                        e = pts[i + 1] if i == len(pts) - 2 else ((q[0] + pts[i + 1][0]) / 2, (q[1] + pts[i + 1][1]) / 2)
                        c1 = (cur[0] + 2 / 3 * (q[0] - cur[0]), cur[1] + 2 / 3 * (q[1] - cur[1]))
                        c2 = (e[0] + 2 / 3 * (q[0] - e[0]), e[1] + 2 / 3 * (q[1] - e[1]))
                        c.curve_to(*P(c1), *P(c2), *P(e)); cur = e
                else:
                    c.close_path()
            x += adv * k + track


@functools.lru_cache()
def face(name="sans600"):
    return Face(REPO / "build" / "fonts" / f"{name}.woff2")


def text(c, s, x, y, size, col=WHITE, a=1., anchor="m", heavy=.045, track=0, font="sans600"):
    """y is the baseline. heavy: extra weight as a share of the size."""
    f = face(font)
    w = f.width(s, size, track)
    x0 = x - w / 2 if anchor == "m" else x - w if anchor == "r" else x
    if a <= 0:
        return w
    c.new_path()
    f.path(c, s, x0, y, size, track)
    c.set_source_rgba(*hx(col, a))
    if heavy:
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_line_width(size * heavy)
        c.stroke_preserve()
    c.fill()
    return w


# ------------------------------------------------------------------ shapes
def rr(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()


def paint(c, fill=None, line=None, lw=4, a=1.):
    if fill:
        c.set_source_rgba(*hx(fill, a))
        c.fill_preserve() if line else c.fill()
    if line:
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_source_rgba(*hx(line, a)); c.set_line_width(lw); c.stroke()


def box(c, x, y, w, h, r=10, fill=G2, line=None, lw=4, a=1.):
    rr(c, x, y, w, h, r); paint(c, fill, line, lw, a)


def disc(c, x, y, r, fill=None, line=None, lw=4, a=1.):
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); paint(c, fill, line, lw, a)


def poly(c, pts, fill=None, line=None, lw=4, a=1., close=True):
    c.new_path(); c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    if close:
        c.close_path()
    paint(c, fill, line, lw, a)


def radial(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *hx(col, a)); g.add_color_stop_rgba(1, *hx(col, 0))
    c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def beam(c, x, top_w, bot_w, y0, y1, col=WHITE, a=.12):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *hx(col, a)); g.add_color_stop_rgba(1, *hx(col, a * .15))
    c.new_path(); c.move_to(x - top_w, y0); c.line_to(x + top_w, y0); c.line_to(x + bot_w, y1); c.line_to(x - bot_w, y1)
    c.close_path(); c.set_source(g); c.fill()


class at:
    """with at(c, x, y, scale, rot): local origin."""
    def __init__(s, c, x=0, y=0, sc=1., rot=0., sy=None): s.a = (c, x, y, sc, rot, sy)
    def __enter__(s):
        c, x, y, sc, rot, sy = s.a
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(max(sc, 1e-4), max(sy if sy is not None else sc, 1e-4))
    def __exit__(s, *e): s.a[0].restore()


class solid:
    """with solid(c, z, depth): in 3D, what is drawn inside stands z px nearer and is `depth` deep; flat cairo ignores it."""
    def __init__(s, c, z=0., depth=None): s.c, s.z, s.d = c, z, depth
    def __enter__(s):
        if hasattr(s.c, "ops"):
            s.c.save(); s.c.z += s.z; s.c.depth = s.d or s.c.depth
    def __exit__(s, *e):
        if hasattr(s.c, "ops"): s.c.restore()


# ------------------------------------------------------------------ people
LOOKS = {
    "boss": dict(skin=DRED, line=RED, body=DRED, leg=DRED, kind="suit", hair="slick", hc="#8F230B"),
    "you": dict(skin="#111115", line=WHITE, body="#E9E7EE", leg="#111115", kind="apron", hair="bun", hc=WHITE),
    "banker": dict(skin="#111115", line=LINE, body=G3, leg="#111115", kind="suit", hair="bowler", hc=G4),
    "buyer": dict(skin="#111115", line=LINE, body=G4, leg="#111115", kind="suit", hair="short", hc=G5),
    "landlord": dict(skin="#111115", line=LINE, body=G2, leg="#111115", kind="coat", hair="fedora", hc=G3),
    "c1": dict(skin="#111115", line=LINE, body=G4, leg="#111115", kind="tee", hair="curly", hc=G3),
    "c2": dict(skin="#111115", line=LINE, body=G5, leg="#111115", kind="dress", hair="long", hc=G5),
    "c3": dict(skin="#111115", line=LINE, body=G3, leg="#111115", kind="tee", hair="cap", hc=LINE),
}
REST = ((-.15, -.36), (.15, -.36))
POSE = dict(rest=REST, hips=((-.14, -.44), (.14, -.44)), wide=((-.30, -.62), (.30, -.62)), up=((-.24, -1.0), (.24, -1.0)),
            point_r=((-.14, -.44), (.36, -.70)), point_l=((-.36, -.70), (.14, -.44)), shock=((-.13, -.80), (.13, -.80)),
            tie=((-.14, -.44), (.03, -.62)), present_r=((-.16, -.38), (.31, -.52)), present_l=((-.31, -.52), (.16, -.38)),
            hold=((-.02, -.52), (.13, -.52)), type=((.10, -.46), (.20, -.46)), rub=((-.03, -.53), (.03, -.55)))


def limb(c, pts, w, fill, line, ol):
    for ww, col in ((w + 2 * ol, line), (w, fill)):
        c.new_path(); c.move_to(*pts[0])
        for p in pts[1:]:
            c.line_to(*p)
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.set_source_rgba(*hx(col)); c.set_line_width(ww); c.stroke()


def ik(sx, sy, hx_, hy, L, bend):
    dx, dy = hx_ - sx, hy - sy
    d = max(1e-3, math.hypot(dx, dy))
    if d > 1.98 * L:
        hx_, hy, d = sx + dx / d * 1.98 * L, sy + dy / d * 1.98 * L, 1.98 * L
        dx, dy = hx_ - sx, hy - sy
    h = math.sqrt(max(0, L * L - d * d / 4))
    return (sx + dx / 2 - dy / d * h * bend, sy + dy / 2 + dx / d * h * bend), (hx_, hy)


def eyes(c, mood, look, blink, col):
    lw = .0135
    for s in (-1, 1):
        x, y = s * .043 + look * .014, -.853
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        if mood in ("happy", "laugh") or blink:
            c.new_path()
            if blink and mood not in ("happy", "laugh"):
                c.move_to(x - .02, y); c.line_to(x + .02, y)
            else:
                c.arc(x, y + .012, .021, math.pi * 1.1, math.pi * 1.9)
            c.set_source_rgba(*hx(col)); c.set_line_width(lw); c.stroke()
            continue
        r = .029 if mood == "shock" else .024
        c.save(); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.clip()
        if mood in ("smirk", "tired", "flat"):                         # half-closed lid
            c.rectangle(x - .05, y - (.004 if mood != "tired" else -.002), .1, .06); c.clip()
        disc(c, x, y, r, WHITE)
        disc(c, x + look * .009, y + (.006 if mood != "shock" else 0), .011 if mood != "shock" else .009, "#0A0A0C")
        c.restore()
        c.new_path()
        if mood in ("smirk", "flat"):
            c.move_to(x - .028, y - .004); c.line_to(x + .028, y - .004)
            c.set_source_rgba(*hx(col)); c.set_line_width(.010); c.stroke()
        b = dict(smirk=(-.052, -.040), angry=(-.058, -.032), sad=(-.038, -.054), shock=(-.062, -.062), tired=(-.036, -.044),
                 flat=(-.042, -.042)).get(mood, (-.05, -.05))
        c.new_path(); c.move_to(x + s * .026, y + b[0]); c.line_to(x - s * .022, y + b[1])
        c.set_source_rgba(*hx(col)); c.set_line_width(.012); c.stroke()


def mouth(c, mood, talk, look, col):
    x, y = look * .012, -.790
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.new_path()
    if talk > .12:
        c.save(); c.translate(x, y); c.scale(.024, .008 + .022 * min(1, talk)); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*hx(WHITE)); c.fill(); return
    if mood == "laugh":
        c.arc(x, y - .012, .032, 0, math.pi); c.close_path(); c.set_source_rgba(*hx(WHITE)); c.fill(); return
    if mood == "shock":
        c.arc(x, y + .004, .016, 0, 2 * math.pi)
    elif mood == "happy":
        c.arc(x, y - .018, .030, math.pi * .15, math.pi * .85)
    elif mood == "smirk":
        c.move_to(x - .022, y + .004); c.curve_to(x, y + .012, x + .02, y + .006, x + .034, y - .014)
    elif mood in ("sad", "tired"):
        c.arc(x, y + .026, .026, math.pi * 1.2, math.pi * 1.8)
    else:
        c.move_to(x - .02, y); c.line_to(x + .02, y)
    c.set_source_rgba(*hx(col)); c.set_line_width(.012); c.stroke()


def hair(c, L, back_layer):
    k, col, ln, o = L["hair"], L["hc"], L["line"], .007
    if back_layer:
        if k == "long":
            rr(c, -.105, -.955, .21, .30, .09); paint(c, col, ln, o)
        elif k == "curly":
            for i in range(9):
                a = math.pi * (1 + i / 8)
                disc(c, .095 * math.cos(a), -.875 + .085 * math.sin(a), .042, col, ln, o)
        elif k == "bun":
            disc(c, .03, -.985, .046, col, ln, o)
        return
    c.save(); c.new_path(); c.arc(0, -.85, .0925, 0, 2 * math.pi); c.clip()
    if k in ("bun", "long", "curly", "short"):
        c.new_path(); c.arc(0, -.945, .086, 0, 2 * math.pi); paint(c, col)
    elif k == "slick":
        c.new_path(); c.move_to(-.12, -.86); c.curve_to(-.08, -.915, .0, -.93, .06, -.892); c.curve_to(.085, -.885, .1, -.86, .12, -.85)
        c.line_to(.12, -1.0); c.line_to(-.12, -1.0); c.close_path(); paint(c, col)
    c.restore()
    if k == "bowler":
        c.new_path(); c.arc(0, -.915, .082, math.pi, 2 * math.pi); c.close_path(); paint(c, col, ln, o)
        box(c, -.12, -.925, .24, .022, .011, col, ln, o)
    elif k == "fedora":
        poly(c, [(-.078, -.915), (-.066, -1.0), (-.02, -.985), (.02, -.985), (.066, -1.0), (.078, -.915)], col, ln, o)
        box(c, -.078, -.935, .156, .024, .004, ln)
        box(c, -.135, -.917, .27, .02, .01, col, ln, o)
    elif k == "cap":
        c.new_path(); c.arc(0, -.895, .088, math.pi, 2 * math.pi); c.close_path(); paint(c, col, ln, o)
        box(c, .02, -.905, .13, .02, .01, col, ln, o)


def person(c, who, x, y, h, t, pose=REST, mood="flat", look=0., talk=0., lean=0., walk=None, sit=False, seed=0, flip=False, bounce=0.):
    """x, y: feet on the ground; h: height in px. pose: hand targets in body units. walk: distance walked in px."""
    L = LOOKS[who]
    if isinstance(pose, str):
        pose = POSE[pose]
    br = math.sin(t * 2.1 + seed * 1.7)
    o = .0075
    c.save(); c.translate(x, y - bounce); c.scale(-h if flip else h, h)
    if flip:
        look = -look
    if not sit:                                                     # soft shadow on the floor
        c.save(); c.scale(1, .12); radial(c, 0, 0, .26, "#000000", .55); c.restore()
    hip = -.40 + (.004 * br if walk is None else 0)
    for s in (-1, 1):
        fx, fy = s * .05, 0.
        if walk is not None:
            ph = walk / (h * .42) * 2 * math.pi + (0 if s > 0 else math.pi)
            fx, fy = .10 * math.sin(ph), -.05 * max(0, math.cos(ph))
        if sit:
            knee, foot = (s * .05 + .19, hip + .02), (s * .05 + .20, hip + .21)
        else:
            knee, foot = ik(s * .042, hip, fx, fy, .205, -1 if walk is None else -1)
            if walk is None:
                knee = (s * .052, hip / 2)
        limb(c, [(s * .042, hip), knee, foot], .052, L["leg"], L["line"], o)
    c.save(); c.translate(0, hip); c.rotate(lean); c.translate(0, -hip)
    c.translate(0, .005 * br)
    hair(c, L, True)
    # torso
    K = L["kind"]
    c.new_path()
    if K == "dress":
        c.move_to(-.085, -.70); c.line_to(.085, -.70); c.line_to(.07, -.54); c.line_to(.15, -.30); c.line_to(-.15, -.30); c.line_to(-.07, -.54)
    elif K == "coat":
        c.move_to(-.105, -.715); c.curve_to(-.05, -.735, .05, -.735, .105, -.715); c.line_to(.10, -.45); c.line_to(.135, -.20); c.line_to(-.135, -.20); c.line_to(-.10, -.45)
    else:
        c.move_to(-.105, -.715); c.curve_to(-.05, -.735, .05, -.735, .105, -.715); c.line_to(.092, -.385); c.line_to(-.092, -.385)
    c.close_path(); paint(c, L["body"], L["line"], o * 2)
    if K == "suit":
        ln = L["line"]
        shirt = "#FFD9CC" if who == "boss" else "#E9E7EE"
        poly(c, [(-.045, -.725), (.045, -.725), (0, -.56)], shirt)
        poly(c, [(-.013, -.72), (.013, -.72), (.018, -.60), (0, -.572), (-.018, -.60)], RED if who == "boss" else "#111115")
        for s in (-1, 1):
            poly(c, [(s * .047, -.725), (s * .066, -.65), (s * .002, -.55)], None, ln, o * 1.2, close=False)
        disc(c, 0, -.49, .008, ln); disc(c, 0, -.44, .008, ln)
    elif K == "coat":                                                # double-breasted, belted, collar up
        for s in (-1, 1):
            poly(c, [(s * .02, -.725), (s * .075, -.70), (s * .035, -.60)], G4, L["line"], o)
            for j in range(3):
                disc(c, s * .034, -.56 + j * .055, .008, L["line"])
        box(c, -.10, -.435, .20, .026, .006, G4, L["line"], o)
        poly(c, [(0, -.40), (0, -.205)], None, L["line"], o, close=False)
    elif K == "apron":
        poly(c, [(-.055, -.64), (.055, -.64), (.088, -.39), (-.088, -.39)], G3)
        for s in (-1, 1):
            poly(c, [(s * .05, -.64), (s * .06, -.72)], None, G3, .012, close=False)
        box(c, -.035, -.50, .07, .05, .01, G2, LINE, .005)
    # neck and head
    limb(c, [(0, -.72), (0, -.76)], .045, L["skin"], L["line"], o)
    c.save(); c.translate(0, -.76); c.rotate(.035 * math.sin(t * 1.3 + seed) + look * .03); c.translate(0, .76)
    disc(c, 0, -.85, .0925, L["skin"], L["line"], o * 2)
    hair(c, L, False)
    disc(c, 0, -.85, .0925, None, L["line"], o * 2)
    blink = ((t * .31 + seed * .37) % 1) < .035
    eyes(c, mood, look, blink, WHITE if who != "boss" else "#FFE7DF")
    mouth(c, mood, talk, look, WHITE if who != "boss" else "#FFE7DF")
    c.restore()
    # arms on top
    for s, (hx_, hy) in zip((-1, 1), pose):
        out = cl((abs(hx_) - .20) / .06) if hy < -.48 else 0          # elbow out for hands near the body, down for a reach
        el, hd = ik(s * .098, -.685, hx_, hy + .006 * br, .178, -s * (1 - 2 * out) if hy > -.75 else s)
        limb(c, [(s * .098, -.685), el, hd], .046, L["skin"] if K in ("tee", "dress", "apron") else L["body"], L["line"], o)
        disc(c, hd[0], hd[1], .027, L["skin"], L["line"], o)
    c.restore(); c.restore()


def hand(x, y, h, pose, i, flip=False):
    """World position of hand i (0 left, 1 right) of a person drawn with this pose."""
    p = POSE[pose] if isinstance(pose, str) else pose
    return x + (-1 if flip else 1) * p[i][0] * h, y + p[i][1] * h


# ------------------------------------------------------------------ props
def label(c, s, x, y, size=44, fill="#0E0E12", line=LINE, col=WHITE, p=1., rot=0., padx=.55):
    """A tag centred on x, y that pops in with p 0 to 1."""
    if p <= 0:
        return
    w = face().width(s, size) + size * 2 * padx
    with at(c, x, y, back(p), rot):
        box(c, -w / 2, -size * .82, w, size * 1.64, size * .3, fill, line, 4)
        text(c, s, 0, size * .36, size, col)


def money(c, x, y, w=168, h=68, mine=False, a=1., txt="$10M", rot=0.):
    with at(c, x, y, 1, rot):
        box(c, -w / 2, -h / 2, w, h, 12, "#B5300F" if mine else "#D9D7DE", RED if mine else WHITE, 4, a)
        box(c, -w / 2 + 9, -h / 2 + 9, w - 18, h - 18, 7, None, "#FF9A7C" if mine else G5, 2, a)
        text(c, txt, 0, h * .20, h * .56, WHITE if mine else "#17171C", a)


def coin(c, x, y, r=24, mine=False, spin=0.):
    with at(c, x, y, 1, 0, 1):
        c.scale(max(.25, abs(math.cos(spin))), 1)
        disc(c, 0, 0, r, "#D9D7DE", WHITE, 4)
        text(c, "$", 0, r * .5, r * 1.35, "#17171C")


def ball(c, x, y, r, txt="$60M", sub="DEBT", rot=0.):
    radial(c, x, y, r * 1.9, RED, .30)
    with at(c, x, y, 1, rot):
        disc(c, 0, 0, r, "#26100B", RED, 6)
        disc(c, -r * .36, -r * .40, r * .16, "#FF8E6E", a=.45)
        text(c, txt, 0, r * .16, r * .56, WHITE)
        text(c, sub, 0, r * .56, r * .29, "#FF9A7C")


def chain(c, x0, y0, x1, y1, sag=40, n=9):
    for i in range(n + 1):
        p = i / n
        disc(c, mix(x0, x1, p), mix(y0, y1, p) + sag * 4 * p * (1 - p), 10, None, "#FF7A55", 5)


def company(c, x, y, w, h, t, lit=1., squash=0., sign="YOUR COMPANY", face_in=None, door=True):
    """The company: a small shop-factory, base centre at x, y."""
    c.save(); c.translate(x, y); c.scale(1 + .05 * squash, 1 - .09 * squash); w2 = w / 2
    box(c, w2 * .42, -h * 1.24, w * .13, h * .32, 6, G2, LINE, 4)                            # chimney and smoke
    for i in range(4):
        p = (t * .28 + i / 4) % 1
        disc(c, w2 * .42 + w * .065 + 26 * math.sin(p * 5 + i), -h * 1.26 - p * 120, 13 + 24 * p, G4, a=.45 * (1 - p))
    box(c, -w2, -h, w, h, 8, G1, WHITE, 5)
    poly(c, [(-w2 - 14, -h), (-w2 + w * .1, -h - h * .13), (w2 - w * .1, -h - h * .13), (w2 + 14, -h)], G2, WHITE, 5)
    sz = min(w * .098, 52)
    box(c, -w * .44, -h * .93, w * .88, sz * 1.8, 10, "#0C0C10", WHITE, 4)
    text(c, sign, 0, -h * .93 + sz * 1.25, sz, WHITE)
    for r in range(2):
        for k in range(4):
            wx, wy, ww, wh = -w * .43 + k * w * .225, -h * .68 + r * h * .20, w * .185, h * .145
            on = lit * (1 if (k * 7 + r * 3) % 5 else .45)
            box(c, wx, wy, ww, wh, 5, "#F2EFF8", None, a=.10 + .46 * on)
            box(c, wx, wy, ww, wh, 5, None, LINE, 3)
            poly(c, [(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], None, G3, 3, close=False)
    if door:
        n = 8
        for i in range(n):                                                               # awning
            box(c, -w * .43 + i * w * .86 / n, -h * .27, w * .86 / n, h * .085, 5, "#E9E7EE" if i % 2 else G3)
        box(c, -w * .09, -h * .19, w * .18, h * .19, 5, G3, LINE, 4)
        disc(c, w * .055, -h * .09, 5, WHITE)
        for s in (-1, 1):
            box(c, s * w * .27 - w * .12, -h * .165, w * .24, h * .115, 5, "#F2EFF8", LINE, 3, .38 * lit + .1)
    c.restore()


def bank(c, x, y, w, h, sign="BANK"):
    c.save(); c.translate(x, y)
    box(c, -w * .54, -h * .07, w * 1.08, h * .07, 4, G3, LINE, 4)
    box(c, -w * .46, -h * .72, w * .92, h * .65, 4, G1, LINE, 4)
    for k in range(4):
        box(c, -w * .40 + k * w * .235, -h * .70, w * .095, h * .63, 6, G4, LINE, 3)
    box(c, -w * .52, -h * .80, w * 1.04, h * .10, 4, G3, LINE, 4)
    poly(c, [(-w * .56, -h * .80), (0, -h * 1.02), (w * .56, -h * .80)], G2, LINE, 5)
    text(c, sign, 0, -h * .835, h * .10, WHITE)
    c.restore()


def bubble(c, s, x, y, p, size=42, col="#0E0E12", line=WHITE, tail=1):
    if p <= 0:
        return
    w = face().width(s, size) + 56
    with at(c, x, y, back(p)):
        poly(c, [(tail * 10, 30), (tail * 46, 30), (tail * 44, 66)], line)
        box(c, -w / 2, -42, w, 84, 24, col, line, 4)
        text(c, s, 0, size * .35, size)


def crate(c, x, y, w, h, txt, size=44, fill="#D9D7DE", line=WHITE, col="#17171C", a=1., rot=0., sub=None):
    """A strapped crate, base centre at x, y."""
    with at(c, x, y, 1, rot):
        box(c, -w / 2, -h, w, h, 8, fill, line, 4, a)
        for s in (-1, 1):
            box(c, s * w * .36 - 4, -h + 5, 8, h - 10, 2, G5 if fill != RED else "#FF9A7C", a=.55 * a)
        text(c, txt, 0, -h / 2 + size * .36 - (size * .30 if sub else 0), size, col, a)
        if sub:
            text(c, sub, 0, -h / 2 + size * .36 + size * .62, 34, col, a, heavy=.02)


def hook(c, x, y, top=-300, w=170):
    """A crane hook on two cables, its spreader bar at y."""
    for s in (-1, 1):
        poly(c, [(x + s * 7, top), (x + s * 7, y - 70)], None, LINE, 5, close=False)
        poly(c, [(x, y - 40), (x + s * w, y)], None, LINE, 5, close=False)
    box(c, x - 30, y - 92, 60, 46, 8, "#8F230B", RED, 5)
    c.new_path(); c.arc(x, y - 34, 14, -math.pi / 2, math.pi); paint(c, None, RED, 7)
    box(c, x - w - 8, y - 5, 2 * w + 16, 13, 5, G4, LINE, 3)


def dial(c, x, y, r, frac, mark=None, a=1.):
    """A weighing dial: frac 0 to 1 sweeps 270 degrees; mark draws a reference tick."""
    disc(c, x, y, r, "#101015", WHITE, 8); disc(c, x, y, r - 16, None, G3, 3)
    ang = lambda f: math.pi * (.75 + 1.5 * f)
    for i in range(16):
        q, k = ang(i / 15), (.80 if i % 5 else .74)
        poly(c, [(x + r * k * math.cos(q), y + r * k * math.sin(q)), (x + r * .88 * math.cos(q), y + r * .88 * math.sin(q))], None, G5, 5, close=False)
    if mark is not None:
        q = ang(mark)
        poly(c, [(x + r * .70 * math.cos(q), y + r * .70 * math.sin(q)), (x + r * .98 * math.cos(q), y + r * .98 * math.sin(q))], None, TEAL, 11, close=False)
    q = ang(frac)
    poly(c, [(x + 13 * math.cos(q + 1.57), y + 13 * math.sin(q + 1.57)), (x + r * .72 * math.cos(q), y + r * .72 * math.sin(q)), (x - 13 * math.cos(q + 1.57), y - 13 * math.sin(q + 1.57))], RED, "#FF9A7C", 3)
    disc(c, x, y, 20, RED, "#FF9A7C", 4)


def paper_bill(c, x, y, w, h, title, big, sub, q=1., rot=0., warn=None):
    """A sheet that unrolls downward from y (top edge) with q 0 to 1."""
    if q <= 0:
        return
    with at(c, x, y, 1, rot):
        box(c, -w / 2, 0, w, h * q, 6, "#F4F2F8", WHITE, 3)
        c.save(); c.rectangle(-w / 2, 0, w, h * q); c.clip()
        text(c, title, 0, h * .24, h * .17, "#17171C")
        for i in range(8):
            box(c, -w * .42 + i * w * .108, h * .30, w * .07, 4, 2, G4)
        text(c, big, 0, h * .62, h * .28, "#D93A12" if warn else "#17171C")
        text(c, sub, 0, h * .85, max(34, h * .13), G3, heavy=.02)
        c.restore()
        box(c, -w / 2 - 12, -9, w + 24, 18, 9, G5, WHITE, 3)


def rain(c, t, n=90, x0=-200, x1=1280, y1=None, a=.35):
    y1 = GY if y1 is None else y1
    for i in range(n):
        x = x0 + (i * 137.5) % (x1 - x0); sp = 1500 + (i * 53) % 700
        y = (i * 211 + t * sp) % (y1 + 200) - 200
        poly(c, [(x, y), (x - 10, y + 52)], None, "#B9B6C6", 3, a, close=False)


def umbrella(c, x, y, r, col=G3, line=LINE):
    poly(c, [(x, y), (x, y + r * 1.55)], None, line, 8, close=False)
    c.new_path(); c.arc(x, y + r * .42, r, math.pi * 1.08, math.pi * 1.92); c.close_path(); paint(c, col, line, 5)
    for s in (-.36, .36):
        poly(c, [(x, y - r * .57), (x + s * r, y + r * .12)], None, line, 3, close=False)


def tag(c, s, x, y, size=46, p=1., rot=0., string=None, fill="#0E0E12", line=LINE, col=WHITE):
    """A key tag with a hole; string: y where its thread starts."""
    if p <= 0:
        return
    w = face().width(s, size) + size * 1.3
    if string is not None:
        poly(c, [(x, string), (x, y - size * 1.25)], None, G5, 4, close=False)
    with at(c, x, y, back(p), rot):
        poly(c, [(-w / 2, -size * .7), (-size * .5, -size * 1.35), (size * .5, -size * 1.35), (w / 2, -size * .7), (w / 2, size * .85), (-w / 2, size * .85)], fill, line, 5)
        disc(c, 0, -size * 1.02, size * .15, INK, line, 4)
        text(c, s, 0, size * .42, size, col)


# ------------------------------------------------------------------ backdrops (drawn with a slower parallax)
def city(c, seed, x0=-200, x1=1300, base=GY, dim=1.):
    rng = np.random.default_rng(seed)
    x = x0
    while x < x1:
        w, h = rng.uniform(90, 190), rng.uniform(260, 760)
        box(c, x, base - h, w, h, 3, "#1B1B23")
        for i in range(int(w // 34)):
            for j in range(int(h // 48)):
                if rng.random() < .30:
                    c.rectangle(x + 12 + i * 34, base - h + 18 + j * 48, 12, 18); c.set_source_rgba(*hx("#B9B6C6", .34 * dim)); c.fill()
        x += w + rng.uniform(4, 26)


def floor(c, x0=-300, x1=1500, col="#101015"):
    g = cairo.LinearGradient(0, GY, 0, GY + 420)
    g.add_color_stop_rgba(0, *hx("#24242D")); g.add_color_stop_rgba(.4, *hx(col)); g.add_color_stop_rgba(1, *hx(INK))
    c.rectangle(x0, GY, x1 - x0, H - GY + 200); c.set_source(g); c.fill()
    poly(c, [(x0, GY), (x1, GY)], None, "#3A3A46", 3, close=False)


def panels(c, x0=-300, x1=1500, gap=150, top=-100):
    for i in range(int((x1 - x0) / gap) + 1):
        box(c, x0 + i * gap, top, gap - 10, GY - top, 4, "#13131A" if i % 2 else "#16161E")


def curtains(c, col="#1A1A22", x0=-300, x1=1500):
    for i in range(int((x1 - x0) / 70) + 1):
        x = x0 + i * 70
        g = cairo.LinearGradient(x, 0, x + 70, 0)
        g.add_color_stop_rgba(0, *hx("#0D0D12")); g.add_color_stop_rgba(.5, *hx(col)); g.add_color_stop_rgba(1, *hx("#0D0D12"))
        c.rectangle(x, -200, 71, GY + 200); c.set_source(g); c.fill()


# ------------------------------------------------------------------ captions: word by word
def phrases(words, most=4):
    """words: [(shown, start, end, line)], split at punctuation, at most `most` words."""
    out, cur = [], []
    for i, w in enumerate(words):
        cur.append(w)
        last = i + 1 == len(words) or words[i + 1][3] != w[3]
        if last or w[0][-1] in ".,?!" or len(cur) == most:
            if last and len(cur) == 1 and out and out[-1][-1][3] == w[3] and len(out[-1]) < most and out[-1][-1][0][-1] not in ".,?!":
                out[-1] += cur
            else:
                out.append(cur)
            cur = []
    return out


def captions(c, phr, t, key, y=1476, size=78, maxw=800):
    for i, p in enumerate(phr):
        a = p[0][1] - .06
        b = phr[i + 1][0][1] - .06 if i + 1 < len(phr) else p[-1][2] + .5
        if not a <= t < min(b, p[-1][2] + .6):
            continue
        f, sp = face(), size * .27
        ws = [f.width(w[0], size) for w in p]
        tot = sum(ws) + sp * (len(ws) - 1)
        k = min(1, maxw / tot)
        q = back(pr(t, a, .14), 1.2)
        with at(c, W / 2, y, k * (.86 + .14 * q)):
            x = -tot / 2
            for (w, s, e, _), ww in zip(p, ws):
                on = eo(pr(t, s - .05, .10))
                kw = w.strip(".,?!").lower() in key
                text(c, w, x + 0, 5, size, "#000000", .65, "l", .20)
                text(c, w, x, 0, size, mix_hex("#77747F", RED if kw else WHITE, on), 1, "l", .05)
                x += ww + sp
        return


def mix_hex(a, b, p):
    A, B = hx(a), hx(b)
    return "#" + "".join(f"{int(round(255 * mix(u, v, p))):02x}" for u, v in zip(A[:3], B[:3]))


# ------------------------------------------------------------------ frame
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
VIG = (1 - .42 * np.clip(((_xx - W / 2) / (W * .78)) ** 2 + ((_yy - H * .47) / (H * .62)) ** 2, 0, 1) ** 1.3)[..., None].astype(np.float32)


def finish(world, over, blur_px=0.):
    """world, over: cairo surfaces. Motion blur on the pan, bloom on bright lines, vignette, then the overlay."""
    f = np.frombuffer(world.get_data(), np.uint8).reshape(H, W, 4)[..., :3].copy()
    if blur_px >= 3:
        k = int(blur_px) | 1
        f = cv2.blur(f, (k, 1))
    g = GY + DROP + 4                                              # a polished floor: the set mirrored, fading out
    m = H - g
    r = cv2.blur(f[g - m:g][::-1], (5, 9)).astype(np.float32) * (.30 * np.linspace(1, 0, m) ** 1.4)[:, None, None]
    f[g:] = np.clip(f[g:] + r, 0, 255).astype(np.uint8)
    s = cv2.resize(f, (W // 4, H // 4), interpolation=cv2.INTER_AREA).astype(np.float32)
    b = np.clip(s - 70, 0, None)
    b = cv2.GaussianBlur(b, (0, 0), 3) * .34 + cv2.GaussianBlur(b, (0, 0), 14) * .42
    x = (f.astype(np.float32) + cv2.resize(b, (W, H), interpolation=cv2.INTER_LINEAR)) * VIG
    o = np.frombuffer(over.get_data(), np.uint8).reshape(H, W, 4).astype(np.float32)
    x = x * (1 - o[..., 3:] / 255) + o[..., :3]
    return np.clip(x, 0, 255).astype(np.uint8)


def surface():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    return s, cairo.Context(s)


# ------------------------------------------------------------------ 3D (31 Dec 2026, Pietro: "animations needs to be in 3d")
from playbook import play3                                             # every drawing function above also draws solids on a studio3d Ctx
play3.install(globals())
