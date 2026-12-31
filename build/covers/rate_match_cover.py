"""Cover for "match the cash flow to the discount rate" (31 Dec 2026 slot B), 3D since 31 Dec: three glass tanks whose width is
the rate, gold sand poured to its value, the two matched ones level at the mint line, the trap over it in coral.

    python3 build/covers/rate_match_cover.py <out.jpg>
"""
import pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from studio3d import cover3d as V

GOLD, MINT, CORAL, SKY, TEAL = (255, 194, 72), (110, 226, 176), (255, 104, 90), (120, 190, 255), (60, 170, 170)


def solids(c):
    base, top, S = 1440, 880, 3.6; L = lambda v: base - v * S
    for x, w, edge, v in ((330, 250, GOLD, 100), (592, 200, CORAL, 125), (822, 200, MINT, 150)):
        c.box(x, base + 26, w + 12, 50, (24, 62, 66), d=190, r=8, z=26)
        c.box(x, (top + base) / 2, w, base - top, edge, d=6, r=6, z=-146, a=.10, mt="glass", ns=1)
        for sx in (x - w / 2 + 2, x + w / 2 - 2):
            for z in (0, -148): c.rod((sx, top, z), (sx, base, z), 3, edge, em=.4)
            c.rod((sx, top, 0), (sx, top, -148), 3, edge, em=.4)
        for z in (0, -148): c.rod((x - w / 2, top, z), (x + w / 2, top, z), 3, edge, em=.4)
        c.box(x, (L(100) + base) / 2, w - 12, base - L(100), (232, 172, 62), d=134, r=5, z=-6, mt="matte")
        if v > 100: c.box(x, (L(v) + L(100)) / 2, w - 12, L(100) - L(v) - 2, CORAL if v == 125 else SKY, d=134, r=5, z=-6, mt="matte")
        c.cone((x, L(v) + 1, -72), (x, L(v) - 22, -72), 60, 9, (GOLD, CORAL, SKY)[(v - 100) // 25], mt="matte")
        c.rod((x, top - 20, -72), (x, L(v) - 16, -72), 7, GOLD, em=.35)
        c.cone((x, top - 16, -72), (x, top - 66, -72), 11, 58, edge, em=.3)
    c.wire([(190, L(100)), (936, L(100))], 5, MINT, 1, z=16, em=.8)
    c.text("?", 592, L(100) + 150, 170, "#0A1A1C", font="serif700", d=16, z=8)


if __name__ == "__main__":
    V.make(sys.argv[1], solids, "DCF INTERVIEW", "Which rate", "goes with it?", (12, 42, 46), TEAL, 1492, (9, 32, 35), GOLD, TEAL, eye=(760, 560, 2100), sizes=(124, 124))
