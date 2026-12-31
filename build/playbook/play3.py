"""The Playbook world in 3D (31 Dec 2026). Same function names and arguments as engine.py; when the context is a studio3d Ctx
the solid version here is used. Depth, in one rule: z is how near a thing stands. 0 is the line the story happens on; the
back wall and the city are far behind it; people stand at 0; what they hold or what passes in front of them is nearer
(with c.layer(90): ...). People take z= too: person(c, "you", 600, GY, 470, t, z=-80)."""
import math
import numpy as np
from studio3d.stage import Ctx, linear, hexc

CLAY = {"#111115": "#C9C5D2", "#5A1607": "#FF4A1C", "#8F230B": "#A92A0C"}       # line-art inks to clay colours
LOOK3 = {
    "boss": dict(skin="#FF5A2C", body="#D8330C", leg="#8E2008", shoe="#4A1004", hair="#7A1B06", shirt="#FFE3D8", tie="#4A1004", eye="#FFFFFF"),
    "you": dict(skin="#F1ECE6", body="#F7F5F2", leg="#3A3A46", shoe="#17171C", hair="#6B6878", apron="#3F4350"),
    "banker": dict(skin="#B9B6C2", body="#565869", leg="#3A3B47", shoe="#131318", hair="#24242C", shirt="#E9E7EE", tie="#15151A"),
    "buyer": dict(skin="#B9B6C2", body="#8385A0", leg="#4A4B5A", shoe="#131318", hair="#33343F", shirt="#E9E7EE", tie="#15151A"),
    "landlord": dict(skin="#B9B6C2", body="#6E7084", leg="#3A3B47", shoe="#131318", hair="#4A4B58", trim="#8C8A96"),
    "c1": dict(skin="#A9A6B4", body="#7C7B8A", leg="#33343E", shoe="#131318", hair="#33343F"),
    "c2": dict(skin="#A9A6B4", body="#9A98A6", leg="#A9A6B4", shoe="#131318", hair="#55555F"),
    "c3": dict(skin="#A9A6B4", body="#56576A", leg="#33343E", shoe="#131318", hair="#D9D7DE"),
}


def install(g):
    """Wrap engine.py's drawing functions: a Ctx gets the solid version, a cairo context the drawn one."""
    E = type("E", (), {k: staticmethod(v) if callable(v) else v for k, v in g.items()})
    back, face = g["back"], g["face"]
    WHITE, RED, LINE, TEAL, GY, G1, G2, G3, G4, G5 = (g[k] for k in "WHITE RED LINE TEAL GY G1 G2 G3 G4 G5".split())
    cl, mix, ik, POSE = g["cl"], g["mix"], g["ik"], g["POSE"]

    def text(c, s, x, y, size, col=WHITE, a=1., anchor="m", heavy=.045, track=0, font="sans600"):
        return c.text(s, x, y, size, col, a, anchor, max(heavy, .012), font, track=track, z=3, em=.35 if col in (WHITE, TEAL, RED) else 0)

    def paint(c, fill=None, line=None, lw=4, a=1.):
        path = c.path
        if fill:
            c.shape([q for q in path if q[0] != "Z"], fill, a=a)
        elif line:
            for pts, closed in c.points(path):
                c.wire(pts + [pts[0]] if closed else pts, lw / 2, line, a)
        c.path = []

    def box(c, x, y, w, h, r=10, fill=G2, line=None, lw=4, a=1.):
        cx, cy = x + w / 2, y + h / 2
        if fill:
            c.box(cx, cy, w, h, fill, r=r, a=a, mt="glass" if a < .5 else None)
            if line in (RED, TEAL):                              # an accent outline becomes a raised rim
                c.frame(cx, cy, w, h, line, lw=lw, d=min(14, c.depth), r=r, z=4, a=a, em=.5)
        elif line:
            c.frame(cx, cy, w, h, line, lw=lw, d=10, r=r, z=4, a=a, em=.5 if line in (RED, TEAL) else 0)

    def disc(c, x, y, r, fill=None, line=None, lw=4, a=1.):
        if fill and a < .7:
            c.ball(x, y, r, fill, a=a, mt="matte", rz=r * .8)
        elif fill:
            c.disc(x, y, r, fill, d=min(c.depth, r * .8), bevel=r * .2, a=a)
        elif line:
            c.ring(x, y, r, lw / 2, line, a=a)

    def poly(c, pts, fill=None, line=None, lw=4, a=1., close=True):
        if fill:
            c.shape([["M" if i == 0 else "L", *p] for i, p in enumerate(pts)], fill, a=a)
        elif line:
            c.wire(list(pts) + [pts[0]] if close else pts, lw / 2, line, a)

    def radial(c, x, y, r, col, a):
        if hexc(col) == "#000000":
            return                                               # real shadows now
        c.glow(x, y, r, col, a * .55, z=-560 if c.z == 0 else -30)

    def beam(c, x, top_w, bot_w, y0, y1, col=WHITE, a=.12):
        c.sheet([(x - top_w, y0), (x, y0), (x, y1), (x - bot_w, y1)], [(col, 0), (col, a * .8), (col, a * .15), (col, 0)], z=-120)
        c.sheet([(x, y0), (x + top_w, y0), (x + bot_w, y1), (x, y1)], [(col, a * .8), (col, 0), (col, 0), (col, a * .15)], z=-120)

    # ---------------------------------------------------------------- people: clay figures on the same skeleton
    def face3(c, L, mood, look, talk, blink, boss):
        ink, R = "#17120F" if boss else "#1B1B22", .098
        def on(x, y, up=0.):                                     # a point on the head's front
            return x, y, math.sqrt(max(0, (R + .002) ** 2 - x * x - (y + .85) ** 2)) + up
        for s in (-1, 1):
            x, y = s * .038 + look * .022, -.856
            px, py, pz = on(x, y)
            if blink or mood in ("happy", "laugh"):
                pts = [on(x + d, y + (.0 if blink and mood not in ("happy", "laugh") else .010 - .018 * math.cos(d / .022 * 1.35)), .001) for d in (-.021, -.011, 0, .011, .021)]
                for p, q in zip(pts, pts[1:]): c.rod(p, q, .0058, ink, mt="gloss")
            else:
                r = .030 if mood == "shock" else .025
                c._op("ball", "#FFFFFF", mt="gloss", sc=[r, r * (1 if mood == "shock" else .92), .013], at=[px, py, pz - .003], ns=1)
                c._op("ball", "#0A0A0C", mt="gloss", sc=[r * .5, r * .5, .008], at=[px + look * .009, py + .003, pz + .008], ns=1)
                c._op("ball", "#FFFFFF", mt="light", sc=[r * .14, r * .14, .003], at=[px + look * .009 + .005, py - .003, pz + .0155], ns=1)
            b = dict(smirk=(-.044, -.030), angry=(-.052, -.026), sad=(-.034, -.050), shock=(-.060, -.062), tired=(-.032, -.042), flat=(-.040, -.040)).get(mood, (-.050, -.050))
            c.rod(on(x + s * .026, y + b[0], .003), on(x - s * .022, y + b[1], .003), .0064, L["hair"] if L["hair"] != "#FFFFFF" else "#8C8A96")
        x, y = look * .018, -.796
        if talk > .12 or mood in ("laugh", "shock"):
            w, h = (.026, .008 + .020 * min(1, talk)) if talk > .12 else (.032, .020) if mood == "laugh" else (.015, .017)
            c._op("ball", "#3A0D08" if boss else "#2A1A1E", mt="gloss", sc=[w, h, .010], at=[*on(x, y, -.002)], ns=1)
            if h > .012: c._op("ball", "#FFFFFF", sc=[w * .72, h * .28, .006], at=[*on(x, y - h * .55, .005)], ns=1)
        else:
            f = dict(happy=lambda d: -.012 * (d / .03) ** 2 * 1.6 + .006, smirk=lambda d: .006 - .010 * max(0, d / .03) ** 2 * 1.6, sad=lambda d: .010 * (d / .03) ** 2 * 1.4 - .004,
                     tired=lambda d: .010 * (d / .03) ** 2 - .003).get(mood, lambda d: 0)
            pts = [on(x + d + (.008 if mood == "smirk" else 0), y + f(d), .001) for d in (-.028, -.016, -.005, .005, .016, .028)]
            for p, q in zip(pts, pts[1:]): c.rod(p, q, .0055, ink, mt="gloss")
        c._op("ball", L["skin"], mt="skin", sc=[.012, .014, .014], at=[*on(look * .026, -.826, .002)], ns=1)      # nose

    def hair3(c, L, k):
        col = L["hair"]
        cap = lambda sy=1., dy=0., r=.104, cut=1.35, z=-.006: c._op("dome", col, mt="satin", s=[cut], sc=[r, -r * sy, r], at=[0, -.85 + dy, z])
        if k == "slick":
            c.save(); c.translate(0, -.85); c.tilt(.42); c.translate(0, .85); cap(1.04, -.006); c.restore()
            c.rod((-.055, -.925, .070), (.060, -.940, .055), .020, col)
        elif k == "bun":
            c.save(); c.translate(0, -.85); c.tilt(.45); c.translate(0, .85); cap(1.03, -.004); c.restore(); c.ball(.0, -.985, .044, col, z=-.03)
        elif k == "short":
            c.save(); c.translate(0, -.85); c.tilt(.40); c.translate(0, .85); cap(1.04, -.006, cut=1.45); c.restore()
        elif k == "long":
            c.save(); c.translate(0, -.85); c.tilt(.45); c.translate(0, .85); cap(1.05, -.006, .108, 1.5); c.restore()
            c._op("ball", col, sc=[.105, .15, .06], at=[0, -.80, -.055])
        elif k == "curly":
            for i in range(15):
                a = i * 2.4; r = .035 + .062 * math.sqrt(i / 15); c.ball(r * math.cos(a), -.925 + .35 * r + .02 * math.sin(i * 5), .037, col, z=r * math.sin(a) * .9 - .015)
        elif k == "bowler":
            c._op("dome", col, s=[1.571], sc=[.094, -.092, .094], at=[0, -.905, 0]); c.cone((0, -.900, 0), (0, -.914, 0), .134, .134, col); c.cone((0, -.914, 0), (0, -.934, 0), .097, .095, "#0E0E12")
        elif k == "fedora":
            c.cone((0, -.898, 0), (0, -.910, 0), .146, .146, col); c.cone((0, -.910, 0), (0, -.990, 0), .098, .078, col); c.cone((0, -.911, 0), (0, -.934, 0), .1005, .096, "#D9D7DE")
            c._op("ball", col, sc=[.078, .012, .078], at=[0, -.990, 0])
        elif k == "cap":
            c._op("dome", col, s=[1.571], sc=[.102, -.090, .102], at=[0, -.885, 0]); c._op("ball", col, sc=[.075, .008, .07], at=[.02, -.886, .10])

    def person(c, who, x, y, h, t, pose=g["REST"], mood="flat", look=0., talk=0., lean=0., walk=None, sit=False, seed=0, flip=False, bounce=0., z=0.):
        L, K = LOOK3[who], g["LOOKS"][who]
        if isinstance(pose, str): pose = POSE[pose]
        kind = K["kind"]; br = math.sin(t * 2.1 + seed * 1.7)
        c.save(); c.translate(x, y - bounce); c.dz(c.z + z); c.z = 0.; c.scale(-h if flip else h, h, h)
        if flip: look = -look
        c.save(); c.turn(look * .16 + .03 * math.sin(t * .9 + seed))
        hip = -.40 + (.004 * br if walk is None else 0)
        for s in (-1, 1):
            fx, fy, fz = s * .055, -.022, .0
            if walk is not None:
                ph = walk / (h * .42) * 2 * math.pi + (0 if s > 0 else math.pi)
                fx, fy, fz = .10 * math.sin(ph), -.022 - .05 * max(0, math.cos(ph)), s * .03
            if sit: knee, foot = (s * .05 + .19, hip + .02, s * .05), (s * .05 + .20, hip + .19, s * .05)
            else:
                k2, f2 = ik(s * .044, hip, fx, fy, .20, -1); knee, foot = (*k2, fz * .5), (*f2, fz)
                if walk is None: knee = (s * .054, hip / 2, .008)
            c.cone((s * .046, hip, 0), knee, .038, .032, L["leg"]); c.ball(knee[0], knee[1], .032, L["leg"], z=knee[2]); c.cone(knee, foot, .032, .026, L["leg"])
            c._op("ball", L["shoe"], mt="gloss", sc=[.034, .024, .056], at=[foot[0], foot[1] + .002, foot[2] + .022])
        c.save(); c.translate(0, hip); c.rotate(lean); c.translate(0, -hip + .005 * br)
        if kind == "dress": prof = [(.0, -.29), (.155, -.29), (.12, -.42), (.075, -.54), (.088, -.64), (.084, -.70), (.045, -.735), (0, -.74)]
        elif kind == "coat": prof = [(.0, -.20), (.140, -.20), (.118, -.36), (.100, -.45), (.112, -.60), (.108, -.695), (.055, -.738), (0, -.745)]
        else: prof = [(.0, -.375), (.088, -.378), (.094, -.42), (.098, -.52), (.112, -.64), (.105, -.70), (.055, -.738), (0, -.745)]
        flat = .72
        c._op("lathe", L["body"], mt="satin", s=[[a, b] for a, b in prof], sc=[1, 1, flat])
        if kind in ("dress", "coat"): c._op("ball", L["leg"], mt="matte", sc=[prof[1][0] * .96, .004, prof[1][0] * flat * .96], at=[0, prof[1][1] - .004, 0])
        ch = lambda px, py, up=.0: (px, py, flat * math.sqrt(max(0, float(np.interp(-py, [-b for a, b in prof[1:]], [a for a, b in prof[1:]])) ** 2 - px * px)) + up)     # on the chest
        if kind == "suit":
            c.save(); c.translate(0, -.725); c.tilt(-.07); c.dz(ch(0, -.68, .017)[2])
            c.shape([["M", -.050, .004], ["L", .050, .004], ["L", 0, .178]], L["shirt"], d=.03, bevel=.002)
            c.shape([["M", -.013, .008], ["L", .013, .008], ["L", .008, .034], ["L", .017, .125], ["L", 0, .150], ["L", -.017, .125], ["L", -.008, .034]], L["tie"], d=.02, bevel=.003, z=.007, mt="gloss"); c.restore()
            c.cone((0, -.722, 0), (0, -.752, 0), .050, .042, L["shirt"])
            for s in (-1, 1): c.rod(ch(s * .046, -.722, .004), ch(s * .058, -.66, .004), .0095, L["hair"] if who == "boss" else L["leg"]); c.rod(ch(s * .058, -.66, .004), ch(s * .004, -.545, .004), .0095, L["hair"] if who == "boss" else L["leg"])
            for yy in (-.49, -.44): c._op("ball", "#FFD9CC" if who == "boss" else "#D9D7DE", mt="gloss", sc=[.008, .008, .005], at=[*ch(0, yy, .002)], ns=1)
        elif kind == "coat":
            c.cone((0, -.437, 0), (0, -.412, 0), .108, .110, L["trim"])
            for s in (-1, 1):
                c.rod(ch(s * .03, -.725, .008), ch(s * .055, -.625, .006), .013, L["trim"])
                for j in range(3): c._op("ball", "#D9D7DE", mt="gloss", sc=[.008, .008, .005], at=[*ch(s * .034, -.57 + j * .05, .002)], ns=1)
        elif kind == "apron":
            grow = lambda y0, y1: [(float(np.interp(-y, [-b for a, b in prof[1:]], [a for a, b in prof[1:]])) + .006, y) for y in np.linspace(y0, y1, 6)]
            c._op("lathe", L["apron"], mt="matte", s=[[round(a, 4), round(float(b), 4)] for a, b in grow(-.365, -.515)], sc=[1, 1, flat * 1.02], ph=3.6)
            c._op("lathe", L["apron"], mt="matte", s=[[round(a, 4), round(float(b), 4)] for a, b in grow(-.510, -.640)], sc=[1, 1, flat * 1.02], ph=1.15)
            for s in (-1, 1): c.rod(ch(s * .046, -.63, .004), ch(s * .050, -.725, .004), .007, L["apron"])
            c.save(); c.translate(0, -.47); c.dz(ch(0, -.47, .024)[2]); c.box(0, 0, .072, .046, "#59606F", d=.012, r=.008, bevel=.003); c.restore()
        c.cone((0, -.73, 0), (0, -.79, 0), .032, .030, L["skin"], mt="skin")
        c.save(); c.translate(0, -.76); c.rotate(.035 * math.sin(t * 1.3 + seed) + look * .03); c.turn(look * .30); c.translate(0, .76)
        c._op("ball", L["skin"], mt="skin", sc=[.098, .100, .096], at=[0, -.85, 0])
        for s in (-1, 1): c._op("ball", L["skin"], mt="skin", sc=[.014, .024, .018], at=[s * .098, -.842, -.004])
        hair3(c, L, K["hair"]); face3(c, L, mood, look * .5, talk, ((t * .31 + seed * .37) % 1) < .035, who == "boss")
        c.restore(); c.restore(); c.restore()
        c.save(); c.translate(0, hip); c.rotate(lean); c.translate(0, -hip + .005 * br)                    # arms: hands stay where the props expect them
        for s, (hx_, hy) in zip((-1, 1), pose):
            out = cl((abs(hx_) - .20) / .06) if hy < -.48 else 0
            el, hd = ik(s * .108, -.685, hx_, hy + .006 * br, .178, -s * (1 - 2 * out) if hy > -.75 else s)
            near = .105 * cl(1 - (abs(hx_) - .06) / .14) if hy < -.40 else .02
            a, e, q = (s * .108, -.685, 0), (*el, .3 * near + .012), (*hd, near + .02)
            col = L["skin"] if kind in ("tee", "dress", "apron") else L["body"]; m = "skin" if col == L["skin"] else "satin"
            c._op("ball", L["body"], sc=[.036, .036, .036], at=[*a]); c.cone(a, e, .033, .027, col if kind != "apron" else L["body"], mt=m); c._op("ball", col, mt=m, sc=[.027] * 3, at=[*e]); c.cone(e, q, .027, .021, col, mt=m)
            if kind in ("suit", "coat"): c.cone((mix(e[0], q[0], .84), mix(e[1], q[1], .84), mix(e[2], q[2], .84)), q, .0245, .0245, L.get("shirt", "#D9D7DE"))
            c._op("ball", L["skin"], mt="skin", sc=[.029, .029, .027], at=[*q])
        c.restore(); c.restore()

    # ---------------------------------------------------------------- props
    def label(c, s, x, y, size=44, fill="#0E0E12", line=LINE, col=WHITE, p=1., rot=0., padx=.55):
        if p <= 0: return
        w = face().width(s, size) + size * 2 * padx; red = line == RED
        with c.at(x, y, 150 - c.z, back(p), rot, tilt=-.9 * (1 - cl(p))):
            c.box(0, 0, w, size * 1.64, "#C22E0B" if red else "#24242D", d=26, r=size * .3)
            c.frame(0, 0, w - 6, size * 1.64 - 6, "#FF8E6E" if red else "#E9E7EE", lw=4, d=6, r=size * .28, z=3)
            c.text(s, 0, size * .36, size, col, z=1, em=.5)

    def money(c, x, y, w=168, h=68, mine=False, a=1., txt="$10M", rot=0.):
        with c.at(x, y, 60 if c.z == 0 else 0, 1, rot):
            c.box(0, 0, w, h, "#E23C10" if mine else "#E4E1EA", d=max(26, h * .8), r=9, a=a)
            c.box(0, 0, w * .30, h + 2, "#FFB199" if mine else "#B9B6C6", d=max(26, h * .8) + 2, r=2, z=1.5, a=a)
            c.text(txt, 0, h * .20, h * .56, "#17171C" , a, z=2)

    def coin(c, x, y, r=24, mine=False, spin=0.):
        with c.at(x, y, 110 if c.z == 0 else 0, turn=spin, tilt=.25):
            c.disc(0, 0, r * 1.12, "#F2C14E", d=r * .34, bevel=r * .08, mt="metal"); c.ring(0, 0, r * .95, r * .07, "#FFDF8A", mt="metal")
            c.text("$", 0, r * .48, r * 1.3, "#8A5A10", d=2)

    def ball(c, x, y, r, txt="$60M", sub="DEBT", rot=0.):
        c.glow(x, y, r * 1.9, RED, .22, z=-r)
        with c.at(x, y, r, 1, rot):
            c.ball(0, 0, r, "#D8330C", z=-r, mt="gloss")
            c.disc(0, r * .06, r * .72, "#2A0D06", d=r * .5, z=2); c.ring(0, r * .06, r * .72, r * .035, "#FF8E6E", z=1)
            c.text(txt, 0, r * .17, r * .50, WHITE, z=3, em=.4); c.text(sub, 0, r * .50, r * .27, "#FFB199", z=3, em=.3)

    def chain(c, x0, y0, x1, y1, sag=40, n=9):
        n2 = max(n, int(math.dist((x0, y0), (x1, y1)) / 26))
        for i in range(n2 + 1):
            p = i / n2
            with c.at(mix(x0, x1, p), mix(y0, y1, p) + sag * 4 * p * (1 - p), 40, turn=1.2 * (i % 2)): c.ring(0, 0, 13, 4, "#FF7A55", mt="metal")

    def house(c, w, h, d, lit, sign, t, door=True, roof=True, seed=0):
        """The company: walls, windows that glow, a sign board, an awning and a door; base centre at the origin, front at z."""
        c.box(0, -h / 2, w, h, "#4B4D5C", d=d, r=6)
        if roof:
            c.box(0, -h - h * .035, w + 34, h * .07, "#D9D7DE", d=d + 34, r=6, z=17); c.box(0, -h - h * .10, w * .86, h * .08, "#5B5D6E", d=d * .8, r=6, z=-d * .1)
            c.cone((w * .28, -h * 1.10, -d * .5), (w * .28, -h * 1.32, -d * .5), w * .055, w * .048, "#A9A6B4")
            for i in range(5):
                p = (t * .28 + i / 5) % 1; c.ball(w * .28 + 26 * math.sin(p * 5 + i), -h * 1.34 - p * 130, 14 + 26 * p, "#B9B6C6", a=.55 * (1 - p), z=-d * .5, mt="matte")
        sz = min(w * .092, 50); sw = max(w * .60, text_w(sign, sz) + sz * 1.2)
        c.box(0, -h * .93 + sz * .9, min(sw, w * .96), sz * 1.8, "#121218", d=26, r=9, z=22); c.text(sign, 0, -h * .93 + sz * 1.25, sz, WHITE, z=23, em=.6)
        for r in range(2):
            for k in range(4):
                ww, wh = w * .172, h * .145; wx, wy = -w * .43 + k * w * .225 + w * .0925, -h * .68 + r * h * .20 + wh / 2
                on = lit * (1 if (k * 7 + r * 3 + seed) % 5 else .35)
                c.box(wx, wy, ww + 10, wh + 10, "#D9D7DE", d=12, r=5, z=5); c.box(wx, wy, ww, wh, E.mix_hex("#20222C", "#FFE2A8", on), d=10, r=3, z=6.5, mt="satin", em=round(.75 * on, 2))
                c.box(wx, wy, 4, wh, "#D9D7DE", d=6, r=1, z=9)
        if door:
            n = 8
            for i in range(n):
                X = -w * .43 + (i + .5) * w * .86 / n
                with c.at(X, -h * .272, 4, tilt=.95): c.box(0, h * .055, w * .86 / n - 1, h * .125, "#F1EEF6" if i % 2 else "#7C7B8A", d=8, r=3, bevel=2)
            c.box(0, -h * .095, w * .18, h * .19, "#17181F", d=14, r=4, z=5); c.box(0, -h * .10, w * .13, h * .14, "#FFE2A8" if lit > .4 else "#2A2C38", d=6, r=3, z=6, em=round(.6 * lit, 2)); c.ball(w * .065, -h * .085, 5, "#F2C14E", z=11, mt="metal")
            for s in (-1, 1): c.box(s * w * .27, -h * .107, w * .25, h * .125, "#D9D7DE", d=12, r=4, z=5); c.box(s * w * .27, -h * .107, w * .235, h * .110, E.mix_hex("#20222C", "#FFE2A8", lit), d=10, r=3, z=6.5, em=round(.7 * lit, 2))

    def text_w(s, size): return face().width(s, size)

    def company(c, x, y, w, h, t, lit=1., squash=0., sign="YOUR COMPANY", face_in=None, door=True):
        with c.at(x, y, -70 if c.z == 0 else 0):
            c.scale(1 + .05 * squash, 1 - .09 * squash, 1); house(c, w, h, min(300, w * .6), lit, sign, t, door)

    def bank(c, x, y, w, h, sign="BANK"):
        with c.at(x, y, -70 if c.z == 0 else 0):
            d = w * .5; S = "#C9C6D3"
            for i in range(3): c.box(0, -h * .012 - i * h * .024, w * (1.12 - .05 * i), h * .024, S, d=d + 60 - 20 * i, r=3, z=60 - 20 * i, bevel=2)
            c.box(0, -h * .40, w * .86, h * .66, "#5B5D6E", d=d * .8, r=4, z=-40)
            for k in range(4):
                X = -w * .36 + k * w * .24; c.cone((X, -h * .08, 0), (X, -h * .70, 0), w * .046, w * .038, "#F1EEF6"); c.box(X, -h * .70, w * .11, h * .02, S, d=w * .11, r=3, z=w * .055); c.box(X, -h * .085, w * .11, h * .02, S, d=w * .11, r=3, z=w * .055)
            c.box(0, -h * .755, w * 1.04, h * .10, S, d=d + 40, r=4, z=48); c.text(sign, 0, -h * .725, h * .085, "#17171C", z=49)
            c.shape([["M", -w * .56, -h * .805], ["L", 0, -h * 1.02], ["L", w * .56, -h * .805]], "#A9A6B4", d=d + 40, bevel=4, z=48); c.disc(0, -h * .875, h * .045, "#F2C14E", d=14, z=56, mt="metal")

    def bubble(c, s, x, y, p, size=42, col="#0E0E12", line=WHITE, tail=1):
        if p <= 0: return
        w = face().width(s, size) + 56
        with c.at(x, y, 130, back(p), tilt=-.8 * (1 - cl(p))):
            c.shape([["M", tail * 10, 24], ["L", tail * 50, 24], ["L", tail * 46, 72]], "#F4F2F8", d=22); c.box(0, 0, w, 84, "#F4F2F8", d=26, r=26); c.text(s, 0, size * .35, size, "#17171C")

    def crate(c, x, y, w, h, txt, size=44, fill="#D9D7DE", line=WHITE, col="#17171C", a=1., rot=0., sub=None):
        red = fill == RED; body = "#E23C10" if red else "#E4E1EA" if fill == "#D9D7DE" else fill
        with c.at(x, y, 60 if c.z == 0 else 0, 1, rot):
            d = min(200, max(70, w * .7)); c.box(0, -h / 2, w, h, body, d=d, r=8, a=a)
            for s in (-1, 1): c.box(s * w * .40, -h / 2, w * .05, h + 3, "#FFB199" if red else "#8C8A96", d=d + 3, r=2, z=1.5, a=a)
            c.text(txt, 0, -h / 2 + size * .36 - (size * .30 if sub else 0), size, col, a, z=1)
            if sub: c.text(sub, 0, -h / 2 + size * .36 + size * .62, 34, col, a, heavy=.02, z=1)

    def hook(c, x, y, top=-300, w=170):
        with c.at(0, 0, 0 if c.z else -150):
            for s in (-1, 1):
                c.rod((x + s * 9, top, 0), (x + s * 9, y - 80, 0), 4, "#D9D7DE", mt="metal")
                for q in (-1, 1): c.rod((x, y - 34, 0), (x + s * w, y, q * 90), 4, "#D9D7DE", mt="metal")
            c.box(x, y - 74, 84, 58, "#D8330C", d=70, r=10, z=35); c.ring(x, y - 34, 16, 7, "#FF7A55", mt="metal")
            for q in (-1, 1): c.box(x, y + 2, 2 * w + 24, 16, "#F2C14E", d=16, r=4, z=q * 90 + 8, mt="satin")

    def dial(c, x, y, r, frac, mark=None, a=1.):
        with c.at(x, y, 10):
            c.disc(0, 0, r, "#E4E1EA", d=70, bevel=8); c.disc(0, 0, r - 16, "#1B1C25", d=20, z=2); ang = lambda f: math.pi * (.75 + 1.5 * f)
            for i in range(16):
                q, k = ang(i / 15), (.78 if i % 5 else .70); c.rod((r * k * math.cos(q), r * k * math.sin(q), 6), (r * .84 * math.cos(q), r * .84 * math.sin(q), 6), 3 if i % 5 else 5, "#D9D7DE")
            if mark is not None: q = ang(mark); c.rod((r * .66 * math.cos(q), r * .66 * math.sin(q), 9), (r * .96 * math.cos(q), r * .96 * math.sin(q), 9), 7, TEAL, em=.6)
            q = ang(frac); c.cone((0, 0, 22), (r * .72 * math.cos(q), r * .72 * math.sin(q), 18), 13, 3, "#FF4A1C", mt="gloss"); c.ball(0, 0, 22, "#FF4A1C", z=16, mt="gloss")

    def paper_bill(c, x, y, w, h, title, big, sub, q=1., rot=0., warn=None):
        if q <= 0: return
        with c.at(x, y, 110 if c.z == 0 else 0, 1, rot, tilt=.10 * (1 - q)):
            c.box(0, h * q / 2, w, h * q, "#F7F5FA", d=7, r=5, bevel=2)
            for s, yy, sz, col in ((title, .24, h * .17, "#17171C"), (big, .62, h * .28, "#D93A12" if warn else "#17171C"), (sub, .85, max(34, h * .13), "#30303B")):
                if q > yy + .06: c.text(s, 0, h * yy, sz, col, d=3)
            if q > .4: c.box(0, h * .31, w * .84, 4, "#55555F", d=3, r=1, z=1, bevel=.5)
            c.rod((-w / 2 - 14, 0, 0), (w / 2 + 14, 0, 0), 11, "#8C8A96", mt="metal")

    def rain(c, t, n=90, x0=-200, x1=1280, y1=None, a=.35):
        y1 = GY if y1 is None else y1
        for i in range(n):
            x = x0 + (i * 137.5) % (x1 - x0); sp = 1500 + (i * 53) % 700; y = (i * 211 + t * sp) % (y1 + 200) - 200; z = -400 + (i * 97) % 700
            c.rod((x, y, z), (x - 10, y + 52, z), 1.8, "#B9C6E6", a=.5, mt="light", ns=1)

    def umbrella(c, x, y, r, col=G3, line=LINE):
        with c.at(x, y, 60):
            c.rod((0, 0, 0), (0, r * 1.55, 0), 5, "#D9D7DE", mt="metal")
            c._op("dome", "#4A4B58", s=[1.25], sc=[r * 1.05, -r, r * 1.05], at=[0, r * .42, 0], a=.999); c.ball(0, -r * .60, 8, "#D9D7DE")
            for i in range(8): q = i * math.pi / 4 + .2; c.ball(r * math.cos(q), r * .11, 7, "#D9D7DE", z=r * math.sin(q))

    def tag(c, s, x, y, size=46, p=1., rot=0., string=None, fill="#0E0E12", line=LINE, col=WHITE):
        if p <= 0: return
        w = face().width(s, size) + size * 1.3
        if string is not None: c.rod((x, string, 60), (x, y - size * 1.25, 60), 2.5, "#8C8A96")
        with c.at(x, y, 60, back(p), rot, turn=1.4 * (1 - cl(p))):
            pts = [(-w / 2, -size * .7), (-size * .5, -size * 1.35), (size * .5, -size * 1.35), (w / 2, -size * .7), (w / 2, size * .85), (-w / 2, size * .85)]
            c.shape([["M" if i == 0 else "L", *q] for i, q in enumerate(pts)], "#24242D" if col == WHITE else fill, d=18, bevel=5)
            c.ring(0, -size * 1.02, size * .17, 5, "#F2C14E", z=3, mt="metal"); c.text(s, 0, size * .42, size, col, em=.5)

    # ---------------------------------------------------------------- places
    def city(c, seed, x0=-200, x1=1300, base=GY, dim=1.):
        rng = np.random.default_rng(seed)
        for row, zf in ((0, -900), (1, -560)):
            x = x0 - 500 + 200 * row
            while x < x1 + 500:
                w, h = rng.uniform(150, 260), rng.uniform(420, 1050) * (1.25 - .5 * row); c.box(x + w / 2, base - h / 2, w, h, "#23242F" if row else "#1A1B24", d=200, r=3, z=zf)
                for i in range(int(w // 44)):
                    for j in range(int(h // 74)):
                        if rng.random() < .22: c.box(x + 26 + i * 44, base - h + 34 + j * 74, 18, 28, "#FFDFA0", d=4, r=1, z=zf + 2, bevel=.5, a=.35 + .6 * dim if dim < .5 else 1, em=.8 * dim, ns=1)
                x += w + rng.uniform(6, 60)

    def floor(c, x0=-300, x1=1500, col="#101015"): pass          # the stage has a real floor
    def panels(c, x0=-300, x1=1500, gap=150, top=-100):
        for i in range(-3, int((x1 - x0) / 260) + 4): c.box(x0 + i * 260 + 125, GY - 760, 244, 1520, "#23242E" if i % 2 else "#1E1F28", d=40, r=6, z=-520)
        c.box(600, GY - 34, 2600, 68, "#2E303C", d=30, r=4, z=-500)

    def curtains(c, col="#1A1A22", x0=-300, x1=1500):
        red = hexc(col)[1:3] > "30"
        for i in range(-6, int((x1 - x0) / 64) + 8): c.rod((x0 + i * 64, -260, -560), (x0 + i * 64, GY, -560), 40, "#6A1A08" if red else "#262733", mt="matte")

    for k, f in dict(text=text, paint=paint, box=box, disc=disc, poly=poly, radial=radial, beam=beam, person=person, label=label, money=money, coin=coin, ball=ball, chain=chain,
                     company=company, bank=bank, bubble=bubble, crate=crate, hook=hook, dial=dial, paper_bill=paper_bill, rain=rain, umbrella=umbrella, tag=tag, city=city, floor=floor,
                     panels=panels, curtains=curtains).items():
        def wrap(new, old):
            import functools
            @functools.wraps(old)
            def go(c, *a, **kw):
                if isinstance(c, Ctx): return new(c, *a, **kw)
                kw.pop("z", None); return old(c, *a, **kw)
            return go
        g[k] = wrap(f, g[k])

    old_rr = g["rr"]
    g["rr"] = old_rr
