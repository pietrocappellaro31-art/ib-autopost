"""Cover for the takeover premium measured from the unaffected price (28 Dec 2026 slot B): 1080 x 1920, essentials
inside y 420 to 1500. Drawn fresh from the film's model (never a frame grab): the share-price column ($24 slate, the
hatched teal leak to $27, the dashed run to the gold $30 offer line) and the gold caliper whose lower jaw is shown at
both candidate bases, $27 and $24, each with a question mark. Deep rust with gold, teal and ivory: distinct from the
deep teal DTL, ink blue NCI, olive SOTP, deep violet dilution and deep wine gross-net covers.

    python3 build/covers/premium_cover.py <out.jpg>
"""
import sys, pathlib, math
import cv2
import numpy as np
import cairocffi as cairo

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "studio"))
from cut import text, W, H
from fig35 import rgba, surface, over

BG0, BG1 = (96, 40, 22), (16, 6, 4)
IVORY, GOLD, TEAL, SLATE, INKD = (246, 240, 230), (255, 198, 72), (64, 214, 196), (170, 182, 196), (14, 10, 8)


def rr(c, x0, y0, x1, y1, r):
    c.new_path()
    c.arc(x1 - r, y0 + r, r, -math.pi / 2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi / 2)
    c.arc(x0 + r, y1 - r, r, math.pi / 2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 3 * math.pi / 2); c.close_path()


def main(out):
    s, c = surface()
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *rgba(BG0)); g.add_color_stop_rgba(1, *rgba(BG1))
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    g = cairo.RadialGradient(540, 1150, 40, 540, 1150, 760)
    g.add_color_stop_rgba(0, *rgba((200, 110, 60), .28)); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    # model: $0 at y 1490, $1 = 18 px ($30 at y 950)
    y0, px = 1490, 18
    vy = lambda v: y0 - v * px
    x0, x1 = 290, 590
    # slate base to $24
    g = cairo.LinearGradient(0, vy(24), 0, vy(0))
    g.add_color_stop_rgba(0, *rgba((214, 222, 232))); g.add_color_stop_rgba(1, *rgba((110, 122, 140)))
    rr(c, x0, vy(24), x1, vy(0), 10); c.set_source(g); c.fill()
    # teal leak $24 to $27, hatched
    rr(c, x0, vy(27), x1, vy(24) + 2, 6); c.set_source_rgba(*rgba(TEAL)); c.fill()
    c.save(); c.rectangle(x0, vy(27), x1 - x0, 3 * px); c.clip()
    for k in range(-6, 14):
        xx = x0 + k * 26
        c.move_to(xx, vy(24)); c.line_to(xx + 3 * px, vy(27)); c.set_source_rgba(*rgba(INKD, .25)); c.set_line_width(6); c.stroke()
    c.restore()
    # dashed run to the offer, and the gold offer line
    c.set_dash([12, 9]); c.rectangle(x0 + 3, vy(30), x1 - x0 - 6, 3 * px); c.set_source_rgba(1, 1, 1, .45); c.set_line_width(4); c.stroke(); c.set_dash([])
    c.move_to(x0 - 40, vy(30)); c.line_to(x1 + 300, vy(30)); c.set_source_rgba(*rgba(GOLD)); c.set_line_width(12); c.stroke()
    # the caliper: spine and the top jaw, the lower jaw at both candidate bases (dashed ghosts)
    jx = x1 + 50
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(jx, vy(30) - 16); c.line_to(jx, vy(24) + 16); c.set_source_rgba(*rgba(GOLD)); c.set_line_width(14); c.stroke()
    for v, col in ((27, TEAL), (24, IVORY)):
        c.set_dash([18, 12]); c.move_to(x0 - 20, vy(v)); c.line_to(jx, vy(v))
        c.set_source_rgba(*rgba(col)); c.set_line_width(9); c.stroke(); c.set_dash([])
    img = over(np.zeros((H, W, 3), np.uint8), s)
    text(img, "TAKEOVER PREMIUM", "headline", 56, GOLD, 540, 436, anchor="c", tracking=4, shadow="dark")
    text(img, "Measure from", "display", 128, IVORY, 540, 510, anchor="c", shadow="dark")
    text(img, "which price?", "display", 128, GOLD, 540, 656, anchor="c", shadow="dark")
    text(img, "?", "display", 110, TEAL, jx + 36, vy(27) - 96, shadow="dark")
    text(img, "?", "display", 110, IVORY, jx + 36, vy(24) - 20, shadow="dark")
    text(img, "$30 offer", "display", 58, GOLD, x1 + 60, vy(30) - 80, shadow="dark")
    text(img, "leak", "display", 44, INKD, (x0 + x1) / 2, vy(27) + 4, anchor="c")
    text(img, "before", "display", 56, INKD, (x0 + x1) / 2, vy(24) + 34, anchor="c")
    text(img, "the leak", "display", 56, INKD, (x0 + x1) / 2, vy(24) + 96, anchor="c")
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 94])


if __name__ == "__main__":
    main(sys.argv[1])
