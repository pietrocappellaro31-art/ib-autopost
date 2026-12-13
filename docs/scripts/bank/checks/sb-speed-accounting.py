"""Numbers check: sb-speed-accounting (5 quick accounting answers and the round's length)."""
import os

from _common import BANK, house, vo_rows

cash_change = -20                                # 2: inventory +$20M paid for: cash -$20M
assert cash_change == -20
assert (200 - 120) * 100 // 200 == 40            # 3: gross margin 40%
ni_change_today = 0                              # 4: capitalised, no expense on day one
assert ni_change_today == 0 and 50 / 10 == 5     #    bonus: $5M a year of depreciation over 10 years
assert 500 - 300 == 200                          # 5: equity

rows = vo_rows(open(os.path.join(BANK, "sb-speed-accounting.md"), encoding="utf-8").read())
words = sum(len(r[1].split()) for r in rows)
secs = words / (115 / 44.2) + 5 * 1.5            # narrator pace (w8-safe-cap) plus five timer beats
assert 28 <= secs <= 36, secs
print(f"about {secs:.0f} s ({words} words plus 5 x 1.5 s)")
house("sb-speed-accounting", "speed-round")
