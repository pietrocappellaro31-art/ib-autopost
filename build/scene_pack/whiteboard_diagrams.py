"""
Scene pack SP3 (13 Dec 2026): whiteboard diagrams drawn on by a hand with a marker.

Four diagrams every IB interview leans on, drawn stroke by stroke on a whiteboard while a hand holding the marker
follows the ink: the EV bridge (equity value to enterprise value), the three statements and their links (with a dot
that keeps running along each link), a DCF waterfall (present value of each year and of the terminal value, stacked
to EV, each year's undiscounted cash flow shown as a dashed ghost the bar falls short of), and LBO returns bars
(entry equity, the three sources of value, exit equity, then the multiple and IRR). The bridges run DOWN the board,
one row per step, so they read in a vertical Reel; reel_film.waterfall is the column version.

Everything is drawn with a Pen, which records every stroke: the diagram's SVG (paths drawn on with stroke-dashoffset,
text inked letter by letter with cine's data-type, scribbled marker fills), the hand's path (the tip sits on the end
of the ink at every moment, worked from the stroke lengths; the test checks it), the colour of the marker in the hand,
and a "marker" sound for each stroke. Every number on a board is worked in this file from its inputs (dcf_numbers,
lbo_numbers, the bridge's running level) and checked by the test against separate formulas; boards say
"Illustrative numbers". No real company, figure or brand.

Same drawing style as build/reel_film.py and build/cine.py: flat fills, ink outlines, depth layers that never blur.

Use in a film shot (vertical Reel, build/reel_film.py):

    import sys; sys.path.insert(0, "build/scene_pack")
    import whiteboard_diagrams as WB
    from reel_film import shot

    layers, anc = WB.room()                                  # {name: (z, svg)}, anchors (content box, surface)
    pen = WB.Pen("ev")
    ev = WB.ev_bridge(pen, anc["content"], at=[1.0, 2.4, 3.6, 4.8, 6.0])   # row times from the narration (at_word)
    sh = shot(8.0, WB.stack(layers, [ev["svg"]], pen), [], WB.cam("board", 8.0))
    fx = pen.events() + ev["events"]                          # marker scratches and the hit on the total

Diagrams take a box (x, y, w, h on any layer) and lay themselves out inside it, so they also work on another set's
screen, e.g. reel_film.deal_room's anchors["screen"] (pass no hand: WB.stack(..., pen=None), or draw them straight
into that set's board layer). Each returns dict(svg, end, events, info, rects): info holds every number shown, rects
the regions worth a close camera ("answer": the total row; "note"), end the time the drawing finishes.

    ev_bridge(pen, box, at=None, t0=0.0, step=1.4, items=EV_ITEMS)        equity value, + debt, + minorities, - cash
    three_statements(pen, box, at=None, t0=0.0, live_until=None)          5 links, a dot running along each
    dcf_waterfall(pen, box, at=None, t0=0.0, fcf=..., wacc=.10, g=.02)    PV by year, PV of TV, = EV; TV share noted
    lbo_returns(pen, box, at=None, t0=0.0, **deal)                         equity in, growth, multiple, paydown, out
    bridge(pen, box, rows, at, ...)                                         any bridge, rows top to bottom

Cameras: cam("board", d) frames the content box inside Instagram's safe area with a slow push; cam("detail", d,
rect=info["rects"]["answer"]) pushes in on one region; cam("wide", d) starts on the room and pushes in to the board.
frame(rect) gives the camera for any rect on any layer. Sound: pen.events() gives ("marker", t, gain, pan,
{"sec": ...}) for reel_film.sound / sfx.foley_track; the bridges add a "hit" when the total lands.

    python3 build/scene_pack/whiteboard_diagrams.py            writes previews/whiteboard_diagrams.png
"""

import html as _html
import math
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

import cine as C                                                        # noqa: E402
from reel_film import lay, shot, _r, INK, RED, TEAL, MUSTARD            # noqa: E402

BOARD_Z = .5
SURFACE = (600, -90, 760, 960)            # the white surface (world units on the board layer)
CONTENT = (700, 40, 560, 700)             # where diagrams go in the board shot
SAFE_AREA = (60, 220, 930, 1390)          # screen x0, y0, x1, y1 a diagram stays inside (buttons right, captions below)
MARKERS = dict(ink="#1E2230", blue="#1F4FA3", green="#23804A", red="#C8372D", orange="#C47A10")
GHOST = "#8E96A3"
REST = (CONTENT[0] + CONTENT[2] + 700, CONTENT[1] + CONTENT[3] + 1000)   # the hand off frame, in every board camera
HAND_LOOK = "modern_navy"

# Advance widths (per 1000 em) of the film fonts, read from build/fonts/sans600.woff2 and serif700.woff2 with
# fontTools on 13 Dec 2026, so layout is exact without fontTools at run time.
_CHARS = (' !"#$%&\'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~'
          '−×')
_ADV = {
    "Sans": [236, 309, 471, 656, 600, 960, 713, 260, 337, 337, 556, 600, 299, 402, 299, 437, 600, 600, 600, 600, 600,
             600, 600, 600, 600, 600, 319, 319, 600, 600, 600, 493, 899, 672, 663, 642, 689, 600, 577, 712, 719, 423,
             545, 678, 521, 817, 719, 712, 641, 712, 664, 611, 580, 689, 638, 949, 655, 632, 599, 329, 437, 329, 600,
             559, 600, 559, 600, 513, 600, 558, 350, 545, 588, 275, 275, 562, 294, 888, 588, 563, 600, 600, 393, 499,
             374, 588, 524, 819, 544, 524, 502, 363, 376, 363, 600, 600, 600],
    "Serif": [218, 343, 471, 566, 562, 970, 751, 235, 409, 409, 459, 563, 312, 352, 312, 390, 569, 569, 569, 569, 569,
              569, 569, 569, 569, 569, 312, 312, 563, 563, 563, 448, 905, 712, 686, 664, 751, 630, 608, 727, 803, 400,
              409, 744, 614, 925, 746, 746, 655, 746, 728, 578, 671, 756, 703, 1037, 685, 667, 599, 380, 390, 380, 563,
              543, 400, 570, 643, 535, 634, 547, 381, 591, 660, 344, 325, 640, 346, 969, 662, 602, 644, 626, 497, 487,
              379, 654, 584, 866, 603, 598, 506, 371, 315, 371, 563, 563, 563],
}
_W = {fam: dict(zip(_CHARS, adv)) for fam, adv in _ADV.items()}
MINUS = "−"


def textw(text, size, family="Sans"):
    """Width of text in world units at font-size `size` (the film fonts' own advance widths)."""
    tab = _W[family]
    return sum(tab.get(ch, 600) for ch in text) * size / 1000


def fit(text, size, maxw, family="Sans", floor=12.0):
    """The largest font size up to `size` at which text is at most maxw wide."""
    return max(floor, min(size, size * maxw / max(textw(text, size, family), 1e-6)))


def _pathd(pts):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def _len(pts):
    return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:]))


def _col(c):
    return MARKERS.get(c, c)


# ------------------------------------------------------------------------------------------------ the pen

class Pen:
    """A marker that records what it draws. Every method returns SVG and logs a move (t0, t1, timed points, colour),
    so hand_svg() can put the hand's tip on the end of the ink and events() can lay a marker sound on each stroke.
    Moves must not overlap in time (one hand). uid keeps element ids unique between pens."""

    def __init__(self, uid="p", rest=None):
        self.uid, self.n, self.moves = uid, 0, []
        self.rest = rest

    def _id(self):
        self.n += 1
        return f"wbid-{self.uid}{self.n}"

    def _log(self, t0, t1, pts_t, color):
        self.moves.append(dict(t0=pts_t[0][0], t1=pts_t[-1][0], pts=pts_t, color=color))      # exact: the hand keys use them

    def stroke(self, pts, t0, t1, color="ink", width=5.0, op=1.0, log=True):
        """A marker line through pts, inked from the first point to the last between t0 and t1 at an even speed
        (linear dash, so the tip is exactly on each vertex at its time; curves are passed as fine polylines)."""
        L = max(_len(pts), 1e-6)
        timed, acc = [(t0, *pts[0])], 0.0
        for a, b in zip(pts, pts[1:]):
            acc += math.hypot(b[0] - a[0], b[1] - a[1])
            timed.append((t0 + (t1 - t0) * acc / L, *b))
        if log:
            self._log(t0, t1, timed, color)
        anim = C.kv(dash=[[0, 0], [t0, 0], [t1, 1, "lin"]], opacity=[[0, 0], [t0, 0], [t0 + .02, op, "lin"]])
        return (f'<path d="{_pathd(pts)}" fill="none" stroke="{_col(color)}" stroke-width="{width}" '
                f'stroke-linecap="round" stroke-linejoin="round" {anim}/>')

    def write(self, text, x, y, size, t0, t1, color="ink", anchor="start", family="Sans", weight=600, tid=None):
        """Text inked letter by letter between t0 and t1 (cine data-type, linear); the tip runs along the baseline
        with a small up and down per letter. Returns svg; the text's left x and width are in self.last."""
        w = textw(text, size, family)
        xl = x - (w if anchor == "end" else w / 2 if anchor == "middle" else 0)
        n = len(text)
        tid = tid or self._id()
        timed, acc = [], 0.0
        tab = _W[family]
        for i, ch in enumerate(text):
            timed.append((t0 + (t1 - t0) * i / n, xl + acc, y - size * (.22 if i % 2 else .5)))
            acc += tab.get(ch, 600) * size / 1000
        timed.append((t1, xl + w, y - size * .3))
        self._log(t0, t1, timed, color)
        self.last = dict(x=xl, w=w, y=y, size=size)
        fam = "'Serif',serif" if family == "Serif" else "'Sans',sans-serif"
        return (f'<text id="{tid}" x="{xl:.1f}" y="{y:.1f}" font-family="{fam}" font-weight="{weight}" font-size="{size:.1f}" '
                f'fill="{_col(color)}" data-type=\'[[0,0],[{t0:.3f},0],[{t1:.3f},{n},"lin"]]\'>{_html.escape(text)}</text>')

    def scribble(self, rect, t0, t1, color="blue", rtl=False, step=11.0, width=4.0, op=.5):
        """A marker fill: a zigzag across rect (x, y, w, h), left to right (rtl: right to left)."""
        x, y, w, h = rect
        k = max(2, int(w / step))
        xs = [x + 2 + (w - 4) * i / k for i in range(k + 1)]
        pts = [(xx, y + 3 if i % 2 == 0 else y + h - 3) for i, xx in enumerate(xs)]
        if rtl:
            pts = pts[::-1]
        return self.stroke(pts, t0, t1, color, width=width, op=op)

    def ring(self, cx, cy, rx, ry, t0, t1, color="red", width=5.0, seed=0):
        """A hand-drawn loop round something: a little more than one turn, opening slightly, starting top left."""
        rng = random.Random(seed)
        pts, n = [], 40
        for i in range(n + 1):
            a = math.radians(-120 + 395 * i / n)
            k = 1 + .07 * i / n + rng.uniform(-.012, .012)
            pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a)))
        return self.stroke(pts, t0, t1, color, width=width)

    def arrow(self, pts, t0, t1, color="ink", width=5.0, head=16):
        """A line ending in an arrowhead; the head is drawn as its own quick stroke in the last 0.15 s."""
        th = max(t0 + .05, t1 - .15)
        (ax, ay), (bx, by) = pts[-2], pts[-1]
        a = math.atan2(by - ay, bx - ax)
        w1 = (bx - head * math.cos(a - .5), by - head * math.sin(a - .5))
        w2 = (bx - head * math.cos(a + .5), by - head * math.sin(a + .5))
        return self.stroke(pts, t0, th, color, width) + self.stroke([w1, (bx, by), w2], th + .001, t1, color, width)

    # ---- the hand

    def keys(self, rest=None, travel=.32, hover=14.0):
        """Translate keys for the hand's tip: drawing moves (linear, exact on the ink), quick travels between them
        (lifted a touch), and back to rest, off the drawing, whenever it is idle for long."""
        rest = rest or self.rest or REST
        moves = sorted(self.moves, key=lambda m: m["t0"])
        for a, b in zip(moves, moves[1:]):
            if b["t0"] < a["t1"] - 1e-3:
                raise ValueError(f"pen moves overlap: {a['t0']}-{a['t1']} and {b['t0']}-{b['t1']}")
        keys = [[0.0, *rest]]
        cur, cur_t, at_rest = rest, 0.0, True

        def add(t, x, y, ease):
            t = round(max(t, keys[-1][0] + .001), 4)
            keys.append([t, round(x, 2), round(y, 2), ease])

        for m in moves:
            t0, (_, sx, sy) = m["t0"], m["pts"][0]
            gap = t0 - cur_t
            if not at_rest and gap > 2 * travel + .6:                     # idle: go to rest and come back
                add(cur_t + travel, *rest, "inout")
                at_rest, cur = True, rest
            if at_rest:
                add(max(cur_t, t0 - travel * 1.4), *rest, "lin")
                add(t0, sx, sy, "out")
            elif gap > .04:                                               # a short lifted hop
                mx, my = (cur[0] + sx) / 2, (cur[1] + sy) / 2 - hover
                add(cur_t + gap / 2, mx, my, "sine")
                add(t0, sx, sy, "sine")
            else:
                add(t0, sx, sy, "lin")
            for t, x, y in m["pts"][1:]:
                add(t, x, y, "lin")
            cur, cur_t, at_rest = m["pts"][-1][1:], m["t1"], False
        if not at_rest:
            add(cur_t + travel * 1.4, *rest, "inout")
        return keys

    def tip(self, t, rest=None):
        """Where the hand's tip is at time t (cine's own key interpolation)."""
        return C._keyed_py(self.keys(rest), t)

    def hand_svg(self, look=HAND_LOOK, scale=1.0, rest=None):
        """The hand holding the marker, its tip on keys(): a shirt cuff and jacket sleeve that run off frame to the
        lower right, the marker's barrel band showing the colour in use."""
        L = C.LOOKS.get(look, C.LOOKS[HAND_LOOK])
        skin, coat, cuff = L["skin"], L["coat"], L.get("cuff", "#F7F5F2")
        moves = sorted(self.moves, key=lambda m: m["t0"])
        bands = ""
        first = moves[0]["color"] if moves else "ink"
        for name, hexc in MARKERS.items():
            on = 1 if name == first else 0
            keys = [[0, on]]
            for m in moves:
                v = 1 if m["color"] == name else 0
                if v != on:
                    keys += [[round(max(m["t0"] - .06, keys[-1][0] + .001), 3), keys[-1][1]], [round(max(m["t0"] - .02, keys[-1][0] + .002), 3), v, "lin"]]
                    on = v
            bands += (f'<g {C.kv(opacity=keys)}><path d="M-5,-15 L0,0 L5,-15 Z" fill="{hexc}"/>'
                      f'<rect x="-11" y="-152" width="22" height="34" rx="5" fill="{hexc}" stroke="{INK}" stroke-width="2.4"/></g>')
        body = (f'<rect x="-11" y="-120" width="22" height="104" rx="5" fill="#E9EAEC" stroke="{INK}" stroke-width="2.6"/>'
                f'<path d="M-7,-17 L-5,-15 L0,0 L5,-15 L7,-17 Z" fill="#D8D9DC" stroke="{INK}" stroke-width="2"/>')
        hand = (f'<path d="M-30,-120 C-44,-96 -38,-58 -14,-46 C2,-38 26,-44 34,-62 C42,-82 40,-112 30,-126 Z" fill="{skin}" '
                f'stroke="{INK}" stroke-width="3.2"/>'
                f'<path d="M-24,-60 C-30,-50 -22,-40 -10,-42" fill="none" stroke="{INK}" stroke-width="2.4"/>'
                f'<path d="M14,-50 C22,-60 22,-80 14,-92 M24,-60 C32,-72 32,-92 24,-104" fill="none" stroke="{INK}" stroke-width="2.2" opacity=".55"/>'
                f'<ellipse cx="-24" cy="-84" rx="11" ry="24" transform="rotate(14,-24,-84)" fill="{skin}" stroke="{INK}" stroke-width="2.8"/>')
        sleeve = (f'<rect x="-38" y="-170" width="78" height="40" rx="6" fill="{cuff}" stroke="{INK}" stroke-width="3"/>'
                  f'<rect x="-46" y="-1700" width="94" height="1540" rx="10" fill="{coat}" stroke="{INK}" stroke-width="3.5"/>'
                  f'<path d="M-30,-190 L-30,-1680" stroke="#FFFFFF" stroke-width="8" opacity=".07"/>')
        inner = f'<g transform="rotate(143) scale({scale})">{sleeve}{hand}{body}{bands}</g>'
        return f'<g {C.kv(translate=self.keys(rest))}>{inner}</g>'

    def events(self, gain=.32, pan=0.0):
        """Marker sounds, one per stroke (long strokes in pieces of at most 1.1 s), for sfx.foley_track."""
        out = []
        for m in sorted(self.moves, key=lambda m: m["t0"]):
            t, t1 = m["t0"], m["t1"]
            while t1 - t > .08:
                d = min(1.1, t1 - t)
                out.append(("marker", round(t, 3), gain, pan, dict(sec=round(max(.18, d), 3))))
                t += d
        return out


# ------------------------------------------------------------------------------------------------ bridges

def _fmt(v, kind, first=False):
    s = f"{abs(v):,.0f}"
    if kind == "up" and not first:
        return "+" + s
    if kind == "down":
        return MINUS + s
    return s


def bridge(pen, box, rows, at=None, t0=0.0, step=1.4, title="", note="", foot="Illustrative numbers", ring_last=True,
           note_color="red", min_label=20.0):
    """A bridge drawn DOWN the board, one row per step. rows: [(label, value, kind, ghost)], kind "total" (a bar from
    zero), "up" (adds to the running level), "down" (takes from it), "sum" (value None: the running level, worked
    here, drawn under a total rule and circled). ghost: an undiscounted value drawn as a dashed outline that the
    bar falls short of. at: each row's start time (shot s); default t0 + 1.1 + i * step (the title before).
    Per row: the label is written, the bar outlined, filled with a scribble (left to right as money comes in,
    right to left as it goes out), the value written at the bar's end; a dashed connector carries the level down.
    Returns dict(svg, end, events, info, rects)."""
    x0, y0, w, h = box
    n = len(rows)
    at = list(at) if at is not None else [t0 + (1.1 if title else 0) + i * step for i in range(n)]
    # levels, worked here
    level, spans = 0.0, []
    for label, v, kind, ghost in rows:
        if kind == "total":
            lo, hi, level = 0.0, v, v
        elif kind == "up":
            lo, hi, level = level, level + v, level + v
        elif kind == "down":
            lo, hi, level = level - v, level, level - v
        elif kind == "sum":
            v, lo, hi = level, 0.0, level
        else:
            raise ValueError(kind)
        spans.append(dict(label=label, v=v, kind=kind, lo=lo, hi=hi, level=level,
                          ghost=(lo, lo + ghost) if ghost else None, text=_fmt(v, kind, first=not spans)))
    title_h = 74 if title else 0
    foot_h = (56 if note else 0) + (34 if foot else 0)
    rh = (h - title_h - foot_h) / n
    bar_h = min(rh * .5, 60)
    size = min(30.0, rh * .34)
    vsize, ssize = size * 1.05, size * 1.3
    # label column: as wide as the widest label, at most 42% of the box (labels shrink to fit)
    lw_max = w * .42
    lsize = size
    while lsize > min_label and max(textw(s["label"], lsize) for s in spans) + 20 > lw_max:
        lsize -= 1
    lw = max(textw(s["label"], lsize) for s in spans) + 20
    bx0, bw = x0 + lw, w - lw
    # px: every bar end plus its value text must fit the box
    px = min([(bw - 14 - (26 if s["kind"] == "sum" and ring_last else 0)
               - textw(s["text"], ssize if s["kind"] == "sum" else vsize, "Serif")) / max(s["hi"], 1e-9) for s in spans]
             + [(bw - 6) / s["ghost"][1] for s in spans if s["ghost"]])
    svg, events, end = "", [], 0.0
    if title:
        tt0 = max(0.0, at[0] - 1.1)
        tt1 = max(tt0 + .3, at[0] - .35)
        ts = fit(title, min(38.0, size * 1.25), w)
        svg += pen.write(title, x0, y0 + ts, ts, tt0, tt1 - .2, "ink")
        tw = pen.last["w"]
        svg += pen.stroke([(x0, y0 + ts + 14), (x0 + tw * .55, y0 + ts + 17), (x0 + tw, y0 + ts + 13)], tt1 - .19, tt1, "ink", 4)
    if foot:
        fs = fit(foot, 19.0, w, floor=14)
        svg += (f'<text x="{x0 + w:.1f}" y="{y0 + h - 8:.1f}" font-family="\'Sans\',sans-serif" font-weight="500" font-size="{fs:.1f}" '
                f'text-anchor="end" fill="{GHOST}" {C.kv(opacity=[[0, 0], [at[0], 0], [at[0] + .3, 1]])}>'
                f'{_html.escape(foot)}</text>')
    rects, rows_out = {}, []
    for i, s in enumerate(spans):
        t = at[i]
        nxt = at[i + 1] if i + 1 < n else t + step
        dur = min(1.6, (nxt - t) * .92)
        yc = y0 + title_h + rh * (i + .5)
        by = yc - bar_h / 2
        col = dict(total="blue", up="green", down="red", sum="ink")[s["kind"]]
        fill = "blue" if s["kind"] == "sum" else col
        q = (lambda a, b, t=t, dur=dur: (t + dur * a, t + dur * b))
        if s["kind"] == "sum":                                           # the total rule, a double line
            ty = yc - rh / 2 + 6
            a0, a1 = q(0, .1)
            svg += pen.stroke([(bx0 - 8, ty), (x0 + w - 4, ty + 1)], a0, a1, "ink", 3.5)
            a0, a1 = q(.11, .2)
            svg += pen.stroke([(x0 + w - 4, ty + 8), (bx0 - 8, ty + 7)], a0, a1, "ink", 3.5)
            lab, out, scr, val = q(.21, .42), q(.43, .58), q(.59, .8), q(.81, 1)
        else:
            lab, out, scr, val = q(0, .27), q(.28, .5), q(.51, .76), q(.77, 1)
        svg += pen.write(s["label"], x0, yc + lsize * .36, lsize, *lab, "ink")
        if s["ghost"]:
            g0, g1 = s["ghost"]
            svg += (f'<rect x="{bx0 + g0 * px:.1f}" y="{by:.1f}" width="{(g1 - g0) * px:.1f}" height="{bar_h:.1f}" fill="none" '
                    f'stroke="{GHOST}" stroke-width="3" stroke-dasharray="9 7" {C.kv(opacity=[[0, 0], [lab[1], 0], [lab[1] + .2, 1]])}/>')
        xa, xb = bx0 + s["lo"] * px, bx0 + s["hi"] * px
        xb = max(xb, xa + 3)
        rtl = s["kind"] == "down"
        rect = [(xa, by), (xb, by), (xb, by + bar_h), (xa, by + bar_h), (xa, by - 1)]
        if rtl:
            rect = [(xb, by), (xb, by + bar_h), (xa, by + bar_h), (xa, by), (xb + 1, by)]
        svg += pen.stroke(rect, *out, col, 4.5)
        svg += pen.scribble((xa, by, xb - xa, bar_h), *scr, fill, rtl=rtl, op=.55)
        vs = ssize if s["kind"] == "sum" else vsize
        svg += pen.write(s["text"], xb + 12, yc + vs * .36, vs, *val, "ink" if s["kind"] in ("total", "sum") else col, family="Serif", weight=700)
        vt = pen.last
        if i + 1 < n:                                                    # the level carried down to the next row
            lx = bx0 + s["level"] * px
            ny = y0 + title_h + rh * (i + 1.5) - bar_h / 2
            svg += (f'<path d="M{lx:.1f},{by + bar_h + 3:.1f} L{lx:.1f},{ny - 3:.1f}" stroke="{INK}" stroke-width="2.5" '
                    f'stroke-dasharray="5 6" opacity=".7" {C.kv(opacity=[[0, 0], [val[1], 0], [val[1] + .2, .7]])}/>')
        rows_out.append(dict(label=s["label"], value=s["v"], text=s["text"], kind=s["kind"], lo=s["lo"], hi=s["hi"],
                             bar=(round(xa, 1), round(by, 1), round(xb - xa, 1), round(bar_h, 1)),
                             value_box=(round(vt["x"], 1), round(vt["y"] - vt["size"], 1), round(vt["w"], 1), round(vt["size"] * 1.2, 1))))
        end = val[1]
        if s["kind"] == "sum":
            events.append(("hit", round(val[1], 3), .35, 0, dict(pitch=196)))
            rects["answer"] = (x0, round(yc - rh / 2, 1), w, round(rh, 1))
            if ring_last:
                r0 = val[1] + .12
                svg += pen.ring(vt["x"] + vt["w"] / 2, vt["y"] - vt["size"] * .36, vt["w"] / 2 + 18, vt["size"] * .78,
                                r0, r0 + .6, "red", seed=i)
                end = r0 + .6
    if note:
        ns = fit(note, 26.0, w)
        ny = y0 + h - (34 if foot else 0) - 14
        svg += pen.write(note, x0, ny, ns, end + .1, end + .1 + min(1.6, .055 * len(note)), note_color)
        rects["note"] = (x0, ny - ns - 10, w, ns + 24)
        end = end + .1 + min(1.6, .055 * len(note))
    info = dict(rows=rows_out, level=level, px=px, label_size=lsize, box=box)
    return dict(svg=svg, end=round(end, 3), events=events, info=info, rects=rects)


# ------------------------------------------------------------------------------------------------ the four boards

EV_ITEMS = [("Equity value", 800, "total"), ("Debt", 300, "up"), ("Minority interest", 50, "up"), ("Cash", 150, "down")]


def ev_bridge(pen, box=CONTENT, at=None, t0=0.0, step=1.4, items=EV_ITEMS, title="Equity value to EV"):
    """Equity value, plus debt and minority interest, less cash, equals enterprise value (worked from items).
    Illustrative numbers. info["ev"] is the total."""
    rows = [(lab, v, kind, None) for lab, v, kind in items] + [("Enterprise value", None, "sum", None)]
    out = bridge(pen, box, rows, at=at, t0=t0, step=step, title=title,
                 note=f"EV = equity + debt + minorities {MINUS} cash")
    out["info"]["ev"] = out["info"]["level"]
    return out


def dcf_numbers(fcf=(100, 110, 120, 130, 140), wacc=.10, g=.02):
    """Present value of each year's free cash flow (end-year discounting), the Gordon growth terminal value at the
    end of the last year and its present value, the enterprise value and the terminal value's share of it."""
    pv = [f / (1 + wacc) ** (i + 1) for i, f in enumerate(fcf)]
    tv = fcf[-1] * (1 + g) / (wacc - g)
    pv_tv = tv / (1 + wacc) ** len(fcf)
    ev = sum(pv) + pv_tv
    return dict(fcf=list(fcf), wacc=wacc, g=g, pv=pv, tv=tv, pv_tv=pv_tv, ev=ev, tv_share=pv_tv / ev)


def dcf_waterfall(pen, box=CONTENT, at=None, t0=0.0, step=1.3, fcf=(100, 110, 120, 130, 140), wacc=.10, g=.02,
                  title="DCF: what EV is made of"):
    """Each year's PV stacked, the PV of the terminal value, = EV,
    then the terminal value's share of EV written under it. Illustrative numbers; info["dcf"] holds the working."""
    d = dcf_numbers(fcf, wacc, g)
    # no ghosts here: a year's discount (9 to 53 on these numbers) is a few px at this scale and read as a stray mark
    rows = [(f"PV year {i + 1}", p, "total" if i == 0 else "up", None) for i, p in enumerate(d["pv"])]
    rows += [("PV terminal value", d["pv_tv"], "up", None), ("Enterprise value", None, "sum", None)]
    foot = (f"Illustrative: FCF {fcf[0]:g} to {fcf[-1]:g}, WACC {wacc * 100:g}%, growth {g * 100:g}%")
    out = bridge(pen, box, rows, at=at, t0=t0, step=step, title=title, foot=foot,
                 note=f"Terminal value = {d['tv_share'] * 100:.0f}% of EV")
    out["info"]["dcf"] = d
    return out


def lbo_numbers(ebitda_in=100.0, mult_in=10.0, debt_in=600.0, ebitda_out=150.0, mult_out=11.0, debt_out=300.0, years=5):
    """Entry and exit equity, and the three sources of the gain: EBITDA growth at the entry multiple, the multiple's
    change on exit EBITDA, and the debt paid down. MOIC = exit equity / entry equity; IRR = MOIC ** (1 / years) - 1
    (no interim dividends)."""
    eq_in = ebitda_in * mult_in - debt_in
    eq_out = ebitda_out * mult_out - debt_out
    growth = (ebitda_out - ebitda_in) * mult_in
    multiple = (mult_out - mult_in) * ebitda_out
    paydown = debt_in - debt_out
    moic = eq_out / eq_in
    return dict(ebitda_in=ebitda_in, mult_in=mult_in, debt_in=debt_in, ebitda_out=ebitda_out, mult_out=mult_out,
                debt_out=debt_out, years=years, eq_in=eq_in, eq_out=eq_out, growth=growth, multiple=multiple,
                paydown=paydown, moic=moic, irr=moic ** (1 / years) - 1)


def lbo_returns(pen, box=CONTENT, at=None, t0=0.0, step=1.4, title="LBO: where the return comes from", **deal):
    """Entry equity, + EBITDA growth, + multiple expansion, + debt paydown, = exit equity, then the multiple of money
    and the IRR. Illustrative numbers; info["lbo"] holds the working."""
    d = lbo_numbers(**deal)
    kind = lambda v: "up" if v >= 0 else "down"                          # noqa: E731
    rows = [("Equity in", d["eq_in"], "total", None), ("EBITDA growth", abs(d["growth"]), kind(d["growth"]), None),
            ("Multiple expansion" if d["multiple"] >= 0 else "Multiple contraction", abs(d["multiple"]), kind(d["multiple"]), None),
            ("Debt paydown", abs(d["paydown"]), kind(d["paydown"]), None), ("Equity out", None, "sum", None)]
    foot = (f"Illustrative: {d['mult_in']:g}x on {d['ebitda_in']:g} in, {d['mult_out']:g}x on {d['ebitda_out']:g} out, "
            f"debt {d['debt_in']:g} to {d['debt_out']:g}")
    out = bridge(pen, box, rows, at=at, t0=t0, step=step, title=title, foot=foot,
                 note=f"{d['moic']:.1f}x money, {d['irr'] * 100:.1f}% IRR over {d['years']:g} years")
    out["info"]["lbo"] = d
    return out


STATEMENTS = [("IS", "Income statement", ["Revenue", "D&A", "Net income"]),
              ("CFS", "Cash flow statement", ["Net income", "+ D&A", f"{MINUS} Capex", "Ending cash"]),
              ("BS", "Balance sheet", ["Cash", "PP&E", "Retained earnings"])]
# (from statement, item), (to statement, item), side, lane (0 inner, 1 outer), colour. Lanes chosen so no two
# links cross: worked in the test (test_links_do_not_cross).
LINKS = [(("IS", "Net income"), ("CFS", "Net income"), "right", 0, "blue"),
         (("IS", "D&A"), ("CFS", "+ D&A"), "right", 1, "green"),
         (("CFS", f"{MINUS} Capex"), ("BS", "PP&E"), "left", 0, "red"),
         (("CFS", "Ending cash"), ("BS", "Cash"), "right", 0, "orange"),
         (("IS", "Net income"), ("BS", "Retained earnings"), "left", 1, "blue")]


def _bez(p0, p1, p2, p3, n=26):
    out = []
    for i in range(n + 1):
        u = i / n
        a, b, c, d = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def statements_layout(box=CONTENT, title=True):
    """Where each statement's box and line item sit, and each link's path (lists of points)."""
    x0, y0, w, h = box
    margin, head, item, gap = 52, 50, 38, 44
    title_h = 66 if title else 0
    total = sum(head + item * len(it) + 16 for _, _, it in STATEMENTS) + gap * 2
    k = min(1.0, (h - title_h) / total)
    head, item, gap = head * k, item * k, gap * k
    bx, bw = x0 + margin, w - 2 * margin
    y = y0 + title_h
    boxes, items = {}, {}
    for key, name, its in STATEMENTS:
        bh = head + item * len(its) + 16 * k
        boxes[key] = (bx, y, bw, bh)
        for j, it in enumerate(its):
            items[(key, it)] = y + head + item * (j + .5) + 4 * k
        y += bh + gap
    lanes = {0: 20, 1: margin - 10}           # how far each lane's curve reaches out (a cubic peaks at .75 of its handles)
    paths = []
    for (fa, ia), (fb, ib), side, lane, _ in LINKS:
        ya, yb = items[(fa, ia)], items[(fb, ib)]
        ex = bx + bw if side == "right" else bx
        sgn = 1 if side == "right" else -1
        o = lanes[lane] * sgn
        paths.append(_bez((ex + 2 * sgn, ya), (ex + o / .75, ya), (ex + o / .75, yb), (ex + 3 * sgn, yb)))
    return dict(boxes=boxes, items=items, paths=paths, item_size=min(26.0, 26 * k + 2), head_size=min(28.0, 28 * k + 2),
                head=head, title_h=title_h)


def _dot_keys(pts, t_start, t_end, period=1.5):
    """A dot running along pts from start to end, again and again, from t_start to t_end."""
    L = _len(pts)
    keys, op = [[0, *pts[0]]], [[0, 0], [t_start, 0]]
    t = t_start
    while t + period <= t_end + 1e-6:
        acc = 0.0
        keys.append([round(t + .001, 3), *pts[0], "lin"])
        for a, b in zip(pts, pts[1:]):
            acc += math.hypot(b[0] - a[0], b[1] - a[1])
            keys.append([round(t + period * .8 * acc / L, 3), round(b[0], 1), round(b[1], 1), "lin"])
        op += [[round(t + .001, 3), 0], [round(t + .1, 3), 1, "lin"], [round(t + period * .72, 3), 1], [round(t + period * .8, 3), 0, "lin"]]
        t += period
    return keys, op


def three_statements(pen, box=CONTENT, at=None, t0=0.0, live_until=None, title="How the 3 statements link"):
    """The income statement, cash flow statement and balance sheet as three boxes down the board, then five links
    drawn one by one (each item underlined at both ends, the arrow between them, a dot that keeps running along
    it): net income starts the cash flow statement, D&A is added back, capex becomes PP&E, ending cash becomes
    the balance sheet's cash, net income adds to retained earnings. at: 3 box times then 5 link times (shot s)."""
    L = statements_layout(box, bool(title))
    if at is None:
        at = [t0 + 1.0, t0 + 2.9, t0 + 5.0] + [t0 + 6.9 + 1.4 * k for k in range(len(LINKS))]
    at = list(at)
    live_until = live_until if live_until is not None else at[-1] + 8
    x0, y0, w, h = box
    svg = ""
    if title:
        ts = fit(title, 36.0, w)
        tt0 = max(0.0, at[0] - 1.0)
        svg += pen.write(title, x0, y0 + ts, ts, tt0, at[0] - .35, "ink")
        tw = pen.last["w"]
        svg += pen.stroke([(x0, y0 + ts + 13), (x0 + tw, y0 + ts + 12)], at[0] - .34, at[0] - .15, "ink", 4)
    lefts = {}
    for k, (key, name, its) in enumerate(STATEMENTS):
        t = at[k]
        nxt = at[k + 1] if k + 1 < len(at) else t + 2
        dur = min(2.0, (nxt - t) * .94)
        bx, by, bw, bh = L["boxes"][key]
        o0, o1 = t, t + dur * .3
        svg += pen.stroke([(bx, by), (bx + bw, by + 1), (bx + bw - 1, by + bh), (bx, by + bh), (bx + 1, by - 2)], o0, o1, "ink", 4.5)
        hs = L["head_size"]
        svg += pen.write(name, bx + 16, by + L["head"] * .5 + hs * .38, hs, o1 + .01, o1 + dur * .25, "blue")
        svg += pen.stroke([(bx, by + L["head"]), (bx + bw, by + L["head"])], o1 + dur * .26, o1 + dur * .32, "ink", 3)
        it0, per = o1 + dur * .33, dur * .37 / len(its)
        for j, it in enumerate(its):
            yy = L["items"][(key, it)]
            svg += pen.write(it, bx + 20, yy + L["item_size"] * .36, L["item_size"], it0 + per * j, it0 + per * (j + .9), "ink")
            lefts[(key, it)] = (pen.last["x"], pen.last["w"])
    dots = ""
    for k, ((fa, ia), (fb, ib), side, lane, col) in enumerate(LINKS):
        t = at[3 + k]
        nxt = at[4 + k] if 4 + k < len(at) else t + 1.4
        dur = min(1.4, (nxt - t) * .94)
        u0, u1 = t, t + dur * .2
        xa, wa = lefts[(fa, ia)]
        ya = L["items"][(fa, ia)] + L["item_size"] * .55
        pts = L["paths"][k]
        if side == "right":
            ul = [(xa, ya), (xa + wa, ya + 1)]
        else:
            ul = [(xa + wa, ya), (xa, ya + 1)]
        svg += pen.stroke(ul, u0, u1, col, 4)
        svg += pen.arrow(pts, u1 + .02, t + dur * .78, col, 4.5)
        xb, wb = lefts[(fb, ib)]
        yb = L["items"][(fb, ib)] + L["item_size"] * .55
        tl = [(xb, yb), (xb + wb, yb + 1)] if side == "left" else [(xb + wb, yb), (xb, yb + 1)]
        svg += pen.stroke(tl, t + dur * .8, t + dur, col, 4)
        kk, op = _dot_keys(pts, t + dur, live_until, period=1.6 + .17 * k)
        dots += f'<g {C.kv(translate=kk)}><circle r="7.5" fill="{_col(col)}" stroke="#FFFFFF" stroke-width="2.5" {C.kv(opacity=op)}/></g>'
    svg += f'<g>{dots}</g>'
    end = at[-1] + min(1.4, 1.4)
    info = dict(links=[(a, b) for a, b, *_ in LINKS], layout=L)
    return dict(svg=svg, end=round(end, 3), events=[], info=info,
                rects=dict(answer=L["boxes"]["BS"], top=L["boxes"]["IS"]))


# ------------------------------------------------------------------------------------------------ the room

def room(seed=5, clock=(10, 10)):
    """The set: a meeting room wall with a big whiteboard. Layers, far to near: wall (z .3: painted panels, a ceiling
    light strip, a framed print of plain shapes, a clock), board (z .5: aluminium frame, white surface with a faint
    ghost of old erased work and a gloss sheen, magnets holding a sticky note, a tray with three markers and an
    eraser), floor (z .46) and furniture (z .48: a low cabinet with a plant, a chair back), just behind the board so
    the board and the hand always draw over them. Diagrams and the hand go on
    the board layer above the surface (stack()). Anchors: content (the box diagrams use in the board shot),
    surface, board_z."""
    rng = random.Random(seed)
    sx, sy, sw, sh = SURFACE
    wall = (f'<rect x="-2600" y="-1600" width="7200" height="4400" fill="#4E5A61"/>'
            + "".join(f'<path d="M{-2600 + k * 300},-1600 L{-2600 + k * 300},2800" stroke="#465259" stroke-width="6"/>' for k in range(25))
            + '<rect x="-2600" y="-520" width="7200" height="36" fill="#3F4A50"/>'
            + '<rect x="-400" y="-500" width="2700" height="14" rx="7" fill="#FFF6DE" opacity=".85"/>')
    # a framed print of plain shapes (left) and a clock (right), far enough out to show only in the wide shot
    wall += (_r(-40, 120, 300, 380, "#F2EEE6", sw=5) + _r(-10, 150, 240, 320, "#E3DCCD", sw=2)
             + f'<circle cx="110" cy="250" r="70" fill="{MUSTARD}" stroke="{INK}" stroke-width="3"/>'
             + _r(30, 340, 160, 80, TEAL, sw=3) + _r(150, 300, 60, 130, RED, sw=3))
    hh, mm = clock
    ah, am = math.radians((hh % 12 + mm / 60) * 30), math.radians(mm * 6)
    cx, cy = 972, -120                       # above the board: in the wide shot, just off the top of the board shot
    wall += (f'<circle cx="{cx}" cy="{cy}" r="58" fill="#F7F5F2" stroke="{INK}" stroke-width="6"/>'
             + "".join(f'<path d="M{cx + 45 * math.sin(math.radians(k * 30)):.1f},{cy - 45 * math.cos(math.radians(k * 30)):.1f} '
                       f'L{cx + 52 * math.sin(math.radians(k * 30)):.1f},{cy - 52 * math.cos(math.radians(k * 30)):.1f}" stroke="{INK}" stroke-width="3"/>'
                       for k in range(12))
             + f'<path d="M{cx},{cy} L{cx + 26 * math.sin(ah):.1f},{cy - 26 * math.cos(ah):.1f}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
             + f'<path d="M{cx},{cy} L{cx + 40 * math.sin(am):.1f},{cy - 40 * math.cos(am):.1f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
             + f'<g transform="translate({cx},{cy})"><g data-spin=\'[{1 / 60:.5f}]\'><path d="M0,10 L0,-46" stroke="{RED}" stroke-width="2.5"/></g></g>')
    # the board
    board = (C.defs() + '<defs><linearGradient id="wbSheen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/>'
             '<stop offset=".45" stop-color="#FFFFFF" stop-opacity=".0"/><stop offset=".5" stop-color="#FFFFFF" stop-opacity=".55"/>'
             '<stop offset=".56" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient></defs>')
    board += f'<rect x="{sx - 8}" y="{sy + 12}" width="{sw + 16}" height="{sh + 16}" rx="10" fill="#000" opacity=".22"/>'   # its shadow
    board += _r(sx - 22, sy - 22, sw + 44, sh + 44, "#C9CED6", rx=12, sw=4.5) + f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="#FBFBF8" stroke="#9AA1AD" stroke-width="2"/>'
    # the ghost of old, half-erased work: a few faint strokes and an arrow
    for _ in range(9):
        gx, gy = rng.uniform(sx + 40, sx + sw - 160), rng.uniform(sy + 30, sy + sh - 60)
        gw = rng.uniform(60, 160)
        board += f'<path d="M{gx:.0f},{gy:.0f} q{gw / 2:.0f},{rng.uniform(-14, 14):.0f} {gw:.0f},{rng.uniform(-6, 6):.0f}" stroke="#AEB4BE" stroke-width="5" fill="none" opacity=".13" stroke-linecap="round"/>'
    board += f'<ellipse cx="{sx + sw * .7:.0f}" cy="{sy + sh * .82:.0f}" rx="150" ry="46" fill="#C5CAD2" opacity=".12"/>'   # an eraser smear
    board += f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="url(#wbSheen)" opacity=".5"/>'
    # magnets and a sticky note in the top right corner
    board += (f'<g transform="translate({sx + sw - 92},{sy + 12}) rotate(4)">' + _r(0, 0, 76, 70, "#F6E27A", sw=2.4)
              + f'<path d="M12,26 L62,26 M12,40 L54,40" stroke="{INK}" stroke-width="3" opacity=".6"/></g>'
              + f'<circle cx="{sx + sw - 54}" cy="{sy + 16}" r="9" fill="{RED}" stroke="{INK}" stroke-width="2.4"/>'
              + f'<circle cx="{sx + 24}" cy="{sy + 22}" r="9" fill="{TEAL}" stroke="{INK}" stroke-width="2.4"/>')
    # the tray, three markers (black, blue, red) and an eraser
    ty = sy + sh + 22
    board += _r(sx - 10, ty, sw + 20, 26, "#B9BFC8", rx=4, sw=3.5)
    for k, c in enumerate(("ink", "blue", "red")):
        mx = sx + 60 + k * 70
        board += (_r(mx, ty - 14, 58, 14, "#E9EAEC", rx=5, sw=2.2) + _r(mx + 40, ty - 14, 20, 14, MARKERS[c], rx=5, sw=2.2))
    board += _r(sx + sw - 200, ty - 30, 130, 30, "#3B3F4C", rx=6, sw=3) + _r(sx + sw - 196, ty - 10, 122, 10, "#D9D2C6", rx=3, sw=0)
    # The floor and furniture sit just BEHIND the board plane (z .46, .48), so the board and the hand's sleeve always
    # draw over them; placed from the wide camera (to_screen): the floor line a little under the tray, the cabinet
    # left of the board's frame and the chair right of it.
    fy = 945
    floor = (f'<rect x="-2600" y="{fy}" width="7200" height="1800" fill="#7A5E48"/>'
             + f'<path d="M-2600,{fy} L4600,{fy}" stroke="{INK}" stroke-width="4"/>'
             + f'<rect x="-2600" y="{fy - 22}" width="7200" height="22" fill="#3F4A50"/>'
             + "".join(f'<path d="M{-2600 + k * 180},{fy + 2} L{-2600 + k * 180 - 260},{fy + 1800}" stroke="#6C523E" stroke-width="3"/>' for k in range(42)))
    furn = _r(300, 760, 240, 200, "#D9D2C6", rx=6, sw=4) + f'<path d="M420,772 L420,950" stroke="{INK}" stroke-width="3"/>'
    furn += _r(440, 702, 80, 58, "#B5553A", rx=6, sw=3)
    for k, (a, ln) in enumerate([(-30, 140), (-8, 180), (14, 160), (36, 120)]):
        furn += (f'<g transform="translate(480,704) rotate({a})"><g data-swing=\'[2,{.4 + k * .06:.2f},{k},0,0]\'>'
                 f'<path d="M0,0 C-22,{-ln * .4:.0f} -18,{-ln * .8:.0f} 0,{-ln} C18,{-ln * .8:.0f} 22,{-ln * .4:.0f} 0,0 Z" '
                 f'fill="{("#2F6B4A", "#3A7D57")[k % 2]}" stroke="{INK}" stroke-width="3"/></g></g>')
    furn += _r(1430, 690, 200, 270, "#22252E", rx=30, sw=4) + _r(1448, 708, 164, 110, "#2C303B", rx=22, sw=0)
    layers = dict(wall=(.3, wall), floor=(.46, floor), furniture=(.48, furn), board=(BOARD_Z, board))
    return layers, dict(content=CONTENT, surface=SURFACE, board_z=BOARD_Z)


_SHOT_N = [0]


def stack(layers, drawings, pen=None, look=HAND_LOOK, extra=None):
    """The shot's layer list in depth order: the diagrams (svg strings) and the hand on the board layer, above the
    surface. Element ids are made unique per call (every pen id starts "wbid-"), so one board can play in many
    shots. extra: more (z, svg) pairs."""
    _SHOT_N[0] += 1
    tag = f"wb{_SHOT_N[0]}-"
    items = dict(layers)
    z, base = items["board"]
    top = "".join(drawings) + (pen.hand_svg(look) if pen is not None else "")
    items["board"] = (z, base + top.replace("wbid-", tag))
    out = list(items.values()) + list(extra or [])
    return [lay(z, svg) for z, svg in sorted(out, key=lambda zs: zs[0])]


# ------------------------------------------------------------------------------------------------ cameras

def frame(rect, z=BOARD_Z, fill=.96, area=SAFE_AREA, w=1080, h=1920):
    """Camera [cx, cy, zoom] that fits rect (x, y, w, h on layer z) inside area (screen x0, y0, x1, y1), centred,
    using cine's layout: layer scale s = (1 + (zoom - 1) z) * h / 1080, screen = centre + s (world - l)."""
    rx, ry, rw, rh = rect
    ax0, ay0, ax1, ay1 = area
    st = h / C.H0
    s = min((ax1 - ax0) / rw, (ay1 - ay0) / rh) * fill
    zm = 1 + (s / st - 1) / z
    lx = rx + rw / 2 - ((ax0 + ax1) / 2 - w / 2) / s
    ly = ry + rh / 2 - ((ay0 + ay1) / 2 - h / 2) / s
    return [round(C.W0 / 2 + (lx - C.W0 / 2) / z, 2), round(C.H0 / 2 + (ly - C.H0 / 2) / z, 2), round(zm, 4)]


def to_screen(x, y, camk, z=BOARD_Z, w=1080, h=1920):
    """Where world (x, y) on layer z lands on screen for camera [cx, cy, zoom] (cine's layout formula)."""
    cx, cy, zm = camk[:3]
    s = (1 + (zm - 1) * z) * h / C.H0
    lx, ly = C.W0 / 2 + (cx - C.W0 / 2) * z, C.H0 / 2 + (cy - C.H0 / 2) * z
    return w / 2 + s * (x - lx), h / 2 + s * (y - ly)


def cam(name, d, rect=None, z=BOARD_Z):
    """Camera keys (shot s), each with a slow move so no shot is static. "board": the content box, a slow push in;
    "detail": rect (e.g. a diagram's rects["answer"]), push in; "wide": the room with the board, then (from 25% of d)
    a push in to the board shot."""
    if name == "board":
        a, b = frame(rect or CONTENT, z, .93), frame(rect or CONTENT, z, .99)
        return [[0, *a], [d, *b, "inout"]]
    if name == "detail":
        a, b = frame(rect, z, .8), frame(rect, z, .88)
        return [[0, *a], [d, *b, "inout"]]
    if name == "wide":
        sx, sy, sw, sh = SURFACE
        wide = frame((sx - 260, sy - 160, sw + 520, sh + 520), z, 1.0, area=(0, 0, 1080, 1920))
        wide[2] = max(wide[2], .02)
        return [[0, *wide], [d * .25, *wide], [d, *frame(CONTENT, z, .97), "inout"]]
    raise ValueError(name)


# ------------------------------------------------------------------------------------------------ demo and preview

def demo_boards():
    """The four boards with their pens, timed for the demo shots."""
    p1, p2, p3, p4 = Pen("ev"), Pen("ts"), Pen("dcf"), Pen("lbo")
    ev = ev_bridge(p1, at=[2.4, 3.7, 5.0, 6.3, 7.6])
    ts = three_statements(p2, t0=0.0, live_until=13.5)
    dcf = dcf_waterfall(p3, at=[1.5 + 1.1 * k for k in range(7)])
    lbo = lbo_returns(p4, at=[1.1 + 1.3 * k for k in range(5)])
    return [(p1, ev), (p2, ts), (p3, dcf), (p4, lbo)]


DEMO_DURS = [11.0, 14.0, 12.8, 10.5]


def demo_shots():
    """Four shots: the room, pushing in as the EV bridge is drawn; the three statements and their links; the DCF
    waterfall; the LBO returns bars."""
    layers, _ = room()
    shots = []
    for k, ((pen, b), d) in enumerate(zip(demo_boards(), DEMO_DURS)):
        cm = cam("wide", d) if k == 0 else cam("board", d)
        shots.append(shot(d, stack(layers, [b["svg"]], pen), [], cm, shake=.1))
    return shots


def preview_times():
    """Film seconds for the preview: the EV ring going round, a link being drawn with dots running, the DCF note,
    the LBO hand filling a bar."""
    boards = demo_boards()
    starts = [sum(DEMO_DURS[:k]) for k in range(4)]
    ev, ts, dcf, lbo = (b for _, b in boards)
    return [round(starts[0] + ev["end"] - .9, 2), round(starts[1] + 6.9 + 1.4 * 3 + .6, 2),
            round(starts[2] + dcf["end"] + .5, 2), round(starts[3] + 1.1 + 1.3 * 2 + .8, 2)]


def preview(out=HERE / "previews" / "whiteboard_diagrams.png", work=None):
    """Render four stills of the demo and tile them 2 x 2 into one 1080 x 1920 preview PNG (under 1 MB)."""
    from PIL import Image
    work = pathlib.Path(work or HERE / "work")
    work.mkdir(parents=True, exist_ok=True)
    html, total = C.film_html(demo_shots(), 1080, 1920, mark=False)
    pngs = C.stills(html, preview_times(), work, "wbd", 1080, 1920)
    sheet = Image.new("RGB", (1080, 1920), "#0A0A0A")
    for i, p in enumerate(pngs):
        im = Image.open(p).convert("RGB").resize((536, 953), Image.LANCZOS)
        sheet.paste(im, ((i % 2) * 544, (i // 2) * 967))
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(out, optimize=True)
    return out, pngs, total


if __name__ == "__main__":
    o, pngs, total = preview()
    print(o, o.stat().st_size, "bytes;", f"demo {total:.1f} s;", [p.name for p in pngs])
