"""studio3d (31 Dec 2026): real 3D objects for the Reels, drawn from Python. Pietro, 31 Dec: "animations needs to be in 3d,
not in 2d - keep the same format for the rest". Standard and examples: docs/production/3d-standard.md.

    st = Stage()                                      # one headless Chrome page; 1080x1920 by default
    c = Ctx()                                         # a drawing context: same calls as cairo, but things have depth
    c.box(540, 1000, 200, 300, "#F2C14E", mt="metal") # centre x, centre y, w, h; front face at the context's z
    img = st.frame(c, eye=(540, 700, 2600))           # BGR numpy picture, ready for the flat text overlay

World units are frame pixels: x right, y down, z towards the viewer. The plane z = 0 lands exactly on the frame's pixels
for every eye position, so flat labels drawn later still line up with objects standing on it.
"""
import base64, contextlib, functools, http.server, json, math, os, pathlib, threading

import cv2
import numpy as np

BUILD = pathlib.Path(__file__).resolve().parent.parent
MINT, BLUE, GOLD, CORAL, IVORY = "#8BE0BC", "#7FB5F0", "#F2C14E", "#FF6F61", "#F4F2EA"


def hexc(col):
    if isinstance(col, str):
        return col
    return "#" + "".join(f"{int(max(0, min(255, round(v if max(col[:3]) > 1 else v * 255)))):02x}" for v in col[:3])


def linear(col):
    h = hexc(col).lstrip("#")
    return [(((int(h[i:i + 2], 16) / 255) + .055) / 1.055) ** 2.4 if int(h[i:i + 2], 16) > 10 else int(h[i:i + 2], 16) / 255 / 12.92 for i in (0, 2, 4)]


# ---------------------------------------------------------------- the renderer
def setup():
    """three.js, once per machine (build/studio/package.json pins the version)."""
    if not (BUILD / "studio/node_modules/three/build/three.module.js").exists():
        import subprocess
        subprocess.run(["npm", "ci", "--silent"], cwd=BUILD / "studio", check=True)


class Stage:
    def __init__(self, w=1080, h=1920, floor=1290):
        from playwright.sync_api import sync_playwright
        setup()
        class Quiet(http.server.SimpleHTTPRequestHandler):
            def log_message(self, *a): pass
        hd = functools.partial(Quiet, directory=str(BUILD))
        self.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), hd)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.pw = sync_playwright().start()
        exe = next((p for p in (os.environ.get("CHROME", ""), "/usr/bin/google-chrome") if p and os.path.exists(p)), None)
        self.b = self.pw.chromium.launch(executable_path=exe, args=["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist",
                                                                    "--disable-background-networking", "--no-first-run"])
        self.p = self.b.new_page(viewport=dict(width=w, height=h)); self.log = []
        self.p.on("console", lambda m: self.log.append(m.text)); self.p.on("pageerror", lambda e: self.log.append("PAGEERROR " + str(e)))
        self.p.goto(f"http://127.0.0.1:{self.srv.server_address[1]}/studio3d/stage.html")
        self.p.wait_for_function("window.boot !== undefined", timeout=60000)
        self.p.evaluate("o => window.boot(o)", dict(w=w, h=h, floor=floor))
        self.w, self.h, self.sent, self.first = w, h, set(), True

    def frame(self, ctx, eye=None, view=None, light=None, bg="#0A0A0C", floor="#15151B", floor_y=None, mirror=.4, fog=3200):
        """eye: (x, y, distance) of the viewer; view: (centre x, centre y, zoom) of the picture; floor=None: no floor."""
        new = {k: v for k, v in GLYPHS.items() if k not in self.sent and k in ctx.glyphs}
        f = dict(ops=ctx.ops, glyphs=new, eye=eye or (self.w / 2, self.h * .36, 2600), view=view or (self.w / 2, self.h / 2, 1), light=light or {},
                 bg=bg, floor=floor, mirror=mirror, fog=fog, first=self.first)
        if floor_y is not None:
            f["floorY"] = floor_y
        self.sent |= set(new); self.first = False
        url = self.p.evaluate("s => window.shot(JSON.parse(s))", json.dumps(f, separators=(",", ":")))
        bad = [x for x in self.log if "PAGEERROR" in x or "THREE.WebGLProgram" in x]
        if bad:
            raise RuntimeError(bad[0][:600])
        return cv2.imdecode(np.frombuffer(base64.b64decode(url.split(",", 1)[1]), np.uint8), cv2.IMREAD_COLOR)

    def close(self):
        self.b.close(); self.pw.stop(); self.srv.shutdown()


# ---------------------------------------------------------------- type: raised letters from the page's own font files
GLYPHS, _FACES = {}, {}


def face(name):
    if name not in _FACES:
        from fontTools.ttLib import TTFont
        p = BUILD / "studio3d/fonts" / f"{name}.woff2"            # the page's fonts with overlapping strokes merged: solids need clean outlines
        p = p if p.exists() else BUILD / "fonts" / f"{name}.woff2"
        f = TTFont(str(p)); _FACES[name] = (f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm, {})
    return _FACES[name]


def glyph(name, ch):
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    gs, cmap, upm, adv = face(name); gid = f"{name}:{ord(ch):x}"
    if gid not in GLYPHS:
        pen = DecomposingRecordingPen(gs); n = cmap[ord(ch)]; gs[n].draw(pen); out, cur = [], (0, 0); k = 1 / upm
        r = lambda *a: [round(v * k, 5) for v in a]
        for op, a in pen.value:
            if op == "moveTo": cur = a[0]; out.append(["M", *r(*cur)])
            elif op == "lineTo": cur = a[0]; out.append(["L", *r(*cur)])
            elif op == "curveTo": out.append(["C", *r(*a[0], *a[1], *a[2])]); cur = a[2]
            elif op == "qCurveTo":
                pts = list(a)
                for i in range(len(pts) - 1):
                    q = pts[i]; e = pts[i + 1] if i == len(pts) - 2 else ((q[0] + pts[i + 1][0]) / 2, (q[1] + pts[i + 1][1]) / 2)
                    out.append(["Q", *r(*q, *e)]); cur = e
        GLYPHS[gid] = out; adv[ch] = gs[n].width / upm
    return gid, adv[ch]


def text_width(s, size, font="sans600", track=0):
    return sum(glyph(font, ch)[1] for ch in s) * size + track * max(0, len(s) - 1)


# ---------------------------------------------------------------- the context
class Ctx:
    """Collects one frame's objects. save/restore/translate/scale/rotate and the path calls work as in cairo; turn, tilt and
    dz add the third dimension. z is the depth of the FRONT of what is drawn next; bodies extend away from the viewer."""

    def __init__(self):
        self.M, self.st, self.ops, self.glyphs = np.eye(4), [], [], set()
        self.z, self.depth, self.src, self.lw, self.path, self.n, self.dash, self.mt = 0., 26., ((1, 1, 1), 1.), 2., [], 0, None, None

    # ---- space
    def save(self): self.st.append((self.M.copy(), self.z, self.depth, self.mt))
    def restore(self): self.M, self.z, self.depth, self.mt = self.st.pop()
    def _t(self, x, y, z): m = np.eye(4); m[:3, 3] = x, y, z; self.M = self.M @ m
    def translate(self, x, y): self._t(x, y, 0)
    def dz(self, z): self._t(0, 0, z)
    def scale(self, x, y=None, z=None):
        y = x if y is None else y; self.M = self.M @ np.diag([x, y, math.sqrt(abs(x * y)) if z is None else z, 1.])
    def rotate(self, a):
        m = np.eye(4); m[0, 0] = m[1, 1] = math.cos(a); m[0, 1], m[1, 0] = -math.sin(a), math.sin(a); self.M = self.M @ m
    def turn(self, a):                                          # about the vertical axis: a door, a coin, a page
        m = np.eye(4); m[0, 0] = m[2, 2] = math.cos(a); m[0, 2], m[2, 0] = math.sin(a), -math.sin(a); self.M = self.M @ m
    def tilt(self, a):                                          # about the horizontal axis: falling back, a lid
        m = np.eye(4); m[1, 1] = m[2, 2] = math.cos(a); m[1, 2], m[2, 1] = -math.sin(a), math.sin(a); self.M = self.M @ m

    @contextlib.contextmanager
    def at(self, x=0, y=0, z=0, sc=1., rot=0., turn=0., tilt=0.):
        """with c.at(x, y, z, sc, rot, turn, tilt): a local origin; inside it the context's own z starts again from 0."""
        self.save(); self._t(x, y, z + self.z); self.z = 0.
        if rot: self.rotate(rot)
        if turn: self.turn(turn)
        if tilt: self.tilt(tilt)
        if sc != 1: self.scale(max(sc, 1e-4))
        try: yield self
        finally: self.restore()

    @contextlib.contextmanager
    def layer(self, z, depth=None, mt=None):
        """with c.layer(120): what is drawn inside stands 120 px nearer."""
        self.save(); self.z = z; self.depth = depth or self.depth; self.mt = mt or self.mt
        try: yield self
        finally: self.restore()

    def _op(self, k, c="#fff", a=1., mt=None, z=0., **kw):
        if a <= .004:
            return None
        self.n += 1
        m = self.M @ np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, self.z + z], [0, 0, 0, 1.]])
        m[2, 3] += self.n * .02                                 # later things sit a hair in front: no flicker between touching faces
        o = dict(k=k, c=hexc(c), m=[round(float(v), 4) for v in m[:3].ravel()], **kw)
        mt = mt or self.mt
        if mt: o["mt"] = mt
        if a < .995: o["a"] = round(a, 3)
        self.ops.append(o); return o

    # ---- solids
    def box(self, x, y, w, h, c, d=None, r=10, bevel=None, z=0., **kw):
        """A block with soft edges: centre x, y; front face at z; d deep."""
        d = self.depth if d is None else d
        small = abs(self.M[0, 0]) > 20 or abs(self.M[1, 1]) > 20      # inside a figure drawn in units of its own height
        if min(w, h) > (.002 if small else .5):
            return self._op("box", c, z=z, s=[round(float(v), 4 if small else 1) for v in (w, h, d, r, min(6, .18 * min(w, h)) if bevel is None else bevel)], at=[round(x, 2), round(y, 2), 0], **kw)
    def frame(self, x, y, w, h, c, lw=6, d=10, r=10, z=0., **kw):
        return self._op("frame", c, z=z, s=[round(float(v), 1) for v in (w, h, d, r, lw)], at=[x, y, 0], **kw)
    def rod(self, p0, p1, r, c, z=0., **kw):
        """A round-ended bar between two (x, y, z) points."""
        p0, p1 = [[float(v) for v in (*p, 0)[:3]] for p in (p0, p1)]
        l = math.dist(p0, p1)
        return self._op("cap", c, z=z, s=[round(l, 2 if l > 2 else 4), round(r, 4)], p=[p0, p1], **kw)
    def cone(self, p0, p1, r0, r1, c, z=0., **kw):
        """A tapered cylinder, r0 at p0 to r1 at p1."""
        p0, p1 = [[float(v) for v in (*p, 0)[:3]] for p in (p0, p1)]
        return self._op("cone", c, z=z, s=[r1, r0, round(math.dist(p0, p1), 3)], p=[p0, p1], **kw)
    def ball(self, x, y, r, c, z=0., rz=None, ry=None, **kw):
        return self._op("ball", c, z=z, sc=[r, ry or r, rz or r], at=[x, y, 0], **kw)
    def disc(self, x, y, r, c, d=None, z=0., bevel=3, **kw):
        return self._op("disc", c, z=z, s=[round(float(v), 4) for v in (r, self.depth if d is None else d, bevel)], at=[x, y, 0], **kw)
    def ring(self, x, y, r, t, c, z=0., arc=2 * math.pi, **kw):
        return self._op("ring", c, z=z, s=[round(r, 3), round(t, 3), round(arc, 3)], at=[x, y, 0], **kw)
    def lathe(self, prof, c, z=0., flat=1., **kw):
        """A turned body from (radius, y) points; flat squeezes it front to back."""
        return self._op("lathe", c, z=z, s=[[round(a, 4), round(b, 4)] for a, b in prof], sc=[1, 1, flat], **kw)
    def shape(self, cmds, c, d=None, bevel=2, z=0., **kw):
        d = self.depth if d is None else d
        return self._op("ext", c, z=z, s=[[q[0], *[round(float(v), 2 if abs(self.M[0, 0]) < 20 else 4) for v in q[1:]]] for q in cmds], d=d, b=min(bevel, d / 2.2), **kw)
    def text(self, s, x, y, size, c="#fff", a=1., anchor="m", heavy=.045, font="sans600", d=None, z=0., track=0, **kw):
        """Raised letters; y is the baseline."""
        w = text_width(s, size, font, track)
        if not s.strip() or a <= 0:
            return w
        x0 = x - w / 2 if anchor == "m" else x - w if anchor == "r" else x
        g = [(glyph(font, ch)[0], round(glyph(font, ch)[1] * size + track, 3)) for ch in s]; self.glyphs |= {q[0] for q in g}
        dep = round((.10 if size >= 60 else .05) if d is None else d / size, 3)
        self._op("txt", c, a, z=z + 1, g=g, x=round(x0, 2), y=round(y, 2), b=round(heavy / 2, 4), d=dep, **kw)
        if self.ops[-1]["k"] == "txt": self.ops[-1]["z"] = round(size, 2)
        return w

    # ---- light
    def glow(self, x, y, r, c, a=.5, z=0., dark=False, ry=None):
        return self._op("glow", c, a, "glow", z, sc=[r, ry or r, 1], at=[x, y, 0], em=1 if dark else 0)
    def sheet(self, pts, cols, z=0., add=True):
        """A polygon of light: cols holds (colour, opacity) for each corner."""
        return self._op("flat", "#fff", 1, "add" if add else "sheet", z, s=[[round(float(v), 1) for v in p] for p in pts], vc=[[round(v, 4) for v in linear(q)] + [round(a, 3)] for q, a in cols])

    # ---- cairo's path calls: filled paths become extruded solids, strokes become round bars
    def new_path(self): self.path = []
    def _pt(self): return next((q[-2:] for q in reversed(self.path) if q[0] != "Z"), (0, 0))
    def move_to(self, x, y): self.path.append(["M", x, y])
    def line_to(self, x, y): self.path.append(["L" if self.path else "M", x, y])
    def curve_to(self, *a): self.path.append(["C", *a])
    def close_path(self): self.path.append(["Z"])
    def rectangle(self, x, y, w, h): self.path += [["M", x, y], ["L", x + w, y], ["L", x + w, y + h], ["L", x, y + h], ["Z"]]
    def arc(self, x, y, r, a0, a1):
        while a1 < a0: a1 += 2 * math.pi
        n = max(2, int(abs(a1 - a0) / .2) + 1)
        for i in range(n + 1):
            q = a0 + (a1 - a0) * i / n; self.path.append(["L" if self.path and self.path[-1][0] != "Z" or i else "M", x + r * math.cos(q), y + r * math.sin(q)])
    def set_source_rgba(self, r, g, b, a=1.): self.src = ((r, g, b), a)
    def set_source_rgb(self, r, g, b): self.src = ((r, g, b), 1.)
    def set_line_width(self, w): self.lw = w
    def set_line_cap(self, *_): pass
    def set_line_join(self, *_): pass
    def set_dash(self, d, *_): self.dash = d or None
    def clip(self): self.path = []
    def points(self, path=None):
        """The current path as lists of points (curves sampled)."""
        subs, cur = [], None
        for q in (self.path if path is None else path):
            if q[0] == "M": cur = [tuple(q[1:3])]; subs.append([cur, False])
            elif q[0] == "L": cur.append(tuple(q[1:3]))
            elif q[0] == "C":
                p0 = cur[-1]; a = [p0, q[1:3], q[3:5], q[5:7]]
                for i in range(1, 9):
                    u = i / 8; w = ((1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3); cur.append(tuple(sum(w[k] * a[k][j] for k in range(4)) for j in (0, 1)))
            elif q[0] == "Z" and subs: subs[-1][1] = True
        return subs
    def fill_preserve(self):
        col, a = self.src
        if a > 0 and len(self.path) > 2:
            self.shape([q for q in self.path if q[0] != "Z"], col, a=a)
    def fill(self): self.fill_preserve(); self.path = []
    def stroke_preserve(self):
        col, a = self.src
        for pts, closed in self.points():
            if closed: pts = pts + [pts[0]]
            self.wire(pts, self.lw / 2, col, a)
    def stroke(self): self.stroke_preserve(); self.path = []
    def wire(self, pts, r, col, a=1., z=0., **kw):
        if self.dash: pts_l = _dash(pts, self.dash)
        else: pts_l = [pts]
        for ps in pts_l:
            for p, q in zip(ps, ps[1:]):
                if math.dist(p, q) > 1e-6: self.rod(p, q, r, col, z=z, a=a, **kw)


def _dash(pts, d):
    on, off = d[0], d[-1]; out, cur, left, draw = [], [pts[0]], on, True
    for p, q in zip(pts, pts[1:]):
        L = math.dist(p, q); s = 0
        while L - s > left:
            s += left; m = (p[0] + (q[0] - p[0]) * s / L, p[1] + (q[1] - p[1]) * s / L)
            if draw: out.append(cur + [m])
            cur, draw = [m], not draw; left = on if draw else off
        left -= L - s; cur.append(q)
    if draw and len(cur) > 1: out.append(cur)
    return out


def finish(img, bloom=.4, vignette=.35):
    """Bloom on the bright parts and a soft vignette, before the flat text goes on."""
    h, w = img.shape[:2]
    s = cv2.resize(img, (w // 4, h // 4), interpolation=cv2.INTER_AREA).astype(np.float32); b = np.clip(s - 150, 0, None)
    b = cv2.GaussianBlur(b, (0, 0), 4) * .5 + cv2.GaussianBlur(b, (0, 0), 16) * .6
    x = img.astype(np.float32) + bloom * cv2.resize(b, (w, h), interpolation=cv2.INTER_LINEAR)
    if vignette:
        x *= _vig(w, h, vignette)
    return np.clip(x, 0, 255).astype(np.uint8)


@functools.lru_cache()
def _vig(w, h, k):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    return (1 - k * np.clip(((x - w / 2) / (w * .78)) ** 2 + ((y - h * .47) / (h * .62)) ** 2, 0, 1) ** 1.3)[..., None]
