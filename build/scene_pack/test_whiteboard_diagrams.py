"""
Test for scene pack SP3 (whiteboard_diagrams). Every number on the four boards is worked again here with separate
formulas; the hand's tip must sit on the ink while it draws; links must not cross; every word and number must stay
inside the content box and the content box inside Instagram's safe area; then the demo renders in Chromium with no
page error, no blur, ink that grows while the hand draws, unique ids across shots, and a preview under 1 MB.

    python3 build/scene_pack/test_whiteboard_diagrams.py        (also runs under pytest)
"""

import math
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

import cine as C                                          # noqa: E402
import whiteboard_diagrams as WB                          # noqa: E402
from reel_film import check_shots, full_frame_check       # noqa: E402

M = WB.MINUS


def _texts(svg):
    return re.findall(r"<text [^>]*>([^<]*)</text>", svg)


def test_ev_bridge_numbers():
    """800 equity + 300 debt + 50 minority interest - 150 cash = 1,000 enterprise value."""
    b = WB.ev_bridge(WB.Pen("t1"))
    assert b["info"]["ev"] == 800 + 300 + 50 - 150 == 1000
    assert [r["text"] for r in b["info"]["rows"]] == ["800", "+300", "+50", f"{M}150", "1,000"]
    assert f"EV = equity + debt + minorities {M} cash" in _texts(b["svg"])


def test_dcf_numbers():
    """End-year discounting at 10%: 100/1.1 = 90.91, 110/1.21 = 90.91, 120/1.331 = 90.16, 130/1.4641 = 88.79,
    140/1.61051 = 86.93. Terminal value at the end of year 5 = 140 x 1.02 / (0.10 - 0.02) = 1,785, worth
    1,785 / 1.61051 = 1,108.34 today. EV = 447.70 + 1,108.34 = 1,556.04; terminal value 71.2% of it."""
    d = WB.dcf_numbers()
    df = [1.0]
    for _ in range(5):
        df.append(df[-1] * 1.1)
    pv = [100 / df[1], 110 / df[2], 120 / df[3], 130 / df[4], 140 / df[5]]
    for a, b in zip(d["pv"], pv):
        assert abs(a - b) < 1e-9
    assert abs(d["tv"] - 1785.0) < 1e-9
    assert abs(d["pv_tv"] - 1785.0 / df[5]) < 1e-9 and abs(d["pv_tv"] - 1108.34) < .01
    assert abs(d["ev"] - 1556.04) < .01 and abs(d["tv_share"] - .7123) < .0001
    b = WB.dcf_waterfall(WB.Pen("t2"))
    texts = [r["text"] for r in b["info"]["rows"]]
    assert texts == ["91", "+91", "+90", "+89", "+87", "+1,108", "1,556"]
    # the board's rounded parts add up to the board's rounded total (no visible rounding gap)
    parts = [int(t.replace("+", "").replace(",", "")) for t in texts[:-1]]
    assert sum(parts) == int(texts[-1].replace(",", ""))
    assert "Terminal value = 71% of EV" in _texts(b["svg"])
    assert "Illustrative: FCF 100 to 140, WACC 10%, growth 2%" in _texts(b["svg"])


def test_lbo_numbers():
    """Buy at 10x 100 EBITDA = 1,000 EV with 600 debt: 400 equity. Sell at 11x 150 = 1,650 with 300 debt: 1,350.
    Gain 950 = EBITDA growth (150 - 100) x 10 = 500 + multiple (11 - 10) x 150 = 150 + paydown 600 - 300 = 300.
    MOIC 1,350 / 400 = 3.375x; IRR = 3.375 ** (1/5) - 1 = 27.54%."""
    d = WB.lbo_numbers()
    assert d["eq_in"] == 400 and d["eq_out"] == 1350
    assert d["eq_in"] + d["growth"] + d["multiple"] + d["paydown"] == d["eq_out"]
    assert (d["growth"], d["multiple"], d["paydown"]) == (500, 150, 300)
    assert abs(d["moic"] - 3.375) < 1e-12
    assert abs((1 + d["irr"]) ** 5 - d["moic"]) < 1e-9 and abs(d["irr"] - .2754) < .0001
    b = WB.lbo_returns(WB.Pen("t3"))
    assert [r["text"] for r in b["info"]["rows"]] == ["400", "+500", "+150", "+300", "1,350"]
    assert "3.4x money, 27.5% IRR over 5 years" in _texts(b["svg"])
    # a deal where the multiple contracts: the row says so and takes value away
    d2 = WB.lbo_numbers(mult_out=9.0)
    b2 = WB.lbo_returns(WB.Pen("t4"), mult_out=9.0)
    assert d2["multiple"] == -150 and b2["info"]["rows"][2]["label"] == "Multiple contraction"
    assert b2["info"]["rows"][2]["text"] == f"{M}150" and b2["info"]["level"] == d2["eq_out"] == 1050


def test_bridge_levels():
    rows = [("Start", 100, "total", None), ("Out", 30, "down", None), ("In", 5, "up", 20), ("End", None, "sum", None)]
    b = WB.bridge(WB.Pen("t5"), WB.CONTENT, rows, title="x")
    r = b["info"]["rows"]
    assert [(x["lo"], x["hi"]) for x in r] == [(0, 100), (70, 100), (70, 75), (0, 75)] and b["info"]["level"] == 75
    assert "answer" in b["rects"] and b["end"] > 0


def _expected(m, t):
    pts = m["pts"]
    for (ta, xa, ya), (tb, xb, yb) in zip(pts, pts[1:]):
        if ta <= t <= tb:
            q = (t - ta) / max(tb - ta, 1e-9)
            return xa + (xb - xa) * q, ya + (yb - ya) * q
    return pts[-1][1:]


def test_hand_tip_on_the_ink():
    """At a quarter, half and three quarters of every stroke, and at its end, the hand's tip is within half a unit
    of where the ink has got to; long idle gaps send it to rest, off the board."""
    for pen, b in WB.demo_boards():
        keys = pen.keys()
        ts = [k[0] for k in keys]
        assert ts == sorted(ts) and len(set(ts)) == len(ts)
        for m in pen.moves:
            for f in (.25, .5, .75, 1.0):
                t = m["t0"] + (m["t1"] - m["t0"]) * f - (1e-4 if f == 1.0 else 0)
                ex, ey = _expected(m, t)
                tx, ty = C._keyed_py(keys, t)
                assert math.hypot(tx - ex, ty - ey) < .5, (pen.uid, m["t0"], f, (tx, ty), (ex, ey))
        assert C._keyed_py(keys, 0.0) == list(WB.REST)
        assert C._keyed_py(keys, b["end"] + 3) == list(WB.REST)


def test_pen_refuses_overlap():
    p = WB.Pen("t6")
    p.stroke([(0, 0), (10, 0)], 0, 1)
    p.stroke([(0, 0), (10, 0)], .5, 1.5)
    try:
        p.keys()
    except ValueError:
        return
    raise AssertionError("overlapping moves accepted")


def _cross(p1, p2, p3, p4):
    d = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])      # noqa: E731
    return d(p3, p4, p1) * d(p3, p4, p2) < 0 and d(p1, p2, p3) * d(p1, p2, p4) < 0


def test_links_do_not_cross():
    L = WB.statements_layout()
    paths = L["paths"]
    for i in range(len(paths)):
        for j in range(i + 1, len(paths)):
            for a, b in zip(paths[i], paths[i][1:]):
                for c, d in zip(paths[j], paths[j][1:]):
                    assert not _cross(a, b, c, d), (WB.LINKS[i][:2], WB.LINKS[j][:2])
    # and every curve stays inside the content box
    x0, y0, w, h = WB.CONTENT
    for pth in paths:
        assert all(x0 <= x <= x0 + w and y0 <= y <= y0 + h for x, y in pth)


def test_content_in_safe_area():
    """The content box's corners stay inside the safe area for the whole board camera move."""
    ax0, ay0, ax1, ay1 = WB.SAFE_AREA
    x0, y0, w, h = WB.CONTENT
    for k in WB.cam("board", 6.0) + WB.cam("wide", 6.0)[-1:]:
        for x, y in ((x0, y0), (x0 + w, y0), (x0, y0 + h), (x0 + w, y0 + h)):
            sx, sy = WB.to_screen(x, y, k[1:4])
            assert ax0 - .5 <= sx <= ax1 + .5 and ay0 - .5 <= sy <= ay1 + .5, (k, x, y, sx, sy)


def test_no_blur_unique_ids_no_dashes():
    shots = WB.demo_shots()
    assert check_shots(shots) == []
    html, _ = C.film_html(shots, 1080, 1920, mark=False)
    # the ids the pens make (text ids that highlighters and carets look up) and any clipPath are unique per shot;
    # shared gradient defs repeat in every set, as in reel_film's, and paint the same from any copy
    ids = re.findall(r'\bid="(wb\d+-[^"]+)"', html) + re.findall(r'<clipPath id="([^"]+)"', html)
    dup = {i for i in ids if ids.count(i) > 1}
    assert len(ids) > 40 and not dup, sorted(dup)[:5]
    src = (HERE / "whiteboard_diagrams.py").read_text()
    assert "—" not in src and "–" not in src


def test_render_ink_motion_bounds_and_preview():
    from playwright.sync_api import sync_playwright
    from PIL import Image
    import numpy as np
    work = HERE / "work"
    work.mkdir(exist_ok=True)
    shots = WB.demo_shots()
    html, total = C.film_html(shots, 1080, 1920, mark=False)
    src = work / "test_wbd.html"
    src.write_text(html)
    starts = [sum(WB.DEMO_DURS[:k]) for k in range(4)]
    times = sorted({0.0, *WB.preview_times(), *(s + d - .05 for s, d in zip(starts, WB.DEMO_DURS)),
                    starts[2] + .02, starts[2] + 6.0, starts[2] + 6.5})
    errors, outs, boxes = [], {}, []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto(src.resolve().as_uri())
        pg.evaluate("document.fonts.ready")
        for t in times:
            pg.evaluate(f"seek({t})")
            o = work / f"test_wbd-{t:06.2f}.png"
            pg.screenshot(path=str(o))
            outs[round(t, 2)] = o
        for i in range(len(shots)):
            pg.evaluate(f"seek({starts[i] + 1})")
            boxes.append(pg.evaluate(f"""[...document.querySelectorAll('#shot{i} text')].map(t => {{
                const r = t.getBBox(); return [t.textContent, r.x, r.y, r.width, r.height]; }})"""))
        b.close()
    assert not errors, errors
    # every word and number on the boards lies inside the content box (2 units of slack for glyph overhang)
    x0, y0, w, h = WB.CONTENT
    for i, bx in enumerate(boxes):
        assert len(bx) > 10, (i, len(bx))
        for text, x, y, bw, bh in bx:
            assert x0 - 2 <= x and x + bw <= x0 + w + 2 and y0 - 2 <= y and y + bh <= y0 + h + 2, (i, text, x, y, bw, bh)
    arr = {t: np.asarray(Image.open(o).convert("RGB")).astype(float) for t, o in outs.items()}
    for t, a in arr.items():
        assert a.mean(axis=2).std() > 12, f"{t}: flat frame"
    bad = [r for r in full_frame_check(list(outs.values())) if r["dark"] > .25]
    assert not bad, bad

    def ink(a):              # marker ink in the safe area: dark, or saturated blue / green / red
        ax0, ay0, ax1, ay1 = WB.SAFE_AREA
        a = a[ay0:ay1, ax0:ax1]
        mx, mn = a.max(axis=2), a.min(axis=2)
        return float(((mx < 90) | ((mx - mn) > 90)).mean())
    # the DCF board (drawn from 0.4 s), with the hand off frame: blank as the shot opens, inked when it is done
    t0, t_end = round(starts[2] + .02, 2), round(starts[2] + WB.DEMO_DURS[2] - .05, 2)
    assert ink(arr[t0]) < .01 and ink(arr[t_end]) > ink(arr[t0]) + .03, (ink(arr[t0]), ink(arr[t_end]))
    # and the picture moves while the hand draws (held board camera)
    t2, t3 = round(starts[2] + 6.0, 2), round(starts[2] + 6.5, 2)
    diff = np.abs(arr[t2] - arr[t3]).mean(axis=2)
    assert (diff > 25).mean() > .01, f"board too still ({(diff > 25).mean():.4f})"
    out, _, _ = WB.preview()
    assert out.exists() and out.stat().st_size < 1_000_000, out.stat().st_size
    with Image.open(out) as im:
        assert im.size == (1080, 1920)


if __name__ == "__main__":
    n = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            n += 1
            print("PASS", name)
    print(f"{n} tests passed")
