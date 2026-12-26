"""Cover for sum of the parts (27 Dec 2026 slot A): 1080 x 1920, essentials inside y 420 to 1500.
Drawn fresh from the film's model (never a frame grab): the steel block (wide, 6x) and the software block (narrow,
15x) on one baseline, the shortcut's flat 10.5x lid hatched in coral over steel, and the two answers as the headline.
Olive graphite with steel blue, mint, coral and gold: distinct from the espresso breakeven, deep violet dilution and
deep wine gross-net covers.

    python3 build/covers/sotp_cover.py <out.jpg>
"""
import sys, pathlib, math
import cv2
import numpy as np
import cairocffi as cairo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text, W, H
from fig35 import rgba, surface, over

BG0, BG1 = (44, 48, 30), (10, 12, 6)
IVORY, GOLD, STEEL, MINT, CORAL, INKD = (246, 244, 230), (255, 204, 92), (126, 168, 222), (110, 226, 176), (255, 118, 98), (16, 18, 8)


def main(out):
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(540, 1150, 40, 540, 1150, 720)
    g.add_color_stop_rgba(0, *rgba((130, 140, 70), .30)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    base, ys = 1400, 34
    sx0, sx1, wx0, wx1 = 190, 190 + 80 * 7.0, 190 + 80 * 7.0 + 14, 190 + 100 * 7.0 + 14
    for x0, x1, m, col in ((sx0, sx1, 6, STEEL), (wx0, wx1, 15, MINT)):
        y = base - m * ys
        g = cairo.LinearGradient(0, y, 0, base)
        g.add_color_stop_rgba(0, *rgba(tuple(min(255, int(v * .85 + 38)) for v in col))); g.add_color_stop_rgba(1, *rgba(tuple(int(v * .55) for v in col)))
        c.rectangle(x0, y, x1 - x0, base - y); c.set_source(g); c.fill()
    ly = base - 10.5 * ys
    c.rectangle(sx0, ly, sx1 - sx0, base - 6 * ys - ly); c.set_source_rgba(*rgba(CORAL, .32)); c.fill_preserve()
    c.save(); c.clip()
    for q in range(-40, 900, 26):
        c.move_to(sx0 + q, ly); c.line_to(sx0 + q - 300, ly + 300)
    c.set_source_rgba(*rgba(CORAL, .5)); c.set_line_width(3); c.stroke(); c.restore()
    c.rectangle(sx0 - 6, ly - 6, wx1 - sx0 + 12, 12); c.set_source_rgba(*rgba(CORAL)); c.fill()
    c.move_to(sx0 - 20, base + 2); c.line_to(wx1 + 20, base + 2); c.set_source_rgba(*rgba(IVORY, .6)); c.set_line_width(3); c.stroke()
    img = over(np.zeros((H, W, 3), np.uint8), s)
    text(img, "SUM OF THE PARTS", "headline", 58, GOLD, 540, 440, anchor="c", tracking=6, shadow="dark")
    text(img, "$780M", "display", 150, MINT, 540, 520, anchor="c", shadow="dark")
    text(img, "OR $1,050M?", "display", 120, IVORY, 540, 690, anchor="c", shadow="dark")
    text(img, "6x", "display", 72, INKD, (sx0 + sx1) / 2, base - 6 * ys + 40, anchor="c")
    text(img, "15x", "display", 60, INKD, (wx0 + wx1) / 2, base - 15 * ys + 24, anchor="c")
    text(img, "10.5x?", "display", 64, CORAL, sx0 + 20, ly - 84, shadow="dark")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1])
