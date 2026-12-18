"""The cut: an edit-decision-list compositor (18 Dec 2026, Pietro's v5.2 §6 hybrid production, §10 connected sequences).

Shots of different kinds on one timeline, cut on spoken words:
  page  - a rendered 3D hero object (build/studio/<page>.html, its own local clock and shot name)
  clip  - licensed footage from the IB Picture Library (build/picture_library/clips/, rights in its pictures.json)
  draw  - a custom 2D editorial diagram drawn per frame with cairo
Each shot carries ONE dominant typographic message; captions are secondary and skipped where the type already says it.
Narration, sound and the checks come from film.py.

    python3 build/studio/cut.py twoclocks [--edit full|short] [--opening A|B|C --to 3.2] [--stills '{"n": t}']
"""
import argparse, json, math, pathlib, re, subprocess, sys, time

import cairocffi as cairo
import cv2
import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
BUILD = HERE.parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(BUILD))
import film as F                                  # noqa: E402
from kinetic import engine as E                   # noqa: E402

W, H, FPS = 1080, 1920, 30
INK, PAPER, RED, TEAL = (10, 10, 10), (247, 245, 242), (217, 58, 18), (94, 200, 180)
RED_INK, TEAL_INK, GREY = (184, 48, 14), (35, 128, 111), (142, 138, 132)


def ease_out(x):
    x = min(1, max(0, x)); return 1 - (1 - x) ** 3


def ease_io(x):
    x = min(1, max(0, x)); return 4 * x * x * x if x < .5 else 1 - (-2 * x + 2) ** 3 / 2


def prog(t, a, d):
    return min(1, max(0, (t - a) / d))


# ---------------------------------------------------------------- typography (brand fonts through the Kinetic sprites)
_spr = {}


def text(frame, s, role, size, color, x, y, alpha=1.0, anchor="l", tracking=0, shadow=None):
    """y is the top of the text box. anchor l|c|r. shadow: 'dark' or 'light' soft shadow for contrast."""
    if alpha <= .003 or not s:
        return 0
    k = (s, role, size, color, tracking)
    if k not in _spr:
        _spr[k] = E.text_sprite(s, role, size, color, tracking)
    sp = _spr[k]
    w = sp.shape[1] - 2 * E.PAD
    x0 = x - (w / 2 if anchor == "c" else w if anchor == "r" else 0)
    if shadow:
        sk = (s, role, size, "sh" + shadow, tracking)
        if sk not in _spr:
            base = E.text_sprite(s, role, size, (0, 0, 0) if shadow == "dark" else (255, 250, 240), tracking)
            _spr[sk] = cv2.GaussianBlur(base, (0, 0), 9)
        E.blend(frame, _spr[sk], x0 - E.PAD, y - E.PAD, alpha * .9)
    E.blend(frame, sp, x0 - E.PAD, y - E.PAD, alpha)
    return w


def fit(s, role, size, width):
    while size > 30 and E.font(role, size).getlength(s) > width:
        size -= 2
    return size


def scrim(frame, top=0, bottom=0, strength=.6):
    if top:
        g = np.linspace(strength, 0, top, dtype=np.float32)[:, None, None]
        frame[:top] = (frame[:top] * (1 - g)).astype(np.uint8)
    if bottom:
        g = np.linspace(0, strength, bottom, dtype=np.float32)[:, None, None]
        frame[H - bottom:] = (frame[H - bottom:] * (1 - g)).astype(np.uint8)


# ---------------------------------------------------------------- shot kinds
class Clip:
    """Licensed footage, cover-cropped to 9:16, graded quieter and warmer so it sits with the rest of the film."""
    def __init__(self, src, start=0.0, span=8.0, focus=(.5, .5), grade=.8):
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-i", str(src), "-t", "%.2f" % span,
                              "-vf", f"fps=30,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}",
                              "-f", "image2pipe", "-c:v", "mjpeg", "-q:v", "2", "-"], capture_output=True, check=True).stdout
        self.jpgs, i = [], 0
        while True:
            a = raw.find(b"\xff\xd8", i); b = raw.find(b"\xff\xd9", a + 2)
            if a < 0 or b < 0:
                break
            self.jpgs.append(raw[a:b + 2]); i = b + 2
        lut_b = np.clip(np.arange(256) * grade * .97, 0, 255).astype(np.uint8)
        lut_r = np.clip(np.arange(256) * grade * 1.03, 0, 255).astype(np.uint8)
        self.luts = (lut_b, np.clip(np.arange(256) * grade, 0, 255).astype(np.uint8), lut_r)

    def frame(self, tl):
        j = self.jpgs[min(len(self.jpgs) - 1, max(0, int(tl * FPS)))]
        f = cv2.imdecode(np.frombuffer(j, np.uint8), cv2.IMREAD_COLOR)
        b, g, r = cv2.split(f)
        return cv2.merge([cv2.LUT(b, self.luts[0]), cv2.LUT(g, self.luts[1]), cv2.LUT(r, self.luts[2])])


class Page3D:
    def __init__(self, page):
        self.page = page

    def frame(self, tl, shot, **kw):
        o = json.dumps(dict(shot=shot, **kw))
        url = self.page.p.evaluate(f"renderAt({tl:.4f}, {o})")
        import base64
        return cv2.imdecode(np.frombuffer(base64.b64decode(url.split(",", 1)[1]), np.uint8), cv2.IMREAD_COLOR)


# ---------------------------------------------------------------- the two clocks diagram (custom, drawn per frame)
_paper = None


def paper():
    global _paper
    if _paper is None:
        r = np.random.default_rng(4)
        p = np.zeros((H, W, 3), np.float32) + np.array([218, 230, 236], np.float32)     # BGR of #ECE6DA
        p += r.normal(0, 3.2, (H, W, 1)).astype(np.float32)
        yy, xx = np.mgrid[0:H, 0:W]
        v = ((xx - W / 2) / W) ** 2 + ((yy - H * .45) / H) ** 2
        p *= (1 - .22 * v)[..., None]
        _paper = np.clip(p, 0, 255).astype(np.uint8)
    return _paper.copy()


def month_x(y, m):                       # Sep 2013 .. Sep 2015 across x 150..930
    k = (y - 2013) * 12 + (m - 9)
    return 150 + k * (780 / 24)


def two_clocks(t, ev, frame=None):
    """ev: times of 'cash' (the cash rail steps down at Apr 2014), 'profit' (the profit rail steps down at Q2 2015),
    'addback' (the ghost drop on the cash rail is cancelled), 'flat' (the cash line glows: it did not move)."""
    f = paper() if frame is None else frame
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    c.set_antialias(cairo.ANTIALIAS_BEST)
    def col(rgb, a=1):
        c.set_source_rgba(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, a)
    CASH_Y, PROF_Y, DROP = 820, 1250, 200
    x_cash, x_prof = month_x(2014, 4), month_x(2015, 6)
    # the playhead runs through time, pausing on each event
    keys = [(ev["start"], 150), (ev["cash"], x_cash), (ev["profit"] - .25, x_prof - 20), (ev["profit"], x_prof), (ev["profit"] + 1.2, 930)]
    px = keys[0][1]
    for (ta, xa), (tb, xb) in zip(keys, keys[1:]):
        if t >= ta:
            px = xa + (xb - xa) * ease_io(prog(t, ta, max(.05, tb - ta)))
    # years
    for yr, x in ((2014, month_x(2014, 1)), (2015, month_x(2015, 1))):
        col(GREY, .5); c.set_line_width(2); c.move_to(x, 690); c.line_to(x, 1560); c.stroke()
    surf.flush()
    # rails: drawn up to the playhead
    def rail(y0, xstep, tstep, color, ghost=None):
        k = ease_out(prog(t, tstep, .35))
        col(color); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(150, y0)
        if px < xstep:
            c.line_to(px, y0)
        else:
            c.line_to(xstep, y0); c.line_to(xstep, y0 + DROP * k); c.line_to(max(xstep, px), y0 + DROP * k)
        c.stroke()
    rail(CASH_Y, x_cash, ev["cash"], TEAL_INK)
    rail(PROF_Y, x_prof, ev["profit"], RED_INK)
    # the add-back: the drop everyone expects on the cash rail, cancelled
    ga = prog(t, ev["addback"] - .1, .3) * (1 - prog(t, ev["addback"] + 1.1, .4))
    if ga > 0:
        yb = CASH_Y + DROP
        c.set_dash([14, 10]); col(RED_INK, .7 * ga); c.set_line_width(5)
        c.move_to(x_prof, yb); c.line_to(x_prof, yb + DROP * ease_out(prog(t, ev["addback"] - .1, .3))); c.stroke(); c.set_dash([])
        ua = ease_out(prog(t, ev["addback"] + .35, .35))
        if ua > 0:
            col(TEAL_INK, ga); c.set_line_width(7)
            c.move_to(x_prof + 26, yb + DROP); c.line_to(x_prof + 26, yb + DROP - DROP * ua); c.stroke()
            c.move_to(x_prof + 12, yb + DROP - DROP * ua + 18); c.line_to(x_prof + 26, yb + DROP - DROP * ua); c.line_to(x_prof + 40, yb + DROP - DROP * ua + 18); c.stroke()
    # the flat line glows: cash did not move
    fl = prog(t, ev["flat"], .4)
    if fl > 0:
        col(TEAL, .35 * fl); c.set_line_width(26); c.move_to(x_cash + 20, CASH_Y + DROP); c.line_to(930, CASH_Y + DROP); c.stroke()
    # playhead
    col(INK, .85); c.set_line_width(2.5); c.move_to(px, 690); c.line_to(px, 1560); c.stroke()
    c.arc(px, 690, 8, 0, 2 * math.pi); c.fill()
    # a crack at the profit drop: the phone's fracture, echoed
    ck = prog(t, ev["profit"], .35)
    if ck > 0:
        col(RED_INK, .9); c.set_line_width(2.2)
        cx0, cy0 = x_prof, PROF_Y + DROP * .5
        for a, L in ((-.4, 42), (.5, 36), (2.4, 40), (3.5, 30), (1.6, 26)):
            c.move_to(cx0, cy0); c.line_to(cx0 + math.cos(a) * L * ck, cy0 + math.sin(a) * L * ck); c.stroke()
    surf.flush()
    arr = np.ndarray((H, W, 4), np.uint8, surf.get_data()).copy()
    E.blend_full(f, arr)
    # type: rail names, years, event labels
    text(f, "CASH", "headline", 40, TEAL_INK, 150, CASH_Y - 76, tracking=8)
    text(f, "PROFIT", "headline", 40, RED_INK, 150, PROF_Y - 76, tracking=8)
    text(f, "2014", "display", 52, (60, 56, 52), month_x(2014, 1), 610, anchor="c")
    text(f, "2015", "display", 52, (60, 56, 52), month_x(2015, 1), 610, anchor="c")
    a1 = ease_out(prog(t, ev["cash"] + .1, .3))
    text(f, "Deal closes,", "headline", 36, INK, x_cash + 22, CASH_Y + DROP + 30, a1)
    text(f, "25 Apr 2014: cash out", "headline", 36, INK, x_cash + 22, CASH_Y + DROP + 76, a1)
    a2 = ease_out(prog(t, ev["profit"] + .15, .3))
    text(f, "−$7.5B", "display", 84, RED_INK, x_prof - 28, PROF_Y + DROP - 120, a2, anchor="r")
    text(f, "write-down, non-cash", "headline", 34, INK, x_prof - 28, PROF_Y + DROP - 20, a2, anchor="r")
    a3 = ease_out(prog(t, ev["flat"] + .05, .3))
    text(f, "unchanged", "emphasis", 60, TEAL_INK, 930, CASH_Y + DROP - 92, a3, anchor="r")
    a4 = ease_out(prog(t, ev["addback"] + .4, .3)) * (1 - prog(t, ev["addback"] + 1.1, .4))
    text(f, "add back", "headline", 34, TEAL_INK, x_prof + 4, CASH_Y + DROP + 150, a4, anchor="r")
    return f


# ---------------------------------------------------------------- the edit
def w(tl, key, word, n=0, end=False):
    c = 0
    for x in tl["words"][key]:
        if x["n"] == word:
            if c == n:
                return x["b"] if end else x["a"]
            c += 1
    raise KeyError(f"{key}: no '{word}' #{n}")


def edl(tl, edit, opening):
    L = tl["lines"]
    total = tl["total"]
    shots = []
    if opening == "A":                   # conceptual: type on paper
        shots.append(dict(kind="paperhook", t0=0, t1=w(tl, "L1", "so") if edit == "full" else w(tl, "L1", "when")))
    elif opening == "C":                 # curiosity: the calendar first
        shots.append(dict(kind="calendar", t0=0, t1=w(tl, "L1", "so") if edit == "full" else w(tl, "L1", "when"), head="2014 or 2015?"))
    else:                                # B, visual: the phone cracks, then a cut tight on the fracture
        nk = w(tl, "L1", "nokia")
        q0 = w(tl, "L1", "so") if edit == "full" else w(tl, "L1", "when")
        shots.append(dict(kind="phone_open", t0=0, t1=nk - .05))
        shots.append(dict(kind="phone_detail", t0=nk - .05, t1=q0))
    q = w(tl, "L1", "so") if edit == "full" else w(tl, "L1", "when")
    if opening != "C":
        shots.append(dict(kind="calendar", t0=q - .05, t1=L["L2"]["a"] - .05, head="When did the cash go?"))
    shots.append(dict(kind="signing", t0=L["L2"]["a"] - .05, t1=L["L3"]["a"] - .1))
    if edit == "full":
        ev = dict(start=L["L3"]["a"] + .2, cash=w(tl, "L3", "buying") + .35, profit=w(tl, "L3", "writedown"),
                  addback=w(tl, "L3", "adds"), flat=w(tl, "L3", "doesn't") if any(x["n"] == "doesn't" for x in tl["words"]["L3"]) else w(tl, "L3", "move"))
    else:
        cash = L["L3"]["a"] + .15                                           # the short edit: cash first, then profit, in order
        ev = dict(start=L["L3"]["a"] - .1, cash=cash, profit=max(w(tl, "L3", "writedown") + .3, cash + .7), addback=1e9,
                  flat=max(w(tl, "L3", "not"), cash + 1.3))
    shots.append(dict(kind="clocks", t0=L["L3"]["a"] - .1, t1=L["L4"]["a"] - .1, ev=ev))
    shots.append(dict(kind="phone_payoff", t0=L["L4"]["a"] - .1, t1=total))
    return shots


def render(film_key, edit, opening, t_to=None, stills=None, tag=""):
    film = F.FILMS[film_key]
    work = BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "timeline.json", "w"), indent=1)
    shots = edl(tl, edit, opening)
    page = F.Page(film, tl)
    p3 = Page3D(page)
    lib = BUILD / "picture_library" / "clips"
    cal = Clip(lib / "calendar_flip_35332817.mp4", 2.2, 5.1, grade=.86)      # from where the pages start turning
    sig = Clip(lib / "signing_documents.mp4", 1.0, 11.5, grade=.8)
    L = tl["lines"]
    events = [(.3, "crack", .9)]
    for s in shots:
        if s["kind"] == "calendar":
            events += [(s["t0"] + .05, "dissolve", .5)]
        if s["kind"] == "signing":
            events += [(s["t0"] + .4, "slide", .4)]
        if s["kind"] == "clocks":
            ev = s["ev"]
            events += [(ev["cash"], "settle", .7), (ev["profit"], "crack", .5)]
            if ev["addback"] < 1e8:
                events += [(ev["addback"] + .35, "zero", .55)]
            events += [(ev["flat"], "type", .5)]
        if s["kind"] == "phone_payoff":
            events += [(s["t0"] + .1, "light", .5)]

    def frame_at(t):
        s = next((x for x in shots if x["t0"] <= t < x["t1"]), shots[-1])
        tl_ = t - s["t0"]
        k = s["kind"]
        cap = True
        if k == "phone_open":
            f = p3.frame(t, "open")
            scrim(f, top=760, strength=.55)
            text(f, "WRITE-DOWN ON NOKIA PHONES", "headline", 32, GREY, 92, 300, tracking=8)
            text(f, "−$7.5B", "display", 190, RED, 84, 340)
            text(f, "Microsoft, quarter to 30 June 2015 (earnings release, 21 Jul 2015)", "regular", 24, GREY, 92, 560)
        elif k == "phone_detail":
            f = p3.frame(tl_, "detail", dur=max(1.0, s["t1"] - s["t0"]))
            scrim(f, top=760, strength=.55)
            text(f, "WRITE-DOWN ON NOKIA PHONES", "headline", 32, GREY, 92, 300, tracking=8)
            text(f, "−$7.5B", "display", 190, RED, 84, 340)
        elif k == "paperhook":
            f = paper()
            text(f, "WRITE-DOWN ON NOKIA PHONES", "headline", 32, (90, 86, 80), 92, 520, tracking=8)
            text(f, "−$7.5B", "display", 230, RED_INK, 84, 560)
            a = ease_out(prog(t, w(tl, "L1", "so") if edit == "full" else w(tl, "L1", "when"), .3))
            text(f, "When did the cash go?", "emphasis", 92, INK, 88, 860, a)
        elif k == "calendar":
            f = cal.frame(tl_)
            scrim(f, top=820, strength=.7)
            e = ease_out(prog(tl_, .05, .3))
            words_ = s["head"].split(); half = (len(words_) + 1) // 2
            for i, ln in enumerate([" ".join(words_[:half]), " ".join(words_[half:])] if len(s["head"]) > 14 else [s["head"]]):
                text(f, ln, "display", 112, PAPER, 88, 300 + i * 128 + 24 * (1 - e), e, shadow="dark")
        elif k == "signing":
            f = sig.frame(tl_)
            scrim(f, top=900, strength=.78)
            e = ease_out(prog(tl_, .05, .35))
            if edit == "full":                                             # "Not in 2015." first, then "2014" on its word
                y15 = L["L2"]["a"]                                         # spoken years align loosely: anchor on the line
                y14 = w(tl, "L2", "went") + .2
                e15 = ease_out(prog(t, y15 - .05, .25)) * (1 - ease_out(prog(t, y14 - .1, .25)))
                if e15 > 0:
                    text(f, "2015", "display", 300, (190, 184, 176), 76, 250, e15, shadow="dark")
                    sk = ease_out(prog(t, y15 + .35, .3))
                    if sk > 0:
                        cv2.line(f, (80, 420), (int(80 + 640 * sk), 420), (14, 48, 184), 14, cv2.LINE_AA)
                e = ease_out(prog(t, y14 - .05, .3))
            text(f, "2014", "display", 300, TEAL, 76, 250 + 30 * (1 - e), e, shadow="dark")
            text(f, "THE DEAL CLOSES, 25 APR 2014", "headline", 32, PAPER, 92, 600, e, tracking=6)
            text(f, "Price agreed in 2013: \u201cEUR 5.44 billion in cash\u201d (Microsoft)", "regular", 27, (220, 214, 206), 92, 652, e)
            text(f, "ILLUSTRATIVE FOOTAGE", "headline", 22, (200, 194, 186), 988, 238, .85, anchor="r", tracking=5)
        elif k == "clocks":
            f = two_clocks(t, s["ev"])
            ev = s["ev"]
            heads = [(ev["start"], "Buying moved the cash." if edit == "full" else "Buying moved the cash."),
                     (ev["profit"] - .05, "The write-down moved only profit." if edit == "full" else "The write-down moved profit."),
                     (ev["addback"] - .05, "Cash flow adds it back."), (ev["flat"] - .05, "Cash doesn\u2019t move." if edit == "full" else "Not cash.")]
            heads = [h for h in heads if h[0] < 1e8]
            cur = max((h for h in heads if t >= h[0]), default=heads[0], key=lambda h: h[0])
            e = ease_out(prog(t, cur[0], .3))
            text(f, cur[1], "display", fit(cur[1], "display", 84, 880), INK, 88, 300 + 16 * (1 - e), e)
            cap = False                                                     # the headline already carries the line
        else:                                                               # phone_payoff
            f = p3.frame(tl_, "payoff", dur=max(2.0, s["t1"] - s["t0"]))
            scrim(f, top=820, strength=.6)
            s1, s2 = L["L4"]["a"], w(tl, "L4", "profit")
            e1, e2 = ease_out(prog(t, s1 - .05, .3)), ease_out(prog(t, s2 - .05, .3))
            text(f, "Cash pays", "display", 104, TEAL, 84, 300, e1, shadow="dark")
            text(f, "when you buy.", "display", 104, PAPER, 84, 414, e1, shadow="dark")
            text(f, "Profit pays", "display", 104, RED, 84, 570, e2, shadow="dark")
            text(f, "when you admit it.", "display", 104, PAPER, 84, 684, e2, shadow="dark")
            ha = ease_out(prog(t, L["L5"]["a"], .3))
            text(f, "@investmentbankinginterviews", "headline", 30, (200, 194, 186), 92, 900, ha, tracking=2)
            cap = t >= L["L5"]["a"] - .05                                    # the payoff lines are on screen; the ask is captioned
        if cap:
            for c in tl["captions"]:
                if c["a"] - .04 <= t <= c["b"] + .12:
                    a = ease_out(prog(t, c["a"] - .04, .12)) * (1 - prog(t, c["b"], .12))
                    sc = c["text"]
                    lines, cur_ = [], ""
                    for word in sc.split():
                        tt = (cur_ + " " + word).strip()
                        if len(tt) > 30 and cur_:
                            lines.append(cur_); cur_ = word
                        else:
                            cur_ = tt
                    lines.append(cur_)
                    y0 = 1372 - (len(lines) - 1) * 58
                    for i, l in enumerate(lines):
                        text(f, l, "headline", 46, PAPER, 114, y0 + i * 58, a, shadow="dark")
                    cv2.rectangle(f, (92, int(y0) + 6), (97, int(y0 + 46 + (len(lines) - 1) * 58)), (180, 200, 94), -1)
        return f

    try:
        if stills:
            for name, t in stills.items():
                cv2.imwrite(str(work / f"cut_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 92])
            return dict(total=tl["total"], lines=tl["lines"])
        t1 = min(t_to or tl["total"], tl["total"])
        vid = work / f"video{tag}.mp4"
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                                "-i", "-", "-c:v", "libx264", "-preset", "medium", "-b:v", "12M", "-maxrate", "14M", "-bufsize", "24M",
                                "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(vid)],
                               stdin=subprocess.PIPE)
        clock = time.time()
        n = int(round(t1 * FPS))
        for i in range(n):
            enc.stdin.write(frame_at(i / FPS).tobytes())
            if i % 150 == 0:
                print(f"frame {i}/{n} {time.time() - clock:.0f}s", flush=True)
        enc.stdin.close(); enc.wait()
    finally:
        page.close()
    if t_to:
        return dict(video=str(vid))
    music = dict(film["music"])
    libj = json.load(open(BUILD / "music_library" / "library.json"))
    tr = next(x for x in libj["tracks"] if x["id"] == music["id"])
    music["file"] = str(BUILD / "music_library" / "audio" / tr["file"])
    six = L["L4"]["a"]
    audio = F.mix(work, voice, starts, events, tl["total"], music, (six - .6, six - .05))
    final = work / f"{film['slug']}{tag}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(audio), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-shortest", str(final)], check=True)
    res = F.check(final, work, film, tl)
    credit = re.search(r'"(Music: [^"]+)"', tr.get("note", ""))
    res["music"] = dict(ok=True, detail=credit.group(1) if credit else tr["title"])
    json.dump(res, open(work / f"checks{tag}.json", "w"), indent=1)
    return dict(final=str(final), total=tl["total"], checks={k: (v["ok"], v["detail"][:120]) for k, v in res.items()})


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("film")
    ap.add_argument("--edit", default="full")
    ap.add_argument("--opening", default="B")
    ap.add_argument("--to", type=float)
    ap.add_argument("--stills")
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    print(json.dumps(render(a.film, a.edit, a.opening, a.to, json.loads(a.stills) if a.stills else None, a.tag), indent=1, default=str))
