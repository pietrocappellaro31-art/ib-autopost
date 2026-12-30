"""Cover for "unlevering beta" (31 Dec 2026 slot A): 1080 x 1920, essentials inside y 420 to 1500. Drawn fresh from the
film's model (never a frame grab): the risk columns, ten gold equity stacks of chips with their top chips arcing over
into four empty debt columns, a mint level line at 1.0 still dashed, and the five-second clock ring of the hook.
Warm charcoal and copper with gold, mint and coral: distinct from the ocean navy, dark wine, plum, forest and rust
covers of the last days.

    python3 build/covers/unlever_beta_cover.py <out.jpg>
"""
import sys, pathlib, math
import cv2
import numpy as np
import cairocffi as cairo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text, W, H
from fig35 import rgba, surface, over

BG0, BG1 = (48, 32, 24), (10, 7, 8)
IVORY, GOLD, MINT, SKY, CORAL, COPPER, INKD = (246, 240, 232), (255, 194, 72), (110, 226, 176), (120, 190, 255), (255, 108, 92), (214, 132, 84), (14, 10, 8)


def rr(c, x0, y0, x1, y1, r):
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def chip(c, x, y, w, h, col, a=1.0):
    g = cairo.LinearGradient(0, y, 0, y + h)
    g.add_color_stop_rgba(0, *rgba(tuple(min(255, int(v * .7 + 255 * .3)) for v in col), a))
    g.add_color_stop_rgba(1, *rgba(tuple(int(v * .72) for v in col), a))
    rr(c, x, y, x + w, y + h, 8); c.set_source(g); c.fill()


def main(out):
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(540, 1180, 40, 540, 1180, 760)
    g.add_color_stop_rgba(0, *rgba(COPPER, .30)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    # coin stacks: 10 equity stacks at 1.4 (14 coins), 4 empty debt slots; the top coins arc over into the first debt slot
    base, ch, pitch, cw = 1470, 38, 48, 40
    x0 = 540 - 14 * pitch / 2

    def coin(xc, y, col, a=1.0):
        c.save(); c.translate(xc, y); c.scale(1, .34)
        c.arc(0, 30, cw / 2 + 2, 0, 2 * math.pi); c.set_source_rgba(*rgba(tuple(int(v * .55) for v in col), a)); c.fill()
        c.rectangle(-cw / 2 - 2, 0, cw + 4, 30); c.fill()
        c.arc(0, 0, cw / 2 + 2, 0, 2 * math.pi); c.set_source_rgba(*rgba(tuple(min(255, int(v * .8 + 50)) for v in col), a)); c.fill()
        c.arc(0, 0, cw / 2 - 6, 0, 2 * math.pi); c.set_source_rgba(*rgba(tuple(int(v * .75) for v in col), a)); c.set_line_width(5); c.stroke()
        c.restore()
    for i in range(14):
        xc = x0 + i * pitch + pitch / 2
        rr(c, xc - cw / 2 - 6, base - 15 * ch - 20, xc + cw / 2 + 6, base + 14, 12)
        c.set_source_rgba(*rgba(GOLD if i < 10 else MINT, .40)); c.set_line_width(3); c.stroke()
        if i < 10:
            for r in range(13):
                coin(xc, base - r * ch, GOLD)
    for i in range(10):
        k = .12 + .085 * i
        xs, ys = x0 + i * pitch + pitch / 2, base - 13 * ch
        xd, yd = x0 + 10 * pitch + pitch / 2, base - i * ch
        coin(xs + (xd - xs) * k, ys + (yd - ys) * k - 230 * math.sin(math.pi * k), tuple(int(GOLD[q] + (MINT[q] - GOLD[q]) * k) for q in range(3)))
    c.set_dash([16, 10]); c.move_to(x0 - 10, base - 9.6 * ch); c.line_to(x0 + 14 * pitch + 10, base - 9.6 * ch)
    c.set_source_rgba(*rgba(MINT, .95)); c.set_line_width(6); c.stroke(); c.set_dash([])
    c.move_to(x0 - 20, base + 20); c.line_to(x0 + 14 * pitch + 20, base + 20); c.set_source_rgba(*rgba(IVORY, .85)); c.set_line_width(5); c.stroke()
    # the hook's stopwatch, above the empty debt slots
    sx, sy, sr = x0 + 12 * pitch, 905, 74
    c.arc(sx, sy, sr, 0, 2 * math.pi); c.set_source_rgba(*rgba(INKD, .9)); c.fill()
    c.arc(sx, sy, sr, 0, 2 * math.pi); c.set_source_rgba(*rgba(CORAL, .35)); c.set_line_width(14); c.stroke()
    c.arc(sx, sy, sr, -math.pi / 2, -math.pi / 2 + 2 * math.pi * .8); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_source_rgba(*rgba(CORAL, 1)); c.set_line_width(14); c.stroke()
    rr(c, sx - 16, sy - sr - 34, sx + 16, sy - sr - 10, 6); c.set_source_rgba(*rgba(CORAL, 1)); c.fill()
    img = over(np.zeros((H, W, 3), np.uint8), s)
    text(img, "WACC INTERVIEW", "headline", 56, COPPER, 540, 436, anchor="c", tracking=4, shadow="dark")
    text(img, "Unlever this", "display", 124, IVORY, 540, 510, anchor="c", shadow="dark")
    text(img, "beta in 5s", "display", 140, GOLD, 540, 646, anchor="c", shadow="dark")
    text(img, "5", "display", 96, IVORY, sx, sy - 54, anchor="c")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1])
