"""Cover for "who carries the synergy risk" (30 Dec 2026 slot B): 1080 x 1920, essentials inside y 420 to 1500. Drawn
fresh from the film's model (never a frame grab): the 10 x 10 combined-company board (three gold sellers' columns,
seven sky buyer's columns) with its mint synergy row breaking off and falling, each square tumbling out of its own
column. Dark wine with gold, sky and mint: distinct from the deep ocean goodwill, midnight plum fund, forest night
catch-up, deep rust premium and deep teal DTL covers.

    python3 build/covers/synergy_risk_cover.py <out.jpg>
"""
import sys, pathlib, math
import cv2
import numpy as np
import cairocffi as cairo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text, W, H
from fig35 import rgba, surface, over

BG0, BG1 = (70, 16, 38), (12, 3, 8)
IVORY, GOLD, SKY, MINT, CORAL = (246, 240, 232), (255, 198, 72), (110, 180, 255), (120, 236, 170), (255, 108, 92)


def rr(c, x0, y0, x1, y1, r):
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def fill(c, x0, y0, x1, y1, col, r=8):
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
    g.add_color_stop_rgba(0, *rgba((200, 70, 110), .22)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    P, gx0, gy1 = 56, 260, 1490                      # 9 standing rows; the synergy row in the air above
    for r in range(1, 10):
        y0 = gy1 - r * P
        for q in range(10):
            fill(c, gx0 + q * P + 4, y0 + 4, gx0 + (q + 1) * P - 4, y0 + P - 4, GOLD if q < 3 else SKY)
    ytop = gy1 - 10 * P
    c.set_dash([10, 8]); rr(c, gx0 + 4, ytop + 4, gx0 + 10 * P - 4, ytop + P - 4, 8)
    c.set_source_rgba(*rgba(CORAL, .8)); c.set_line_width(4); c.stroke(); c.set_dash([])
    for q in range(10):                              # the synergy squares breaking off, tilted, above the board
        x = gx0 + q * P + P / 2 + (q - 4.5) * 6
        y = ytop - 42 - 14 * math.sin(q * 1.3) - 6 * (q % 3)
        a = (q - 4.5) * .07 + .12 * math.sin(q * 2.1)
        c.save(); c.translate(x, y); c.rotate(a)
        fill(c, -P / 2 + 4, -P / 2 + 4, P / 2 - 4, P / 2 - 4, GOLD if q < 3 else SKY)
        rr(c, -P / 2 + 4, -P / 2 + 4, P / 2 - 4, P / 2 - 4, 8); c.set_source_rgba(*rgba(MINT, .95)); c.set_line_width(5); c.stroke()
        c.restore()
    img = over(np.zeros((H, W, 3), np.uint8), s)
    text(img, "M&A INTERVIEW", "headline", 56, GOLD, 540, 436, anchor="c", tracking=4, shadow="dark")
    text(img, "Synergies vanish.", "display", 110, IVORY, 540, 506, anchor="c", shadow="dark")
    text(img, "Who pays?", "display", 132, GOLD, 540, 630, anchor="c", shadow="dark")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1])
