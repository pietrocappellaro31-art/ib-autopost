"""
Test for scene pack SP2 (trading_floor_rows). Renders the demo shots in Chromium and fails on any page error, a
blank or near-black still, a layer that can blur, a pose field the rig does not know, a hand that misses its
target, a wall clock that disagrees with zoneinfo, a floor shot whose faces fall into the caption band, a headline
wider than its panel, a clipPath id repeated across shots (blank screens), screens that do not move, or a preview
over 1 MB.

    python3 build/scene_pack/test_trading_floor_rows.py        (also runs under pytest)
"""

import math
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

import cine as C                                                         # noqa: E402
import trading_floor_rows as TF                                          # noqa: E402
from reel_film import check_shots, full_frame_check, ACTION_BOTTOM       # noqa: E402

RIG_FIELDS = set(re.search(r"const BASE = \{(.*?)\};", C.RUNTIME, re.S).group(1).replace("\n", " ").split(","))
RIG_FIELDS = {f.split(":")[0].strip() for f in RIG_FIELDS if ":" in f}


def test_pose_fields_known_to_rig():
    for name, p in TF.TRADER_POSES.items():
        assert not set(p) - RIG_FIELDS, f"{name}: {set(p) - RIG_FIELDS}"
        for f in ("shF", "shB"):                       # keys never spin an arm the long way round
            assert -90 <= p[f] <= 270, (name, f, p[f])


def test_hands_reach_their_targets():
    """reach() is two-bone IK; hand() is the rig's forward formula. The phone sits at the ear, both hands on the
    head, within 2 rig units (the hand is about 12 across)."""
    p = TF.TRADER_POSES
    for (sh, el), target, shoulder in (((p["phone"]["shF"], p["phone"]["elF"]), TF.EAR, TF.SHOULDER_F),
                                       ((p["hands_head"]["shF"], p["hands_head"]["elF"]), TF.HEAD_TOP, TF.SHOULDER_F),
                                       ((p["hands_head"]["shB"], p["hands_head"]["elB"]), (TF.HEAD_TOP[0] - 10, TF.HEAD_TOP[1] + 4), TF.SHOULDER_B)):
        hx, hy = TF.hand(sh, el, shoulder)
        assert math.hypot(hx - target[0], hy - target[1]) < 2, (sh, el, hx, hy, target)


def test_clocks_match_zoneinfo():
    """9:30 in New York on Monday 14 Dec 2026 (EST, UTC-5): London GMT (UTC+0) 14:30, Hong Kong (UTC+8) 22:30,
    Tokyo (UTC+9) 23:30. In July (EDT, BST) London is still 5 hours ahead, Hong Kong 12 and Tokyo 13."""
    assert TF.clock_times() == [("NEW YORK", 9, 30), ("LONDON", 14, 30), ("HONG KONG", 22, 30), ("TOKYO", 23, 30)]
    assert TF.clock_times((9, 30), (2027, 7, 12)) == [("NEW YORK", 9, 30), ("LONDON", 14, 30), ("HONG KONG", 21, 30), ("TOKYO", 22, 30)]
    # 15 Mar 2027: the US has been on EDT since 14 Mar, the UK goes to BST only on 28 Mar, so London is 4 hours ahead
    assert TF.clock_times((9, 30), (2027, 3, 15))[1] == ("LONDON", 13, 30)


def test_floor_layout():
    """In the floor shot the rows climb the frame back to front, every face above the caption band, the wall above
    the back row."""
    L = TF.check_layout()
    assert 0 < L["wall_top"] < L["band_bottom"] < L["back"] < L["mid"] < L["front"] < ACTION_BOTTOM, L
    for name, R in TF.ROWS.items():
        xs = R["xs"]
        gaps = [b - a for a, b in zip(xs, xs[1:])]
        assert min(gaps) >= 400 * R["scale"] - 1e-6, (name, gaps)          # a desk depth: no monitors over the next face


def test_flash_fits_panel():
    hx, hy, hw, hh = TF.HEADLINE
    for text in ("ALDR AGREES TO BUY BKRN", "RATES", "EXTRAORDINARILY LONG HEADLINE HERE"):
        _, _, info = TF.flash(text, 0)
        widest = max(len(s) for s in info["lines"]) * .62 * info["size"]
        assert widest <= hw - 40 + 1e-6 and len(info["lines"]) <= 2, (text, info)
        assert info["size"] * 1.08 * len(info["lines"]) < hh * .8


def test_keys_in_order():
    for keys in (TF.type_keys(0, 2, seed=3), TF.look_keys(1.0, "point_up", lead=.3), TF.look_keys(.2, back=False),
                 TF.look_keys(2.0, "hands_head", hold=1.0)):
        ts = [k[0] for k in keys]
        assert ts == sorted(ts) and len(set(ts)) == len(ts), ts
    lag = TF.ripple({s: (x, g) for s, (_, x, g) in TF.seats().items()}, 1.0, "F2")
    assert lag["F2"] == 0 and all(v >= 0 for v in lag.values()) and max(lag.values()) < 2.0, lag


def test_no_blur_unique_clips():
    shots = TF.demo_shots()
    assert check_shots(shots) == []
    html, _ = C.film_html(shots, 1080, 1920, mark=False)
    ids = re.findall(r'<clipPath id="([^"]+)"', html)
    dup = {i for i in ids if ids.count(i) > 1}
    assert ids and not dup, sorted(dup)[:5]


def test_render_motion_and_preview():
    from playwright.sync_api import sync_playwright
    from PIL import Image
    import numpy as np
    work = HERE / "work"
    work.mkdir(exist_ok=True)
    html, total = C.film_html(TF.demo_shots(), 1080, 1920, mark=False)
    src = work / "test_tfr.html"
    src.write_text(html)
    errors, outs = [], {}
    times = sorted({0.0, *TF.PREVIEW_TIMES, 1.9, round(total - .05, 2)})
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto(src.resolve().as_uri())
        pg.evaluate("document.fonts.ready")
        for t in times:
            pg.evaluate(f"seek({t})")
            o = work / f"test_tfr-{t:05.2f}.png"
            pg.screenshot(path=str(o))
            outs[t] = o
        b.close()
    assert not errors, errors
    arr = {t: np.asarray(Image.open(o).convert("RGB")).astype(float) for t, o in outs.items()}
    for t, a in arr.items():
        assert a.mean(axis=2).std() > 12, f"{t}: flat frame"
        # the screens read in every shot: ticker green and red pixels are present (blank monitors had none)
        green = ((a[..., 1] > 180) & (a[..., 0] < 170) & (a[..., 2] < 190)).mean()
        red = ((a[..., 0] > 220) & (a[..., 1] < 170) & (a[..., 2] < 160)).mean()
        assert green > .002 and red > .002, f"{t}: screens look blank (green {green:.4f}, red {red:.4f})"
    bad = [r for r in full_frame_check(list(outs.values())) if r["dark"] > .25]
    assert not bad, bad
    # the floor shot is alive at a held camera: tickers, lines and typing change the picture between 1.4 and 1.9 s
    diff = np.abs(arr[1.4] - arr[1.9]).mean(axis=2)
    assert (diff > 25).mean() > .01, f"floor shot too still ({(diff > 25).mean():.4f} of pixels changed)"
    out, _, _ = TF.preview()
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
