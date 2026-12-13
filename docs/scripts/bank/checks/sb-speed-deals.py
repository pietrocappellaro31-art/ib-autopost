"""Numbers check: sb-speed-deals (5 quick deal answers and the round's length)."""
import os

from _common import BANK, house, vo_rows

assert 300 / 100 == 3                                    # 1: MOIC 3.0x
irr = 2 ** (1 / 5) - 1
assert round(irr * 100) == 15 and 1.15 ** 5 > 2          # 2: about 15% (14.9%), and 1.15^5 is just over 2
assert round(1.15 ** 5, 2) == 2.01
assert (50 - 40) * 100 // 40 == 25                       # 3: premium 25% (not 20%: 10 / 50)
assert 400 / 100 == 4                                    # 4: leverage 4.0x
assert 500 * (100 - 60) // 100 == 200                    # 5: equity $200M
assert round((3 ** (1 / 5) - 1) * 100) == 25             # bonus: about 25% (24.6%)

rows = vo_rows(open(os.path.join(BANK, "sb-speed-deals.md"), encoding="utf-8").read())
words = sum(len(r[1].split()) for r in rows)
secs = words / (115 / 44.2) + 5 * 1.5
assert 28 <= secs <= 36, secs
print(f"about {secs:.0f} s ({words} words plus 5 x 1.5 s)")
house("sb-speed-deals", "speed-round")
