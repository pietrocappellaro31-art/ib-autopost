"""Cover for "goodwill and the new DTL" (30 Dec 2026 slot A): 1080 x 1920, essentials inside y 420 to 1500. Drawn fresh
from the film's model (never a frame grab): the dashed gold price frame on its floor line, the mint book-equity and sky
write-up stack pressed into the floor (hatched coral below the line), a coral DTL slab falling onto it, and the gold
goodwill block at the top under a question mark. Deep ocean navy with gold, mint, sky and coral: distinct from the
midnight plum fund, forest night catch-up, deep rust premium and deep teal DTL covers.

    python3 build/covers/goodwill_dtl_cover.py <out.jpg>
"""
import sys, pathlib, math
import cv2
import numpy as np
import cairocffi as cairo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text, W, H
from fig35 import rgba, surface, over

BG0, BG1 = (18, 44, 86), (3, 8, 20)
IVORY, GOLD, MINT, SKY, CORAL, INKD = (240, 244, 250), (255, 198, 72), (112, 224, 176), (120, 186, 255), (255, 110, 96), (6, 12, 24)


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
    g.add_color_stop_rgba(0, *rgba((40, 140, 210), .28)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    S, floor = 1.16, 1450
    x0, x1 = 330, 750
    top = floor - 500 * S
    sk = 25 * S
    b0 = floor + sk
    b1 = b0 - 300 * S
    w1 = b1 - 100 * S
    fill(c, x0, b1 + 2, x1, b0, MINT)
    fill(c, x0, w1, x1, b1 - 2, SKY)
    c.save(); c.rectangle(x0 - 10, floor, x1 - x0 + 20, sk + 2); c.clip()
    rr(c, x0, floor, x1, b0, 6); c.set_source_rgba(*rgba(CORAL, .9)); c.fill()
    c.set_line_width(4); c.set_source_rgba(*rgba(INKD, .55))
    for xx in range(x0 - 60, x1 + 60, 22):
        c.move_to(xx, floor); c.line_to(xx + 40, floor + 40); c.stroke()
    c.restore()
    c.move_to(x0 - 50, floor); c.line_to(x1 + 50, floor); c.set_source_rgba(*rgba(IVORY, .9)); c.set_line_width(5); c.stroke()
    fill(c, x0, top, x1, w1 - 2, GOLD)                                   # goodwill
    c.set_dash([18, 11]); rr(c, x0 - 10, top - 10, x1 + 10, floor + 2, 14)
    c.set_source_rgba(*rgba(GOLD, .95)); c.set_line_width(6); c.stroke(); c.set_dash([])
    # the DTL slab, tilted, falling onto the stack from the right
    c.save(); c.translate(x1 + 110, top + 20); c.rotate(-.18)
    fill(c, -150, -int(sk / 2) - 6, 150, int(sk / 2) + 6, CORAL, 8)
    c.restore()
    for k in range(3):
        c.move_to(x1 + 230 + 18 * k, top - 40 + 30 * k); c.line_to(x1 + 260 + 18 * k, top - 80 + 30 * k)
        c.set_source_rgba(*rgba(IVORY, .7)); c.set_line_width(4); c.stroke()
    img = over(np.zeros((H, W, 3), np.uint8), s)
    text(img, "M&A INTERVIEW", "headline", 56, GOLD, 540, 436, anchor="c", tracking=4, shadow="dark")
    text(img, "The goodwill", "display", 118, IVORY, 540, 510, anchor="c", shadow="dark")
    text(img, "trap", "display", 140, CORAL, 540, 640, anchor="c", shadow="dark")
    text(img, "GOODWILL ?", "display", 58, INKD, (x0 + x1) / 2, top + 50, anchor="c")
    text(img, "DTL", "display", 44, INKD, x1 + 116, top - 8, anchor="c")
    text(img, "Book equity", "display", 60, INKD, (x0 + x1) / 2, (b0 + b1) / 2 - 30, anchor="c")
    text(img, "Write-up", "display", 56, INKD, (x0 + x1) / 2, (b1 + w1) / 2 - 28, anchor="c")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1])
