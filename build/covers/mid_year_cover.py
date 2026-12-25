"""Cover for the mid-year convention (RESERVE, built 25 Dec 2026): 1080 x 1920, essentials inside y 420 to 1500.
Drawn fresh from the film's model (never a frame grab): the one-year beam balanced on a gold fulcrum at mid-year,
twelve monthly coins on it, and the two answers as the headline. Midnight indigo with gold and coral: distinct from the
forest green LTM window, the dark slate forward multiple and the deep teal growth gap covers.

    python3 build/covers/mid_year_cover.py <out.jpg>
"""
import sys, pathlib, math
import cv2
import numpy as np
import cairocffi as cairo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text, W, H
from fig35 import rgba, surface, over

BG0, BG1 = (34, 30, 74), (12, 10, 30)
IVORY, GREY, GOLD, GOLD_D, CORAL, SKY = (246, 242, 234), (190, 186, 214), (255, 200, 88), (218, 150, 50), (255, 120, 104), (160, 190, 255)


def rrect(c, x0, y0, x1, y1, r):
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def main(out):
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(540, 1150, 40, 540, 1150, 700)
    g.add_color_stop_rgba(0, *rgba((110, 100, 200), .3)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    bx0, bx1, by = 170, 910, 1180
    rrect(c, bx0 - 20, by - 12, bx1 + 20, by + 12, 12); c.set_source_rgba(*rgba((226, 222, 240))); c.fill()
    for i in range(12):
        x = bx0 + (i + .5) / 12 * (bx1 - bx0)
        gr = cairo.LinearGradient(0, by - 100, 0, by - 14)
        gr.add_color_stop_rgba(0, *rgba(GOLD)); gr.add_color_stop_rgba(1, *rgba(GOLD_D))
        rrect(c, x - 24, by - 100, x + 24, by - 16, 10); c.set_source(gr); c.fill()
    fx = (bx0 + bx1) / 2
    c.move_to(fx, by + 16); c.line_to(fx - 70, by + 140); c.line_to(fx + 70, by + 140); c.close_path(); c.set_source_rgba(*rgba(GOLD)); c.fill()
    c.move_to(fx - 150, by + 144); c.line_to(fx + 150, by + 144); c.set_source_rgba(*rgba(IVORY, .5)); c.set_line_width(5); c.stroke()
    img = over(np.zeros((H, W, 3), np.uint8), s)
    text(img, "DCF: PV OF $100M", "headline", 56, SKY, 540, 440, anchor="c", tracking=6, shadow="dark")
    text(img, "$90.9M", "display", 140, CORAL, 540, 520, anchor="c", shadow="dark")
    text(img, "OR $95.3M?", "display", 120, IVORY, 540, 680, anchor="c", shadow="dark")
    text(img, "JAN", "headline", 52, GREY, bx0, by + 40, anchor="l", shadow="dark")
    text(img, "DEC", "headline", 52, GREY, bx1, by + 40, anchor="r", shadow="dark")
    text(img, "MID-YEAR", "headline", 54, GOLD, fx, by + 170, anchor="c", shadow="dark")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1])
