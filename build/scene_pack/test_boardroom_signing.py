"""
Test for scene pack SP4 (boardroom_signing). Works every placed hand again by forward kinematics, checks the rendered
hands in Chromium against those numbers, the faces against Instagram's safe area, the table's parallax, the flash
limits, the page and screen text inside their boxes, the pen's nib on the ink, unique ids, no blur, sound names that
sfx knows, motion, and the preview size.

    python3 build/scene_pack/test_boardroom_signing.py        (also runs under pytest)
"""

import math
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

import cine as C                                      # noqa: E402
import sfx                                            # noqa: E402
import boardroom_signing as BR                        # noqa: E402
import whiteboard_diagrams as WB                      # noqa: E402
from reel_film import check_shots, full_frame_check, ACTION_BOTTOM, SAFE   # noqa: E402
from trading_floor_rows import hand, SHOULDER_F, SHOULDER_B               # noqa: E402

RIG_FIELDS = set(re.search(r"const BASE = \{(.*?)\};", C.RUNTIME, re.S).group(1).replace("\n", " ").split(","))
RIG_FIELDS = {f.split(":")[0].strip() for f in RIG_FIELDS if ":" in f}


def _all_keys():
    ks = []
    for side in "ab":
        ks += BR.sign_keys(.3, 2.0, side) + BR.shake_keys(.2, side) + BR.clap_keys(1, 2, side)
        ks += [[0, BR.seated_pose(n, side)] for n in BR.SEATED_POSES]
    return ks


def test_pose_fields_and_key_order():
    for k in _all_keys():
        unknown = set(k[1]) - RIG_FIELDS
        assert not unknown, unknown
    for keys in (BR.sign_keys(.3, 2.0, "a"), BR.shake_keys(.2, "b"), BR.clap_keys(1.0, 2.0, "a")):
        ts = [k[0] for k in keys]
        assert ts == sorted(ts), ts


def test_ik_round_trip():
    # to_torso and to_world are inverses (any lean, either facing, any scale)
    for args in ((800, 1060, 1, 1.0, 80, 16), (1120, 1060, -1, 1.0, 0, 3), (640, 1040, 1, .96, 0, -7)):
        p = (937.0, 871.0)
        q = BR.to_world(BR.to_torso(p, *args), *args)
        assert math.hypot(q[0] - p[0], q[1] - p[1]) < 1e-9


def test_signing_hand_on_the_folio():
    # every signing key puts the pen hand on scribble_path, worked again from the angles (cine's arm chain)
    for side in "ab":
        keys = BR.sign_keys(.3, 2.0, side)[2:-1]
        wx, wy = BR._write_point(side)
        n = len(keys)
        for i, (t, p, *_) in enumerate(keys, 1):
            hx, hy = BR.to_world(hand(p["shF"], p["elF"]), BR.X[side], BR.GROUND, BR.DIR[side], 1.0, p["rootY"], p["lean"])
            dx, dy = BR.scribble_path(i / n)
            assert math.hypot(hx - (wx + BR.DIR[side] * dx), hy - (wy + dy)) < .5, (side, t, hx, hy)
        # the hand rides above the folio top (TABLE_Y - 14), never into the table
        assert all(BR.to_world(hand(p["shF"], p["elF"]), BR.X[side], BR.GROUND, BR.DIR[side], 1, p["rootY"], p["lean"])[1] < BR.TABLE_Y - 14
                   for _, p, *_ in keys)
        rest = BR.seated_pose("sign_rest", side)
        bx, by = BR.to_world(hand(rest["shB"], rest["elB"], SHOULDER_B), BR.X[side], BR.GROUND, BR.DIR[side], 1, rest["rootY"], rest["lean"])
        assert abs(by - (BR.WRITE_Y + 2)) < .5 and abs(bx - (BR.X[side] + BR.DIR[side] * (BR.WRITE_FWD - 34))) < .5


def test_handshake_hands_meet():
    ka, kb = BR.shake_keys(.2, "a"), BR.shake_keys(.2, "b")
    _, t_pump, t_end, _ = BR.shake_times(.2)
    pumps = [(k, j) for k, j in zip(ka, kb) if t_pump - 1e-6 <= k[0] <= t_end + 1e-6]
    assert len(pumps) == 2 * BR.SHAKE["pumps"] + 1
    for k, j in pumps:
        assert k[0] == j[0]
        ha, hb = BR.hand_world(k[1], "a"), BR.hand_world(j[1], "b")
        assert abs(ha[0] - BR.MID) < .5 and abs(hb[0] - BR.MID) < .5, (ha, hb)
        assert math.hypot(ha[0] - hb[0], ha[1] - hb[1]) < .5, (ha, hb)
        assert BR.SHAKE_Y - .5 < ha[1] < BR.SHAKE_Y + 8.5
    # they stand where the step ends, a hand's reach apart
    assert BR.shake_pos(.2, "a")[-1][1] == BR.shake_x("a") and BR.shake_x("b") - BR.shake_x("a") == 2 * BR.SHAKE_FWD


def test_claps_meet():
    together = [k for k in BR.clap_keys(1.0, 2.0, "a")[2:-1:2]]
    assert len(together) >= 3
    for _, p, *_ in together:
        f, b = hand(p["shF"], p["elF"], SHOULDER_F), hand(p["shB"], p["elB"], SHOULDER_B)
        assert math.hypot(f[0] - b[0], f[1] - b[1]) < 6.5, (f, b)          # palms 2 x 2 px apart round CLAP_AT


def test_faces_in_the_safe_area_and_table_parallax():
    seated_head, standing_head = BR.GROUND - 285, BR.GROUND - 330
    for name, heads in (("two", [seated_head]), ("a", [seated_head]), ("b", [seated_head]),
                        ("wide", [seated_head, standing_head, BR.ADVISER_GROUND - 330 * BR.ADVISER_SCALE]),
                        ("shake", [standing_head])):
        for k in BR.cam(name, 3.0):
            for y in heads:
                sy = BR.screen_xy(960, y, BR.ACTOR_Z, k[1:4])[1]
                assert SAFE["top"] < sy < ACTION_BOTTOM - 150, (name, y, sy)
            # the table edge may ride up over the people by parallax: at most 4 world px in any camera
            a = BR.screen_xy(900, BR.TABLE_Y, BR.ACTOR_Z, k[1:4])[1]
            t = BR.screen_xy(900, BR.TABLE_Y, BR.TABLE_Z, k[1:4])[1]
            s = (1 + (k[3] - 1) * BR.ACTOR_Z) * 1920 / 1080
            assert abs(t - a) / s < 4.0, (name, (t - a) / s)


def test_flash_limits():
    for bad in ([1.0, 1.2], [0.0, 0.3]):
        try:
            BR.flashes(bad)
        except ValueError:
            continue
        raise AssertionError(f"accepted {bad}")
    try:
        BR.flashes([1.0], peak=.6)
        raise AssertionError("accepted a bright flash")
    except ValueError:
        pass
    html = "".join(s for _, s in [BR.flashes([1.0, 1.4, 1.9])])
    peaks = [float(v) for v in re.findall(r'\[[\d.]+, ([\d.]+), "lin"\]', html)]
    assert peaks and max(peaks) <= BR.MAX_FLASH


def test_pen_on_ink_and_page_text_fits():
    pen = BR.SignPen("t")
    pg = BR.page(pen, t_a=.5, t_b=2.5, t_stamp=4.4)
    for m in pen.moves:
        for f in (.25, .5, .75, 1.0):
            t = m["t0"] + (m["t1"] - m["t0"]) * f
            tip = pen.tip(t)
            near = min(math.hypot(tip[0] - x, tip[1] - y) for _, x, y in m["pts"])
            seg = max(math.hypot(b[1] - a[1], b[2] - a[2]) for a, b in zip(m["pts"], m["pts"][1:]))
            assert near <= seg / 2 + .5, (t, tip, near)
    px, py, pw, ph = BR.PAPER
    for key in "ab":
        for stroke in pg["info"][key]["strokes"]:
            assert all(px < x < px + pw and py < y < py + ph for x, y in stroke)
    for line in BR._wrap(BR.WITNESS, 26, pw - 140):
        assert WB.textw(line, 26, "Serif") <= pw - 140
    names = [e[0] for e in pg["events"] + BR.sign_events(0, 1) + BR.toy_events(0)]
    assert set(names) <= set(sfx.FOLEY), set(names) - set(sfx.FOLEY)
    for co in (BR.ACQUIRER, BR.TARGET):                                   # nameplate text fits the tent card
        fs = BR.nameplate_size(co)
        assert fs >= 11 and WB.textw(co.name, fs) + len(co.name) <= BR.NAMEPLATE_TEXT_W + 1e-9, (co.name, fs)


def test_no_blur_unique_ids_no_dashes():
    shots = BR.demo_shots()
    assert check_shots(shots) == []
    html, _ = C.film_html(shots, 1080, 1920, mark=False)
    clips = re.findall(r'<clipPath id="([^"]+)"', html)
    texts = re.findall(r'\bid="(wbid-[^"]+)"', html)
    actors = [s["id"] for sh in shots for s in [a["spec"] for a in sh["actors"]]]
    for ids in (clips, texts, actors):
        assert len(ids) == len(set(ids)), sorted({i for i in ids if ids.count(i) > 1})[:5]
    assert len(clips) >= 4
    for name in (BR.ACQUIRER.name, BR.TARGET.name, BR.ACQUIRER.legal, BR.TARGET.legal):
        assert name in html
    for f in ("boardroom_signing.py", "test_boardroom_signing.py"):
        src = (HERE / f).read_text()
        assert chr(0x2014) not in src and chr(0x2013) not in src


def test_render_hands_text_motion_and_preview():
    from playwright.sync_api import sync_playwright
    from PIL import Image
    import numpy as np
    work = HERE / "work"
    work.mkdir(exist_ok=True)
    shots = BR.demo_shots()
    html, total = C.film_html(shots, 1080, 1920, mark=False)
    src = work / "test_brs.html"
    src.write_text(html)
    st = BR.demo_starts()
    _, t_pump, _, _ = BR.shake_times(.2)
    times = sorted({0.0, *BR.preview_times(), total - .05, st[1] + 1.2, st[1] + 1.7, st[2] + .05, st[2] + 2.2,
                    st[3] + t_pump + .1 + .04})
    hand_js = """([id]) => { const g = document.getElementById(id); const e = g.querySelector('.elF > g[transform="translate(0,70)"] ellipse');
        const m = g.ownerSVGElement.getScreenCTM().inverse().multiply(e.getScreenCTM()); return [m.e, m.f]; }"""
    errors, outs = [], {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto(src.resolve().as_uri())
        pg.evaluate("document.fonts.ready")
        for t in times:
            pg.evaluate(f"seek({t})")
            o = work / f"test_brs-{t:06.2f}.png"
            pg.screenshot(path=str(o))
            outs[round(t, 2)] = o
        # rendered hands where the python worked them (idle sway is at most 1.2 degrees: a few px)
        pg.evaluate(f"seek({st[3] + t_pump + .01})")
        ha, hb = pg.evaluate(hand_js, ["d3a"]), pg.evaluate(hand_js, ["d3b"])
        sign_t = .3 + (2.0 - .3) * .5
        pg.evaluate(f"seek({st[1] + sign_t})")
        hs = pg.evaluate(hand_js, ["d1a"])
        # text boxes: the page's text inside the paper, the screen's inside the screen
        pg.evaluate(f"seek({st[2] + 5.0})")
        page_boxes = pg.evaluate("""[...document.querySelectorAll('#shot2 text')].map(t => { const r = t.getBBox();
            const m = t.ownerSVGElement.getScreenCTM().inverse().multiply(t.getScreenCTM());
            const P = [[r.x, r.y], [r.x + r.width, r.y], [r.x, r.y + r.height], [r.x + r.width, r.y + r.height]]
                .map(([x, y]) => [m.a * x + m.c * y + m.e, m.b * x + m.d * y + m.f]);
            const xs = P.map(p => p[0]), ys = P.map(p => p[1]);
            return [t.textContent, Math.min(...xs), Math.min(...ys), Math.max(...xs) - Math.min(...xs), Math.max(...ys) - Math.min(...ys)]; })""")
        pg.evaluate(f"seek({st[4] + 1.5})")
        scr_boxes = pg.evaluate("""[...document.querySelectorAll('#shot4 g[clip-path] text')].map(t => { const r = t.getBBox();
            const m = t.ownerSVGElement.getScreenCTM().inverse().multiply(t.getScreenCTM());
            return [t.textContent, m.a * r.x + m.e, m.d * r.y + m.f, m.a * r.width, m.d * r.height]; })""")
        b.close()
    assert not errors, errors
    assert math.hypot(ha[0] - hb[0], ha[1] - hb[1]) < 8 and abs(ha[0] - BR.MID) < 6, (ha, hb)
    wx, wy = BR._write_point("a")
    dx, dy = BR.scribble_path(.5)
    assert math.hypot(hs[0] - (wx + dx), hs[1] - (wy + dy)) < 6, hs
    px, py, pw, ph = BR.PAPER
    assert len(page_boxes) >= 10
    for text, x, y, w, h in page_boxes:
        assert px + 10 <= x and x + w <= px + pw - 10 and py <= y and y + h <= py + ph, (text, x, y, w, h)
    sx, sy, sw, sh = BR.SCREEN
    assert len(scr_boxes) >= 4
    for text, x, y, w, h in scr_boxes:
        assert sx - 1 <= x and x + w <= sx + sw + 1 and sy - 1 <= y and y + h <= sy + sh + 1, (text, x, y, w, h)
    arr = {t: np.asarray(Image.open(o).convert("RGB")).astype(float) for t, o in outs.items()}
    for t, a in arr.items():
        assert a.mean(axis=2).std() > 12, f"{t}: flat frame"
        assert a.mean() < 235, f"{t}: washed out"
    bad = [r for r in full_frame_check(list(outs.values())) if r["dark"] > .25]
    assert not bad, bad
    # the signing two-shot moves (pens, heads, dust) and the signature page inks up as it is signed
    d = np.abs(arr[round(st[1] + 1.2, 2)] - arr[round(st[1] + 1.7, 2)]).mean(axis=2)
    assert (d > 25).mean() > .01, f"two-shot too still ({(d > 25).mean():.4f})"

    def blue_ink(a):
        r, g, bl = a[..., 0], a[..., 1], a[..., 2]
        return float((((bl - r) > 40) & (bl < 160) & (g < 110)).mean())     # the blue-black ink (INK_BLUE #1F3A7A)
    i0, i1 = blue_ink(arr[round(st[2] + .05, 2)]), blue_ink(arr[round(st[2] + 2.2, 2)])
    assert i1 > i0 + .002, (i0, i1)
    out, _, _ = BR.preview()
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
