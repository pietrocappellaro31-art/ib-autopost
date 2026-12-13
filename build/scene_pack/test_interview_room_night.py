"""
Test for scene pack SP1 (interview_room_night). Renders the demo shots in Chromium and fails on any page error, a
blank or near-black still, a layer that can blur, a pose field the rig does not know, the "think" hand away from
the chin, talk keys out of order, or a preview over 1 MB.

    python3 build/scene_pack/test_interview_room_night.py        (also runs under pytest)
"""

import math
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

import cine as C                                     # noqa: E402
import interview_room_night as IR                    # noqa: E402
from reel_film import check_shots, full_frame_check  # noqa: E402

RIG_FIELDS = set(re.search(r"const BASE = \{(.*?)\};", C.RUNTIME, re.S).group(1).replace("\n", " ").split(","))
RIG_FIELDS = {f.split(":")[0].strip() for f in RIG_FIELDS if ":" in f}


def test_pose_fields_known_to_rig():
    for table in (IR.CANDIDATE_POSES, IR.INTERVIEWER_POSES):
        for name, p in table.items():
            unknown = set(p) - RIG_FIELDS
            assert not unknown, f"{name}: {unknown}"
    assert set(IR.SEATED) <= RIG_FIELDS


def test_think_hand_at_chin():
    hx, hy = IR.think_hand()
    d = math.hypot(hx - IR.CHIN[0], hy - IR.CHIN[1])
    assert d < 12, f"hand {hx:.1f},{hy:.1f} is {d:.1f} from the chin"


def test_keys_in_order():
    for keys in (IR.talk(0.4, 2.3, "answer"), IR.talk(0, 1.4, "ask"), IR.think_keys(1.0, 2.5)):
        ts = [k[0] for k in keys]
        assert ts == sorted(ts) and len(set(ts)) == len(ts), ts
    assert IR.talk(0, 1, "answer")[-1][1]["mouth"] == 0


def test_no_blur_and_anchors():
    shots = IR.demo_shots()
    assert check_shots(shots) == []
    layers, anc = IR.room()
    assert anc["seat_y"] > anc["desk_y"] and anc["cand_x"] < anc["int_x"]
    assert abs(layers["chairs"][0] - IR.ACTOR_Z) < .02 and abs(layers["floor"][0] - IR.ACTOR_Z) < .03


def test_render_and_preview():
    from playwright.sync_api import sync_playwright
    from PIL import Image
    import numpy as np
    work = HERE / "work"
    work.mkdir(exist_ok=True)
    html, total = C.film_html(IR.demo_shots(), 1080, 1920, mark=False)
    src = work / "test_irn.html"
    src.write_text(html)
    errors, outs = [], []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto(src.resolve().as_uri())
        pg.evaluate("document.fonts.ready")
        for t in [0.0, *IR.PREVIEW_TIMES, total - .05]:
            pg.evaluate(f"seek({t})")
            o = work / f"test_irn-{t:05.2f}.png"
            pg.screenshot(path=str(o))
            outs.append(o)
        b.close()
    assert not errors, errors
    for o in outs:
        a = np.asarray(Image.open(o).convert("L")).astype(float)
        assert a.std() > 12, f"{o.name}: flat frame (std {a.std():.1f})"
    bad = [r for r in full_frame_check(outs) if r["dark"] > .25]
    assert not bad, bad
    out, _, _ = IR.preview()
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
