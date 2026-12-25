"""Cover for gross vs net in a PE fund (26 Dec 2026 slot A): 1080 x 1920, essentials inside y 420 to 1500.
Drawn fresh from the film's model (never a frame grab): the fund tank of $2M units above the waterfall gate, the
investors' basin (gold capital, mint profit) and the manager's basin (fee and carry units), with the two answers as
the headline. Deep wine with gold and mint: distinct from the deep teal, forest green, dark slate and midnight indigo
covers of the last days.

    python3 build/covers/gross_net_cover.py <out.jpg>
"""
import sys, pathlib, math
import cv2
import numpy as np
import cairocffi as cairo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text, W, H
from fig35 import rgba, surface, over

BG0, BG1 = (78, 20, 44), (24, 6, 14)
IVORY, GREY, GOLD, MINT, FEE, SKY, GLASS = (248, 240, 236), (224, 196, 204), (255, 204, 92), (120, 232, 190), (255, 146, 110), (150, 204, 255), (236, 210, 220)


def rrect(c, x0, y0, x1, y1, r):
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def unit(c, x, y, sz, col):
    rrect(c, x - sz / 2, y - sz / 2, x + sz / 2, y + sz / 2, 8)
    g = cairo.LinearGradient(0, y - sz / 2, 0, y + sz / 2)
    g.add_color_stop_rgba(0, *rgba(col)); g.add_color_stop_rgba(1, *rgba(tuple(int(v * .72) for v in col)))
    c.set_source(g); c.fill()


def main(out):
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(540, 1150, 40, 540, 1150, 720)
    g.add_color_stop_rgba(0, *rgba((170, 70, 110), .3)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    # the tank: a few gold units left, some falling through the gate
    tx0, tx1, ty0, ty1 = 250, 830, 820, 960
    c.set_line_width(5); c.set_source_rgba(*rgba(GLASS, .6))
    c.move_to(tx0, ty0); c.line_to(tx0, ty1); c.line_to(515, ty1); c.move_to(565, ty1); c.line_to(tx1, ty1); c.line_to(tx1, ty0); c.stroke()
    for k in range(22):
        unit(c, tx0 + 30 + (k % 11) * 52, ty1 - 30 - (k // 11) * 52, 42, GOLD)
    for k, (dx, dy) in enumerate(((0, 40), (-30, 100), (40, 150))):
        unit(c, 540 + dx, ty1 + dy, 38, GOLD)
    c.move_to(540, 1150); c.line_to(470, 1200); c.move_to(540, 1150); c.line_to(610, 1200)
    c.set_source_rgba(*rgba(GOLD)); c.set_line_width(7); c.stroke()
    # basins
    lx0, gx0, by, p = 190, 760, 1470, 46
    for x0, cols in ((lx0, 11), (gx0, 3)):
        c.move_to(x0 - 10, by - 5 * p - 10); c.line_to(x0 - 10, by + 10); c.line_to(x0 + cols * p + 10, by + 10); c.line_to(x0 + cols * p + 10, by - 5 * p - 10)
        c.set_source_rgba(*rgba(GLASS, .55)); c.set_line_width(5); c.stroke()
    for k in range(41):
        unit(c, lx0 + p / 2 + (k % 11) * p, by - p / 2 - (k // 11) * p, 38, GOLD if k < 25 else MINT)
    for k in range(13):
        unit(c, gx0 + p / 2 + (k % 3) * p, by - p / 2 - (k // 3) * p, 38, FEE if k < 5 else SKY)
    img = over(np.zeros((H, W, 3), np.uint8), s)
    text(img, "PE FUND: 2.0x GROSS", "headline", 56, MINT, 540, 440, anchor="c", tracking=6, shadow="dark")
    text(img, "1.8x OR 1.64x", "display", 130, IVORY, 540, 520, anchor="c", shadow="dark")
    text(img, "FOR INVESTORS?", "display", 92, GOLD, 540, 670, anchor="c", shadow="dark")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1])
