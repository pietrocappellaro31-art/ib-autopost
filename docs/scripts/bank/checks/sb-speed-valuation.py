"""Numbers check: sb-speed-valuation (5 quick valuation answers and the round's length)."""
import os

from _common import BANK, house, vo_rows

assert 800 + 300 - 100 == 1000                   # 1: EV $1B
assert 1000 / 100 == 10                          # 2: 10x
assert 25 / 2 == 12.5                            # 3: P/E 12.5x
assert round(110 / 1.10, 9) == 100               # 4: $100 today
assert 8 * 50 == 400                             # 5: $400M
assert 400 - 100 == 300                          # bonus: equity $300M

rows = vo_rows(open(os.path.join(BANK, "sb-speed-valuation.md"), encoding="utf-8").read())
words = sum(len(r[1].split()) for r in rows)
secs = words / (115 / 44.2) + 5 * 1.5
assert 28 <= secs <= 36, secs
print(f"about {secs:.0f} s ({words} words plus 5 x 1.5 s)")
house("sb-speed-valuation", "speed-round")
