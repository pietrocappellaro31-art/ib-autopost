"""Measures flashing on the built site against WCAG 2.3.1 (three flashes or below threshold).
    python3 tests/flash.py            films the moving parts of site/dist (add a word to run only the matching ones) in a real browser and counts flashes
A general flash: two opposite changes in relative luminance of 10% or more, the darker below 0.80. A red flash: the same with a saturated red.
Limit: three in any second over a quarter of any 341 x 256 pixel window (at 1024 x 768). Fails on more than three. The count is on the strict side: 8-pixel cells, and text sliding past counts too.
Fast scrolling makes black and white sections slide past, on any website; runs above two also show the count with all animations off."""
import base64
import functools
import http.server
import io
import sys
import threading
from pathlib import Path

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

DIST = Path(__file__).resolve().parent.parent / "site" / "dist"
C = 8  # one cell is 8 x 8 pixels


def lin(a):
    a = a.astype(np.float32) / 255
    return np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)


def flashes(series, times, step, dark=None):
    """Per cell, the most opposite pairs of changes of at least `step` within one second. Follows each cell's running extremes."""
    n, h, w = series.shape
    lo, hi, way = series[0].copy(), series[0].copy(), np.zeros((h, w), np.int8)
    turns = np.zeros((n, h, w), bool)
    for k in range(1, n):
        x = series[k]
        lo, hi = np.minimum(lo, x), np.maximum(hi, x)
        ok = np.ones_like(way, bool) if dark is None else lo < dark
        up, down = (x - lo >= step) & (way != 1) & ok, (hi - x >= step) & (way != -1) & ok
        turns[k] = up | down
        way = np.where(up, 1, np.where(down, -1, way))
        lo, hi = np.where(up | (way == 1) & (x > hi - 1e-9), np.where(up, x, lo), lo), hi
        hi = np.where(up | down, x, hi)
        lo = np.where(up | down, x, lo)
    best = np.zeros((h, w), np.int16)
    j = 0
    run = np.zeros((h, w), np.int16)
    for k in range(n):
        run += turns[k]
        while times[k] - times[j] > 1:
            run -= turns[j]
            j += 1
        best = np.maximum(best, run)
    return best // 2


def worst(count, need=.25):
    """The highest count reached at the same time by a quarter of some 341 x 256 window."""
    for f in range(int(count.max()), 0, -1):
        m = np.pad((count >= f).astype(np.int32).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
        a, b = min(256 // C, count.shape[0]), min(341 // C, count.shape[1])
        s = m[a:, b:] - m[:-a, b:] - m[a:, :-b] + m[:-a, :-b]
        if s.max() >= need * (256 // C) * (341 // C):
            return f
    return 0


def main(only=""):
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    handler = functools.partial(Quiet, directory=str(DIST))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    base, bad = f"http://127.0.0.1:{srv.server_port}", 0

    def wheel(pg, n=22, d=260):
        for _ in range(n):
            pg.mouse.wheel(0, d)
            pg.wait_for_timeout(170)

    def tap(sel, n, gap):
        def f(pg):
            pg.locator(sel).first.scroll_into_view_if_needed()
            pg.wait_for_timeout(500)
            for _ in range(n):
                el = pg.locator(sel).first
                if el.is_visible() and el.is_enabled():
                    el.evaluate("e=>e.click()")
                pg.wait_for_timeout(gap)
        return f

    def cards(pg):
        pg.click("[data-go]")
        for _ in range(8):
            pg.keyboard.press("Space")
            pg.wait_for_timeout(260)
            pg.keyboard.press("2")
            pg.wait_for_timeout(260)

    def sliders(pg):
        el = pg.locator(".cs input").nth(2)
        el.scroll_into_view_if_needed()
        el.focus()
        for k in range(40):
            pg.keyboard.press("Home" if k % 2 else "End")
            pg.wait_for_timeout(240)

    def menu(pg):
        for _ in range(5):
            pg.locator(".menu-btn").first.evaluate("e=>e.click()")
            pg.wait_for_timeout(450)
            pg.keyboard.press("Escape")
            pg.wait_for_timeout(450)

    def film(br, W, H, path, act, still=False):
        """The worst flash and red flash counts of one run. still: the same run with every animation switched off."""
        pg = br.new_page(viewport={"width": W, "height": H}, reduced_motion="reduce" if still else "no-preference")
        frames, cdp = [], pg.context.new_cdp_session(pg)

        def got(e):
            frames.append((e["metadata"]["timestamp"], e["data"]))
            cdp.send("Page.screencastFrameAck", {"sessionId": e["sessionId"]})
        cdp.on("Page.screencastFrame", got)
        pg.goto(base + path)
        cdp.send("Page.startScreencast", {"format": "jpeg", "quality": 60, "maxWidth": W, "maxHeight": H})
        pg.wait_for_timeout(600)
        act(pg)
        pg.wait_for_timeout(300)
        cdp.send("Page.stopScreencast")
        T, L, R = [], [], []
        for t, d in frames:
            a = lin(np.asarray(Image.open(io.BytesIO(base64.b64decode(d))).convert("RGB")))
            h, w = a.shape[0] // C * C, a.shape[1] // C * C
            a = a[:h, :w].reshape(h // C, C, w // C, C, 3).mean((1, 3))
            if L and L[0].shape != a.shape[:2]:
                continue
            T.append(t)
            L.append(a @ np.array([.2126, .7152, .0722], np.float32))
            s = a.sum(2)
            R.append(np.where(a[..., 0] / np.maximum(s, 1e-6) >= .8, np.maximum(a[..., 0] - a[..., 1] - a[..., 2], 0) * 320, 0))
        pg.close()
        return worst(flashes(np.stack(L), T, .1, .8)), worst(flashes(np.stack(R), T, 20)), len(T) / max(T[-1] - T[0], .01)

    def nav(pg):
        for p in ("/practice/", "/", "/calculators/", "/questions/"):
            pg.goto(base + p)
            pg.wait_for_timeout(700)

    runs = [("/", "scroll", wheel), ("/", "replay pressed again and again", tap(".tw .mv-again", 8, 380)), ("/build-a-dcf/", "scroll", lambda p: wheel(p, 34)),
            ("/questions/depreciation-goes-up-by-10/", "plays by itself", lambda p: (wheel(p, 3), p.wait_for_timeout(9000))),
            ("/questions/depreciation-goes-up-by-10/", "Next pressed fast", tap("[data-next]", 9, 160)),
            ("/questions/what-is-net-present-value/", "drawing replayed", tap(".fg .mv-again", 8, 380)), ("/practice/", "cards turned fast", cards),
            ("/calculators/", "slider thrown end to end, 4 times a second", sliders), ("/calculators/", "scroll", wheel), ("/today/", "scroll", lambda p: wheel(p, 10)),
            ("/superday-prep/", "scroll", wheel), ("/", "menu opened and closed", menu), ("/", "page to page", nav)]
    runs = [r for r in runs if only in r[0] + " " + r[1]]
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for W, H in ((390, 768), (1024, 768)):
            for path, what, act in runs:
                g, r, fps = film(br, W, H, path, act)
                limit, note = 3, ""
                if "scroll" in what and max(g, r) > 2:  # text sliding past is counted too: compare with the same page, all animations off
                    g0, r0, _ = film(br, W, H, path, act, still=True)
                    note = f"  scrolling alone, no animations: {g0}, red {r0}"
                bad += max(g, r) > limit
                print(f"{W:>5} {path:<42} {what:<44} flashes/s {g}, red {r}  ({fps:.0f} frames a second){note}", flush=True)
        br.close()
    srv.shutdown()
    print("over the limit:", bad)
    sys.exit(bool(bad))


if __name__ == "__main__":
    # the counter itself: a square blinking 4 times a second must be caught, a slow fade must not
    t = [k / 30 for k in range(60)]
    blink = np.stack([np.full((40, 50), float(k // 4 % 2), np.float32) for k in range(60)])
    fade = np.stack([np.full((40, 50), k / 60, np.float32) for k in range(60)])
    assert worst(flashes(blink, t, .1, .8)) >= 3 and worst(flashes(fade, t, .1, .8)) == 0
    main(*sys.argv[1:2])
