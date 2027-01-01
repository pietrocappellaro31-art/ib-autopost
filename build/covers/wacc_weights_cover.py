"""Cover for "WACC weights: book or market value" (2 Jan 2027 slot A), 3D: the balance beam tipped down on its equity end under a
tall stack of gold blocks, two sky-blue debt blocks up on the other end, the bronze fulcrum on its rate rail with a mint glow where
the balance point belongs. Bronze-olive room (no cover of the last days used it).

    python3 build/covers/wacc_weights_cover.py <out.jpg>
"""
import math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from studio3d import cover3d as V

GOLD, MINT, SKY, BRONZE, CORAL = (255, 196, 76), (139, 224, 188), (127, 181, 240), (196, 150, 84), (255, 111, 97)
BASE = 1470
BEAM_Y = 1270


def solids(c):
    c.box(540, BASE + 14, 820, 26, (40, 34, 20), d=150, r=8, z=30)
    c.wire([(170, BASE - 2), (910, BASE - 2)], 4, BRONZE, 1, z=34, em=.7)
    for i in range(7):
        x = 190 + 116.7 * i
        c.rod((x, BASE - 14, 34), (x, BASE + 8, 34), 2.6, BRONZE, em=.5)
    p = 540
    c.shape([["M", p, BEAM_Y + 13], ["L", p + 80, BASE - 6], ["L", p - 80, BASE - 6], ["Z"]], BRONZE, d=120, bevel=6, z=20, mt="metal")
    c.disc(p, BASE - 6, 12, MINT, d=10, z=40, em=.9)
    c.glow(p + 190, BASE - 20, 90, MINT, .5, z=40)              # where the balance point should be
    with c.at(p, BEAM_Y, 0, rot=.13):
        c.box(0, 0, 800, 26, (86, 78, 60), d=150, r=10, z=20)
        for j in range(2):
            c.box(-330, -13 - 34 - 68 * j, 132, 64, SKY, d=110, r=10, mt="satin")
        for j in range(6):
            c.box(330, -13 - 34 - 68 * j, 132, 64, GOLD, d=110, r=10, mt="metal", em=.1)
        with c.at(330 - 150, -13 - 34 - 68 * 6 + 10, 140, turn=.7, tilt=.3):
            c.box(0, 0, 132, 64, GOLD, d=110, r=10, mt="metal", em=.2)


if __name__ == "__main__":
    V.make(sys.argv[1], solids, "WACC INTERVIEW", "Book or market?", "Which weights?", (62, 50, 24), (230, 170, 80), BASE + 28, (34, 28, 14), GOLD, MINT,
           sizes=(124, 110))
