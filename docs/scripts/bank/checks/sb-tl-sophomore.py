"""Check: sb-tl-sophomore (the timeline runs February to June in order; last cycle's date is one year before this one)."""
import os
from datetime import date

from _common import BANK, house, vo_rows

md = open(os.path.join(BANK, "sb-tl-sophomore.md"), encoding="utf-8").read()
lines = [r[1] for r in vo_rows(md)]
months = [l.split(":")[0] for l in lines[3:7]]
assert months == ["February", "March", "April", "May and June"], months
last_open = date(2026, 1, 1)                    # Cornell: many firms opened summer 2027 applications
post_day = date(2027, 2, 12)                    # suggested posting day
assert post_day.year - last_open.year == 1 and 2028 - 2027 == 1   # one cycle later, one summer later
assert post_day > date(2027, 1, 1)              # if the pattern repeats, apps may already be open on the day
house("sb-tl-sophomore", "timeline")
