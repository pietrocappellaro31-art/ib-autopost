"""Cover for the LTM window (25 Dec 2026, slot A): 1080 x 1920, essentials inside y 420 to 1500.
Drawn fresh from the film's model (never a frame grab): the five quarter bars (20, 25, 25, 30, then the gold 30) under
the gold four-quarter window, rolled onto LTM, the old quarter dimmed. Deep forest green with gold and coral: distinct
from the deep teal growth gap, the aubergine terminal value glass and the navy LBO covers.

    python3 build/covers/ltm_window_cover.py <out.jpg>
"""
import sys, pathlib, math
import cv2
import numpy as np
import cairocffi as cairo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text, W, H
from fig35 import rgba, surface, over

GREEN0, GREEN1 = (18, 52, 44), (6, 20, 18)
IVORY, GREY, GOLD, GOLD_D, CORAL, MINT = (246, 242, 234), (176, 196, 188), (255, 196, 84), (220, 150, 50), (255, 116, 104), (120, 230, 190)
BAR, BAR_D, DIM = (196, 222, 210), (130, 168, 152), (64, 84, 78)
Q = [("Q1", 20), ("Q2", 25), ("Q3", 25), ("Q4", 30), ("Q1", 30)]


def rrect(c, x0, y0, x1, y1, r):
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def main(out):
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(GREEN0)); g.add_color_stop_rgba(1, *rgba(GREEN1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(540, 1050, 40, 540, 1050, 700)
    g.add_color_stop_rgba(0, *rgba((60, 130, 110), .3)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    base, pxv, bw, sp, x0 = 1330, 15.0, 130, 160, 150
    for i, (_, v) in enumerate(Q):
        x = x0 + i * sp
        col0, col1 = (GOLD, GOLD_D) if i == 4 else ((DIM, DIM) if i == 0 else (BAR, BAR_D))
        gr = cairo.LinearGradient(x, 0, x + bw, 0)
        gr.add_color_stop_rgba(0, *rgba(col0)); gr.add_color_stop_rgba(1, *rgba(col1))
        rrect(c, x, base - v * pxv, x + bw, base, 12); c.set_source(gr); c.fill()
    # the gold LTM window (Q2 to the new Q1), and the coral dashed five-quarter trap behind it
    c.set_dash([20, 14]); rrect(c, x0 - 22, 806, x0 + 4 * sp + bw + 22, base + 22, 30)
    c.set_source_rgba(*rgba(CORAL, .9)); c.set_line_width(6); c.stroke(); c.set_dash([])
    rrect(c, x0 + sp - 12, 840, x0 + 4 * sp + bw + 12, base + 10, 26)
    c.set_source_rgba(*rgba(GOLD, .1)); c.fill_preserve(); c.set_source_rgba(*rgba(GOLD, 1)); c.set_line_width(9); c.stroke()
    c.move_to(130, base + 2); c.line_to(950, base + 2); c.set_source_rgba(*rgba(IVORY, .5)); c.set_line_width(3); c.stroke()
    img = over(np.zeros((H, W, 3), np.uint8), s)
    text(img, "LTM EBITDA", "headline", 56, MINT, 540, 440, anchor="c", tracking=8, shadow="dark")
    text(img, "$110M", "display", 150, GOLD, 540, 510, anchor="c", shadow="dark")
    text(img, "OR $130M?", "display", 112, IVORY, 540, 660, anchor="c", shadow="dark")
    for i, (q, v) in enumerate(Q):
        text(img, q, "headline", 52, GOLD if i == 4 else (GREY if i == 0 else IVORY), x0 + i * sp + bw / 2, base + 22, anchor="c", shadow="dark")
    text(img, "FY 2025", "headline", 46, GREY, x0 + 1.5 * sp + bw / 2, base + 86, anchor="c", shadow="dark")
    text(img, "NEW", "headline", 46, GOLD, x0 + 4 * sp + bw / 2, base + 86, anchor="c", shadow="dark")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1])
