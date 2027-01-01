"""Cover for "a 10% price cut and the volume to keep profit" (1 Jan 2027 slot B), 3D: a row of copper unit columns, each
with gold margin chips on top; the top two chips of the front units lift off in coral, and empty mint places wait on the
floor for the extra units. Forest-green room (no cover of the last days used it).

    python3 build/covers/price_cut_cover.py <out.jpg>
"""
import pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from studio3d import cover3d as V

GOLD, MINT, COPPER, CORAL, SAGE = (255, 196, 76), (139, 224, 188), (214, 128, 84), (255, 111, 97), (110, 170, 120)
BASE = 1470


def solids(c):
    pitch, wid, cost, chip = 58, 46, 330, 26
    for i in range(10):
        x = 170 + pitch * i
        c.box(x, BASE - cost / 2, wid, cost - 2, COPPER, d=80, r=6, mt="satin")
        for j in range(5):
            y = BASE - cost - chip * (j + .5)
            if j >= 3:
                dx, dy, rot = [(30, -120, .4), (-20, -210, -.6), (50, -300, .9), (-40, -160, -.3), (20, -250, .7), (60, -140, -.8),
                               (-30, -330, .5), (10, -190, -.5), (40, -280, .3), (-10, -130, -.9)][i]
                if j == 4:
                    dx, dy, rot = -dx * .8 + 10, dy - 110, -rot
                with c.at(x + dx, y + dy * .45 - 40, 120 + 40 * j + 8 * i, turn=rot * 1.4, rot=rot * .3):
                    c.box(0, 0, wid + 6, chip - 5, CORAL, d=86, r=4, mt="metal", em=.25)
            else:
                c.box(x, y, wid + 6, chip - 5, GOLD, d=86, r=4, mt="metal", em=.12)
    for i in range(10, 13):                                     # places for the extra units
        c.frame(170 + pitch * i, BASE - 8, wid + 4, 12, MINT, lw=3, d=80, r=3, z=2, em=.8)
    c.box(540, BASE + 16, 860, 30, (26, 52, 34), d=150, r=8, z=20)


if __name__ == "__main__":
    V.make(sys.argv[1], solids, "CONSULTING CASE", "10% off.", "Sell how much more?", (18, 30, 20), SAGE, 1496, (12, 22, 14), GOLD, MINT,
           sizes=(140, 88))
