"""Kinetic Reel engine (Pietro, 14 Dec 2026): the benchmark short-form standard from The Dating Lens, rebuilt for
@investmentbankinginterviews in the channel's own colours and fonts (build/kinetic/brand.json). Behaviour copied,
identity never: no gold, no lens rings, no Dating Lens handle or fonts.

    from kinetic.engine import render
    render(SCRIPT)                      # see build/kinetic/proto_depreciation.py

Spec sections are cited as §n (docs/production/kinetic-standard.md).
"""
import json, math, os, pathlib, subprocess, sys, functools, re, random
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont
import cairocffi as cairo

RENDER_VERSION = "kinetic-2.4"
HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent
sys.path.insert(0, str(REPO / "build"))
BRAND = json.load(open(HERE / "brand.json"))

W, H, FPS = 1080, 1920, 30
SAFE = dict(top=220, bottom=480, left=90, right=170)          # §2
SAFE_BOX = (SAFE["left"], SAFE["top"], W - SAFE["right"], H - SAFE["bottom"])
WORD_LEAD = 0.05                                                # §3
LEAD_IN, HOLD_AFTER, LINE_GAP = 0.15, 1.0, 0.30
MAX_PHRASE_WORDS = 7
SR = 48000


# ---------------------------------------------------------------- colours and fonts (roles only, §0)
def _hex(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb(role):
    c = BRAND["colors"]
    v = c["series"][role] if role in c.get("series", {}) else c[role]
    return _hex(v)


def bgr(role):
    r, g, b = rgb(role)
    return (b, g, r)


def font_path(role):
    return str(REPO / BRAND["fonts"][role])


@functools.lru_cache(maxsize=256)
def font(role, size):
    return ImageFont.truetype(font_path(role), int(round(size)))


def contrast(a, b):
    def lum(c):
        c = [x / 255 for x in c]
        c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
        return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + .05) / (lb + .05)


def on_color(role):
    """Text colour that contrasts best with a fill role (§7: dark text on a light accent, light text on a dark one)."""
    fill = rgb(role)
    return max([rgb("text"), rgb("background")], key=lambda c: contrast(c, fill))


# ---------------------------------------------------------------- easing (§5.4: never linear)
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out(t):
    t = clamp(t)
    return 1 - (1 - t) ** 3


def ease_in(t):
    t = clamp(t)
    return t ** 3


def ease_in_out(t):
    t = clamp(t)
    return 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2


def back_out(t, s=1.7):
    t = clamp(t) - 1
    return 1 + (s + 1) * t ** 3 + s * t ** 2


def smoothstep(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def prog(t, a, d):
    return clamp((t - a) / d) if d > 0 else (1.0 if t >= a else 0.0)


# ---------------------------------------------------------------- sprites (premultiplied BGRA uint8)
PAD = 32


def _pil_to_premult(img):
    a = np.asarray(img, dtype=np.uint8)                      # RGBA
    out = np.empty_like(a)
    al = a[..., 3:4].astype(np.float32) / 255
    out[..., :3] = (a[..., 2::-1].astype(np.float32) * al).astype(np.uint8)   # RGB -> BGR, premultiplied
    out[..., 3] = a[..., 3]
    return out


@functools.lru_cache(maxsize=4096)
def text_sprite(text, role, size, color, tracking=0):
    """A word or label as a premultiplied BGRA sprite with PAD on every side. color: an RGB tuple."""
    f = font(role, size)
    if tracking:
        widths = [f.getlength(ch) for ch in text]
        w = int(sum(widths) + tracking * max(0, len(text) - 1))
    else:
        w = int(math.ceil(f.getlength(text)))
    asc, desc = f.getmetrics()
    img = Image.new("RGBA", (w + 2 * PAD, asc + desc + 2 * PAD), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if tracking:
        x = PAD
        for ch, cw in zip(text, widths):
            d.text((x, PAD), ch, font=f, fill=color + (255,))
            x += cw + tracking
    else:
        d.text((PAD, PAD), text, font=f, fill=color + (255,))
    return _pil_to_premult(img)


@functools.lru_cache(maxsize=4096)
def blurred(key, px):
    spr = text_sprite(*key)
    if px <= 0:
        return spr
    return cv2.GaussianBlur(spr, (0, 0), sigmaX=px / 2.0)


def blend(frame, spr, x, y, alpha=1.0):
    """Composite a premultiplied BGRA sprite onto a BGR uint8 frame at (x, y) (top-left of the sprite)."""
    if alpha <= 0.003 or spr is None:
        return
    h, w = spr.shape[:2]
    x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(0, x), max(0, y), min(frame.shape[1], x + w), min(frame.shape[0], y + h)
    if x1 <= x0 or y1 <= y0:
        return
    s = spr[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32)
    roi = frame[y0:y1, x0:x1].astype(np.float32)
    a = s[..., 3:4] / 255.0 * alpha
    frame[y0:y1, x0:x1] = np.clip(roi * (1 - a) + s[..., :3] * alpha, 0, 255).astype(np.uint8)


def blend_full(frame, layer, alpha=1.0):
    """Composite a full-frame premultiplied BGRA layer, only where it has content."""
    a = layer[..., 3]
    ys, xs = np.nonzero(a[::8, ::8])
    if len(ys) == 0 or alpha <= 0.003:
        return
    y0, y1 = max(0, ys.min() * 8 - 8), min(H, ys.max() * 8 + 16)
    x0, x1 = max(0, xs.min() * 8 - 8), min(W, xs.max() * 8 + 16)
    blend(frame, layer[y0:y1, x0:x1], x0, y0, alpha)


def scale_sprite(spr, s):
    if abs(s - 1) < 1e-3:
        return spr
    h, w = spr.shape[:2]
    return cv2.resize(spr, (max(1, int(w * s)), max(1, int(h * s))), interpolation=cv2.INTER_LINEAR if s > 1 else cv2.INTER_AREA)


def blur_layer(layer, px):
    """Wide blurs at quarter size (§11)."""
    if px < 0.5:
        return layer
    small = cv2.resize(layer, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    small = cv2.GaussianBlur(small, (0, 0), sigmaX=max(.3, px / 8))
    return cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR)


# ---------------------------------------------------------------- living background (§4)
class Background:
    def __init__(self, series_role, seed=1):
        rng = np.random.default_rng(seed)
        self.sw, self.sh = W // 4, H // 4
        yy, xx = np.mgrid[0:self.sh, 0:self.sw].astype(np.float32)
        self.xx, self.yy = xx / self.sw, yy / self.sh * (H / W)          # aspect-correct units of frame width
        self.base = np.array(bgr("background"), np.float32)
        self.fields = [
            dict(col=np.array(bgr("accent"), np.float32), k=.13, r=.50, cx=.30, cy=.55, w=.23, ph=rng.uniform(0, 6)),
            dict(col=np.array(bgr(series_role), np.float32), k=.10, r=.42, cx=.75, cy=1.15, w=.19, ph=rng.uniform(0, 6)),
            dict(col=np.array(bgr("accent2"), np.float32), k=.06, r=.38, cx=.55, cy=.35, w=.29, ph=rng.uniform(0, 6)),
        ]
        dark = sum(rgb("background")) < 3 * 128
        d = np.sqrt(((xx / self.sw) - .5) ** 2 + ((yy / self.sh) - .5) ** 2) / math.sqrt(.5)
        if dark:
            self.vig = (1 - .42 * smoothstep_np(d)).astype(np.float32)[..., None]   # edges to ~58%
            self.tint = None
        else:
            self.vig = None
            self.tint = (.06 * smoothstep_np(d)).astype(np.float32)[..., None]
        self.grain = np.clip(rng.normal(0, 3, (H, W, 1)), -9, 9).astype(np.int16)  # σ ≈ 3/255, made once

    def frame(self, t):
        img = np.tile(self.base, (self.sh, self.sw, 1))
        for f in self.fields:
            cx = f["cx"] + .10 * math.sin(f["w"] * t + f["ph"])
            cy = f["cy"] + .07 * (H / W) * math.sin(f["w"] * .83 * t + f["ph"] * 1.7)
            r = f["r"] * (1 + .06 * math.sin(f["w"] * 1.3 * t + f["ph"] * .5))
            dd = ((self.xx - cx) ** 2 + (self.yy - cy) ** 2) / (r * r)
            m = np.exp(-dd * 1.6)[..., None] * f["k"]
            img = img * (1 - m) + f["col"] * m
        if self.vig is not None:
            img = img * self.vig
        else:
            img = img * (1 - self.tint) + np.array(bgr("accent"), np.float32) * self.tint
        big = cv2.resize(img, (W, H), interpolation=cv2.INTER_CUBIC)
        return np.clip(big.astype(np.int16) + self.grain, 0, 255).astype(np.uint8)


def smoothstep_np(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


# ---------------------------------------------------------------- cairo canvas helpers (antialiased vectors, §2)
class Canvas:
    def __init__(self):
        self.surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        self.ctx = cairo.Context(self.surf)
        self.ctx.set_antialias(cairo.ANTIALIAS_BEST)
        self.texts = []                                          # (sprite, x, y, alpha) composited after shapes

    def color(self, role_or_rgb, a=1.0):
        c = rgb(role_or_rgb) if isinstance(role_or_rgb, str) else role_or_rgb
        self.ctx.set_source_rgba(c[0] / 255, c[1] / 255, c[2] / 255, a)

    def rrect(self, x, y, w, h, r):
        c = self.ctx
        r = min(r, w / 2, h / 2)
        c.new_sub_path()
        c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
        c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
        c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
        c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
        c.close_path()

    def text(self, s, role, size, color, x, y, alpha=1.0, anchor="lt", tracking=0):
        if alpha <= 0.003 or not s:
            return None
        col = rgb(color) if isinstance(color, str) else tuple(color)
        spr = text_sprite(s, role, int(round(size)), col, tracking)
        h, w = spr.shape[:2]
        tw, th = w - 2 * PAD, h - 2 * PAD
        ox = {"l": 0, "c": tw / 2, "r": tw}[anchor[0]]
        oy = {"t": 0, "m": th / 2, "b": th}[anchor[1]]
        self.texts.append((spr, x - ox - PAD, y - oy - PAD, alpha))
        return (x - ox, y - oy, tw, th)

    def over(self):
        """23 Dec 2026: a second drawing layer composited AFTER the text (hinge lines and flaps over glyphs)."""
        if getattr(self, "_over", None) is None:
            self._over = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
            self._octx = cairo.Context(self._over)
            self._octx.set_antialias(cairo.ANTIALIAS_BEST)
        return self._octx

    def array(self):
        self.surf.flush()
        arr = np.ndarray((H, W, 4), np.uint8, self.surf.get_data()).copy()   # BGRA premultiplied
        if getattr(self, "under", None) is not None:                         # a full-bleed picture under the drawing
            base = np.dstack([self.under, np.full((H, W), 255, np.uint8)])
            blend_premult(base, arr, 0, 0)
            arr = base
        for spr, x, y, a in self.texts:
            blend_premult(arr, spr, x, y, a)
        if getattr(self, "_over", None) is not None:
            self._over.flush()
            blend_premult(arr, np.ndarray((H, W, 4), np.uint8, self._over.get_data()).copy(), 0, 0)
        return arr


def blend_premult(dst, spr, x, y, alpha=1.0):
    """Premultiplied over premultiplied (both BGRA)."""
    h, w = spr.shape[:2]
    x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(0, x), max(0, y), min(dst.shape[1], x + w), min(dst.shape[0], y + h)
    if x1 <= x0 or y1 <= y0 or alpha <= 0.003:
        return
    s = spr[y0 - y:y1 - y, x0 - x:x1 - x].astype(np.float32) * alpha
    d = dst[y0:y1, x0:x1].astype(np.float32)
    a = s[..., 3:4] / 255.0
    dst[y0:y1, x0:x1] = np.clip(s + d * (1 - a), 0, 255).astype(np.uint8)


def wrap(text, role, size, width):
    f = font(role, size)
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if f.getlength(t) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- scenes (§6)
STAGE_C = (540, 600)            # the stage's optical centre (scene zooms scale about it)


class Scene:
    kind = "base"
    tilt = False

    def __init__(self, data, beat):
        self.data = data
        self.beat = beat            # dict(start, end)
        self.events = []            # (time, sfx name, gain)

    def continue_with(self, data, beat):
        """Called when the next beat has the same scene type (§5.2 continuations)."""
        self.prev = self.data
        self.data = data
        self.cont_start = beat["start"]
        self.beat = dict(start=self.beat["start"], end=beat["end"])

    def draw(self, cv, t):
        raise NotImplementedError


class Chat(Scene):
    kind, tilt = "chat", True

    def __init__(self, data, beat):
        super().__init__(data, beat)
        t = beat["start"] + data.get("first", .35)
        self.msgs = []
        for who, text in data["messages"]:
            if who == "them":
                typing = t
                pop = t + .5
                self.events.append((pop, "ding", 1.0))
                nxt = pop + 1.05
            else:
                typing = None
                pop = t
                self.events.append((pop - .2, "sent", 1.0))
                nxt = pop + .6
            self.msgs.append(dict(who=who, text=text, typing=typing, pop=pop))
            t = nxt
        self.title = data.get("title", "Interviewer")

    def draw(self, cv, t):
        c = cv.ctx
        x0, y0, w, h = 120, 300, 780, 620
        cv.color("card", .96)
        cv.rrect(x0, y0, w, h, 46)
        c.fill()
        cv.color("secondary", .35)
        c.set_line_width(2)
        cv.rrect(x0, y0, w, h, 46)
        c.stroke()
        # header: avatar dot + title
        cv.color("secondary", .55)
        c.arc(x0 + 64, y0 + 58, 22, 0, 2 * math.pi)
        c.fill()
        cv.text(self.title, "headline", 34, "text", x0 + 104, y0 + 58, anchor="lm")
        cv.text("online", "regular", 24, "secondary", x0 + w - 40, y0 + 58, anchor="rm")
        cv.color("secondary", .25)
        c.rectangle(x0 + 30, y0 + 104, w - 60, 2)
        c.fill()
        # bubbles stack from the bottom up, like a phone
        size = 42                    # 18 Dec: phone readability (studio standard §13, captions 44 to 64, labels 28 to 42)
        maxw = 520
        items = []
        for m in self.msgs:
            if t < (m["typing"] if m["typing"] is not None else m["pop"]):
                continue
            if m["who"] == "them" and t < m["pop"]:
                items.append(dict(kind="typing", m=m))
            else:
                items.append(dict(kind="bubble", m=m))
        y = y0 + h - 40
        for it in reversed(items):
            m = it["m"]
            if it["kind"] == "typing":
                bw, bh = 130, 74
                bx = x0 + 40
                by = y - bh
                cv.color((38, 40, 43))
                cv.rrect(bx, by, bw, bh, 34)
                c.fill()
                for k in range(3):
                    ph = (t - m["typing"]) * 2 * math.pi * 2.2 - k * .9
                    dy = -9 * max(0, math.sin(ph))
                    cv.color("secondary", .9)
                    c.arc(bx + 36 + k * 29, by + bh / 2 + dy, 8, 0, 2 * math.pi)
                    c.fill()
                y = by - 18
                continue
            lines = wrap(m["text"], "regular", size, maxw)
            f = font("regular", size)
            tw = max(f.getlength(l) for l in lines)
            bw, bh = tw + 56, len(lines) * size * 1.3 + 36
            k = prog(t, m["pop"], .34)
            s = back_out(k, 1.6) if k < 1 else 1.0
            s = max(.05, s)
            me = m["who"] == "me"
            bx = x0 + w - 40 - bw if me else x0 + 40
            by = y - bh
            ox, oy = (bx + bw, by + bh) if me else (bx, by + bh)          # grow from the tail corner
            c.save()
            c.translate(ox, oy)
            c.scale(s, s)
            c.translate(-ox, -oy)
            cv.color("accent" if me else (38, 40, 43))
            cv.rrect(bx, by, bw, bh, 30)
            c.fill()
            c.restore()
            if s > .82:
                tc = on_color("accent") if me else rgb("text")
                for i, l in enumerate(lines):
                    cv.text(l, "regular", size, tc, bx + 28, by + 18 + i * size * 1.3 + size * .55, anchor="lm",
                            alpha=clamp((s - .82) / .18))
            y = by - 18
            if y < y0 + 130:
                break


class RollList(Scene):
    kind, tilt = "list", True

    def __init__(self, data, beat):
        super().__init__(data, beat)
        self.t0 = beat["start"]
        self.step = data.get("step", .9)
        # 16 Dec 2026: a row may name its spoken `word` (as the bridge does); it then lights on that word instead of
        # running 0.9 s after the last one. Rows without a word keep the fixed step from the row before.
        wt = beat.get("word_t", {})
        self.starts = []
        for k, it in enumerate(data["items"]):
            w = it[2] if isinstance(it, (list, tuple)) and len(it) > 2 else None
            st = wt[norm_tok(w)] - .12 if w and norm_tok(w) in wt else (
                self.starts[-1] + self.step if self.starts else self.t0 + .5)
            if self.starts:
                st = max(st, self.starts[-1] + .35)
            self.starts.append(st)
            self.events.append((st + .12, "tick", 1.0))

    def kf(self, t):
        """Continuous active index: k + the fraction of the way to row k + 1 (the old (t - t0 - .5) / step)."""
        S = self.starts
        if t < S[0]:
            return (t - S[0]) / self.step
        k = max(i for i in range(len(S)) if S[i] <= t)
        nxt = S[k + 1] if k + 1 < len(S) else S[k] + self.step
        return k + (t - S[k]) / max(nxt - S[k], 1e-3)

    def draw(self, cv, t):
        items = self.data["items"]
        title = self.data.get("title")
        c = cv.ctx
        row_h = 128
        kf = self.kf(t)                                           # active index, continuous
        active = int(clamp(math.floor(kf), 0, len(items) - 1)) if kf >= 0 else -1
        scroll = ease_in_out(clamp(kf - math.floor(kf), 0, 1) / .45) + math.floor(kf) if kf >= 0 else -1 + ease_out(prog(t, self.t0, .5))
        scroll = clamp(scroll, -1, len(items) - 1)
        cy = 640
        if title:
            cv.text(title, "headline", 34, "secondary", 160, 300, anchor="lm", tracking=2)
        dim = Canvas()
        for i, it in enumerate(items):
            y = cy + (i - scroll) * row_h
            if y < 330 or y > 990:
                continue
            fade = clamp(1 - abs(i - scroll) / 3.2)
            label, value = (it[0], it[1]) if isinstance(it, (list, tuple)) else (it, "")
            if i == active and kf >= 0:
                kk = prog(t, self.starts[i], .3)
                sc = 1 + .12 * ease_out(kk)
                size = 50 * sc
                # accent arrow
                ax = 168 + 10 * (1 - ease_out(kk))
                cv.color("accent", ease_out(kk))
                c.move_to(ax, y - 16)
                c.line_to(ax + 26, y)
                c.line_to(ax, y + 16)
                c.close_path()
                c.fill()
                cv.text(label, "headline", size, "text", 214, y, anchor="lm")
                if value:
                    cv.text(value, "headline", size, "emphasis", 870, y, anchor="rm")
                # check mark drawn in
                pk = prog(t, self.starts[i] + .12, .28)
                if pk > 0:
                    cx, cyy = 122, y
                    c.set_line_width(7)
                    c.set_line_cap(cairo.LINE_CAP_ROUND)
                    c.set_line_join(cairo.LINE_JOIN_ROUND)
                    cv.color("accent2")
                    pts = [(cx - 16, cyy), (cx - 4, cyy + 13), (cx + 20, cyy - 15)]
                    seg1, seg2 = .35, .65
                    p = ease_out(pk)
                    c.move_to(*pts[0])
                    if p < seg1:
                        f = p / seg1
                        c.line_to(pts[0][0] + (pts[1][0] - pts[0][0]) * f, pts[0][1] + (pts[1][1] - pts[0][1]) * f)
                    else:
                        c.line_to(*pts[1])
                        f = (p - seg1) / seg2
                        c.line_to(pts[1][0] + (pts[2][0] - pts[1][0]) * f, pts[1][1] + (pts[2][1] - pts[1][1]) * f)
                    c.stroke()
            else:
                done = kf >= 0 and i < active
                col = "secondary"
                dim.text(label, "headline", 44, col, 214, y, anchor="lm", alpha=.85 * fade)
                if value:
                    dim.text(value, "headline", 44, col, 870, y, anchor="rm", alpha=.85 * fade)
                if done:
                    dim.ctx.set_line_width(5)
                    dim.color("accent2", .6 * fade)
                    dim.ctx.move_to(102, y)
                    dim.ctx.line_to(114, y + 11)
                    dim.ctx.line_to(136, y - 13)
                    dim.ctx.stroke()
        self.dim_layer = blur_layer(dim.array(), 6)               # inactive rows softly blurred

    def extra(self):
        return getattr(self, "dim_layer", None)


class Arrows(Scene):
    """Three statements as nodes; arrows travel along lanes between them (cause -> effect)."""
    kind = "arrows"

    NODES = {"IS": (500, 330), "CF": (500, 615), "BS": (500, 900)}
    NAMES = {"IS": "Income statement", "CF": "Cash flow statement", "BS": "Balance sheet"}

    def __init__(self, data, beat):
        super().__init__(data, beat)
        self.lanes = []                      # dict(frm, to, label, start, side)
        self._add(data, beat)

    def _add(self, data, beat):
        # 17 Dec 2026: a lane may name its spoken `word` (as list rows and bridge steps do); it then starts on that
        # word instead of at a fixed `at` offset from the beat start.
        start, wt = beat["start"], beat.get("word_t", {})
        for i, ln in enumerate(data["lanes"]):
            w = norm_tok(ln["word"]) if ln.get("word") else None
            st = wt[w] - .15 if w in wt else start + ln.get("at", .25 + i * .9)
            self.lanes.append(dict(ln, start=st))
            if i == 0:
                self.events.append((st + .05, "zip", 1.0))      # only when the arrow mode changes
        self.focus = data.get("focus")
        self.focus_t = start

    def continue_with(self, data, beat):
        super().continue_with(data, beat)
        self._add(data, beat)

    def draw(self, cv, t):
        c = cv.ctx
        for k, (x, y) in self.NODES.items():
            on = self.focus == k
            fk = ease_out(prog(t, self.focus_t, .5)) if on else 0
            bw, bh = 560, 108
            cv.color("card", .97)
            cv.rrect(x - bw / 2, y - bh / 2, bw, bh, 30)
            c.fill()
            c.set_line_width(2 + 2 * fk)
            cv.color("accent" if on else "secondary", .4 + .6 * fk if on else .35)
            cv.rrect(x - bw / 2, y - bh / 2, bw, bh, 30)
            c.stroke()
            cv.text(self.NAMES[k], "headline", 42, "text", x, y, anchor="cm")
        for ln in self.lanes:
            p = prog(t, ln["start"], .7)
            if p <= 0:
                continue
            side = ln.get("side", 0)                                  # horizontal offset of the lane
            if "frm" in ln:
                x0, y0 = self.NODES[ln["frm"]]
                x1, y1 = self.NODES[ln["to"]]
                x0 += side
                x1 += side
                y0 += 58
                y1 -= 58
            else:                                                     # side input into a node
                x1, y1 = self.NODES[ln["to"]]
                x1 += ln.get("dx", 270)
                y1 -= ln.get("dy", 58)
                x0, y0 = x1 + ln.get("from_dx", 150), y1 - ln.get("from_dy", 170)
            e = ease_out(p)
            xe, ye = x0 + (x1 - x0) * e, y0 + (y1 - y0) * e
            # flowing dashed lane
            c.set_line_width(6)
            c.set_line_cap(cairo.LINE_CAP_ROUND)
            col = ln.get("color", "accent")
            cv.color(col, .9)
            c.set_dash([16, 14], -((t - ln["start"]) * 70) % 30)
            c.move_to(x0, y0)
            c.line_to(xe, ye)
            c.stroke()
            c.set_dash([])
            # head
            ang = math.atan2(y1 - y0, x1 - x0)
            hs = 22
            cv.color(col)
            c.move_to(xe + math.cos(ang) * 6, ye + math.sin(ang) * 6)
            c.line_to(xe - math.cos(ang - .5) * hs, ye - math.sin(ang - .5) * hs)
            c.line_to(xe - math.cos(ang + .5) * hs, ye - math.sin(ang + .5) * hs)
            c.close_path()
            c.fill()
            if ln.get("label"):
                lp = ease_out(prog(t, ln["start"] + .35, .4))
                mx, my = (x0 + x1) / 2, (y0 + y1) / 2
                if ln.get("label_at") == "start":
                    mx, my = x0, y0 - 34
                lx = mx + ln.get("lx", 34)
                cv.text(ln["label"], "headline", 36, ln.get("label_color", "text"), lx, my + 6 * (1 - lp),
                        anchor=ln.get("lanchor", "lm"), alpha=lp)


class Circles(Scene):
    """Two circles whose gap shows distance; the gap morphs between beats (§6)."""
    kind = "circles"

    def __init__(self, data, beat):
        super().__init__(data, beat)
        self.g_from = data.get("gap_from", data["gap"])
        self.g_to = data["gap"]
        self.r_from = data.get("r_from", data.get("r", 190))
        self.r_to = data.get("r", 190)
        self.t0 = beat["start"]
        self.events.append((beat["start"], "swell_up" if self.g_to < self.g_from else "swell_down", 1.0))

    def continue_with(self, data, beat):
        cur_g, cur_r = self.gap(beat["start"])
        super().continue_with(data, beat)
        self.g_from, self.g_to = cur_g, data["gap"]
        self.r_from, self.r_to = cur_r, data.get("r", cur_r)
        self.t0 = beat["start"]
        self.events.append((beat["start"], "swell_up" if self.g_to < self.g_from else "swell_down", 1.0))

    def gap(self, t):
        k = ease_in_out(prog(t, self.t0 + .2, self.data.get("move", 1.6)))
        return self.g_from + (self.g_to - self.g_from) * k, self.r_from + (self.r_to - self.r_from) * k

    def draw(self, cv, t):
        c = cv.ctx
        g, r = self.gap(t)
        cy = 600
        cx1, cx2 = 540 - r - g / 2, 540 + r + g / 2
        labels = self.data.get("labels", ("Assets", "Liabilities + equity"))
        for (cx, col, lab) in ((cx1, "accent2", labels[0]), (cx2, "accent", labels[1])):
            cv.color(col, .16)
            c.arc(cx, cy, r, 0, 2 * math.pi)
            c.fill()
            cv.color(col, .95)
            c.set_line_width(6)
            c.arc(cx, cy, r, 0, 2 * math.pi)
            c.stroke()
            cv.text(lab, "headline", 34 if len(lab) < 12 else 30, "text", cx, cy, anchor="cm")
        vals = self.data.get("values")
        if vals:
            k = ease_out(prog(t, self.t0 + .5, .5))
            cv.text(vals[0], "headline", 42, "emphasis", cx1, cy + r + 50, anchor="cm", alpha=k)
            cv.text(vals[1], "headline", 42, "emphasis", cx2, cy + r + 50, anchor="cm", alpha=k)


class BalanceLock(Scene):
    """Signature end scene: the two sides of the balance sheet slide level, then an equals sign locks between them."""
    kind = "signature"

    def __init__(self, data, beat):
        super().__init__(data, beat)
        self.t0 = beat["start"]
        self.lock_t = beat.get("word_t", {}).get(norm_tok(data.get("lock_word", "")), self.t0 + data.get("lock", 1.5))
        self.events.append((self.lock_t, "lock", 1.0))

    def draw(self, cv, t):
        c = cv.ctx
        base = 900
        lv = ease_in_out(prog(t, self.t0 + .2, self.lock_t - self.t0 - .35))
        h_l = 430 + (500 - 430) * lv
        h_r = 560 + (500 - 560) * lv
        bw = 230
        lx, rx = 190, 1080 - 190 - bw
        for x, hh, col, lab in ((lx, h_l, "accent2", self.data.get("labels", ("Assets", "L + E"))[0]),
                                    (rx, h_r, "accent", self.data.get("labels", ("Assets", "L + E"))[1])):
            cv.color(col, .18)
            cv.rrect(x, base - hh, bw, hh, 22)
            c.fill()
            cv.color(col)
            c.set_line_width(6)
            cv.rrect(x, base - hh, bw, hh, 22)
            c.stroke()
            cv.text(lab, "headline", 40, "text", x + bw / 2, base + 50, anchor="cm")
        # the equals sign slides in from both sides and locks
        k = prog(t, self.lock_t - .45, .45)
        e = back_out(k, 1.5) if k < 1 else 1.0
        cx, cy = 540, base - 250
        bar_w, bar_h, gap = 150, 22, 30
        for i, sgn in enumerate((-1, 1)):
            off = (1 - e) * 360 * sgn
            cv.color("text", clamp(k * 3))
            cv.rrect(cx - bar_w / 2 + off, cy - gap / 2 - bar_h + i * (gap + bar_h), bar_w, bar_h, 11)
            c.fill()
        # lock flash ring
        fk = prog(t, self.lock_t, .6)
        if 0 < fk < 1:
            cv.color("accent2", (1 - fk) * .8)
            c.set_line_width(5)
            c.arc(cx, cy, 90 + 160 * ease_out(fk), 0, 2 * math.pi)
            c.stroke()


class Bridge(Scene):
    """15 Dec 2026: the bridge (waterfall), the banker's own chart. Each step grows from the running total on its
    spoken word (`word`, else `at` seconds, else 0.9 s apart), a dashed connector carries the level to the next bar,
    the value rides the bar's top, and the total bar lands with a ring. data: title, steps=[dict(label, value, total?,
    word?, at?)], unit ("$")."""
    kind = "bridge"

    def __init__(self, data, beat):
        super().__init__(data, beat)
        self.t0 = beat["start"]
        wt = beat.get("word_t", {})
        self.steps, run = [], 0.0
        for i, s in enumerate(data["steps"]):
            w = norm_tok(s["word"]) if s.get("word") else None      # the spoken form, e.g. "forty"
            st = wt[w] - .15 if w in wt else self.t0 + s.get("at", .4 + i * .9)
            lo, hi = (0.0, s["value"]) if s.get("total") else (min(run, run + s["value"]), max(run, run + s["value"]))
            self.steps.append(dict(s, start=st, lo=lo, hi=hi, base=run))
            run = s["value"] if s.get("total") else run + s["value"]
            self.events.append((st + .05, "ding2" if s.get("total") else "tick", 1.0))
        self.vmax = max(st["hi"] for st in self.steps) or 1.0
        self.vmin = min(0.0, min(st["lo"] for st in self.steps))  # 16 Dec: a running total may dip below zero

    def fmt(self, v, total):
        u = self.data.get("unit", "$")
        sign = "" if total else ("+" if v > 0 else "-")
        return f"{sign}{u}{abs(v):g}{self.data.get('suffix', '')}"     # 17 Dec: suffix "M" -> "$50M"

    def draw(self, cv, t):
        c = cv.ctx
        base_y, top_y = 930, 420
        x0, x1 = 150, 900                    # inside the safe zone's right edge (910)
        n = len(self.steps)
        gap = 46
        bw = (x1 - x0 - gap * (n - 1)) / n
        if self.vmin < 0:                    # zero line floats; the lowest level stops 70 px above the labels
            lo_y = base_y - 70
            sy = lambda v: top_y + (self.vmax - v) * (lo_y - top_y) / (self.vmax - self.vmin)
        else:
            sy = lambda v: base_y - (top_y - base_y) * -v / self.vmax
        title = self.data.get("title")
        if title:
            cv.text(title, "headline", 34, "secondary", 160, 300, anchor="lm", tracking=2)
        # axis line draws in
        ak = ease_out(prog(t, self.t0, .5))
        cv.color("secondary", .5)
        c.rectangle(x0 - 20, sy(0), (x1 - x0 + 40) * ak, 3)
        c.fill()
        for i, s in enumerate(self.steps):
            k = prog(t, s["start"], .55)
            if k <= 0:
                continue
            e = back_out(k, 1.3) if k < 1 else 1.0
            bx = x0 + i * (bw + gap)
            total, up = s.get("total"), s["value"] >= 0
            col = "accent2" if (total or up) else "accent"
            # grows from the running level: up-steps upward, down-steps downward
            if total:
                y_lo, y_hi = sy(0), sy(s["hi"]) + (sy(0) - sy(s["hi"])) * (1 - e)
            elif up:
                y_lo, y_hi = sy(s["lo"]), sy(s["lo"]) + (sy(s["hi"]) - sy(s["lo"])) * e
            else:
                y_hi, y_lo = sy(s["hi"]), sy(s["hi"]) + (sy(s["lo"]) - sy(s["hi"])) * e
            h = max(2.0, y_lo - y_hi)
            cv.color(col, .2)
            cv.rrect(bx, y_hi, bw, h, 18)
            c.fill()
            cv.color(col)
            c.set_line_width(6)
            cv.rrect(bx, y_hi, bw, h, 18)
            c.stroke()
            # connector from this bar's end level to the next bar
            if i + 1 < n:
                nk = ease_out(prog(t, s["start"] + .35, .4))
                lvl = sy(s["value"] if total else s["base"] + s["value"])
                cv.color("secondary", .7)
                c.set_line_width(3)
                c.set_dash([10, 9])
                c.move_to(bx + bw, lvl)
                c.line_to(bx + bw + gap * nk, lvl)
                c.stroke()
                c.set_dash([])
            lk = ease_out(prog(t, s["start"] + .2, .35))
            ty = (y_hi - 34) if (up or total) else (y_lo + 40)
            cv.text(self.fmt(s["value"], total), "headline", 46 if total else 42, "emphasis" if (total or up) else "text",
                    bx + bw / 2, ty + 8 * (1 - lk), anchor="cm", alpha=lk)
            cv.text(s["label"], "headline", 32, "text", bx + bw / 2, base_y + 46, anchor="cm", alpha=lk)
            if total:
                fk = prog(t, s["start"] + .45, .6)
                if 0 < fk < 1:
                    g = 26 * ease_out(fk)                # the total's outline pulses outward once
                    cv.color("accent2", (1 - fk) * .8)
                    c.set_line_width(5)
                    cv.rrect(bx - g, y_hi - g, bw + 2 * g, h + 2 * g, 18 + g)
                    c.stroke()


class Hero(Scene):
    """18 Dec 2026 (studio standard §5: frame zero carries the proposition): an editorial hero frame of one to three
    huge numbers, each with a small letter-spaced label. As the first scene (with SCRIPT first_zoom=False) it is
    complete at frame 0, no entrance. A row with `word` gets a teal underline drawn on that spoken word.
    data: rows=[dict(label, value, role "text"|"emphasis", word?)], size (default 200)."""
    kind = "hero"

    def __init__(self, data, beat):
        super().__init__(data, beat)
        self.t0 = beat["start"]
        wt = beat.get("word_t", {})
        self.marks = {}
        for i, r in enumerate(data["rows"]):
            if r.get("word") and norm_tok(r["word"]) in wt:
                self.marks[i] = wt[norm_tok(r["word"])]
                self.events.append((self.marks[i], "tick", .8))

    def draw(self, cv, t):
        c = cv.ctx
        rows = self.data["rows"]
        size = self.data.get("size", 200)
        rh = int(46 + size * 1.2 + 70)                       # label + number + air: rows never touch
        y = 680 - rh * len(rows) // 2 + 40                   # optical centre below the series header
        x = 140
        for i, r in enumerate(rows):
            a = 1.0 if self.t0 <= 0 else ease_out(prog(t, self.t0 + .08 * i, .35))      # 80 ms stagger, §12
            dy = 0 if self.t0 <= 0 else 24 * (1 - a)
            cv.text(r["label"].upper(), "headline", 34, "secondary", x + 6, y + dy, alpha=a, tracking=8)
            role = "emphasis" if r.get("role") == "emphasis" else "display"
            col = "emphasis" if r.get("role") == "emphasis" else "text"
            cv.text(r["value"], role, size, col, x, y + 46 + dy, alpha=a)
            if i in self.marks:                                        # underline drawn on the spoken word
                k = ease_out(prog(t, self.marks[i], .35))
                if k > 0:
                    wv = font(role, size).getlength(r["value"])
                    cv.color("accent2", .95)
                    cv.rrect(x + 4, y + 46 + size * 1.16, (wv - 8) * k, 9, 4.5)
                    c.fill()
            if i < len(rows) - 1:                                      # hairline between rows
                cv.color("secondary", .35 * a)
                c.rectangle(x + 6, y + rh - 26, 800, 2)
                c.fill()
            y += rh


class Footage(Scene):
    """18 Dec 2026 (studio standard v5.2 §3, §5): authentic, licensed imagery full-bleed: a clip or a photo from the
    IB Picture Library (rights recorded in its pictures.json), cover-cropped to 9:16, graded to the brand, with ONE
    dominant typographic message. A full-bleed scene cuts in hard (no 0.9x entrance) and drifts only toward its focus.
    data: src (local file), start (s into the clip), focus (x, y in 0..1), head (big line), sub (small label above),
    role ("display"|"emphasis"), color (brand role), word (spoken word that brings the type in), place ("top"|"low"),
    credit (small source line, optional)."""
    kind = "footage"
    full = True

    def __init__(self, data, beat):
        super().__init__(data, beat)
        self.t0 = beat["start"]
        span = min(25.0, max(1.0, (beat.get("end", self.t0 + 8) if beat.get("end", 1e9) < 1e8 else self.t0 + 8) - self.t0 + 1.0))
        self.frames = self._load(data["src"], float(data.get("start", 0)), span)
        wt = beat.get("word_t", {})
        self.type_t = wt.get(norm_tok(data.get("word", "")), self.t0 + .15)

    def _load(self, src, start, span):
        """Decoded once at 720x1280 (cover-crop about the focus), graded; upscaled per frame."""
        fx, fy = self.data.get("focus", (.5, .5))
        is_img = src.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
        if is_img:
            img = cv2.imread(src)
            frames = [img]
        else:
            raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-i", src, "-t", "%.2f" % span,
                                  "-vf", "fps=30", "-f", "image2pipe", "-c:v", "mjpeg", "-q:v", "3", "-"],
                                 capture_output=True, check=True).stdout
            frames, i = [], 0
            while True:
                a = raw.find(b"\xff\xd8", i)
                b = raw.find(b"\xff\xd9", a + 2)
                if a < 0 or b < 0:
                    break
                frames.append(cv2.imdecode(np.frombuffer(raw[a:b + 2], np.uint8), cv2.IMREAD_COLOR))
                i = b + 2
        out = []
        lut = np.clip(np.arange(256) * .74, 0, 255).astype(np.uint8)        # the brand grade: quieter, warmer shadows
        for f in frames:
            h, w = f.shape[:2]
            sc = max(720 / w, 1280 / h) * 1.06                               # room for the drift
            f = cv2.resize(f, (int(w * sc + .5), int(h * sc + .5)), interpolation=cv2.INTER_AREA if sc < 1 else cv2.INTER_CUBIC)
            h, w = f.shape[:2]
            x0 = int(clamp(fx * w - 360, 0, w - 720)); y0 = int(clamp(fy * h - 640, 0, h - 1280))
            f = cv2.LUT(f[y0:y0 + 1280, x0:x0 + 720], lut)
            out.append(f)
        return out

    def draw(self, cv, t):
        k = t - self.t0
        f = self.frames[min(len(self.frames) - 1, max(0, int(k * 30)))] if len(self.frames) > 1 else self.frames[0]
        z = 1 + .05 * smoothstep(clamp(k / 6))                               # a slow drift toward the focus
        big = cv2.resize(f, (int(W * z), int(H * z)), interpolation=cv2.INTER_LINEAR)
        oy, ox = (big.shape[0] - H) // 2, (big.shape[1] - W) // 2
        img = big[oy:oy + H, ox:ox + W].copy()
        # scrims: the type and the captions get a quiet field; the picture keeps its middle
        top = np.linspace(.62, 0, 700, dtype=np.float32)[:, None, None]
        img[:700] = (img[:700] * (1 - top)).astype(np.uint8)
        low = np.linspace(0, .7, 760, dtype=np.float32)[:, None, None]
        img[H - 760:] = (img[H - 760:] * (1 - low)).astype(np.uint8)
        cv.under = img
        e = ease_out(prog(t, self.type_t - .05, .3))
        if e > 0 and self.data.get("head"):
            y = 470 if self.data.get("place", "top") == "top" else 1080
            if self.data.get("sub"):
                cv.text(self.data["sub"].upper(), "headline", 32, "secondary", 92, y - 150 + 20 * (1 - e), alpha=e, tracking=8)
            cv.text(self.data["head"], self.data.get("role", "display"), self.data.get("size", 150),
                    self.data.get("color", "text"), 86, y - 120 + 20 * (1 - e), alpha=e)
        if self.data.get("credit"):
            cv.text(self.data["credit"], "regular", 24, "secondary", 92, 1418, alpha=.8)


class Stake(Scene):
    exit_dur = .2
    """21 Dec 2026: the ownership strip. A field of share tiles filled column by column (`rows` high, default 5), so a
    holder's share of the company is literally the share of the field's width. The holder's tiles are red, newly
    issued tiles teal, the rest quiet. A big readout above gives the holder's percentage, computed from the tiles on
    screen (never typed in). Optional: a dashed threshold line after `line` tiles (drawn on `line_word`, labelled
    `line_label`). A following "stake" beat continues the same field: tile size, count and readout tween on `word`.
    data: total, held (may be fractional), held_word?, held_from?, new_from?, line?, line_word?, line_at_start?,
    line_label?, label, badge?, source?, word?, rows?, ghost_to? + ghost_word? (outlined tiles: the step not yet taken)"""
    kind = "stake"

    def __init__(self, data, beat):
        super().__init__(data, beat)
        self.segs = []
        self._add(data, beat, first=True)

    def _add(self, data, beat, first=False):
        wt = beat.get("word_t", {})
        w = lambda key, d: wt.get(norm_tok(data[key]), d) if data.get(key) else d
        st = beat["start"]
        seg = dict(data, start=w("word", st + (0 if first else .1)), held_t=w("held_word", st + .1),
                   line_t=w("line_word", st + .2), ghost_t=w("ghost_word", 1e9))
        prev = self.segs[-1] if self.segs else None
        if prev is None or prev["held"] != seg["held"]:
            self.events.append((seg["held_t"], "tick", .9))
        if data.get("ghost_to"):
            self.events.append((seg["ghost_t"], "zip", .7))
        if prev is not None and prev["total"] != seg["total"]:
            self.events.append((seg["start"], "whoosh", .8))
            self.events.append((seg["start"] + .9, "ding2", .9))
        if data.get("line") and (prev is None or not prev.get("line")):
            self.events.append((seg["line_t"], "zip", .8))
        self.segs.append(seg)

    def continue_with(self, data, beat):
        self._add(data, beat)
        self.beat = dict(start=self.beat["start"], end=beat["end"])

    X0, Y0, MAXW, MAXH = 150, 750, 760, 290          # 21 Dec review: the field fills the stage (tiles may be tall)

    def layout(self, seg):
        rows = seg.get("rows", 5)
        cols = math.ceil(seg["total"] / rows)
        return rows, min(80.0, self.MAXW / max(1, cols))

    def tile_h(self, rows, s):
        return min(self.MAXH / rows, s * 2.2)

    def draw(self, cv, t):
        c = cv.ctx
        j = max(i for i, s in enumerate(self.segs) if i == 0 or t >= s["start"] - .5)
        cur, prev = self.segs[j], self.segs[j - 1] if j else None
        k = ease_in_out(prog(t, cur["start"], .9)) if prev else 1.0
        tot0 = prev["total"] if prev else cur["total"]
        h0 = prev["held"] if prev else float(cur.get("held_from", 0.0))
        if prev is None and self.beat["start"] <= 0 and not cur.get("held_word"):
            hk = 1.0                                           # the hook: complete at frame 0
        else:
            hk = ease_out(prog(t, cur["held_t"], .8)) if (prev is None or prev["held"] != cur["held"]) else 1.0
        held_v = h0 + (cur["held"] - h0) * hk
        x0, y0 = self.X0, self.Y0
        rows_c, s_c = self.layout(cur)
        rows_p, s_p = self.layout(prev) if prev else (rows_c, s_c)
        lab = cur.get("label", "")
        if cur.get("badge"):                                    # v5.2 §15: an example is said AND shown, large
            bw = font("headline", 40).getlength(cur["badge"]) + 48
            cv.color("accent2", .95)
            cv.rrect(x0 - 4, 268, bw, 66, 14)
            c.fill()
            cv.text(cur["badge"], "headline", 40, "background", x0 + 20, 301, anchor="lm")
        elif lab:
            cv.text(lab.upper(), "headline", 34, "secondary", x0, 272, tracking=6)
        if cur.get("source"):                                   # under the label, never near the captions
            cv.text(cur["source"], "regular", 28, "secondary", x0, 318 if not cur.get("badge") else 344)
        shown_total = tot0 + (cur["total"] - tot0) * ease_in_out(prog(t, cur["start"] + .2, .9)) if prev else cur["total"]
        pct = 100.0 * held_v / max(1e-6, shown_total)
        txt = f"{pct:.1f}".rstrip("0").rstrip(".") + "%"
        cv.text(txt, "display", 230, "text", x0 - 8, 375)
        n_max = int(math.ceil(max(cur["total"], tot0)))
        new_from = cur.get("new_from", 10 ** 9)
        for i in range(n_max):
            a, sc = 1.0, 1.0
            if prev and i >= tot0:                                  # new tiles pop in, in order
                ti = cur["start"] + .25 + .8 * (i - tot0) / max(1, cur["total"] - tot0)
                p = prog(t, ti, .25)
                if p <= 0:
                    continue
                sc, a = (back_out(p, 1.6) if p < 1 else 1.0), p
                kk = 1.0
            else:
                kk = k
            if not prev and i >= cur["total"]:
                continue
            cp, rp = divmod(i, rows_p)
            cc, rc = divmod(i, rows_c)
            th_p, th_c = self.tile_h(rows_p, s_p), self.tile_h(rows_c, s_c)
            s = s_p + (s_c - s_p) * kk                              # the field reflows to its new shape
            th = th_p + (th_c - th_p) * kk
            x = x0 + (cp * s_p + (cc * s_c - cp * s_p) * kk)
            y = y0 + (rp * th_p + (rc * th_c - rp * th_p) * kk)
            gap = max(2.0, s * .16)
            sz, szh = (s - gap) * sc, (th - gap) * sc
            ox, oy = gap / 2 + (s - gap - sz) / 2, gap / 2 + (th - gap - szh) / 2
            cv.color("accent2", .6 * a) if i >= new_from else cv.color("secondary", .26 * a)
            cv.rrect(x + ox, y + oy, sz, szh, max(2, sz * .18))
            c.fill()
            if cur.get("ghost_to") and cur["held"] <= i < cur["ghost_to"]:     # the step he could take: outlined
                gk = prog(t, cur["ghost_t"] + .08 * (i - math.floor(cur["held"])), .25)
                if gk > 0:
                    cv.color("accent", .9 * gk)
                    c.set_line_width(3)
                    cv.rrect(x + ox + 1.5, y + oy + 1.5, sz - 3, szh - 3, max(2, sz * .18))
                    c.stroke()
            fill = clamp(held_v - i)                                # the holder's tiles: red, partial for a fraction
            if fill > 0:
                cv.color("accent", a)
                c.save()
                c.rectangle(x + ox, y + oy + szh * (1 - fill), sz, szh * fill + 1)
                c.clip()
                cv.rrect(x + ox, y + oy, sz, szh, max(2, sz * .18))
                c.fill()
                c.restore()
        if cur.get("line"):
            lk = ease_out(prog(t, cur["line_t"], .5)) if (prev is None or not prev.get("line")) else 1.0
            if cur.get("line_at_start"):
                lk = 1.0                                        # drawn at frame 0; it pulses on its word instead
                pk = prog(t, cur["line_t"], .6)
                if 0 < pk < 1:
                    lxp = x0 + math.ceil(cur["line"] / rows_c) * s_c
                    cv.color("accent", .5 * (1 - pk))
                    c.rectangle(lxp - 14 * ease_out(pk), y0 - 50, 28 * ease_out(pk), rows_c * self.tile_h(rows_c, s_c) + 74)
                    c.fill()
            if lk > 0:
                lx = x0 + math.ceil(cur["line"] / rows_c) * s_c
                ytop, ybot = y0 - 50, y0 + rows_c * self.tile_h(rows_c, s_c) + 24
                cv.color("accent", .95)
                c.set_line_width(5)
                c.set_dash([14, 10])
                c.move_to(lx, ybot)
                c.line_to(lx, ybot - (ybot - ytop) * lk)
                c.stroke()
                c.set_dash([])
                if cur.get("line_label"):
                    cv.text(cur["line_label"], "headline", 38, "text", lx + 16, ytop + 6, alpha=lk, anchor="lb")



class Filing(Scene):
    exit_dur = .2
    """21 Dec 2026: a real document redrawn as typography (v5.2: never a picture of it). A paper card with the
    filer, form and date in a letter-spaced header, an exact quotation in serif, a teal marker drawn behind the
    `mark` words on `mark_word`, and an optional red stamp on `stamp_word`. Several `pages` turn on their spoken
    `word` (the old page lifts away, the next rises). data: pages=[dict(word?, header, quote, size?, mark?,
    mark_word?, note?, stamp?, stamp_word?)]."""
    kind = "filing"

    def __init__(self, data, beat):
        super().__init__(data, beat)
        wt = beat.get("word_t", {})
        get = lambda w, d: wt.get(norm_tok(w), d) if w else d
        self.pages = []
        for i, pg in enumerate(data["pages"]):
            st = get(pg.get("word"), beat["start"]) - (0 if i == 0 else .1)
            if i == 0:
                st = beat["start"]
            p = dict(pg, start=st, mark_t=get(pg.get("mark_word"), st + .5), stamp_t=get(pg.get("stamp_word"), 1e9))
            self.pages.append(p)
            if i:
                self.events.append((st, "swoop", .8))
            if pg.get("mark"):
                self.events.append((p["mark_t"], "tick", .8))
            if pg.get("stamp"):
                self.events.append((p["stamp_t"] + .05, "click", 1.0))

    def _page(self, cv, pg, t, a, dy):
        c = cv.ctx
        X0, X1, Y0 = 110, 910, 360 + dy
        size = pg.get("size", 70)
        lines = [ln for par in pg["quote"].split("\n") for ln in wrap(par, "emphasis", size, X1 - X0 - 110)]
        notes = wrap(pg["note"], "headline", 38, X1 - X0 - 110) if pg.get("note") else []
        lh = size * 1.28
        Y1 = Y0 + 150 + lh * len(lines) + 52 * len(notes) + (30 if notes else 0) + 60
        cv.color("text", a)
        cv.rrect(X0, Y0, X1 - X0, Y1 - Y0, 22)
        c.fill()
        cv.color("accent", a)                                   # a red spine: the filing tab
        cv.rrect(X0, Y0, 14, Y1 - Y0, 7)
        c.fill()
        hs = 26
        while hs > 18 and font("headline", hs).getlength(pg["header"].upper()) + len(pg["header"]) * 5 > X1 - X0 - 110:
            hs -= 1                                                # the header always fits the card
        cv.text(pg["header"].upper(), "headline", hs, (60, 58, 56), X0 + 55, Y0 + 52, alpha=a, tracking=5)
        cv.color((10, 10, 10), .18 * a)
        c.rectangle(X0 + 55, Y0 + 100, X1 - X0 - 110, 2)
        c.fill()
        f = font("emphasis", size)
        mark = pg.get("mark", "").split()
        mk = ease_out(prog(t, pg["mark_t"], .45)) if mark else 0
        y = Y0 + 135
        words_all = " ".join(lines).split()
        # positions of the marked words (first occurrence of the sequence)
        midx = set()
        if mark:
            norm = lambda w: re.sub(r"\W", "", w.lower())
            for i in range(len(words_all) - len(mark) + 1):
                if [norm(w) for w in words_all[i:i + len(mark)]] == [norm(w) for w in mark]:
                    midx = set(range(i, i + len(mark)))
                    break
        wi = 0
        sp = f.getlength(" ")
        for ln in lines:
            x = X0 + 55
            for w in ln.split():
                wl = f.getlength(w)
                if wi in midx and mk > 0:
                    order = sorted(midx).index(wi) / max(1, len(midx))
                    kk = clamp((mk - order * .6) / .4)
                    cv.color("accent2", .55 * a)
                    c.rectangle(x - 4, y + size * .18, (wl + 8) * kk, size * 1.0)
                    c.fill()
                cv.text(w, "emphasis", size, (10, 10, 10), x, y, alpha=a)
                x += wl + sp
                wi += 1
            y += lh
        for n_i, nl in enumerate(notes):
            cv.text(nl, "headline", 38, (40, 38, 36), X0 + 55, y + 22 + 52 * n_i, alpha=a)
        sk = prog(t, pg["stamp_t"], .3)
        if pg.get("stamp") and sk > 0:
            e = back_out(sk, 1.8) if sk < 1 else 1.0
            sw = font("headline", 40).getlength(pg["stamp"]) + 60
            cx, cy = X1 - sw / 2 - 30, Y1 + 10
            c.save()
            c.translate(cx, cy)
            c.rotate(-0.07)
            c.scale(1.6 - .6 * e, 1.6 - .6 * e)
            cv.color("accent", a * min(1, sk * 3))
            cv.rrect(-sw / 2, -42, sw, 84, 12)
            c.fill()
            c.restore()
            cv.text(pg["stamp"], "headline", 40 * (1.6 - .6 * e), "text", cx, cy, alpha=a * min(1, sk * 3), anchor="cm")

    def draw(self, cv, t):
        for i, pg in enumerate(self.pages):
            nxt = self.pages[i + 1]["start"] if i + 1 < len(self.pages) else 1e9
            if t < pg["start"] - .01 or t > nxt + .4:
                continue
            ent = 1.0 if i == 0 else ease_out(prog(t, pg["start"] + .3, .4))     # the old page is gone first
            ex = ease_in(prog(t, nxt, .3))
            self._page(cv, pg, t, ent * (1 - ex), 80 * (1 - ent) - 120 * ex)


class Deadline(Scene):
    exit_dur = .25
    """22 Dec 2026: a conditional payment against a calendar (CVRs, earnouts, milestones, expiry dates). Two hero objects:
    a paper TICKET (the right itself: stub with its name, a huge cash value, the exact terms as fine print, a
    perforation it tears along) and a day RULER (one tick per day, month labels) with a solid red deadline WALL, an
    event PIN, and a red GAP band that grows day by day from the wall to the pin with a live "N DAYS LATE" counter.
    A `moral` replaces the ticket with one large typographic message. Consecutive "deadline" beats continue one
    world; each element appears on its spoken word in the beat that introduces it.
    data: axis=(start "YYYY-MM-DD", end), ticket=dict(stub, stub_sub?, label, value, terms?, source?)?,
    value?, value_word?, wall=dict(date, label, sub, word?)?, pin=dict(date, label, sub, word?)?, gap_word?,
    gap_label? ("DAYS LATE"), tear_word?, after=dict(quote, source, word?)?, moral=dict(label?, text, word?)?,
    sweep? (a cursor runs along the ruler through the beat)"""
    kind = "deadline"
    TX0, TX1, TY0, TY1, PERF = 90, 910, 270, 740, 290
    AX0, AX1, AY = 130, 910, 1030

    def __init__(self, data, beat):
        super().__init__(data, beat)
        import datetime as _dt
        self._dt = _dt
        self.st = {}
        self.vals = []                  # (t, from, to)
        self.sweeps = []                # (t0, t1)
        self.flashes = []               # (element, t)
        self.base = dict(data)
        self._add(data, beat, first=True)

    def _d(self, s):
        return self._dt.date.fromisoformat(s)

    def _add(self, data, beat, first=False):
        wt = beat.get("word_t", {})
        st = beat["start"]
        w = lambda key, d: wt.get(norm_tok(data[key]), d) if data.get(key) else d
        wo = lambda obj, d: wt.get(norm_tok(obj["word"]), d) if obj.get("word") else d
        for el in ("ticket", "wall", "pin", "after", "moral"):
            if data.get(el) and el not in self.st:
                t = 0.0 if (first and st <= 0 and not data[el].get("word")) else wo(data[el], st + .1)
                self.st[el] = dict(data[el], t=t)
                if el in ("wall", "pin"):
                    self.events.append((t, "zip" if el == "wall" else "tick", .9))
                if el == "moral":
                    self.events.append((t, "whoosh", .7))
        if data.get("terms") and "ticket" in self.st:          # the fine print arrives on its word
            self.st["ticket"]["terms"] = data["terms"]
            self.st["ticket"]["terms_t"] = w("terms_word", st + .3)
        if data.get("rows") and "ticket" in self.st:           # a checklist of conditions on the ticket
            self.st["ticket"]["rows"] = [dict(r, t=w("rows_word", st + .2) + .12 * i,
                                              mark_t=wt.get(norm_tok(r["mark_word"]), 1e9) if r.get("mark_word") else 1e9)
                                         for i, r in enumerate(data["rows"])]
            for r in self.st["ticket"]["rows"]:
                if r["mark_t"] < 1e9:
                    self.events.append((r["mark_t"], "tick" if r.get("mark") == "check" else "click", .8))
        for r in self.st.get("ticket", {}).get("rows", []):     # marks may land in a later beat
            if r["mark_t"] >= 1e9 and r.get("mark_word") and norm_tok(r["mark_word"]) in wt:
                r["mark_t"] = wt[norm_tok(r["mark_word"])]
                self.events.append((r["mark_t"], "tick" if r.get("mark") == "check" else "click", .8))
        if data.get("source") and "ticket" in self.st:
            self.st["ticket"]["source"] = data["source"]
        if "axis" in data and "axis" not in self.st:
            self.st["axis"] = dict(a=self._d(data["axis"][0]), b=self._d(data["axis"][1]), t=-1.0 if first else st)
        if "value" in data:
            prev = self.vals[-1][2] if self.vals else self.st.get("ticket", {}).get("value", data["value"])
            if not self.vals:
                self.vals.append((-1.0, prev, prev))
            if prev != data["value"]:
                t = w("value_word", st + .1)
                self.vals.append((t, prev, data["value"]))
                self.events.append((t, "tick", .8))
            elif not self.vals:
                self.vals.append((-1.0, data["value"], data["value"]))
        if data.get("gap_word") and "gap" not in self.st:
            t = w("gap_word", st + .2)
            self.st["gap"] = dict(t=t, label=data.get("gap_label", "DAYS LATE"))
            self.events.append((t, "whoosh", .6))
        if data.get("tear_word") and "tear" not in self.st:
            t = w("tear_word", st + .3)
            self.st["tear"] = dict(t=t)
            self.events.append((t, "swoop", 1.0))
        for el, word in data.get("flash", []):                 # re-point at an element on its word
            ft = wt.get(norm_tok(word), st + .2)
            self.flashes.append((el, ft))
            self.events.append((ft, "tick", .7))
        if data.get("sweep"):
            self.sweeps.append((st, beat["end"] if beat["end"] < 1e8 else st + 4))

    def continue_with(self, data, beat):
        self._add(data, beat)
        self.beat = dict(start=self.beat["start"], end=beat["end"])

    def x_of(self, d):
        ax = self.st["axis"]
        f = (self._d(d) - ax["a"]).days / max(1, (ax["b"] - ax["a"]).days)
        return self.AX0 + (self.AX1 - self.AX0) * f

    def value_at(self, t):
        v = self.vals[0][1] if self.vals else self.st.get("ticket", {}).get("value", 0)
        for (t0, a, b) in self.vals:
            if t >= t0:
                k = ease_out(prog(t, t0, .55))
                v = round(a + (b - a) * k)
        return v

    def _ticket(self, cv, t, a):
        c = cv.ctx
        tk = self.st["ticket"]
        X0, X1, Y0, Y1, P = self.TX0, self.TX1, self.TY0, self.TY1, self.PERF
        tear = self.st.get("tear")
        tk_t = prog(t, tear["t"], .9) if tear else 0.0
        e = ease_in(tk_t)
        # the stub, until it has served (it clears 1.3 s after the tear)
        if tear:
            a *= 1 - ease_in(prog(t, tear["t"] + 1.3, .35))
        if a <= .003:
            return
        cv.color("text", a)
        cv.rrect(X0, Y0, P - X0, Y1 - Y0, 20)
        c.fill()
        cv.color("accent", a)
        c.rectangle(X0 + 22, Y0 + 26, 10, Y1 - Y0 - 52)
        c.fill()
        sx = (X0 + 40 + P) / 2                                     # centred between the red bar and the perforation
        cv.text(tk["stub"], "display", 64, (10, 10, 10), sx, (Y0 + Y1) / 2 - 30, alpha=a, anchor="cm")
        for i, part in enumerate(tk.get("stub_sub", "").split(": ") if tk.get("stub_sub") else []):
            cv.text(part, "headline", 22, (70, 68, 66), sx, (Y0 + Y1) / 2 + 28 + 30 * i, alpha=a, anchor="cm", tracking=3)
        # the main body: falls away on the tear
        if e < 1:
            ab = a * (1 - e)
            dx, dy, rot = 30 * e, 620 * e * e, .07 * e
            c.save()
            c.translate(P + dx, Y1 + dy)
            c.rotate(rot)
            c.translate(-P, -Y1)
            cv.color("text", ab)
            cv.rrect(P, Y0, X1 - P, Y1 - Y0, 20)
            c.fill()
            c.restore()
            ta = ab                                            # 22 Dec review: the print falls WITH the paper
            v = self.value_at(t)
            vtxt = f"${v}"
            col = (10, 10, 10) if v else rgb("accent")
            cv.text(tk["label"].upper(), "headline", 30, (70, 68, 66), P + 44 + dx, Y0 + 34 + dy, alpha=ta, tracking=5)
            vs = 190 if tk.get("rows") and t >= tk["rows"][0]["t"] - .3 else 250
            cv.text(vtxt, "display", vs, col, P + 40 + dx, Y0 + 52 + dy, alpha=ta)
            for i, r in enumerate(tk.get("rows", [])):
                rk = ease_out(prog(t, r["t"], .35))
                if rk <= 0:
                    continue
                ry = Y0 + 272 + 60 * i + dy + 14 * (1 - rk)
                rx = P + 44 + dx
                cv.color((10, 10, 10), .14 * ta * rk)
                c.rectangle(rx, ry - 8, X1 - P - 80, 2)
                c.fill()
                cv.text(r["name"], "headline", 40, (10, 10, 10), rx, ry, alpha=ta * rk)
                cv.text(r["sub"], "regular", 28, (70, 68, 66), rx + 230, ry + 8, alpha=ta * rk)
                mk = prog(t, r["mark_t"], .3)
                if mk > 0:
                    e2 = back_out(mk, 1.8) if mk < 1 else 1.0
                    cx, cy = X1 - 52 + dx, ry + 24
                    good = r.get("mark") == "check"
                    cv.color("accent2" if good else "accent", ta)
                    c.arc(cx, cy, 24 * e2, 0, 2 * math.pi)
                    c.fill()
                    cv.color("text", ta)
                    c.set_line_width(5)
                    if good:
                        c.move_to(cx - 10, cy)
                        c.line_to(cx - 3, cy + 8)
                        c.line_to(cx + 11, cy - 9)
                    else:
                        c.move_to(cx - 9, cy - 9)
                        c.line_to(cx + 9, cy + 9)
                        c.move_to(cx + 9, cy - 9)
                        c.line_to(cx - 9, cy + 9)
                    c.stroke()
            if tk.get("terms"):
                fk = ease_out(prog(t, tk.get("terms_t", -1), .5))
                lines = wrap(tk["terms"], "emphasis", 32, X1 - P - 90)
                cv.color((10, 10, 10), .18 * ta * fk)
                c.rectangle(P + 44, Y0 + 326 + dy, X1 - P - 90, 2)
                c.fill()
                for i, ln in enumerate(lines):
                    cv.text(ln, "emphasis", 32, (40, 38, 36), P + 44 + dx, Y0 + 340 + 38 * i + dy, alpha=ta * fk)
        # perforation and notches, drawn over both halves
        cv.color("background", a)
        for yy in (Y0, Y1):
            c.arc(P, yy, 24, 0, 2 * math.pi)
            c.fill()
        cv.color((10, 10, 10), .35 * a * (1 - e))
        c.set_line_width(3)
        c.set_dash([8, 9])
        c.move_to(P, Y0 + 30)
        c.line_to(P, Y1 - 30)
        c.stroke()
        c.set_dash([])
        if tk.get("source"):
            cv.text(tk["source"], "regular", 30, "secondary", X0, Y1 + 18, alpha=a * (1 - e))
        af = self.st.get("after")
        if af:
            k = ease_out(prog(t, af["t"], .5))
            if k > 0:
                lines = wrap(af["quote"], "emphasis", 46, X1 - P - 60)
                for i, ln in enumerate(lines):
                    cv.text(ln, "emphasis", 46, "text", P + 40, Y0 + 40 + 58 * i + 20 * (1 - k), alpha=a * k)
                cv.text(af["source"], "regular", 26, "secondary", P + 40, Y0 + 60 + 58 * len(lines), alpha=a * k)

    def draw(self, cv, t):
        c = cv.ctx
        mo = self.st.get("moral")
        mk = ease_out(prog(t, mo["t"], .45)) if mo else 0.0
        if "ticket" in self.st and mk < 1:
            self._ticket(cv, t, 1 - mk)
        if mo and mk > 0:
            y = self.TY0 + 10 + 30 * (1 - mk)
            if mo.get("label"):
                cv.text(mo["label"].upper(), "headline", 34, "accent2", self.TX0, y, alpha=mk, tracking=6)
                y += 70
            for i, ln in enumerate(wrap(mo["text"], "display", 104, self.TX1 - self.TX0)):
                cv.text(ln, "display", 104, "text", self.TX0 - 4, y + 120 * i, alpha=mk)
        if "axis" not in self.st:
            return
        ax = self.st["axis"]
        if t < ax["t"]:
            return
        dim = (1 - .72 * mk) * ease_out(prog(t, ax["t"], .4))
        days = (ax["b"] - ax["a"]).days
        gfade = 1 - ease_out(prog(t, self.st["gap"]["t"], .3)) if "gap" in self.st else 1.0   # month names give way
        # the ruler: one tick per day, a taller tick and a label on each month's first day
        for i in range(days + 1):
            d = ax["a"] + self._dt.timedelta(days=i)
            x = self.AX0 + (self.AX1 - self.AX0) * i / days
            first = d.day == 1
            cv.color("secondary", (.85 if first else .35) * dim)
            hh = 26 if first else 10
            c.rectangle(x - (1.5 if first else 1), self.AY - hh, 3 if first else 2, hh)
            c.fill()
            if d.day == 15:                                   # month names mid-month, clear of any wall on the 1st
                cv.text(d.strftime("%b").upper(), "headline", 30, "secondary", x, self.AY + 14, alpha=dim * gfade, anchor="ct", tracking=4)
        cv.color("text", .55 * dim)
        c.rectangle(self.AX0, self.AY, self.AX1 - self.AX0, 3)
        c.fill()
        for (s0, s1) in self.sweeps:                       # a cursor walks the calendar
            if s0 <= t <= s1 + .3:
                f = clamp((t - s0) / max(.5, s1 - s0))
                x = self.AX0 + (self.AX1 - self.AX0) * smoothstep(f)
                cv.color("text", .8 * dim * (1 - clamp((t - s1) / .3)))
                c.rectangle(x - 1.5, self.AY - 60, 3, 60)
                c.fill()
        wl, pn, gp = self.st.get("wall"), self.st.get("pin"), self.st.get("gap")
        if wl and pn and gp:                               # the gap grows day by day, counted
            xw, xp = self.x_of(wl["date"]), self.x_of(pn["date"])
            ndays = (self._d(pn["date"]) - self._d(wl["date"])).days
            k = ease_in_out(prog(t, gp["t"], .8))
            if k > 0:
                cv.color("accent", .9 * dim)
                c.rectangle(xw, self.AY - 34, (xp - xw) * k, 40)
                c.fill()
                n = max(1, int(round(ndays * k)))
                cv.text(f"{n} {gp['label']}", "headline", 46, "text", (xw + xp) / 2, self.AY + 64, alpha=dim * min(1, k * 4), anchor="cm")
        if wl:
            k = ease_out(prog(t, wl["t"], .4)) if wl["t"] > 0 else 1.0
            x = self.x_of(wl["date"])
            top, bot = self.AY - 150, self.AY + 40
            cv.color("accent", dim)
            c.rectangle(x - 6, bot - (bot - top) * k, 12, (bot - top) * k)
            c.fill()
            cv.text(wl["label"].upper(), "headline", 30, "secondary", x - 22, top + 2, alpha=k * dim, anchor="rt", tracking=4)
            cv.text(wl["sub"], "headline", 48, "text", x - 22, top + 40, alpha=k * dim, anchor="rt")
        for el, ft in self.flashes:
            fk = prog(t, ft, .7)
            if 0 < fk < 1 and el in self.st and el in ("wall", "pin"):
                x = self.x_of(self.st[el]["date"])
                r = 20 + 70 * ease_out(fk)
                cv.color("accent" if el == "wall" else "accent2", .8 * (1 - fk) * dim)
                c.set_line_width(5)
                c.arc(x, self.AY - 60, r, 0, 2 * math.pi)
                c.stroke()
        if pn:
            k = ease_out(prog(t, pn["t"], .45))
            x = self.x_of(pn["date"])
            yy = self.AY - 14 - 120 * (1 - k) ** 2
            if k > 0:
                cv.color("accent2", dim * min(1, k * 2))
                c.rectangle(x - 2, yy - 90, 4, 90)
                c.fill()
                c.arc(x, yy, 15, 0, 2 * math.pi)
                c.fill()
                cv.text(pn["label"].upper(), "headline", 30, "accent2", x, yy - 196, alpha=k * dim, anchor="ct", tracking=4)
                cv.text(pn["sub"], "headline", 48, "text", x, yy - 158, alpha=k * dim, anchor="ct")


class Board(Scene):
    """23 Dec 2026: a split-flap price board, for a price or a status that changes over a deal's life (repricings,
    bids raised, offers cut, a status SIGNED / CLAIMED / CLOSED). Rows of flap cells; a row spins (cells cycling)
    until its spoken word, then settles cell by cell from the left with a falling flap. Consecutive "board" beats
    continue one board. Red is a cell fill (white glyph), never a text colour on ink.
    data: header?, header_right?, rows=[dict(key, label, text, size "big"|"mid"|"small", tone "plain"|"red"|"teal",
    word?, spin? (spins from frame 0 until `word`), align "l"|"r", hidden? (appears on `word`))] (first beat),
    set=[dict(key, text, tone?, label?, word, delay?)], focus=[keys] (others dim), focus_word?, pulse=dict(key, word),
    quote=dict(text, source, word?), source? (a quiet source line when no quote is up), moral=dict(label?, text, word?)"""
    kind = "board"
    exit_dur = .25
    X0, X1, Y0 = 90, 910, 268
    SIZES = dict(big=(101, 136, 118, 8), mid=(66, 78, 72, 6), status=(62, 76, 62, 6), small=(50, 60, 50, 6))   # cell w, h, glyph, gap
    LABEL_H, ROW_GAP, HEAD_H = 40, 22, 88
    DIGITS, LETTERS = "0123456789", "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    STEP = .07

    def __init__(self, data, beat):
        super().__init__(data, beat)
        self.rows, self.order = {}, []
        self.quotes, self.sources, self.focus, self.pulses = [], [], [], []
        self.moral = None
        self.header = (data.get("header"), data.get("header_right"))
        self._add(data, beat, first=True)

    def _t(self, beat, word, default):
        return beat.get("word_t", {}).get(norm_tok(word), default) if word else default

    def _change(self, row, t, text, tone=None, label=None, delay=0.0, roll_from=None):
        t = t + delay
        prev = row["hist"][-1] if row["hist"] else dict(t=-1e9, text=" " * len(text), tone=row["tone"])
        row["hist"].append(dict(t=t, text=text, tone=tone or prev["tone"], label=label, prev=prev["text"],
                                roll_from=roll_from))
        n = len(text)
        self.events.append((t, "flap", .55))
        self.events.append((t + .3 + .06 * n, "tick", .8))

    def _add(self, data, beat, first=False):
        st = beat["start"]
        for r in data.get("rows", []):
            row = dict(r, hist=[], tone=r.get("tone", "plain"), t_in=-1.0 if first and not r.get("hidden") else
                       self._t(beat, r.get("word"), st + .1))
            row["spin_from"] = -1.0 if r.get("spin") else None
            self.rows[r["key"]] = row
            self.order.append(r["key"])
            if r.get("spin"):
                row["hist"].append(dict(t=-1e9, text=r.get("spin_text", "?" * len(r["text"])), tone=row["tone"],
                                        label=None, prev=None))
                self._change(row, self._t(beat, r.get("word"), st + .4), r["text"])
            elif r.get("hidden"):
                self._change(row, row["t_in"], r["text"])
            else:
                row["hist"].append(dict(t=-1e9, text=r["text"], tone=row["tone"], label=None, prev=None))
        for u in data.get("set", []):
            rf = None
            if u.get("roll_from") is not None:          # 23 Dec review: a price ROLLS to its new value (the motion is the cut)
                rf = (u["roll_from"], u.get("roll_t0", st + .1))
                self.events.append((rf[1], "flap", .5))
            self._change(self.rows[u["key"]], self._t(beat, u.get("word"), st + .2), u["text"], u.get("tone"),
                         u.get("label"), u.get("delay", 0.0), rf)
        if "focus" in data:
            self.focus.append((self._t(beat, data.get("focus_word"), st), set(data["focus"])))
        if data.get("pulse"):
            pt = self._t(beat, data["pulse"].get("word"), st + .2)
            self.pulses.append((data["pulse"]["key"], pt))
        if data.get("quote"):
            q = data["quote"]
            self.quotes.append(dict(q, t=self._t(beat, q.get("word"), st + .15)))
            self.events.append((self.quotes[-1]["t"], "click", .6))
        if data.get("source"):
            self.sources.append((st if not first else -1.0, data["source"]))
        if data.get("moral"):
            m = data["moral"]
            self.quotes.append(dict(text="", source="", t=self._t(beat, m.get("word"), st + .1)))   # the quote clears
            self.moral = dict(m, t=self._t(beat, m.get("word"), st + .1))
            self.events.append((self.moral["t"], "whoosh", .7))

    def continue_with(self, data, beat):
        self._add(data, beat)
        self.beat = dict(start=self.beat["start"], end=beat["end"])

    def _state(self, row, t):
        """(text shown per cell, tone, label, flap fraction per cell)"""
        h = [x for x in row["hist"] if x["t"] <= t]
        cur = h[-1] if h else row["hist"][0]
        nxt = next((x for x in row["hist"] if x["t"] > t and x.get("roll_from")), None)
        if nxt and t >= nxt["roll_from"][1]:                 # rolling: the value runs down (or up) to the new one
            a, b = nxt["roll_from"][0], float(re.sub(r"[^\d.]", "", nxt["text"]))
            k = ease_out(clamp((t - nxt["roll_from"][1]) / max(.1, nxt["t"] - nxt["roll_from"][1])))
            txt = f"${a + (b - a) * k:.2f}".rjust(len(nxt["text"]))
            label = next((x["label"] for x in reversed(h) if x.get("label")), row["label"])
            return list(txt), nxt["tone"], label, [1.0] * len(txt)
        text, n = cur["text"], len(cur["text"])
        cells, flaps = [], []
        for i, ch in enumerate(text):
            settle = cur["t"] + .18 + .06 * i
            fixed = ch in "$.,-−% "
            if ch == "?" or (t < settle and not fixed and not cur.get("roll_from")):   # a rolled value lands, no scramble
                pool = self.LETTERS if (ch.isalpha() and ch != "?") or row.get("letters") else self.DIGITS
                k = int((t + 1.7 * i) / self.STEP)
                cells.append(pool[((k * 7919 + i * 104729) % 9973) % len(pool)])
                flaps.append(((t + 1.7 * i) / self.STEP) % 1.0)
            else:
                cells.append(ch)
                flaps.append(clamp((t - settle) / .16) if t - settle < .16 and not fixed and not cur.get("roll_from") else 1.0)
        label = next((x["label"] for x in reversed(h) if x.get("label")), row["label"])
        return cells, cur["tone"], label, flaps

    def _alpha_focus(self, key, t):
        f = None
        for (ft, keys) in self.focus:
            if t >= ft:
                f = keys
        return 1.0 if f is None or key in f else .3

    def draw(self, cv, t):
        c, o = cv.ctx, cv.over()
        under = bool(self.moral and self.moral.get("under"))
        mk = ease_out(prog(t, self.moral["t"] + (.0 if under else .22), .4)) if self.moral else 0.0
        a0 = 1 - ease_in_out(prog(t, self.moral["t"], .25)) if self.moral and not under else 1.0
        if a0 > .01:
            # the panel
            y = self.Y0
            ys = {}
            yy = y + self.HEAD_H
            for key in self.order:
                cw, ch, gs, gap = self.SIZES[self.rows[key].get("size", "big")]
                ys[key] = yy
                yy += self.LABEL_H + ch + self.ROW_GAP
            bot = yy + 6
            cv.color("card", .96 * a0)
            cv.rrect(self.X0, y, self.X1 - self.X0, bot - y, 22)
            c.fill()
            cv.color("secondary", .25 * a0)
            c.set_line_width(2)
            cv.rrect(self.X0, y, self.X1 - self.X0, bot - y, 22)
            c.stroke()
            hl, hr = self.header
            if hl:
                cv.text(hl, "headline", 42, "text", self.X0 + 30, y + 22, alpha=a0)
            if hr:
                cv.text(hr.upper(), "headline", 30, "secondary", self.X1 - 30, y + 30, alpha=a0, anchor="rt", tracking=4)
            cv.color("secondary", .3 * a0)
            c.rectangle(self.X0 + 30, y + self.HEAD_H - 14, self.X1 - self.X0 - 60, 2)
            c.fill()
            for key in self.order:
                row = self.rows[key]
                ra = a0 * self._alpha_focus(key, t) * (ease_out(prog(t, row["t_in"], .35)) if row["t_in"] > 0 else 1.0)
                if ra <= .01:
                    continue
                cw, chh, gs, gap = self.SIZES[row.get("size", "big")]
                cells, tone, label, flaps = self._state(row, t)
                ry = ys[key]
                cv.text(label.upper(), "headline", 30, "secondary", self.X0 + 30, ry, alpha=ra, tracking=5)
                n = len(cells)
                wtot = n * cw + (n - 1) * gap
                x0 = self.X0 + 30 if row.get("align", "l") == "l" else self.X1 - 30 - wtot
                cy0 = ry + self.LABEL_H
                bgc = {"plain": (46, 47, 52), "red": rgb("accent"), "teal": rgb("accent2")}[tone]
                fgc = (10, 10, 10) if tone == "teal" else rgb("text")
                for i, chr_ in enumerate(cells):
                    x = x0 + i * (cw + gap)
                    if chr_ == " ":
                        cv.color((22, 23, 26), ra)
                        cv.rrect(x, cy0, cw, chh, 8)
                        c.fill()
                        continue
                    cv.color(bgc, ra)
                    cv.rrect(x, cy0, cw, chh, 8)
                    c.fill()
                    cv.text(chr_, "display", gs, fgc, x + cw / 2, cy0 + chh / 2 + 2, alpha=ra, anchor="cm")
                    # hinge, over the glyph
                    o.set_source_rgba(0, 0, 0, .55 * ra)
                    o.rectangle(x, cy0 + chh / 2 - 1.5, cw, 3)
                    o.fill()
                    f = flaps[i]
                    if f < 1:                                    # the falling flap: top half folds down to the hinge
                        hh = (chh / 2) * (1 - ease_in(f))
                        o.set_source_rgba(bgc[0] / 255 * .7, bgc[1] / 255 * .7, bgc[2] / 255 * .7, .92 * ra)
                        o.rectangle(x, cy0 + chh / 2 - hh, cw, hh)
                        o.fill()
                for (pk, pt) in self.pulses:
                    if pk == key:
                        pk_ = prog(t, pt, .9)
                        if 0 < pk_ < 1:
                            gr = 6 + 12 * ease_out(pk_)
                            cv.color("accent2" if tone != "red" else "text", .85 * (1 - pk_) * ra)
                            c.set_line_width(5)
                            cv.rrect(x0 - gr, cy0 - gr, wtot + 2 * gr, chh + 2 * gr, 12 + gr)
                            c.stroke()
            # the quote (a real document line, redrawn as type) or the quiet source line, under the board
            q = None
            for qq in self.quotes:
                if t >= qq["t"]:
                    q = qq
            qy = bot + 18
            if under and mk > 0:                             # 23 Dec review: the verdict sits UNDER the board, which stays
                m = self.moral
                yv = qy + 18 * (1 - mk)
                if m.get("label"):
                    cv.text(m["label"].upper(), "headline", 32, "accent2", self.X0 + 6, yv, alpha=mk, tracking=6)
                    yv += 54
                vs = 76                                       # one line, so the caption band stays clear
                while vs > 48 and len(wrap(m["text"], "display", vs, self.X1 - self.X0 + 40)) > 1:
                    vs -= 2
                for i, ln in enumerate(wrap(m["text"], "display", vs, self.X1 - self.X0 + 40)):
                    cv.text(ln, "display", vs, "text", self.X0 + 2, yv + int(vs * 1.16) * i, alpha=mk)
            elif q and q["text"]:
                k = ease_out(prog(t, q["t"], .4))
                lines = wrap(q["text"], "emphasis", 42, self.X1 - self.X0 - 20)
                for i, ln in enumerate(lines):
                    cv.text(ln, "emphasis", 42, "text", self.X0 + 6, qy + 50 * i + 14 * (1 - k), alpha=a0 * k)
                cv.text(q["source"], "regular", 30, "secondary", self.X0 + 6, qy + 50 * len(lines) + 6, alpha=a0 * k)
            elif not q:
                src = None
                for (stt, s_) in self.sources:
                    if t >= stt:
                        src = s_
                if src:
                    cv.text(src, "regular", 30, "secondary", self.X0 + 6, qy, alpha=a0)
        if self.moral and mk > 0 and not under:
            m = self.moral
            y = self.Y0 + 160 + 30 * (1 - mk)
            if m.get("label"):
                cv.text(m["label"].upper(), "headline", 34, "accent2", self.X0, y, alpha=mk, tracking=6)
                y += 70
            for i, ln in enumerate(wrap(m["text"], "display", 104, self.X1 - self.X0)):
                cv.text(ln, "display", 104, "text", self.X0 - 4, y + 120 * i, alpha=mk)


SCENES = {"chat": Chat, "list": RollList, "arrows": Arrows, "circles": Circles, "signature": BalanceLock,
          "bridge": Bridge, "hero": Hero, "footage": Footage,
          "stake": Stake, "filing": Filing, "deadline": Deadline, "board": Board}


# ---------------------------------------------------------------- stage transforms (§5.2)
def tilt_matrix(deg, cx=STAGE_C[0], cy=STAGE_C[1], f=1500.0):
    a = math.radians(deg)
    pts = np.float32([[0, 0], [W, 0], [W, H], [0, H]])
    out = []
    for x, y in pts:
        X, Y = x - cx, y - cy
        y2, z2 = Y * math.cos(a), Y * math.sin(a)
        s = f / (f + z2)
        out.append([cx + X * s, cy + y2 * s])
    return cv2.getPerspectiveTransform(pts, np.float32(out))


def transform(layer, scale=1.0, blur=0.0, tilt=0.0, center=STAGE_C):
    out = layer
    if abs(tilt) > .2:
        out = cv2.warpPerspective(out, tilt_matrix(tilt), (W, H), flags=cv2.INTER_LINEAR)
    if abs(scale - 1) > 1e-4:
        cx, cy = center
        M = np.float32([[scale, 0, cx - scale * cx], [0, scale, cy - scale * cy]])
        out = cv2.warpAffine(out, M, (W, H), flags=cv2.INTER_LINEAR)
    if blur > .4:
        out = blur_layer(out, blur)
    return out


# ---------------------------------------------------------------- narration (§3)
def strip_show(tok):
    return tok.replace("*", "")


ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def num_words(n):
    n = int(n)
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ("" if n % 10 == 0 else "-" + ONES[n % 10])
    if n < 1000:
        return ONES[n // 100] + " hundred" + ("" if n % 100 == 0 else " " + num_words(n % 100))
    if n < 1_000_000:
        return num_words(n // 1000) + " thousand" + ("" if n % 1000 == 0 else " " + num_words(n % 1000))
    raise ValueError(n)


ORD = {1: "first", 2: "second", 3: "third", 5: "fifth", 8: "eighth", 9: "ninth", 12: "twelfth"}


def ordinal_words(n):
    if n in ORD:
        return ORD[n]
    if n < 20:
        return ONES[n] + "th"
    t, o = divmod(n, 10)
    if o == 0:
        return TENS[t][:-1] + "ieth"
    return TENS[t] + "-" + ordinal_words(o)


def speak_token(tok):
    """How the narrator says one on-screen token (the screen keeps the digits; the words are the same words, §3)."""
    m = re.fullmatch(r"(\W*)M&A(\W*)", tok)          # 21 Dec 2026: Kokoro read "M&A" as "Emma"
    if m:
        return (m.group(1) + "M and A" + m.group(2)).split()
    # 17 Dec 2026: "$10M" / "$2B" / "$500K" are said "ten million dollars", "two billion dollars", ...
    m = re.fullmatch(r"([^\w$+-]*)([+-]?)\$(\d+)([MBK])(\W*)", tok)
    if m:
        pre, sign, whole, suf, post = m.groups()
        words = ("minus " if sign == "-" else "plus " if sign == "+" else "") + num_words(int(whole))
        words += " " + {"M": "million", "B": "billion", "K": "thousand"}[suf] + " dollars"
        return (pre + words + post).split()
    m = re.fullmatch(r"([^\w$+-]*)([+-]?)\$(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d\d))?(\W*)", tok)
    if m:
        pre, sign, whole, cents, post = m.groups()
        words = ("minus " if sign == "-" else "plus " if sign == "+" else "") + num_words(int(whole.replace(",", "")))
        words += (" " + num_words(int(cents))) if cents and cents != "00" else " dollars"
        return (pre + words + post).split()
    m = re.fullmatch(r"(\W*)(\d+)%(\W*)", tok)
    if m:
        return (m.group(1) + num_words(m.group(2)) + " percent" + m.group(3)).split()
    m = re.fullmatch(r"(\W*)(\d+)\.(\d)%(\W*)", tok)          # 21 Dec 2026: "9.2%" = "nine point two percent"
    if m:
        return (m.group(1) + num_words(m.group(2)) + " point " + ONES[int(m.group(3))] + " percent" + m.group(4)).split()
    m = re.fullmatch(r"(\W*)(19|20)(\d\d)(\W*)", tok)     # 22 Dec 2026: a bare 1900-2099 is a year: "twenty nineteen"
    if m:
        hi, lo = num_words(int(m.group(2))), int(m.group(3))
        tail = ("hundred" if lo == 0 and m.group(2) == "19" else ("" if lo == 0 else ("oh " + ONES[lo] if lo < 10 else num_words(lo))))
        if m.group(2) == "20" and lo < 10:
            hi, tail = "two thousand", ("" if lo == 0 else ONES[lo])
        return (m.group(1) + hi + " " + tail + m.group(4)).split()
    m = re.fullmatch(r"(\W*)(\d{1,2})(st|nd|rd|th)(\W*)", tok)       # 22 Dec 2026: "31st" = "thirty-first"
    if m:
        return (m.group(1) + ordinal_words(int(m.group(2))) + m.group(4)).split()
    m = re.fullmatch(r"(\W*)(\d{1,3}(?:,\d{3})+|\d+)(\W*)", tok)
    if m:
        return (m.group(1) + num_words(int(m.group(2).replace(",", ""))) + m.group(3)).split()
    return [tok]


# 16 Dec 2026: "$40 machine" is said "forty-dollar machine", not "forty dollars machine". Only before these nouns
# (a verb after an amount, "$100 comes in", keeps "dollars").
DOLLAR_NOUNS = {"bonus", "machine", "loan", "bond", "stock", "share", "check", "cost", "expense", "fee", "bill",
                "deal", "company", "payment", "dividend", "salary", "sale", "asset", "item", "gift", "ticket", "coupon",
                "pass", "note", "order", "staff", "price", "right", "investment", "contract", "invoice", "purchase", "truck"}


def speak(show):
    """(spoken text, words per on-screen token) from a show line."""
    out, counts = [], []
    toks = show.split()
    for j, tok in enumerate(toks):
        w = speak_token(strip_show(tok))
        nxt = re.sub(r"\W", "", strip_show(toks[j + 1])) if j + 1 < len(toks) else ""
        if (len(w) > 1 and w[-1] == "dollars" and re.fullmatch(r"\$[\d,]+", strip_show(tok)) and nxt in DOLLAR_NOUNS):
            w = w[:-2] + [w[-2] + "-dollar"]
        out += w
        counts.append(len(w))
    return " ".join(out), counts


def norm_tok(t):
    return re.sub(r"[^\w$%.+-]", "", t.lower()).strip(".")


def narrate(beats, work, voice_name):
    from reel_film import narration
    lines = [b["say"] for b in beats]
    return narration(lines, work, voice_name=voice_name)


def word_times(voice, pauses=None):
    """Absolute word times per beat from the TTS lines (Parakeet word timestamps; even spread as fallback).
    pauses[i]: extra silence before line i (18 Dec: a deliberate held beat before a turn, studio standard §7)."""
    starts, t = [], 0.0
    out = []
    for i, m in enumerate(voice):
        if i and pauses:
            t += pauses[i]
        ws = m["text"].split()
        heard = m.get("words") or []
        first = heard[0][1] if heard else .05
        if i == 0:
            t = max(0.0, LEAD_IN - first)
        starts.append(t)
        al = align_heard(ws, heard) if heard else None
        if al:
            wt = [(w, t + a, t + b) for w, (a, b) in zip(ws, al)]
        else:
            a0, a1 = (heard[0][1], heard[-1][2]) if heard else (.05, m["dur"] - .05)
            lens = np.cumsum([0] + [len(w) + 1 for w in ws])
            wt = [(w, t + a0 + (a1 - a0) * lens[k] / lens[-1], t + a0 + (a1 - a0) * lens[k + 1] / lens[-1]) for k, w in enumerate(ws)]
        out.append(wt)
        t += m["dur"] + LINE_GAP
    return starts, out


NUMWORDS = set(ONES) | set(TENS) | {"hundred", "thousand", "dollars", "percent", "minus", "plus"}
NUMWORDS |= {ordinal_words(i) for i in range(1, 32)}          # 22 Dec 2026: "fifth" is heard as "5th"


def _nw(w):
    return re.sub(r"[^a-z0-9$%-]", "", w.lower())


def align_heard(spoken, heard):
    """Map recogniser words (which turn 'ten dollars' into '$10') onto the spoken words: one span per spoken word."""
    out, i, j = [], 0, 0
    sp = [_nw(w) for w in spoken]
    while i < len(sp) and j < len(heard):
        hw, a, b = heard[j]
        h = _nw(hw)
        if h == sp[i] or h.replace("-", "") == sp[i].replace("-", ""):
            out.append((a, b)); i += 1; j += 1
            continue
        if any(ch.isdigit() for ch in h):
            k = i                              # a number: consume the spoken number words it stands for
            while k < len(sp) and all(part in NUMWORDS for part in sp[k].split("-")):
                k += 1
            n = max(1, k - i)
            for q in range(n):
                out.append((a + (b - a) * q / n, a + (b - a) * (q + 1) / n))
            i += n; j += 1
            continue
        if i + 1 < len(sp) and (h == sp[i + 1] or any(ch.isdigit() for ch in h)) and out:
            pa, pb = out[-1]                   # a word the recogniser dropped: give it the gap before the next word
            out.append((pb, max(pb + .05, a - .02))); i += 1
            continue
        return None
    return out if len(out) == len(spoken) else None


# ---------------------------------------------------------------- captions (§5.1)
def phrases_of(show_tokens):
    """Chunk a beat's show tokens into phrases of at most 7 words, breaking at punctuation first."""
    out, cur = [], []
    for i, tok in enumerate(show_tokens):
        cur.append(i)
        bare = strip_show(tok)
        punct = bare[-1:] in ".?!:;," if bare else False
        hard = bare[-1:] in ".?!:" if bare else False
        if len(cur) >= MAX_PHRASE_WORDS or (hard and len(cur) >= 2) or (punct and len(cur) >= 4):
            out.append(cur)
            cur = []
    if cur:
        if out and len(cur) == 1 and len(out[-1]) < MAX_PHRASE_WORDS:
            out[-1].extend(cur)
        else:
            out.append(cur)
    return out


CAPTION_Y = None


def layout_phrase(tokens, hook):
    """Lines of (token, x, y, role, size) centred in the caption zone; hook 1.3x, shrink 7% steps to <= 4 lines."""
    base = 74
    scale = 1.3 if hook else 1.0
    maxw = W - SAFE["left"] - SAFE["right"] - 20
    while True:
        size = base * scale
        lines, cur, curw = [], [], 0
        sp = font("headline", size).getlength(" ")
        for tok in tokens:
            emph = tok.startswith("*") and tok.rstrip(".,?!:;").endswith("*")
            word = strip_show(tok)
            role = "emphasis" if emph else "headline"
            s = size * (1.08 if emph else 1.0)
            w = font(role, s).getlength(word)
            if cur and curw + sp + w > maxw:
                lines.append((cur, curw))
                cur, curw = [], 0
            cur.append((word, role, s, w, emph))
            curw += (sp if len(cur) > 1 else 0) + w
        if cur:
            lines.append((cur, curw))
        if len(lines) <= (2 if CAPTION_Y else 4) or scale <= .6 + 1e-6:      # 23 Dec: the low band holds two lines
            break
        scale = max(.6, scale * .93)
    lh = size * 1.18
    total = lh * len(lines)
    cy = 1205 if not hook else 1175
    if CAPTION_Y:                                  # 23 Dec 2026: a lower caption band so a hero can fill the stage
        cy = min(CAPTION_Y - (25 if hook else 0), H - SAFE["bottom"] - total / 2 - 56)   # 46 px rise + air
    y = cy - total / 2
    out = []
    x_left = SAFE["left"] + 10
    zone_c = x_left + maxw / 2
    for words, lw in lines:
        x = zone_c - lw / 2
        for (word, role, s, w, emph) in words:
            out.append(dict(word=word, role=role, size=s, x=x, y=y + (lh - s) / 2, w=w, emph=emph))
            x += w + sp
        y += lh
    return out, (zone_c, cy)


class Captions:
    def __init__(self, beats, starts, times):
        self.items = []            # phrases: dict(words=[...], t_in, t_out, kind_out, center)
        for bi, b in enumerate(beats):
            show = b["show"].split()
            spoken, counts = speak(b["show"])
            if spoken.split() != b["say"].split():
                raise SystemExit(f"SHOW != SAY in beat {bi + 1}:\n  say:  {b['say']}\n  show: {b['show']}")
            wts = times[bi]
            wt, k = [], 0                       # one time span per on-screen token (a number may be several words)
            for c in counts:
                wt.append((show[len(wt)], wts[k][1], wts[k + c - 1][2]))
                k += c
            phrases = phrases_of(show)
            for pi, idx in enumerate(phrases):
                lay, center = layout_phrase([show[i] for i in idx], hook=(bi == 0))
                for k, i in enumerate(idx):
                    lay[k]["t"] = wt[i][1] - WORD_LEAD
                last = pi == len(phrases) - 1
                if not last:
                    nxt = wt[phrases[pi + 1][0]][1] - WORD_LEAD
                    t_out, kind = nxt - .16, "lift"
                elif bi + 1 < len(beats):
                    nxt = times[bi + 1][0][1] - WORD_LEAD
                    t_out, kind = nxt - .16, "zoom"
                else:
                    t_out, kind = 1e9, "none"
                self.items.append(dict(words=lay, t_in=lay[0]["t"], t_out=t_out, kind=kind, center=center, beat=bi))
        self.cut = 1e9                 # captions removed from the outro start (§7)
        self.boxes = []                # (t, x0, y0, x1, y1) for the safe-zone QC

    def draw(self, frame, t):
        if t >= self.cut:
            return
        for ph in self.items:
            if t < ph["t_in"] - .01:
                continue
            dur_out = .26 if ph["kind"] == "zoom" else .18
            if t > ph["t_out"] + dur_out:
                continue
            ex = prog(t, ph["t_out"], dur_out) if ph["kind"] != "none" else 0
            for wd in ph["words"]:
                p = (t - wd["t"]) / .26
                if p < 0:
                    continue
                alpha = ease_out(p)
                dy = 46 * (1 - back_out(clamp(p), 1.2))
                bl = 14 if p < .35 else (7 if p < .7 else 0)
                s = 1.0
                if wd["emph"]:
                    k = clamp((t - wd["t"]) / .4)
                    s *= 1 + .35 * math.sin(math.pi * k) * (1 - k)          # §5.3 emphasis pop
                col = rgb("emphasis") if wd["emph"] else rgb("text")
                x, y = wd["x"], wd["y"] + dy
                if ex > 0 and ph["kind"] == "lift":
                    alpha *= 1 - ease_out(ex)
                    y -= 34 * ease_out(ex)
                    bl = max(bl, 0 if ex < .33 else (7 if ex < .66 else 14))
                if ex > 0 and ph["kind"] == "zoom":
                    z = 1 + .7 * ease_in(ex)
                    alpha *= 1 - ease_in_out(ex)
                    cx, cy = ph["center"]
                    x = cx + (x + wd["w"] / 2 - cx) * z - wd["w"] * z / 2
                    y = cy + (y + wd["size"] / 2 - cy) * z - wd["size"] * z / 2
                    s *= z
                    bl = 14
                key = (wd["word"], wd["role"], int(round(wd["size"])), col, 0)
                spr = blurred(key, bl)
                if abs(s - 1) > 1e-3:
                    cx0 = x + wd["w"] / 2
                    cy0 = y + wd["size"] / 2
                    spr = scale_sprite(spr, s)
                    x = cx0 - wd["w"] * s / 2
                    y = cy0 - wd["size"] * s / 2
                    blend(frame, spr, x - PAD * s, y - PAD * s, alpha)
                else:
                    blend(frame, spr, x - PAD, y - PAD, alpha)
                if alpha > .5 and ph["kind"] != "zoom" or (ph["kind"] == "zoom" and ex == 0 and alpha > .5):
                    self.boxes.append((t, x, y, x + wd["w"] * s, y + wd["size"] * 1.25 * s))


# ---------------------------------------------------------------- outro (§7, "Follow Masterclass", 3.4 s)
class EndMark:
    """v4 §17: the brand, integrated and brief: the handle fades in under the last words; no card, no button, no fill."""
    def __init__(self, start):
        self.start = start
        self.events = []

    def apply(self, frame, t, scene_frame_fn=None):
        k = ease_out(prog(t, self.start, .4))
        if k <= 0:
            return
        spr = text_sprite(BRAND["handle"], "headline", 32, rgb("secondary"), 2)
        blend(frame, spr, 540 - spr.shape[1] // 2, 1388 - PAD, k)


class Outro:
    def __init__(self, start):
        self.start = start
        self.events = [(start, "outro_swell", 1.0), (start + 1.0, "click", 1.0), (start + 1.12, "ding2", 1.0),
                       (start + 1.95, "swoop", 1.0), (start + 2.30, "whoosh", 1.0), (start + 2.80, "chime", 1.0)]
        cw, ch = 860, 520
        self.card = ((W - cw) / 2, 640, cw, ch)
        x, y, w, h = self.card
        self.follow_btn = (x + 60, y + h - 150, 360, 96)
        self.msg_btn = (x + w - 60 - 340, y + h - 150, 340, 96)
        self.avatar = (x + 120, y + 130, 74)

    def card_layer(self, u):
        cv = Canvas()
        c = cv.ctx
        x, y, w, h = self.card
        cv.color("card")
        cv.rrect(x, y, w, h, 44)
        c.fill()
        cv.color("accent", .9)
        c.set_line_width(3)
        cv.rrect(x, y, w, h, 44)
        c.stroke()
        ax, ay, ar = self.avatar
        if u < 1.75:                                     # after 1.75 the avatar jumps on its own layer
            self._avatar(cv, ax, ay, ar)
        cv.text(BRAND["display_name"], "headline", 40, "text", x + 220, y + 104, anchor="lm")
        cv.text(BRAND["handle"], "regular", 30, "secondary", x + 220, y + 156, anchor="lm")
        cv.text(BRAND["bio_line"], "regular", 30, "text", x + 60, y + 262, anchor="lm")
        fx, fy, fw, fh = self.follow_btn
        followed = u >= 1.12
        if not followed and u < 1.0:                     # waiting: gentle pulse/glow
            g = .5 + .5 * math.sin(u * 2 * math.pi * 1.6)
            cv.color("accent", .25 * g)
            cv.rrect(fx - 10, fy - 10, fw + 20, fh + 20, 30)
            c.fill()
        press = 1 - .06 * math.sin(math.pi * clamp((u - .95) / .2)) if .95 < u < 1.15 else 1
        c.save()
        c.translate(fx + fw / 2, fy + fh / 2)
        c.scale(press, press)
        c.translate(-(fx + fw / 2), -(fy + fh / 2))
        cv.color("secondary" if followed else "accent", .35 if followed else 1)
        cv.rrect(fx, fy, fw, fh, 24)
        c.fill()
        c.restore()
        cv.text("Following ✓" if followed else "Follow", "headline", 38,
                "text" if followed else on_color("accent"), fx + fw / 2, fy + fh / 2, anchor="cm")
        mx, my, mw, mh = self.msg_btn
        cv.color("secondary", .8)
        c.set_line_width(2.5)
        cv.rrect(mx, my, mw, mh, 24)
        c.stroke()
        cv.text("Message", "headline", 38, "text", mx + mw / 2, my + mh / 2, anchor="cm")
        # finger dot and ripple
        if .7 < u < 1.6:
            tx, ty = fx + fw * .62, fy + fh * .55
            k = ease_out(prog(u, .7, .3))
            px, py = tx + 160 * (1 - k), ty + 220 * (1 - k)
            r = 34 * (.75 if .98 < u < 1.12 else 1.0)
            cv.color((255, 255, 255), .75 * clamp((1.6 - u) / .3))
            c.arc(px, py, r, 0, 2 * math.pi)
            c.fill()
            if u >= 1.0:
                rk = prog(u, 1.0, .5)
                cv.color("accent", (1 - rk) * .9)
                c.set_line_width(6)
                c.arc(tx, ty, 34 + 160 * ease_out(rk), 0, 2 * math.pi)
                c.stroke()
        return cv.array()

    def _avatar(self, cv, ax, ay, ar):
        c = cv.ctx
        cv.color("accent")
        c.set_line_width(5)
        c.arc(ax, ay, ar + 10, 0, 2 * math.pi)
        c.stroke()
        cv.color("accent")
        c.arc(ax, ay, ar, 0, 2 * math.pi)
        c.fill()
        cv.text("IB", "display", ar * .95, on_color("accent"), ax - ar * .08, ay + 2, anchor="cm")
        cv.color("background")
        c.arc(ax + ar * .52, ay + ar * .28, ar * .1, 0, 2 * math.pi)
        c.fill()

    def apply(self, frame, t, scene_frame_fn=None):
        u = t - self.start
        if u < 0:
            return frame
        # 0.00-0.35 the last scene dims under the background colour at ~94%
        dimk = ease_out(prog(u, 0, .35)) * .94
        overlay = np.empty_like(frame)
        overlay[:] = bgr("background")
        frame[:] = cv2.addWeighted(frame, 1 - dimk, overlay, dimk, 0)
        fx, fy, fw, fh = self.follow_btn
        bcx, bcy = fx + fw / 2, fy + fh / 2
        # camera push 1.15-1.75 toward the Follow button
        zk = ease_in_out(prog(u, 1.15, .6))
        zoom = 1 + .9 * zk
        if u < 2.20:
            card = self.card_layer(u)
            # card pops in 0-0.42 (0.72 -> 1.0, back-ease 1.4)
            pk = prog(u, 0, .42)
            s = (.72 + .28 * back_out(pk, 1.4)) if pk < 1 else 1.0
            x, y, w, h = self.card
            ccx, ccy = x + w / 2, y + h / 2
            M = np.float32([[s, 0, ccx - s * ccx], [0, s, ccy - s * ccy]])
            Z = np.float32([[zoom, 0, bcx - zoom * bcx + (W / 2 - bcx) * zk], [0, zoom, bcy - zoom * bcy + (H / 2 - bcy) * zk]])
            M3 = np.vstack([M, [0, 0, 1]])
            Z3 = np.vstack([Z, [0, 0, 1]])
            T = (Z3 @ M3)[:2]
            layer = cv2.warpAffine(card, T, (W, H), flags=cv2.INTER_LINEAR)
            a = clamp(pk * 3)
            a *= 1 - ease_in_out(prog(u, 1.75, .45))            # 1.75-2.20 the card dissolves
            blend_full(frame, layer, a)
            self.btn_screen = ((bcx - bcx) * 1 + bcx + (W / 2 - bcx) * zk, bcy + (H / 2 - bcy) * zk)
            ax, ay, ar = self.avatar
            self.av_screen = (bcx + (ax - bcx) * zoom + (W / 2 - bcx) * zk, bcy + (ay - bcy) * zoom + (H / 2 - bcy) * zk, ar * zoom)
        # 1.75-2.20 a pill grows from the button; the avatar jumps onto its left end
        if u >= 1.75:
            gk = ease_out(prog(u, 1.75, .45))
            fill = ease_in_out(prog(u, 2.35, .55))                # 2.35-2.90 the pill fills the screen
            pw = 360 * zoom * (1 - gk) + 760 * gk
            ph = 96 * zoom * (1 - gk) + 150 * gk
            bx, by = getattr(self, "btn_screen", (W / 2, H / 2))
            pcx = bx + (W / 2 - bx) * gk
            pcy = by + (H / 2 - by) * gk
            x0, y0 = pcx - pw / 2, pcy - ph / 2
            x1, y1 = x0 + pw, y0 + ph
            X0, Y0, X1, Y1 = x0 * (1 - fill), y0 * (1 - fill), x1 + (W - x1) * fill, y1 + (H - y1) * fill
            rad = (ph / 2) * (1 - fill)
            cv = Canvas()
            c = cv.ctx
            cv.color("accent")
            cv.rrect(X0, Y0, X1 - X0, Y1 - Y0, rad)
            c.fill()
            tc = on_color("accent")
            hsize = 44 + (86 - 44) * fill
            hx = (x0 + 150) * (1 - fill) + (W / 2) * fill
            anchor = "lm" if fill < .5 else "cm"
            if fill >= .5:
                cv.text(BRAND["handle"], "headline", hsize * .62 if len(BRAND["handle"]) > 20 else hsize, tc, W / 2, H / 2 + 40, anchor="cm")
            else:
                cv.text(BRAND["handle"], "headline", 40, tc, x0 + 140, pcy, anchor="lm", alpha=clamp((gk - .3) / .4) * (1 - fill * 2))
            # avatar arc jump ~260 px high, landing on the pill's left end
            jk = ease_in_out(prog(u, 1.75, .45))
            sx, sy, sr = getattr(self, "av_screen", (W / 2, H / 2, 74))
            ex_, ey_ = x0 + 75, pcy
            avx = sx + (ex_ - sx) * jk
            avy = sy + (ey_ - sy) * jk - 260 * math.sin(math.pi * jk)
            avr = sr * (1 - jk) + 56 * jk
            if fill < .4:
                ac = Canvas()
                self._avatar(ac, avx, avy, avr)
                av = ac.array()
            else:
                av = None
            # 2.75-3.40 FOLLOW FOR MORE, letter-spaced, gated on the expansion, with the channel's motif below
            tk = ease_out(prog(u, 2.75, .65)) * (1.0 if fill > .9 else 0.0)
            if tk > 0:
                cv.text("FOLLOW FOR MORE", "headline", 56, tc, W / 2, H / 2 - 90 + 14 * (1 - tk), anchor="cm", alpha=tk, tracking=8)
                bw2 = 70
                for i in range(2):                                   # the channel motif: the locked equals sign
                    cv.color(tc, tk)
                    cv.rrect(W / 2 - bw2 / 2, H / 2 + 120 + i * 26, bw2, 12, 6)
                    c.fill()
            blend_full(frame, cv.array(), 1.0)
            if av is not None:
                blend_full(frame, av, 1.0)
        return frame


# ---------------------------------------------------------------- sound design (§8)
def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(d, 1e-4))


def noise(n, seed=0):
    return np.random.default_rng(seed).standard_normal(n)


def lowpass(x, fc):
    a = math.exp(-2 * math.pi * fc / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i in range(0, len(x), 1):
        acc = (1 - a) * x[i] + a * acc
        y[i] = acc
    return y


def sweep_noise(dur, f0, f1, seed=0):
    """Band-ish noise sweep: noise through a moving one-pole lowpass minus a slower one."""
    n = int(dur * SR)
    x = noise(n, seed)
    fc = np.geomspace(f0, f1, n)
    a = np.exp(-2 * np.pi * fc / SR)
    y = np.empty(n)
    acc = 0.0
    for i in range(n):
        acc = (1 - a[i]) * x[i] + a[i] * acc
        y[i] = acc
    return y - lowpass(y, max(60, min(f0, f1) / 4))


@functools.lru_cache(maxsize=64)
def sfx(name):
    t = lambda d: np.arange(int(d * SR)) / SR
    if name == "boom":
        tt = t(1.4)
        f = 34 + 46 * np.exp(-tt * 6)
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(tt), .004, .45) * 1.0
        y += lowpass(noise(len(tt), 3), 400) * env(len(tt), .002, .12) * 2.0
    elif name == "ding":
        tt = t(.9)
        y = (np.sin(2 * np.pi * 1318.5 * tt) * .6 + np.sin(2 * np.pi * 1975.5 * tt) * .25 + np.sin(2 * np.pi * 2637 * tt) * .1) * env(len(tt), .002, .22)
    elif name == "ding2":
        tt = t(1.0)
        y = (np.sin(2 * np.pi * 1046.5 * tt) * .5 + np.sin(2 * np.pi * 1568 * tt) * .35) * env(len(tt), .002, .3)
    elif name == "sent":
        y = sweep_noise(.28, 500, 5000, 4) * env(int(.28 * SR), .08, .12) * 3
    elif name == "tick":
        n = int(.07 * SR)
        y = noise(n, 5) * env(n, .0005, .008) * .9 + np.sin(2 * np.pi * 2400 * np.arange(n) / SR) * env(n, .0005, .012) * .4
    elif name == "zip":
        y = sweep_noise(.2, 1200, 7000, 6) * env(int(.2 * SR), .01, .06) * 3
    elif name in ("swell_up", "swell_down"):
        tt = t(.9)
        f0, f1 = (180, 360) if name == "swell_up" else (360, 180)
        f = np.geomspace(f0, f1, len(tt))
        y = np.sin(2 * np.pi * np.cumsum(f) / SR) * .35 * np.sin(np.pi * tt / .9) ** 2
        y += sweep_noise(.9, 300, 2000, 7) * .6 * np.sin(np.pi * tt / .9) ** 2
    elif name == "lock":
        n = int(.5 * SR)
        tt = np.arange(n) / SR
        y = noise(n, 8) * env(n, .0003, .006) * 1.2
        y[int(.06 * SR):] += noise(n - int(.06 * SR), 9) * env(n - int(.06 * SR), .0003, .008) * 1.0
        y += (np.sin(2 * np.pi * 880 * tt) * .25 + np.sin(2 * np.pi * 2217 * tt) * .12) * env(n, .001, .12)
    elif name == "outro_swell":
        tt = t(1.0)
        y = sweep_noise(1.0, 200, 1500, 10) * .5 * np.sin(np.pi * tt) ** 2 + np.sin(2 * np.pi * 220 * tt) * .12 * np.sin(np.pi * tt) ** 2
    elif name == "click":
        n = int(.05 * SR)
        y = noise(n, 11) * env(n, .0003, .004) + np.sin(2 * np.pi * 1800 * np.arange(n) / SR) * env(n, .0003, .01) * .5
    elif name == "swoop":
        y = sweep_noise(.35, 300, 3000, 12) * env(int(.35 * SR), .12, .1) * 2.5
    elif name == "whoosh":
        tt = t(.6)
        y = sweep_noise(.6, 150, 4000, 13) * np.sin(np.pi * tt / .6) ** 2 * 2.5
    elif name == "flap":                                   # 23 Dec 2026: a split-flap rattle (about 14 flaps)
        n = int(.6 * SR)
        y = np.zeros(n)
        rng = np.random.default_rng(21)
        for k in range(14):
            i0 = int((k * .04 + rng.uniform(0, .012)) * SR)
            m = int(.018 * SR)
            y[i0:i0 + m] += noise(m, 30 + k) * env(m, .0003, .003) * (1 - k / 18)
        y = lowpass(y, 6000)
    elif name == "chime":
        tt = t(1.8)
        y = sum(np.sin(2 * np.pi * f * tt) * g * env(len(tt), .002, d) for f, g, d in
                ((1046.5, .4, .7), (1318.5, .3, .6), (1568, .25, .5), (2093, .12, .35)))
    else:
        raise KeyError(name)
    y = np.asarray(y, np.float64)
    return (y / (np.max(np.abs(y)) + 1e-9) * .8).astype(np.float32)


def write_wav(path, x):
    import wave
    x = np.clip(x, -1, 1)
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


def read_wav_mono(path):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.float32)


# ---------------------------------------------------------------- render (§2, §10, §11)
def render(script, out_dir=None, stills=None, only_stills=False):
    slug = script["slug"]
    work = pathlib.Path(out_dir or REPO / "build" / "out" / slug)
    work.mkdir(parents=True, exist_ok=True)
    beats = [dict(b) for b in script["beats"]]
    global CAPTION_Y
    CAPTION_Y = script.get("caption_y")
    # Studio standard v4 §17 (Pietro, 18 Dec): ONE short ask, integrated, then end. No follow card, no second ask.
    # An episode may set its own share_line (the default fits every interview topic).
    share = script.get("share_line", BRAND.get("share_line", "Send this to a friend with a superday coming up."))
    beats[-1]["show"] = beats[-1]["show"].rstrip() + " " + share
    for b in beats:
        b["say"] = speak(b["show"])[0]                                   # the say line is the show line, spoken
    voice_name = BRAND["narrator"]["name"]
    voice = narrate(beats, work, voice_name)
    starts, times = word_times(voice, [min(.8, float(b.get("pause_before", 0))) for b in beats])
    ends = [starts[i + 1] for i in range(len(starts) - 1)] + [starts[-1] + voice[-1]["dur"]]
    beat_spans = [dict(start=0.0 if i == 0 else starts[i] - .12, end=(starts[i + 1] - .12) if i + 1 < len(starts) else 1e9,
                       word_t={norm_tok(w): a for w, a, z in reversed(times[i])})
                  for i in range(len(beats))]
    # the ask: its first word starts the close; the film ends 0.7 s after the last word (handle shown, nothing else)
    n_ask = len(speak(share)[0].split())
    follow_t = times[-1][-n_ask][1]
    outro_start = follow_t
    total = ends[-1] + .7
    nframes = int(math.ceil(total * FPS))
    # scenes with continuations
    scenes, owner = [], []
    for i, b in enumerate(beats):
        sc = b["visual"]
        if scenes and scenes[-1].kind == sc["type"] and sc["type"] in ("arrows", "circles", "stake", "deadline", "board"):
            scenes[-1].continue_with(sc, beat_spans[i])
        else:
            scenes.append(SCENES[sc["type"]](sc, beat_spans[i]))
        owner.append(len(scenes) - 1)
    scene_spans = []
    for k, s in enumerate(scenes):
        idx = [i for i, o in enumerate(owner) if o == k]
        scene_spans.append((beat_spans[idx[0]]["start"], beat_spans[idx[-1]]["end"]))
    caps = Captions(beats, starts, times)
    caps.cut = 1e9                                                     # the ask is captioned like every other line
    outro = EndMark(ends[-1] - .5)
    bg = Background(script.get("series_role", "Superday in 40s"))
    series_label = f"{script['series']} #{script['episode']}"

    def frame_at(t):
        fr = bg.frame(t)
        # stage: current scene (+ the outgoing one flying past the camera)
        for k, s in enumerate(scenes):
            a0, a1 = scene_spans[k]
            if not (a0 - .01 <= t <= min(a1, total) + .45):
                continue
            cv = Canvas()
            s.draw(cv, t)
            layer = cv.array()
            ent = prog(t, a0, .45) if k > 0 else 1.0                 # §5.2 entrance 0.9 -> 1.0, blur 10 -> 0
            if getattr(s, "full", False):
                ent = 1.0                                            # v5.2: authentic picture cuts in hard
            if k == 0:
                ent = prog(t, 0, .45) if script.get("first_zoom", True) else 1.0
            ek = ease_in_out(ent)
            push = 1 + .045 * smoothstep((t - a0) / max(.1, min(a1, total) - a0))
            scale = (.9 + .1 * ek) * push
            blur = 10 * (1 - ek)
            alpha = ek
            tilt = 24 * (1 - ease_out(ent)) if s.tilt else 0
            if t > a1 and getattr(s, "full", False):                 # full-bleed: a 0.2 s dissolve under the next scene
                alpha *= 1 - prog(t, a1, .2)
            elif t > a1:                                             # exit: fly past the camera
                xk = ease_in(prog(t, a1, getattr(s, "exit_dur", .45)))   # 21 Dec: stake / filing leave fast
                scale *= 1 + .14 * xk
                blur = max(blur, 12 * xk)
                alpha *= 1 - xk
            layer = transform(layer, scale, blur, tilt)
            extra = s.extra() if hasattr(s, "extra") else None
            if extra is not None:
                extra = transform(extra, scale, blur, tilt)
                blend_full(fr, extra, alpha)
            blend_full(fr, layer, alpha)
        # series header (§9): fades in over 0.6 s at the start, out before beat 2
        hk = ease_out(prog(t, .05, .6)) * (1 - ease_in_out(prog(t, beat_spans[min(1, len(beat_spans) - 1)]["start"] - .3, .5)))
        if hk > 0:
            spr = text_sprite(series_label.upper(), "headline", 30, rgb("secondary"), 4)
            blend(fr, spr, SAFE["left"] + 10 - PAD, SAFE["top"] + 8 - PAD, hk)
            cvh = Canvas()
            cvh.color(BRAND["colors"]["series"].get(script["series"], BRAND["colors"]["accent"]) and "accent", hk)
            cvh.ctx.arc(SAFE["left"] - 4, SAFE["top"] + 27, 7, 0, 2 * math.pi)
            cvh.ctx.fill()
        caps.draw(fr, t)
        outro.apply(fr, t)
        return fr

    if stills:
        for name, ts in stills.items():
            cv2.imwrite(str(work / f"still_{name}.jpg"), frame_at(ts), [cv2.IMWRITE_JPEG_QUALITY, 92])
        if only_stills:
            return dict(work=work, starts=starts, times=times, outro_start=outro_start, total=total, scenes=scenes,
                        beat_spans=beat_spans)
    # video
    vid = work / "video.mp4"
    proc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-b:v", "12M", "-maxrate", "14M", "-bufsize", "24M",
                             "-pix_fmt", "yuv420p", str(vid)], stdin=subprocess.PIPE)
    caps.boxes = []
    for i in range(nframes):
        proc.stdin.write(frame_at(i / FPS).tobytes())
    proc.stdin.close()
    proc.wait()
    # audio
    events = [(LEAD_IN + times[0][0][1] - LEAD_IN - .1 if times[0] else 0.05, "boom", 1.0)]
    events[0] = (max(0.0, times[0][0][1] - .1), "boom", 1.0)
    for s in scenes:
        events += s.events
    events += outro.events
    audio = mix(work, voice, starts, events, total, script)
    final = work / f"{slug}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(audio), "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-shortest", str(final)], check=True)
    srt = write_srt(work / f"{slug}.srt", beats, times, total)
    report = qc(final, srt, beats, voice, caps, outro_start, script, work)
    json.dump(dict(render_version=RENDER_VERSION, slug=slug, voice=voice_name, total=total, outro_start=outro_start,
                   follow_t=follow_t, qc=report), open(work / "render.json", "w"), indent=1)
    cover = make_cover(script, work)
    ig, igrep = queue_files(script, work, final, report)
    return dict(final=final, srt=srt, qc=report, work=work, cover=cover, ig_file=ig, ig_report=igrep)


# ---------------------------------------------------------------- cover (§9) and the queue's files
def make_cover(script, work):
    """The designed cover: living background, series kicker, the hook in large type with its *emphasis* words in
    teal italic, the equals motif and the handle. Everything sits inside the 3:4 profile-grid tile (y 240 to 1680)."""
    img = Background(script.get("series_role", "Superday in 40s")).frame(4.0)
    title = script.get("cover_title") or script["beats"][0]["show"]
    toks = title.split()
    size = 112
    while True:
        lines, cur, wcur = [], [], 0
        for t in toks:
            emph = t.startswith("*") or t.endswith("*")
            role = "emphasis" if emph else "display"
            word = strip_show(t)
            ww = font(role, size).getlength(word + " ")
            if cur and wcur + ww > 840:
                lines.append(cur)
                cur, wcur = [], 0
            cur.append((word, role, ww))
            wcur += ww
        lines.append(cur)
        if len(lines) <= 5 or size <= 70:
            break
        size = int(size * .93)
    lh = int(size * 1.12)
    y = 900 - lh * len(lines) // 2
    for ln in lines:
        x = 540 - sum(w for _, _, w in ln) / 2
        for word, role, ww in ln:
            spr = text_sprite(word, role, size, rgb("emphasis" if role == "emphasis" else "text"))
            blend(img, spr, int(x) - PAD, y - PAD)
            x += ww
        y += lh
    kick = text_sprite(f"{script['series']} #{script['episode']}".upper(), "headline", 36, rgb("secondary"), 6)
    blend(img, kick, 540 - kick.shape[1] // 2, 900 - lh * len(lines) // 2 - 120)
    for dy in (0, 26):                                            # the equals motif under the title
        cv2.rectangle(img, (500, y + 60 + dy), (580, y + 72 + dy), bgr("accent"), -1, cv2.LINE_AA)
    hnd = text_sprite(BRAND["handle"], "headline", 32, rgb("secondary"))
    blend(img, hnd, 540 - hnd.shape[1] // 2, 1560 - PAD)
    out = work / "cover.jpg"
    cv2.imwrite(str(out), img, [cv2.IMWRITE_JPEG_QUALITY, 92])
    return out


def queue_files(script, work, final, report):
    """Writes <slug>-youtube.mp4 and its report: the Instagram file and the YouTube Short (the engine's own mix carries
    the library track), in the form build/reel_queue.py checks."""
    import shutil
    slug = script["slug"]
    mp4 = work / f"{slug}-youtube.mp4"
    shutil.copyfile(final, mp4)
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(mp4), "-f", "f32le", "-ac", "2", "-"],
                                     capture_output=True, check=True).stdout, np.float32)
    music = script.get("music") or {}
    tp = float(re.search(r"TP ([-\d.]+)", report["loudness"]["detail"]).group(1))
    vo = -16.0
    mb = measure_i(work / "music_norm.wav") - 16 if (work / "music_norm.wav").exists() else -70.0
    rep = dict(source="kinetic", render_version=RENDER_VERSION, qc_pass=report["pass"],
               wer_music_vs_script=0 if report["words_match"]["ok"] else 1, clipped_samples=int((np.abs(x) >= .999).sum()),
               true_peak=tp, voice_over_music_db=round(vo - mb, 1), credit=music.get("credit"), track=music.get("id"))
    json.dump(rep, open(work / f"{slug}-youtube.json", "w"), indent=1)
    return mp4, rep


def measure_i(path):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    return float(json.loads(p[p.rindex("{"):p.rindex("}") + 1])["input_i"])


def mix(work, voice, starts, events, total, script):
    n = int((total + .5) * SR)
    v = np.zeros(n, np.float32)
    for m, s in zip(voice, starts):
        x = read_wav_mono(m["wav"])
        i = int(s * SR)
        v[i:i + len(x)] += x[:max(0, n - i)]
    fx = np.zeros(n, np.float32)
    for t, name, g in events:
        x = sfx(name) * g
        i = int(max(0, t) * SR)
        fx[i:i + len(x)] += x[:max(0, n - i)]
    # SFX sit under the voice: while the narrator speaks, the bus drops another 6 dB, so no sound
    # (the outro tap lands on "Follow") can cover a word
    win = int(.05 * SR)
    env = np.sqrt(np.convolve(v * v, np.ones(win, np.float32) / win, mode="same"))
    speaking = np.convolve((env > .01).astype(np.float32), np.ones(int(.15 * SR), np.float32) / int(.15 * SR), mode="same")
    fx *= 1 - .5 * np.clip(speaking, 0, 1)
    write_wav(work / "voice.wav", v)
    write_wav(work / "sfx.wav", fx * .5)                         # SFX bus about -6 dB
    music = script.get("music")
    out = work / "mix.wav"
    # one fixed gain for the whole narration (never a dynamic normaliser: its look-ahead pulled the last words down
    # when the loud outro sounds followed them)
    vf = "volume=%.2fdB" % (-16 - measure_i(work / "voice.wav"))
    if music and pathlib.Path(music["file"]).exists():
        mus = work / "music_norm.wav"
        start = music.get("start", 0)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(start), "-i", music["file"], "-t", str(total + .5),
                        "-af", "dynaudnorm,loudnorm=I=-12:TP=-2,afade=t=in:d=0.6,afade=t=out:st=%.2f:d=1.2" % (total - .9),
                        "-ar", str(SR), "-ac", "2", str(mus)], check=True)
        # music bed -12 dB under the voice, sidechain-ducked by the narration (§8.1)
        fc = ("[0:a]%s,asplit=2[vo][sc];[1:a]volume=-16dB[mb];[mb][sc]sidechaincompress=threshold=0.06:ratio=2.5:"
              "attack=30:release=400[duck];[vo][duck][2:a]amix=inputs=3:normalize=0:duration=longest[m]" % vf)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(work / "voice.wav"), "-i", str(mus), "-i", str(work / "sfx.wav"),
                        "-filter_complex", fc, "-map", "[m]", "-ar", str(SR), str(out)], check=True)
    else:
        fc = "[0:a]%s[vo];[vo][1:a]amix=inputs=2:normalize=0:duration=longest[m]" % vf
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(work / "voice.wav"), "-i", str(work / "sfx.wav"),
                        "-filter_complex", fc, "-map", "[m]", "-ar", str(SR), str(out)], check=True)
    # two-pass loudnorm to -14 LUFS, TP -1, LRA 7 (§2)
    # 22 Dec 2026: limit 0.84 -> 0.78, attack 2 -> 1 ms (a sharp tear sound overshot to -0.1 dBTP after AAC)
    p1 = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(out), "-af", "loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json",
                         "-f", "null", "-"], capture_output=True, text=True).stderr
    j = json.loads(p1[p1.rindex("{"):p1.rindex("}") + 1])
    final = work / "mix_norm.wav"
    # second pass: one fixed gain to -14 LUFS plus a true-peak limiter (loudnorm silently turns dynamic when the
    # range is wide, which faded the end of the voice)
    gain = -14 - float(j["input_i"])
    af = "volume=%.2fdB,alimiter=limit=0.78:attack=1:release=60:level=false" % gain
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-af", af, "-ar", str(SR), str(final)], check=True)
    return final


def write_srt(path, beats, times, outro_start):
    def ts(x):
        ms = int(round(x * 1000))
        return "%02d:%02d:%02d,%03d" % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, ms % 1000)
    cues, n = [], 1
    for bi, wts in enumerate(times):
        show = [strip_show(s) for s in beats[bi]["show"].split()]
        _, counts = speak(beats[bi]["show"])
        wt, k = [], 0
        for c in counts:
            wt.append((wts[k][1], wts[k + c - 1][2]))
            k += c
        for k in range(0, len(wt), 6):                                # at most 6 words per cue
            chunk = list(range(k, min(k + 6, len(wt))))
            a, z = wt[chunk[0]][0], wt[chunk[-1]][1] + .15
            if a >= outro_start:
                break
            cues.append(f"{n}\n{ts(a)} --> {ts(min(z, outro_start + 3.4))}\n{' '.join(show[i] for i in chunk)}\n")
            n += 1
    pathlib.Path(path).write_text("\n".join(cues))
    return pathlib.Path(path)


def qc(final, srt, beats, voice, caps, outro_start, script, work):
    res = {}
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(final)],
                                   capture_output=True, text=True).stdout)
    vs = [s for s in pr["streams"] if s["codec_type"] == "video"][0]
    au = [s for s in pr["streams"] if s["codec_type"] == "audio"][0]
    fr = eval(vs["r_frame_rate"])
    res["specs"] = dict(ok=vs["width"] == W and vs["height"] == H and abs(fr - FPS) < .01 and vs["codec_name"] == "h264"
                        and au["codec_name"] == "aac" and int(au["sample_rate"]) == SR and au["channels"] == 2,
                        detail=f'{vs["width"]}x{vs["height"]} {fr:.2f}fps {vs["codec_name"]} / {au["codec_name"]} {au["sample_rate"]} {au["channels"]}ch')
    size_mb = int(pr["format"]["size"]) / 1e6
    dur = float(pr["format"]["duration"])
    kbps = int(pr["format"]["bit_rate"]) / 1000
    res["bitrate"] = dict(ok=1500 < kbps < 25000 and size_mb < 100, detail=f"{kbps:.0f} kb/s, {size_mb:.1f} MB, {dur:.1f} s")
    p = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(final), "-af", "loudnorm=I=-14:TP=-1:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    j = json.loads(p[p.rindex("{"):p.rindex("}") + 1])
    I, TP = float(j["input_i"]), float(j["input_tp"])
    res["loudness"] = dict(ok=abs(I + 14) <= 1 and TP <= -1.0, detail=f"{I:.1f} LUFS, TP {TP:.1f} dBTP")
    s = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(work / "voice.wav"), "-af", "silencedetect=noise=-45dB:d=1.2", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    gaps = [(float(a), float(b)) for a, b in re.findall(r"silence_start: ([\d.]+).*?silence_end: ([\d.]+)", s, re.S)]
    gaps = [g for g in gaps if g[0] < outro_start - .1 and g[1] < outro_start]
    res["silence"] = dict(ok=not gaps, detail=f"{len(gaps)} gaps over 1.2 s before the outro" + (f": {gaps}" if gaps else ""))
    x0, y0, x1, y1 = SAFE_BOX
    bad = [b for b in caps.boxes if (b[1] < x0 - 1 or b[2] < y0 - 1 or b[3] > x1 + 1 or b[4] > y1 + 1)]
    res["safe_zone"] = dict(ok=not bad, detail=f"{len(caps.boxes)} word boxes checked, {len(bad)} outside" + (f" e.g. {bad[0]}" if bad else ""))
    # 21 Dec 2026: a cue may start with a digit ("8%."): skip only index lines and timing lines
    srt_words = [w for line in srt.read_text().splitlines() if line and not line.strip().isdigit() and "-->" not in line
                 for w in line.split()]
    show_words = [strip_show(w) for b in beats for w in b["show"].split()][:len(srt_words)]   # cues stop at the outro
    res["captions_file"] = dict(ok=srt_words == show_words, detail=f"{len(srt_words)} words in the .srt, {len(show_words)} spoken")
    from voice_check import wer
    heard = " ".join(m.get("heard", "") for m in voice)
    said = " ".join(b["say"] for b in beats)
    w = float(wer(said, heard))
    def _plain(txt):   # the recogniser writes spoken numbers as digits ("seven fifty" -> "752"): compare the words only
        out = []
        for t in re.findall(r"[A-Za-z$%0-9.,'-]+", txt.lower().replace("$", " $")):
            t = t.strip(".,")
            if not t or re.search(r"\d", t) or t.split("-")[0] in NUMWORDS or t in ("and", "point"):
                continue
            out.append(t)
        return " ".join(out)
    wn = float(wer(_plain(said), _plain(heard)))
    res["words_match"] = dict(ok=wn <= .02, detail=f"on-screen = spoken by construction; recogniser WER {wn:.3f} on words, {w:.3f} with number formatting")
    used = {m.get("voice") for m in voice}
    res["voice"] = dict(ok=used == {BRAND["narrator"]["name"]}, detail=f"{used} (locked: {BRAND['narrator']['name']})")
    last = HERE / "last_track.json"
    rec = json.load(open(last)) if last.exists() else {}
    base = lambda x: re.sub(r"-short$", "", x or "")
    while rec and base(rec.get("slug")) == base(script["slug"]):   # a re-render or another edit of the same video
        rec = rec.get("before") or {}                                # (23 Dec: the shorter edit): the video before
    prev = rec.get("id")
    cur = (script.get("music") or {}).get("id")
    res["music"] = dict(ok=bool(cur) and cur != prev, detail=f"{cur} (previous video: {prev})")
    if cur:
        json.dump(dict(id=cur, slug=script["slug"], before=rec or None), open(last, "w"))
    # the closing "Follow for more" must stay as loud as the rest of the narration (it once faded under the outro)
    def lvl(f, a, b):
        x = subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.3f" % a, "-t", "%.3f" % (b - a), "-i", str(f), "-ac", "1",
                            "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
        x = np.frombuffer(x, np.float32)
        return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
    ft = outro_start
    v = read_wav_mono(work / "voice.wav")
    loud = np.nonzero(np.abs(v) > .02)[0]
    vend = max(ft + .5, loud[-1] / SR) if len(loud) else ft + 1.0     # to the narrator's last sound
    rest = lvl(final, .3, outro_start - .3) - lvl(work / "voice.wav", .3, outro_start - .3)
    tail = lvl(final, ft, vend) - lvl(work / "voice.wav", ft, vend)
    res["voice_tail"] = dict(ok=bool(tail >= rest - 3), detail=f'closing ask gain {tail - rest:+.1f} dB against the rest of the narration')
    res["pass"] = all(v["ok"] for k, v in res.items() if isinstance(v, dict))
    return res


# ---------------------------------------------------------------- one command line for every episode
def track_music(tid, start=None):
    """A library track as the script's music: file, start (calm_start by default) and the credit line."""
    import music_library as ML
    t = next(x for x in ML.load()["tracks"] if x["id"] == tid)
    if not ML.mixable(t, "instagram") or not ML.mixable(t, "youtube"):
        raise SystemExit(f"{tid} is not licensed for Instagram and YouTube")
    f = HERE.parent / "music_library" / "audio" / t["file"]
    if not f.exists():
        raise SystemExit(f"LOAD THE TRACK FIRST: {t['file']} (ib-music-access skill, IB Music Library artifact)")
    if start is None:
        mm, ss = t.get("calm_start", "0:00").split(":")
        start = int(mm) * 60 + int(ss)
    credit = re.search(r'"(Music: [^"]+)"', t.get("note", ""))
    return dict(file=str(f), id=tid, start=float(start), credit=credit.group(1) if credit else f"Music: {t['title']} by {t['artist']} (Pixabay)")


def cli(script, check=None):
    """python3 build/kinetic/<episode>.py [--stills '{"name": t}'] [--only-stills] [--track <id> [--start s] | --mood <mood>]
    Without --track the library picks by mood, never the previous video's track."""
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills")
    ap.add_argument("--only-stills", action="store_true")
    ap.add_argument("--track")
    ap.add_argument("--start", type=float)
    ap.add_argument("--mood", default="curious")
    a = ap.parse_args()
    if check:
        check()
    if a.track:
        script["music"] = track_music(a.track, a.start)
    elif not a.only_stills:
        import music_library as ML
        last = HERE / "last_track.json"
        prev = json.load(open(last)).get("id") if last.exists() else None
        # 17 Dec 2026: last_track.json is not in the repo (each run is a fresh clone), so the previous video's track
        # also comes from library.json `used` (the last short that is not this slug)
        shorts = [u for u in ML.load()["used"] if u.get("kind") == "short" and u.get("slug") != script["slug"]]
        prev = prev or (shorts[-1]["id"] if shorts else None)
        pick = ML.pick(a.mood, "short", script["slug"], record=False)
        ids = [pick["id"]] + pick.get("others", [])
        tid = next(i for i in ids if i != prev)
        script["music"] = track_music(tid)
    if not a.only_stills and not (HERE / "last_track.json").exists():
        shorts = [u for u in __import__("music_library").load()["used"] if u.get("kind") == "short"
                  and u.get("slug") != script["slug"]]
        if shorts:                                   # seed the music QC's "previous video" from the library
            json.dump(dict(id=shorts[-1]["id"], slug=shorts[-1]["slug"]), open(HERE / "last_track.json", "w"))
    r = render(script, stills=json.loads(a.stills) if a.stills else None, only_stills=a.only_stills)
    if not a.only_stills and r["qc"].get("pass") and script.get("music"):
        import datetime, music_library as ML          # 17 Dec 2026: record every passed render's track (kind short)
        lib = ML.load()
        lib["used"] = [u for u in lib["used"] if u.get("slug") != script["slug"]] + [dict(
            date=str(datetime.date.today()), slug=script["slug"], kind="short", id=script["music"]["id"],
            mood=a.mood if not a.track else "track")]
        ML.save(lib)
    print(json.dumps({k: (str(v) if isinstance(v, pathlib.Path) else v) for k, v in r.items()}, indent=1, default=str))
    return r
