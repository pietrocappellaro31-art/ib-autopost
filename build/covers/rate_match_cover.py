"""Cover for "match the cash flow to the rate" (31 Dec 2026 slot B): 1080 x 1920, essentials inside y 420 to 1500. Drawn
fresh from the film's model (never a frame grab): three glass slots whose width is the rate, gold sand at the same level
in the two matched slots, the narrower middle slot overfilled with a hatched coral band and a question mark, the mint
level line across. Deep teal with gold, coral and mint: distinct from the warm charcoal, wine and navy covers before it.

    python3 build/covers/rate_match_cover.py <out.jpg>
"""
import sys, pathlib, math
import cv2
import numpy as np
import cairocffi as cairo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text, W, H
from fig35 import rgba, surface, over

BG0, BG1 = (12, 46, 50), (3, 10, 12)
IVORY, GOLD, MINT, SKY, CORAL, TEAL, INKD = (240, 246, 244), (255, 196, 76), (110, 228, 178), (120, 190, 255), (255, 104, 90), (60, 170, 170), (8, 16, 18)


def rr(c, x0, y0, x1, y1, r):
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def main(out):
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(540, 1200, 40, 540, 1200, 760)
    g.add_color_stop_rgba(0, *rgba(TEAL, .30)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    base, S = 1470, 3.8                                  # px per $1M of value, as in the film's model
    slots = [(170, 250, 100, GOLD), (450, 200, 125, CORAL), (680, 200, 150, MINT)]
    top = base - 150 * S - 50
    for x0, w, v, edge in slots:
        rr(c, x0, top, x0 + w, base + 6, 18); c.set_source_rgba(1, 1, 1, .06); c.fill_preserve()
        c.set_source_rgba(*rgba(edge, .7)); c.set_line_width(4); c.stroke()
        y = base - v * S
        gg = cairo.LinearGradient(0, y, 0, base)
        gg.add_color_stop_rgba(0, *rgba((255, 222, 150))); gg.add_color_stop_rgba(1, *rgba((178, 130, 46)))
        yfill = base - min(v, 100) * S if edge != MINT else base - 100 * S
        rr(c, x0 + 4, yfill, x0 + w - 4, base + 2, 14); c.set_source(gg); c.fill()
        if edge == CORAL:                                # the invented $25M: hatched coral above the true level
            c.save(); c.rectangle(x0 + 4, y, w - 8, 25 * S); c.clip()
            c.set_source_rgba(*rgba(CORAL, .9)); c.paint()
            c.set_line_width(7); c.set_source_rgba(*rgba(INKD, .45))
            for yy in range(int(y) - 80, int(y + 25 * S) + 40, 24):
                c.move_to(x0 - 10, yy); c.line_to(x0 + w + 10, yy + 36); c.stroke()
            c.restore()
        if edge == MINT:                                 # debt on top of the equity in the firm slot
            rr(c, x0 + 4, y, x0 + w - 4, base - 100 * S + 2, 12); c.set_source_rgba(*rgba(SKY, .95)); c.fill()
        # the stream from the funnel
        cx = x0 + w / 2
        c.move_to(cx - 46, top - 60); c.line_to(cx + 46, top - 60); c.line_to(cx + 8, top - 14); c.line_to(cx - 8, top - 14); c.close_path()
        c.set_source_rgba(*rgba(edge, .85)); c.fill()
        c.rectangle(cx - 5, top - 14, 10, y - top + 14); c.set_source_rgba(*rgba(GOLD, .9)); c.fill()
    y100 = base - 100 * S
    c.move_to(150, y100); c.line_to(900, y100); c.set_source_rgba(*rgba(MINT, 1)); c.set_line_width(7); c.stroke()
    c.move_to(150, base + 14); c.line_to(900, base + 14); c.set_source_rgba(*rgba(IVORY, .85)); c.set_line_width(5); c.stroke()
    img = over(np.zeros((H, W, 3), np.uint8), s)
    text(img, "DCF INTERVIEW", "headline", 56, TEAL, 540, 430, anchor="c", tracking=4, shadow="dark")
    text(img, "Which rate", "display", 136, IVORY, 540, 500, anchor="c", shadow="dark")
    text(img, "goes with it?", "display", 120, GOLD, 540, 640, anchor="c", shadow="dark")
    text(img, "?", "display", 120, INKD, 550, base - 125 * S + 4, anchor="c", shadow=None)
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1])
