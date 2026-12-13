"""
Carousel bank (job "Carousel bank", docs/carousels-bank/plan.md): shared pieces for the ready-made 08:00 ET decks.

The 3 Dec look (Pietro, 3 Dec 22:40, docs/decisions-log.md): "we need to start adding more drawings to carousels - as
in the reels". So every bank deck has
  * a drawn cover: a still of the Reels' own animated world (build/reel_film.py sets, build/cine.py rigged people),
    the hook question large in a dark top panel, the picture clear below it;
  * drawn scenes or drawn diagrams on at least half of the slides;
  * the brand type and colours (build/brand.py: Source Serif 4 700, IBM Plex Sans, ink, paper, red, teal), the IB mark,
    the series, NN / TT, the handle and the Swipe or Save cue.

Rendering: Playwright at an exact 1080 x 1350 viewport (no Chromium window-size crop needed), JPEG quality 92. Every
leaf text box is measured: nothing may sit outside the safe area (cover: 120 px from every edge, the grid crop and
the ratio that has moved before; other slides: the 76/80 px brand padding). check() returns the problems, [] = none.

    from bank_lib import *     (see build/bank_c1.py)
"""

import html as H
import json
import pathlib
import shutil
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(pathlib.Path(__file__).parent))

import cine as C                                                    # noqa: E402
import reel_film as R                                               # noqa: E402
from brand import FONTS, HANDLE, INK, MUTE, PAPER, RED, TEAL, WHITE  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "build" / "out" / "bank"
DECKS = ROOT / "docs" / "carousels-bank" / "decks"
TEAL_ON_INK = "#5EC8B4"
SW, SH = 1080, 1350
COVER_SAFE = 120          # the plan: every word inside the safe area; the cover keeps clear of the outer 120 px
BODY_SAFE = (70, 76)      # top/bottom, left/right on the other slides (the brand padding, header and footer included)

ARROW = ('<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" '
         'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>')
BOOKMARK = ('<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" '
            'stroke-linecap="round" stroke-linejoin="round"><path d="M6 3h12v18l-6-4-6 4z"/></svg>')


# ------------------------------------------------------------------------------------------- drawn scenes

def T(x, y, text, size, fill=INK, anchor="start", weight=700, family="Serif", extra=""):
    """SVG text in the brand fonts (world units of the scene)."""
    return (f'<text x="{x}" y="{y}" font-family="\'{family}\',sans-serif" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" {extra}>{text}</text>')


def bubble(cx, cy, lines, w=520, h=230, tail=(-60, 190)):
    """A thought bubble (the Reels' device): white rounded cloud, two trailing dots towards the head.
    lines: [(text, size, colour)], centred."""
    tx, ty = tail
    s = (f'<g transform="translate({cx},{cy})">'
         f'<circle cx="{tx * .6}" cy="{ty * 1.15}" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/>'
         f'<circle cx="{tx * .3}" cy="{ty * .9}" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
         f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="{min(90, h / 2)}" fill="#fff" stroke="{INK}" stroke-width="5"/>')
    total = sum(sz * 1.15 for _, sz, _ in lines)
    y = -total / 2
    for text, sz, col in lines:
        y += sz * 1.0
        s += T(0, round(y), text, sz, col, anchor="middle")
        y += sz * .15
    return s + '</g>'


def person(aid, look, x, pose_name="relaxed", ground=1060, scale=1.0, dir=1, seed=7, **over):
    p = C.pose(pose_name, **over)
    return C.actor(aid, look, pos=[[0, x, ground]], pose_keys=[[0, p]], dir=dir, walk=False, seed=seed, scale=scale)


def still(slug, name, layers, actors, cam, t=0.4):
    """One clean frame (1080 x 1920) of a one-shot film: the set, the people, no captions, no overlays, no mark.
    cam = (x, y, zoom) in reel_film camera units (cam_x / cam_y). Returns the PNG path."""
    work = OUT / slug
    work.mkdir(parents=True, exist_ok=True)
    s = R.shot(1.0, layers, actors, [[0, *cam], [1.0, *cam]], [], shake=0, vig=.2)
    html, _ = C.film_html([s], R.W, R.H, caps="", mark=False)
    png = C.stills(html, [t], work, f"scene-{name}", R.W, R.H)[0]
    dst = work / f"scene-{name}.png"
    shutil.move(str(png), dst)
    return dst


def crop(png, box, out_w, out_h, name=None):
    """Crop a scene still (x0, y0, x1, y1 on the 1080 x 1920 frame) and size it for a slide panel."""
    im = Image.open(png).convert("RGB").crop(box).resize((out_w, out_h), Image.LANCZOS)
    dst = pathlib.Path(png).with_name((name or pathlib.Path(png).stem + "-crop") + ".png")
    im.save(dst)
    return dst


# ------------------------------------------------------------------------------------------- slides

def _css(bg, fg):
    f = FONTS
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><style>
@font-face{{font-family:'Serif';src:url('{(f / "serif700.woff2").as_uri()}') format('woff2');font-weight:700}}
@font-face{{font-family:'Sans';src:url('{(f / "sans400.woff2").as_uri()}') format('woff2');font-weight:400}}
@font-face{{font-family:'Sans';src:url('{(f / "sans500.woff2").as_uri()}') format('woff2');font-weight:500}}
@font-face{{font-family:'Sans';src:url('{(f / "sans600.woff2").as_uri()}') format('woff2');font-weight:600}}
html,body{{margin:0;padding:0;width:{SW}px;height:{SH}px;overflow:hidden;background:{bg}}}
.slide{{width:{SW}px;height:{SH}px;box-sizing:border-box;padding:150px 80px 150px;font-family:'Sans',sans-serif;color:{fg};
 display:flex;flex-direction:column;justify-content:center;gap:30px;overflow:hidden;position:relative;background:{bg}}}
h1{{margin:0;font-family:'Serif',serif;font-weight:700;line-height:1.05;letter-spacing:-.025em}}
.hdr{{position:absolute;left:80px;right:80px;top:84px;display:flex;justify-content:space-between;align-items:center;
 z-index:3;font-size:25px;font-weight:600;letter-spacing:.13em;text-transform:uppercase}}
.ftr{{position:absolute;left:80px;right:80px;bottom:76px;display:flex;justify-content:space-between;align-items:center;
 font-size:25px;font-weight:600;z-index:3}}
.logo{{font-family:'Serif',serif;font-weight:700;font-size:40px;letter-spacing:-.03em;line-height:1}}
.body{{font-size:34px;line-height:1.34;font-weight:400}}
.pill{{display:inline-block;border-radius:999px;padding:8px 22px;font-size:23px;font-weight:600;letter-spacing:.1em;
 text-transform:uppercase;color:#FFF}}
.card{{background:#FFF;border:3px solid {INK};border-radius:18px;padding:24px 28px;color:{INK}}}
.pic{{display:block;width:100%;border:4px solid {INK};border-radius:18px}}
.k{{color:{TEAL}}} .r{{color:{RED}}} .b{{font-weight:600}}
table{{border-collapse:collapse;width:100%}}
td{{padding:12px 4px;font-size:30px;border-bottom:1px solid rgba(10,10,10,.16)}}
td.v{{text-align:right;font-family:'Serif',serif;font-weight:700;font-size:36px}}
tr.top td{{border-top:3px solid {INK}}} tr.last td{{border-bottom:3px solid {INK}}}
th{{text-align:left;font-size:21px;letter-spacing:.12em;text-transform:uppercase;color:{RED};padding:0 4px 8px;font-weight:600}}
</style></head><body>"""


def headline(text, size, mark=RED):
    """Headline in Source Serif, the last character (full stop or question mark) in red."""
    return f'<h1 style="font-size:{size}px">{text[:-1]}<span style="color:{mark}">{text[-1]}</span></h1>'


class Deck:
    def __init__(self, slug, series, total, title):
        self.slug, self.series, self.total, self.title = slug, series, total, title
        self.pages = []          # (kind, html)
        self.drawn = []          # slide numbers that carry a drawn scene or a drawn diagram

    def _frame(self, bg, fg, inner, cue, icon, accent):
        n = len(self.pages) + 1
        return (_css(bg, fg) + f'<div class="slide">'
                f'<div class="hdr"><span style="display:flex;align-items:center;gap:18px"><span class="logo">IB'
                f'<span style="color:{accent}">.</span></span><span style="opacity:.62">{self.series}</span></span>'
                f'<span style="color:{accent}">{n:02d} / {self.total:02d}</span></div>'
                f'{inner}'
                f'<div class="ftr"><span>{HANDLE}</span><span style="display:flex;align-items:center;gap:12px;'
                f'color:{accent}">{cue} {icon}</span></div></div></body></html>')

    def cover(self, art_png, hook, kicker, sub="", art_h=720):
        """The drawn cover: a dark top panel with the hook large, the scene (1080 x art_h) straight under the text in
        the flow (so the drawing can never sit under a word), and the handle and Swipe row on the ink band below it.
        All words inside 120 px; render() refuses a scene that runs into the bottom row."""
        n = len(self.pages) + 1
        size = 104 if len(hook) <= 34 else 92 if len(hook) <= 48 else 80
        art = pathlib.Path(art_png).resolve().as_uri()
        html = (_css(INK, WHITE) +
                f'<div class="slide" style="padding:0;justify-content:flex-start">'
                f'<div class="cz" style="position:absolute;left:{COVER_SAFE}px;right:{COVER_SAFE}px;top:{COVER_SAFE + 10}px;'
                f'display:flex;flex-direction:column;gap:24px">'
                f'<div style="display:flex;justify-content:space-between;align-items:center;font-size:25px;font-weight:600;'
                f'letter-spacing:.13em;text-transform:uppercase"><span style="display:flex;align-items:center;gap:16px">'
                f'<span class="logo">IB<span style="color:{RED}">.</span></span><span style="background:{RED};padding:6px 14px 4px;'
                f'border-radius:8px">{kicker}</span></span><span style="color:{RED}">{n:02d} / {self.total:02d}</span></div>'
                f'<h1 style="font-size:{size}px">{hook[:-1]}<span style="color:{RED}">{hook[-1]}</span></h1>'
                + (f'<div style="font-size:32px;font-weight:500;color:rgba(255,255,255,.82)">{sub}</div>' if sub else '')
                + f'<div class="art" style="margin:6px -{COVER_SAFE}px 0;height:{art_h}px;flex:none;position:relative;'
                f'background:url(\'{art}\') center/cover"><div style="position:absolute;inset:0;background:linear-gradient(180deg,'
                f'{INK} 0%,rgba(10,10,10,0) 7%,rgba(10,10,10,0) 95%,{INK} 100%)"></div></div></div>'
                f'<div style="position:absolute;left:{COVER_SAFE}px;right:{COVER_SAFE}px;bottom:{COVER_SAFE + 10}px;display:flex;'
                f'justify-content:space-between;align-items:center;font-size:25px;font-weight:600;z-index:3"><span>{HANDLE}</span>'
                f'<span style="display:flex;align-items:center;gap:12px;color:#fff;background:{RED};padding:6px 14px;'
                f'border-radius:10px">Swipe {ARROW}</span></div></div></body></html>')
        self.drawn.append(n)
        self.pages.append(("cover", html))
        return self

    def slide(self, bg, fg, inner, cue="Swipe", icon=ARROW, accent=RED, drawn=False):
        n = len(self.pages) + 1
        if drawn:
            self.drawn.append(n)
        self.pages.append(("body", self._frame(bg, fg, inner, cue, icon, accent)))
        return self

    # ---- render and check

    def render(self):
        from playwright.sync_api import sync_playwright
        work = OUT / self.slug
        work.mkdir(parents=True, exist_ok=True)
        dst = DECKS / self.slug
        dst.mkdir(parents=True, exist_ok=True)
        paths, problems = [], []
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": SW, "height": SH})
            for i, (kind, doc) in enumerate(self.pages, 1):
                src = work / f"s{i:02d}.html"
                src.write_text(doc)
                pg.goto(src.as_uri())
                pg.evaluate("document.fonts.ready")
                pg.wait_for_timeout(150)
                boxes = pg.evaluate("""(() => { const out = [];
                  const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
                  while (w.nextNode()) { const n = w.currentNode; if (!n.textContent.trim()) continue;
                    const r = document.createRange(); r.selectNodeContents(n);
                    for (const b of r.getClientRects()) out.push({t: n.textContent.trim().slice(0, 30),
                      x0: b.left, y0: b.top, x1: b.right, y1: b.bottom}); }
                  const sv = [...document.querySelectorAll('svg text')].map(e => { const b = e.getBoundingClientRect();
                    return {t: e.textContent.slice(0, 30), x0: b.left, y0: b.top, x1: b.right, y1: b.bottom}; });
                  const ov = [...document.querySelectorAll('.slide *')].filter(e => e.scrollWidth > e.clientWidth + 2 &&
                    getComputedStyle(e).overflow !== 'visible').map(e => e.className || e.tagName);
                  const art = document.querySelector('.art'); const ab = art ? art.getBoundingClientRect().bottom : 0;
                  return {art: ab, text: out, svg: sv, overflow: ov, fonts: [...document.fonts].filter(f => f.status === 'loaded').length}; })()""")
                jpg_png = work / f"{self.slug}-{i:02d}.png"
                pg.screenshot(path=str(jpg_png))
                m = COVER_SAFE if kind == "cover" else None
                for bx in boxes["text"] + boxes["svg"]:
                    if m is not None:
                        bad = bx["x0"] < m - 1 or bx["x1"] > SW - m + 1 or bx["y0"] < m - 1 or bx["y1"] > SH - m + 1
                    else:
                        bad = bx["x0"] < BODY_SAFE[1] or bx["x1"] > SW - BODY_SAFE[1] or bx["y0"] < BODY_SAFE[0] or bx["y1"] > SH - BODY_SAFE[0]
                    if bad:
                        problems.append(f"slide {i}: text outside the safe area: {bx['t']!r} "
                                        f"({bx['x0']:.0f},{bx['y0']:.0f})-({bx['x1']:.0f},{bx['y1']:.0f})")
                if kind == "cover" and boxes["art"] > SH - COVER_SAFE - 50:
                    problems.append(f"slide {i}: the cover scene runs into the bottom row (ends at {boxes['art']:.0f} px)")
                if boxes["fonts"] < 2:
                    problems.append(f"slide {i}: brand fonts not loaded ({boxes['fonts']})")
                im = Image.open(jpg_png).convert("RGB")
                if im.size != (SW, SH):
                    problems.append(f"slide {i}: {im.size}")
                jpg = dst / f"{self.slug}-{i:02d}.jpg"
                im.save(jpg, quality=92, optimize=True)
                jpg_png.unlink()
                paths.append(jpg)
            b.close()
        if len(paths) != self.total:
            problems.append(f"{len(paths)} slides, expected {self.total}")
        if not 6 <= self.total <= 10:
            problems.append(f"{self.total} slides: the format is 6 to 10")
        if len(set(self.drawn)) * 2 < self.total:
            problems.append(f"only {len(set(self.drawn))} of {self.total} slides drawn (at least half)")
        if 1 not in self.drawn:
            problems.append("the cover is not drawn")
        for pth in paths:
            if pth.stat().st_size > 8_000_000:
                problems.append(f"{pth.name}: over 8 MB")
        self.paths, self.problems = paths, problems
        return paths, problems


def contact_sheet(paths, out, cols=4, w=270):
    """A contact sheet of a deck (or of several), so every slide is looked at together."""
    h = round(w * SH / SW)
    rows = (len(paths) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * (w + 12) + 12, rows * (h + 12) + 12), "#DDD8D0")
    for k, pth in enumerate(paths):
        im = Image.open(pth).convert("RGB").resize((w, h), Image.LANCZOS)
        sheet.paste(im, (12 + (k % cols) * (w + 12), 12 + (k // cols) * (h + 12)))
    sheet.save(out, quality=88)
    return out


# ------------------------------------------------------------------------------------------- captions

def caption_check(text, hashtags=4):
    """The plan's caption rules, measured: hook line under 125 characters, one share line ("Send this to"), exactly
    `hashtags` hashtags on their own last line, no em dash, no link."""
    problems = []
    first = text.split("\n")[0]
    if len(first) >= 125:
        problems.append(f"hook line {len(first)} characters (must be under 125)")
    if text.count("Send this to") != 1:
        problems.append("needs exactly one share line 'Send this to ...'")
    last = text.strip().split("\n")[-1]
    tags = [w for w in last.split() if w.startswith("#")]
    if len(tags) != hashtags or len(tags) != len(last.split()):
        problems.append(f"last line must be {hashtags} hashtags only, got {last!r}")
    if text.count("#") != hashtags:
        problems.append("hashtags outside the last line")
    if "\u2014" in text or "\u2013" in text:
        problems.append("em or en dash")
    if "http" in text or "www." in text:
        problems.append("link in the caption")
    if len(text) > 2200:
        problems.append("over 2,200 characters")
    return problems
