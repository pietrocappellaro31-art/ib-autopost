"""Cover for "cash-free, debt-free and the working capital peg" (1 Jan 2027 slot A), 3D: the gold price column with its top
bar turning coral and dropping away, a copper crate leaving the working capital rack and turning into a gold coin, the mint
peg line on top of the rack. Aubergine room (no recent cover used it).

    python3 build/covers/wc_peg_cover.py <out.jpg>
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from studio3d import cover3d as V

GOLD, MINT, COPPER, CORAL, PLUM = (255, 196, 76), (139, 224, 188), (214, 128, 84), (255, 111, 97), (150, 96, 150)
BASE = 1470


def solids(c):
    bar, cx = 20, 400
    for i in range(30):                                        # the price column
        c.box(cx, BASE - bar * (i + .5), 250, bar - 3, GOLD, d=120, r=3, mt="metal", em=.15)
    with c.at(cx - 210, BASE - bar * 31.5 + 40, 160, turn=-.7, rot=-.25):   # the shortfall bar dropping away
        c.box(0, 0, 250, bar - 3, CORAL, d=120, r=3, mt="metal", em=.2)
    c.box(cx, BASE + 16, 300, 30, (60, 36, 58), d=170, r=8, z=20)
    rx, rw, sl = 720, 230, 62; rtop = BASE - 5 * sl                # the rack
    c.box(rx, (rtop + BASE) / 2, rw + 14, BASE - rtop, PLUM, d=6, r=6, z=-118, a=.16, mt="glass", ns=1)
    for sx in (rx - rw / 2 - 4, rx + rw / 2 + 4):
        for z in (0, -116):
            c.rod((sx, rtop, z), (sx, BASE, z), 3, PLUM, em=.3)
    for j in range(3):
        c.box(rx, BASE - sl * (j + .5), rw - 30, sl - 12, COPPER, d=86, r=6, z=-12, mt="satin")
    for j in (3, 4):
        c.box(rx, BASE - sl * (j + .5), rw - 30, sl - 12, CORAL, d=86, r=6, z=-12, mt="glass", a=.35)
        c.frame(rx, BASE - sl * (j + .5), rw - 30, sl - 12, CORAL, lw=4, d=8, r=6, z=-8, em=.5)
    c.wire([(rx - rw / 2 - 14, rtop), (rx + rw / 2 + 14, rtop)], 6, MINT, 1, z=8, em=.9)
    with c.at(rx + 20, rtop - 130, 140, turn=.8, rot=.3, sc=.75):    # the crate on its way, half a coin already
        c.box(0, 0, rw - 30, sl - 12, COPPER, d=86, r=6, mt="satin")
    with c.at(rx - 70, rtop - 250, 200, turn=.5):
        c.disc(0, 0, 54, GOLD, d=16, mt="metal", em=.3)


if __name__ == "__main__":
    V.make(sys.argv[1], solids, "M&A INTERVIEW", "What do", "sellers get?", (34, 20, 32), PLUM, 1496, (24, 14, 22), MINT, COPPER,
           sizes=(130, 124))
