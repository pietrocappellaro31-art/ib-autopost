"""Cover for dilution across funding rounds (26 Dec 2026 slot B): 1080 x 1920, essentials inside y 420 to 1500.
Drawn fresh from the film's model (never a frame grab): the share tower inside its 100% bracket, the founder's gold
band at the bottom, the other holders, and the two new rounds of bricks arriving from above. Deep violet with gold,
mint and sky: distinct from the deep wine, dark slate, forest green and teal covers of the last days.

    python3 build/covers/dilution_cover.py <out.jpg>
"""
import sys, pathlib, math
import cv2
import numpy as np
import cairocffi as cairo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text, W, H
from fig35 import rgba, surface, over

BG0, BG1 = (52, 24, 84), (14, 6, 26)
IVORY, LAV, GOLD, MINT, SKY, OTHER = (246, 242, 252), (172, 160, 206), (255, 204, 92), (120, 232, 190), (150, 204, 255), (118, 106, 156)


def rrect(c, x0, y0, x1, y1, r):
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def brick(c, x0, x1, y0, y1, col, a=1.0):
    rrect(c, x0, y0 + 3, x1, y1 - 3, 9)
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *rgba(col, a)); g.add_color_stop_rgba(1, *rgba(tuple(int(v * .7) for v in col), a))
    c.set_source(g); c.fill()


def main(out):
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(540, 1180, 40, 540, 1180, 700)
    g.add_color_stop_rgba(0, *rgba((140, 80, 200), .32)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    # the tower: 8 gold (you), 8 other, in a 100% bracket; two new rounds hovering above
    x0, x1, bot, b = 380, 700, 1480, 28
    for i in range(16):
        brick(c, x0, x1, bot - (i + 1) * b, bot - i * b, GOLD if i < 8 else OTHER)
    c.set_line_width(6); c.set_source_rgba(*rgba(LAV, .9))
    c.move_to(x0 - 14, bot - 16 * b); c.line_to(x0 - 30, bot - 16 * b); c.line_to(x0 - 30, bot); c.line_to(x0 - 14, bot); c.stroke()
    for k in range(4):                                     # round 1 arriving
        brick(c, x0, x1, bot - 16 * b - 34 - (k + 1) * b, bot - 16 * b - 34 - k * b, MINT, .95)
    for k in range(5):                                     # round 2 further up, fading in
        brick(c, x0, x1, bot - 20 * b - 80 - (k + 1) * b, bot - 20 * b - 80 - k * b, SKY, .55 + .08 * k)
    for yy in (bot - 16 * b - 17, bot - 20 * b - 57):      # motion ticks
        for dx in (-60, 0, 60):
            c.move_to(540 + dx, yy - 10); c.line_to(540 + dx, yy + 8)
            c.set_source_rgba(*rgba(IVORY, .5)); c.set_line_width(4); c.stroke()
    img = over(np.zeros((H, W, 3), np.uint8), s)
    text(img, "YOU OWN 50%. TWO ROUNDS.", "headline", 54, MINT, 540, 440, anchor="c", tracking=4, shadow="dark")
    text(img, "30% OR 32%?", "display", 140, IVORY, 540, 512, anchor="c", shadow="dark")
    text(img, "YOU", "display", 64, GOLD, 730, bot - 8 * b - 40, shadow="dark")
    text(img, "50%", "display", 64, GOLD, 730, bot - 8 * b + 30, shadow="dark")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1])
