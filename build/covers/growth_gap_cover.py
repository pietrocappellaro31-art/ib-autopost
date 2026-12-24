"""Cover for the growth gap (24 Dec 2026, slot B): 1080 x 1920, essentials inside y 420 to 1500.
Drawn fresh from the film's model (never a frame grab): two value columns from the same scale (g 4% and g 8%,
the second exactly three times the first) standing on their own rate rulers, the gold gap shrinking from 6 to 2.
Deep teal with gold and coral: distinct from the aubergine terminal value glass and the navy LBO covers.

    python3 build/covers/growth_gap_cover.py <out.jpg>
"""
import sys, pathlib, math
import cv2

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text
import gapgrowth as G
from fig35 import rgba, surface, over
import cairocffi as cairo


def main(out):
    img = G.background()
    s, c = surface()
    base, scale = 1330, .95                      # .95 px per $1M: $200M = 190 px, $600M = 570 px
    for x0, g in ((250, 4), (590, 8)):
        v = G.tv(g)
        h = v * scale
        gr = cairo.LinearGradient(x0, 0, x0 + 240, 0)
        gr.add_color_stop_rgba(0, *rgba(G.COL, .97)); gr.add_color_stop_rgba(1, *rgba(G.COL_D, .97))
        c.rectangle(x0, base - h, 240, h); c.set_source(gr); c.fill()
        for k in range(1, int(v // 200)):                        # $200M blocks: one, then three
            y = base - k * 200 * scale
            c.move_to(x0, y); c.line_to(x0 + 240, y); c.set_source_rgba(*rgba(G.IVORY, .95)); c.set_line_width(8); c.stroke()
        # its rate ruler: growth (sea) and the gap (gold) up to the coral 10% wall
        rx0, rx1, ry = x0 - 10, x0 + 250, base + 34
        pp = (rx1 - rx0) / 10
        c.rectangle(rx0, ry, g * pp, 40); c.set_source_rgba(*rgba(G.SEA, 1)); c.fill()
        c.rectangle(rx0 + g * pp + 3, ry, (10 - g) * pp - 3, 40); c.set_source_rgba(*rgba(G.GOLD, 1)); c.fill()
        c.move_to(rx1, ry - 12); c.line_to(rx1, ry + 52); c.set_source_rgba(*rgba(G.CORAL, 1)); c.set_line_width(7); c.stroke()
    c.move_to(200, base + 2); c.line_to(880, base + 2); c.set_source_rgba(*rgba(G.IVORY, .5)); c.set_line_width(3); c.stroke()
    img = over(img, s)
    text(img, "DCF INTERVIEW", "headline", 40, G.SEA, 540, 450, anchor="c", tracking=10, shadow="dark")
    text(img, "DOUBLE GROWTH,", "display", 104, G.IVORY, 540, 500, anchor="c", shadow="dark")
    text(img, "TRIPLE VALUE?", "display", 104, G.GOLD, 540, 616, anchor="c", shadow="dark")
    text(img, "g 4%", "headline", 52, G.SEA, 370, 1430, anchor="c", shadow="dark")
    text(img, "g 8%", "headline", 52, G.SEA, 710, 1430, anchor="c", shadow="dark")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1])
