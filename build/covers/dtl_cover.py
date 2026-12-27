"""Cover for the deferred tax liability (28 Dec 2026 slot A): 1080 x 1920, essentials inside y 420 to 1500.
Drawn fresh from the film's model (never a frame grab): one $40M point with two depreciation lines falling from it
(books slow in sky, tax fast in coral), the lavender year-1 gap between them cut into four quarters, and the gold
quarter (the 25% tax rate) lifting off into a gold DTL tile. Deep teal with coral, sky, lavender and gold: distinct
from the ink blue NCI, olive SOTP, deep violet dilution and deep wine gross-net covers.

    python3 build/covers/dtl_cover.py <out.jpg>
"""
import sys, pathlib, math
import cv2
import numpy as np
import cairocffi as cairo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text, W, H
from fig35 import rgba, surface, over

BG0, BG1 = (14, 66, 70), (3, 14, 18)
IVORY, GOLD, LAV, SKY, CORAL, INKD = (244, 242, 236), (255, 200, 80), (190, 160, 255), (118, 182, 240), (255, 112, 96), (14, 14, 18)


def rr(c, x0, y0, x1, y1, r):
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def main(out):
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(540, 1180, 40, 540, 1180, 720)
    g.add_color_stop_rgba(0, *rgba((60, 170, 160), .30)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    # model: $40M at year 0; books 40 - 10k, tax 40 - 20k; one year = 230 px, $1M = 13 px
    x0, y0, xs, ps = 150, 950, 250, 13
    vy = lambda v: y0 + (40 - v) * ps
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x0 - 20, vy(0)); c.line_to(940, vy(0)); c.set_source_rgba(1, 1, 1, .25); c.set_line_width(3); c.stroke()
    # gap fill year 0 to 1
    c.move_to(x0, vy(40)); c.line_to(x0 + xs, vy(30)); c.line_to(x0 + xs, vy(20)); c.close_path()
    c.set_source_rgba(*rgba(LAV, .22)); c.fill()
    for col, v1, v2 in ((CORAL, 20, 0), (SKY, 30, 20)):
        c.move_to(x0, vy(40)); c.line_to(x0 + xs, vy(v1)); c.line_to(x0 + 2 * xs, vy(v2))
        c.set_source_rgba(*rgba(col)); c.set_line_width(14); c.stroke()
    c.arc(x0, vy(40), 20, 0, 2 * math.pi); c.set_source_rgba(*rgba(IVORY)); c.fill()
    # the year-1 gap bar, four quarters, the bottom one gold and lifting off
    bx0, bx1 = x0 + xs - 70, x0 + xs + 70
    top, bot = vy(30), vy(20)
    h = (bot - top) / 4
    rr(c, bx0, top, bx1, bot - h, 6); c.set_source_rgba(*rgba(LAV)); c.fill()
    for i in (1, 2):
        c.move_to(bx0, top + i * h); c.line_to(bx1, top + i * h); c.set_source_rgba(*rgba(INKD, .9)); c.set_line_width(5); c.stroke()
    rr(c, bx0 + 3, bot - h + 3, bx1 - 3, bot - 3, 6); c.set_dash([10, 8]); c.set_source_rgba(*rgba(GOLD)); c.set_line_width(4); c.stroke(); c.set_dash([])
    # flight arc to the DTL tile
    tx0, ty0, tx1, ty1 = 700, 1030, 920, 1150
    c.set_dash([8, 12]); c.move_to(bx1 + 10, bot - h / 2); c.curve_to(520, bot - 40, 560, ty1 + 10, tx0 - 10, (ty0 + ty1) / 2)
    c.set_source_rgba(*rgba(GOLD, .7)); c.set_line_width(4); c.stroke(); c.set_dash([])
    g = cairo.LinearGradient(0, ty0, 0, ty1)
    g.add_color_stop_rgba(0, *rgba((255, 222, 140))); g.add_color_stop_rgba(1, *rgba((200, 140, 40)))
    rr(c, tx0, ty0, tx1, ty1, 14); c.set_source(g); c.fill()
    img = over(np.zeros((H, W, 3), np.uint8), s)
    text(img, "DEFERRED TAX LIABILITY", "headline", 54, GOLD, 540, 440, anchor="c", tracking=4, shadow="dark")
    text(img, "Tax you", "display", 150, IVORY, 540, 520, anchor="c", shadow="dark")
    text(img, "pay later", "display", 150, GOLD, 540, 680, anchor="c", shadow="dark")
    text(img, "x 25%", "display", 64, GOLD, bx0 - 20, bot + 10, anchor="r", shadow="dark")
    text(img, "DTL", "display", 72, INKD, (tx0 + tx1) / 2, ty0 + 16, anchor="c")
    text(img, "books", "headline", 50, SKY, x0 + 2 * xs + 24, vy(20) - 10, shadow="dark")
    text(img, "tax", "headline", 50, CORAL, x0 + 2 * xs + 24, vy(0) - 66, shadow="dark")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1])
