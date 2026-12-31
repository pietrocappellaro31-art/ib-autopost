"""Cover for "unlevering beta" (31 Dec 2026 slot A), 3D since 31 Dec: ten gold columns of risk chips, the top ones flying over
into four empty glass debt columns, the mint 1.0 level, and the hook's stopwatch standing in front.

    python3 build/covers/unlever_beta_cover.py <out.jpg>
"""
import math, pathlib, sys
from types import SimpleNamespace

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from studio3d import cover3d as V
import hooks3d

GOLD, MINT, COPPER = (255, 194, 72), (110, 226, 176), (214, 132, 84)
mixc = lambda a, b, k: tuple(int(a[q] + (b[q] - a[q]) * k) for q in range(3))


def solids(c):
    base, ch, P = 1470, 41, 50; x0 = 540 - 7 * P
    for i in range(14):
        xc = x0 + (i + .5) * P
        if i < 10:
            for r in range(12): c.box(xc, base - (r + .5) * ch, P - 7, ch - 5, GOLD, d=104, r=7, mt="metal", em=.28)
        else:
            c.box(xc, base - 7.2 * ch, P - 6, 14.4 * ch, MINT, d=104, r=7, a=.20, mt="glass", ns=1)
    for i in range(10):                                        # the top chips fly over
        k = .06 + .098 * i; xs, ys = x0 + (i + .5) * P, base - 12.5 * ch; xd, yd = x0 + 10.6 * P, base - 2 * ch
        with c.at(xs + (xd - xs) * k, ys + (yd - ys) * k - 170 * math.sin(math.pi * k), 150 * math.sin(math.pi * k), turn=.25 + math.pi * k * .8, rot=.25 * k):
            c.box(0, 0, P + 8, ch, mixc(GOLD, MINT, k), d=96, r=8, em=.25)
    y = base - 10 * ch
    c.set_dash([20, 13]); c.wire([(x0 - 14, y), (x0 + 14 * P + 14, y)], 4, MINT, 1, z=16, em=.8); c.set_dash(None)
    c.box(540, base + 12, 14 * P + 70, 24, (120, 88, 70), d=240, r=6, z=58)
    with c.at(812, 1262, 170, sc=.62):                         # the five-second watch
        c.translate(-490, -1178); hooks3d.clock(c, 1.2, SimpleNamespace(t5=1.15, trap="0.93"))


if __name__ == "__main__":
    V.make(sys.argv[1], solids, "WACC INTERVIEW", "Unlever this", "beta in 5s", (40, 27, 21), COPPER, 1496, (30, 20, 15), GOLD, COPPER)
