"""Cover for forward vs trailing multiples (25 Dec 2026, slot B): 1080 x 1920, essentials inside y 420 to 1500.
Drawn fresh from the film's model (never a frame grab): the $1.2B EV track holding twelve $100M trailing tiles, and
the forward track below it left open with a question mark (the answer is the Reel's). Dark slate with copper and blue:
distinct from slot A's forest green, the deep teal growth gap and the aubergine terminal value glass.

    python3 build/covers/forward_multiple_cover.py <out.jpg>
"""
import sys, pathlib, math
import cv2
import numpy as np
import cairocffi as cairo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text, W, H
from fig35 import rgba, surface, over

S0, S1 = (40, 46, 56), (12, 14, 20)
IVORY, GREY, COPPER, BLUE, BLUE_D = (246, 242, 234), (178, 186, 198), (240, 150, 84), (150, 186, 236), (96, 130, 196)


def rrect(c, x0, y0, x1, y1, r):
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def main(out):
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(S0)); g.add_color_stop_rgba(1, *rgba(S1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    x0, x1 = 150, 930
    u = (x1 - x0) / 12
    for y, filled in ((960, True), (1210, False)):
        rrect(c, x0 - 8, y - 8, x1 + 8, y + 158, 16)
        c.set_source_rgba(*rgba(IVORY, .07)); c.fill_preserve()
        if filled:
            c.set_source_rgba(*rgba(IVORY, .6)); c.set_line_width(3); c.stroke()
            for i in range(12):
                gr = cairo.LinearGradient(0, y, 0, y + 150)
                gr.add_color_stop_rgba(0, *rgba(BLUE)); gr.add_color_stop_rgba(1, *rgba(BLUE_D))
                rrect(c, x0 + i * u + 3, y, x0 + (i + 1) * u - 3, y + 150, 8); c.set_source(gr); c.fill()
        else:
            c.set_dash([18, 12]); c.set_source_rgba(*rgba(COPPER, .95)); c.set_line_width(5); c.stroke(); c.set_dash([])
    c.move_to(x0, 912); c.line_to(x0, 888); c.line_to(x1, 888); c.line_to(x1, 912); c.set_source_rgba(*rgba(IVORY, .8)); c.set_line_width(4); c.stroke()
    img = over(np.zeros((H, W, 3), np.uint8), s)
    text(img, "EV / EBITDA", "headline", 56, COPPER, 540, 440, anchor="c", tracking=8, shadow="dark")
    text(img, "12x TODAY.", "display", 130, IVORY, 540, 510, anchor="c", shadow="dark")
    text(img, "FORWARD?", "display", 130, COPPER, 540, 660, anchor="c", shadow="dark")
    text(img, "EV $1.2B", "headline", 52, IVORY, 540, 820, anchor="c", shadow="dark")
    text(img, "LTM: 12 x $100M", "headline", 52, BLUE, 150, 1130, shadow="dark")
    text(img, "?", "display", 120, COPPER, 540, 1218, anchor="c", shadow="dark")
    text(img, "NTM: next 12 months", "headline", 52, COPPER, 150, 1380, shadow="dark")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1])
