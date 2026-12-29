"""Cover for "return the fund" (29 Dec 2026 slot B): 1080 x 1920, essentials inside y 420 to 1500. Drawn fresh from the
film's model (never a frame grab): the exit tower with five built floors (each with the fund's strip, half gold, half
lavender for the later investors) and five dashed ghost floors above under a question mark, beside the fund vessel
half full (five gold rows, five dashed). Midnight plum with gold, lavender and slate: distinct from the forest night
catch-up, deep rust premium, deep teal DTL, ink blue NCI and olive SOTP covers.

    python3 build/covers/fund_return_cover.py <out.jpg>
"""
import sys, pathlib, math
import cv2
import numpy as np
import cairocffi as cairo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text, W, H
from fig35 import rgba, surface, over

BG0, BG1 = (74, 24, 70), (12, 4, 16)
IVORY, GOLD, LAV, SLATE, INKD, GREY = (246, 240, 230), (255, 198, 72), (196, 166, 255), (176, 188, 204), (14, 10, 8), (190, 176, 196)


def rr(c, x0, y0, x1, y1, r):
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def fill(c, x0, y0, x1, y1, col, r=6):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *rgba(tuple(min(255, int(v * .78 + 255 * .22)) for v in col)))
    g.add_color_stop_rgba(1, *rgba(tuple(int(v * .7) for v in col)))
    rr(c, x0, y0, x1, y1, r); c.set_source(g); c.fill()


def main(out):
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(540, 1150, 40, 540, 1150, 760)
    g.add_color_stop_rgba(0, *rgba((190, 90, 170), .25)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    y0, fh = 1490, 62
    fy = lambda k: (y0 - k * fh, y0 - (k - 1) * fh)
    tx0, tx1, vx0, vx1 = 170, 500, 590, 910
    sw = (tx1 - tx0) * .2
    for k in range(1, 11):
        a, b = fy(k)
        if k <= 5:
            fill(c, tx0, a + 3, tx1, b - 3, SLATE)
            fill(c, tx1 - sw, a + 3, tx1 - sw / 2, b - 3, LAV, 3)
            fill(c, tx1 - sw / 2, a + 3, tx1, b - 3, GOLD, 3)
        else:
            c.set_dash([12, 9]); rr(c, tx0 + 2, a + 5, tx1 - 2, b - 5, 6); c.set_source_rgba(*rgba(IVORY, .5)); c.set_line_width(3); c.stroke(); c.set_dash([])
    cw = (vx1 - vx0) / 10
    for r in range(1, 11):
        a, b = fy(r)
        for q in range(10):
            x0 = vx0 + q * cw
            if r <= 5:
                fill(c, x0 + 3, a + 4, x0 + cw - 3, b - 4, GOLD, 4)
            else:
                rr(c, x0 + 3, a + 4, x0 + cw - 3, b - 4, 4); c.set_source_rgba(*rgba(GREY, .4)); c.set_line_width(2); c.stroke()
    rr(c, vx0 - 8, fy(10)[0] - 8, vx1 + 8, y0 + 8, 12); c.set_source_rgba(*rgba(GOLD, .8)); c.set_line_width(5); c.stroke()
    c.move_to(tx0 - 30, y0 + 4); c.line_to(vx1 + 30, y0 + 4); c.set_source_rgba(*rgba(GREY, .6)); c.set_line_width(4); c.stroke()
    img = over(np.zeros((H, W, 3), np.uint8), s)
    text(img, "VENTURE CAPITAL", "headline", 56, GOLD, 540, 436, anchor="c", tracking=4, shadow="dark")
    text(img, "What exit returns", "display", 108, IVORY, 540, 510, anchor="c", shadow="dark")
    text(img, "the fund?", "display", 128, GOLD, 540, 636, anchor="c", shadow="dark")
    text(img, "?", "display", 150, IVORY, (tx0 + tx1) / 2, fy(8)[0] - 10, anchor="c", shadow="dark")
    text(img, "FUND", "display", 64, IVORY, (vx0 + vx1) / 2, fy(8)[0] + 20, anchor="c", shadow="dark")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1])
