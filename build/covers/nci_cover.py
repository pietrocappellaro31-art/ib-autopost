"""Cover for minority interest in EV (27 Dec 2026 slot B): 1080 x 1920, essentials inside y 420 to 1500.
Drawn fresh from the film's model (never a frame grab): the EV bar over the EBITDA bar as one big fraction, the
subsidiary's ten cells in the EBITDA bar (six gold, four lavender), and the four lavender $20M tickets lifting into the
empty slot at the end of the EV bar. Ink blue with gold, lavender and sky: distinct from the olive SOTP, slate forward-multiple, deep wine
gross-net and deep violet dilution covers.

    python3 build/covers/nci_cover.py <out.jpg>
"""
import sys, pathlib, math
import cv2
import numpy as np
import cairocffi as cairo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text, W, H
from fig35 import rgba, surface, over

BG0, BG1 = (26, 40, 84), (6, 8, 22)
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
    g = cairo.RadialGradient(540, 1120, 40, 540, 1120, 760)
    g.add_color_stop_rgba(0, *rgba((140, 120, 220), .32)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    x0, x1 = 130, 860
    ny0, ny1, fy, dy0, dy1 = 1070, 1200, 1250, 1300, 1430
    pv = (x1 - x0) / 880
    capx, debtx = x0 + 600 * pv, x0 + 800 * pv
    rr(c, x0, ny0, capx - 4, ny1, 12); c.set_source_rgba(*rgba(SKY)); c.fill()
    rr(c, capx - 120 * pv, ny0 + 8, capx - 10, ny1 - 8, 8); c.set_source_rgba(*rgba(GOLD)); c.fill()
    rr(c, capx + 4, ny0, debtx - 4, ny1, 12); c.set_source_rgba(*rgba((150, 150, 165))); c.fill()
    rr(c, debtx + 4, ny0, x1, ny1, 10); c.set_dash([12, 8]); c.set_source_rgba(*rgba(LAV)); c.set_line_width(5); c.stroke(); c.set_dash([])
    c.rectangle(x0 - 12, fy - 5, x1 - x0 + 24, 10); c.set_source_rgba(*rgba(IVORY)); c.fill()
    pe = (x1 - x0) / 100
    corex = x0 + 80 * pe
    rr(c, x0, dy0, corex - 4, dy1, 12); c.set_source_rgba(*rgba(SKY)); c.fill()
    cw = (x1 - corex) / 10
    for i in range(10):
        c.rectangle(corex + i * cw + 1, dy0, cw - 2, dy1 - dy0); c.set_source_rgba(*rgba(GOLD if i < 6 else LAV)); c.fill()
    # one ticket landed in the slot, three on an arc from the EBITDA bar's lavender cells up and over
    hh = (ny1 - ny0 - 12) / 4
    rr(c, debtx + 10, ny1 - 6 - hh, x1 - 6, ny1 - 6, 6); c.set_source_rgba(*rgba(LAV)); c.fill()
    for k in (.28, .55, .80):
        ang = math.pi * (1 - k)
        cx, cy = 905 + 70 * math.cos(ang) * 0 + 60 * math.sin(math.pi * k), (dy0 + dy1) / 2 - (((dy0 + dy1) / 2) - (ny0 + ny1) / 2) * k
        rr(c, cx - 34, cy - 30, cx + 34, cy + 30, 8); c.set_source_rgba(*rgba(LAV, .95)); c.fill_preserve()
        c.set_source_rgba(*rgba(IVORY, .9)); c.set_line_width(3); c.stroke()
    c.set_dash([6, 10]); c.move_to(x1 + 4, (dy0 + dy1) / 2)
    c.curve_to(1010, (dy0 + dy1) / 2 - 20, 1010, (ny0 + ny1) / 2 + 20, x1 + 4, (ny0 + ny1) / 2)
    c.set_source_rgba(*rgba(LAV, .6)); c.set_line_width(3); c.stroke(); c.set_dash([])
    img = over(np.zeros((H, W, 3), np.uint8), s)
    text(img, "EV / EBITDA", "headline", 56, GOLD, 540, 450, anchor="c", tracking=6, shadow="dark")
    text(img, "Why add", "display", 140, IVORY, 540, 540, anchor="c", shadow="dark")
    text(img, "minority", "display", 140, LAV, 540, 692, anchor="c", shadow="dark")
    text(img, "interest?", "display", 140, LAV, 540, 844, anchor="c", shadow="dark")
    text(img, "EV", "display", 56, INKD, x0 + 24, ny0 + 30)
    text(img, "EBITDA", "display", 56, INKD, x0 + 24, dy0 + 30)
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1])
