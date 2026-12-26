"""Cover for breakeven units (RESERVE, built 26 Dec 2026): 1080 x 1920, essentials inside y 420 to 1500.
Drawn fresh from the film's model (never a frame grab): a $50 coin cut into a $30 coral shard and a $20 mint chip, the
chip heading into the thirty-slot fixed-cost roll (twelve slots filled, the trap's point), and the two answers as the
headline. Espresso with copper, gold and mint: distinct from the deep wine gross-net, the deep violet dilution and the
midnight indigo mid-year covers.

    python3 build/covers/breakeven_cover.py <out.jpg>
"""
import sys, pathlib, math
import cv2
import numpy as np
import cairocffi as cairo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text, W, H
from fig35 import rgba, surface, over

BG0, BG1 = (60, 36, 22), (16, 9, 5)
IVORY, GREY, GOLD, COPPER, MINT, CORAL, INKD = (250, 242, 232), (206, 186, 168), (255, 206, 98), (236, 150, 86), (116, 228, 180), (255, 124, 104), (34, 18, 8)


def rrect(c, x0, y0, x1, y1, r):
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def coin(c, x, y, r, col):
    c.arc(x, y, r, 0, 2 * math.pi)
    g = cairo.RadialGradient(x - r * .3, y - r * .3, r * .1, x, y, r)
    g.add_color_stop_rgba(0, *rgba(tuple(min(255, int(v * .65 + 255 * .35)) for v in col)))
    g.add_color_stop_rgba(1, *rgba(tuple(int(v * .75 + INKD[i] * .25) for i, v in enumerate(col))))
    c.set_source(g); c.fill()


def main(out):
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(540, 1100, 40, 540, 1100, 720)
    g.add_color_stop_rgba(0, *rgba((180, 100, 50), .28)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    # the cut coin
    coin(c, 360, 1000, 92 * math.sqrt(.6), CORAL)
    coin(c, 640, 990, 92 * math.sqrt(.4), MINT)
    c.move_to(500, 900); c.line_to(500, 1090); c.set_source_rgba(*rgba(IVORY, .5)); c.set_line_width(4); c.set_dash([10, 8]); c.stroke(); c.set_dash([])
    # the fixed-cost roll: 3 x 10 slots, 12 filled
    gx0, gp, ss, gy0 = 180, 72, 62, 1180
    rrect(c, gx0 - 12, gy0 - 12, gx0 + 10 * gp + 2, gy0 + 3 * gp + 2, 16)
    c.set_source_rgba(*rgba(COPPER, .8)); c.set_line_width(4); c.stroke()
    for k in range(30):
        x, y = gx0 + (k % 10) * gp, gy0 + (k // 10) * gp
        rrect(c, x, y, x + ss, y + ss, 10)
        if k < 12:
            c.set_source_rgba(*rgba(MINT)); c.fill()
        else:
            c.set_source_rgba(1, 1, 1, .05); c.fill_preserve(); c.set_source_rgba(*rgba(COPPER, .55)); c.set_line_width(2); c.stroke()
    img = over(np.zeros((H, W, 3), np.uint8), s)
    text(img, "BREAKEVEN UNITS", "headline", 58, MINT, 540, 440, anchor="c", tracking=6, shadow="dark")
    text(img, "12,000", "display", 150, CORAL, 540, 520, anchor="c", shadow="dark")
    text(img, "OR 30,000?", "display", 124, IVORY, 540, 690, anchor="c", shadow="dark")
    text(img, "$30", "display", 64, INKD, 360, 966, anchor="c")
    text(img, "$20", "display", 54, INKD, 640, 960, anchor="c")
    text(img, "FIXED COSTS $600k", "headline", 54, COPPER, 540, 1420, anchor="c", shadow="dark")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1])
