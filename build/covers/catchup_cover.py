"""Cover for the hurdle and full catch-up (29 Dec 2026 slot A): 1080 x 1920, essentials inside y 420 to 1500. Drawn
fresh from the film's model (never a frame grab): the 3 x 10 profit grid ($1M a cell), sky cells for investors and gold
cells for the manager in waterfall order, the two catch-up cells (9 and 10) lifted out of the first row with a glowing
outline and a question mark. Forest night with gold, sky and ivory: distinct from the deep rust premium, deep teal DTL,
ink blue NCI, olive SOTP, espresso breakeven and deep wine gross-net covers.

    python3 build/covers/catchup_cover.py <out.jpg>
"""
import sys, pathlib, math
import cv2
import numpy as np
import cairocffi as cairo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text, W, H
from fig35 import rgba, surface, over

BG0, BG1 = (14, 62, 48), (2, 14, 10)
IVORY, GOLD, SKY, INKD = (246, 242, 232), (255, 198, 72), (112, 196, 255), (8, 14, 12)


def rr(c, x0, y0, x1, y1, r):
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def cell(c, x0, y0, x1, y1, col):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *rgba(tuple(min(255, int(v + (255 - v) * .25)) for v in col)))
    g.add_color_stop_rgba(1, *rgba(tuple(int(v * .7) for v in col)))
    rr(c, x0, y0, x1, y1, 12); c.set_source(g); c.fill()


def owner(i):
    if i <= 8:
        return "I"
    if i <= 10:
        return "M"
    return "M" if (i - 10) % 5 == 0 else "I"


def main(out):
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(540, 1180, 40, 540, 1180, 760)
    g.add_color_stop_rgba(0, *rgba((60, 170, 120), .24)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    X0, TW, GAP, CH = 150, 780, 10, 120
    CW = (TW - 9 * GAP) / 10
    rows = (1000, 1150, 1290)
    for i in range(1, 31):
        r, k = (i - 1) // 10, (i - 1) % 10
        x0 = X0 + k * (CW + GAP)
        y0 = rows[r] - (40 if i in (9, 10) else 0)
        col = SKY if owner(i) == "I" else GOLD
        cell(c, x0, y0, x0 + CW, y0 + CH, col)
        if i in (9, 10):
            rr(c, x0 - 7, y0 - 7, x0 + CW + 7, y0 + CH + 7, 16)
            c.set_source_rgba(*rgba((255, 236, 170), .95)); c.set_line_width(7); c.stroke()
    img = over(np.zeros((H, W, 3), np.uint8), s)
    text(img, "THE CATCH-UP", "headline", 60, GOLD, 540, 440, anchor="c", tracking=4, shadow="dark")
    text(img, "Manager's carry:", "display", 104, IVORY, 540, 530, anchor="c", shadow="dark")
    text(img, "$4.4M or $6M?", "display", 128, GOLD, 540, 660, anchor="c", shadow="dark")
    xq = X0 + 8.5 * (CW + GAP) + CW / 2 - GAP / 2
    text(img, "?", "display", 120, IVORY, xq, 820, anchor="c", shadow="dark")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1])
