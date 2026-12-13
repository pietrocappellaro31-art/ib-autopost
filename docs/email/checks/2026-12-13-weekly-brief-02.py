"""Checks for docs/email/issues/2026-12-13-weekly-brief-02.md (frame, 13 Dec 2026).
Dates and weekdays are asserted against the official calendars opened on 13 Dec 2026
(BLS December schedule, ECB meeting calendar, BoE 2026 MPC dates, BoJ meeting schedule).
The worked numbers are made-up illustrations and are recomputed here.
The fill run adds the week's real figures below. Run: python3 this_file.py"""
from datetime import date
from math import isclose

# the week and the send day
days = {"PPI": date(2026, 12, 15), "ECB day 1": date(2026, 12, 16), "ECB decision": date(2026, 12, 17),
        "BoE": date(2026, 12, 17), "BoJ day 1": date(2026, 12, 17), "BoJ decision": date(2026, 12, 18)}
names = {k: d.strftime("%a") for k, d in days.items()}
assert names == {"PPI": "Tue", "ECB day 1": "Wed", "ECB decision": "Thu", "BoE": "Thu",
                 "BoJ day 1": "Thu", "BoJ decision": "Fri"}, names
week = (date(2026, 12, 14), date(2026, 12, 18))
assert all(week[0] <= d <= week[1] for d in days.values())
assert date(2026, 12, 19).strftime("%a") == "Sat" and date(2026, 12, 20).strftime("%a") == "Sun"
# CPI (10 Dec) and jobs (4 Dec) fall before the week, so not in this issue
assert date(2026, 12, 10) < week[0] and date(2026, 12, 4) < week[0]
# "three central banks in two days": ECB and BoE on Thu 17, BoJ on Fri 18
assert (days["BoJ decision"] - days["ECB decision"]).days == 1

# story 1, margin squeeze (illustrative)
rev, cogs = 100, 60
assert isclose((rev - cogs) / rev, 0.40)
cogs2, rev2 = cogs * 1.04, rev * 1.02
assert isclose(cogs2, 62.4) and isclose(rev2, 102)
gp2 = rev2 - cogs2
assert isclose(gp2, 39.6)
assert round(gp2 / rev2 * 100, 1) == 38.8          # "about 38.8%"

# story 2, currency and a cross-border price (illustrative)
price_eur_bn = 1.0
usd_a, usd_b = price_eur_bn * 1.10, price_eur_bn * 1.05
assert isclose(usd_a, 1.10) and isclose(usd_b, 1.05)
assert round((1 - usd_b / usd_a) * 100, 1) == 4.5    # "about 4.5% less"

# story 3, carry trade (illustrative): borrow yen at 0.5%, invest in dollars at 4.5%, yen up 5%
borrow, invest, yen_move = 0.005, 0.045, 0.05
assert isclose((invest - borrow) * 100, 4.0)       # "about 4 points a year"
end_in_yen = (1 + invest) / (1 + yen_move)          # dollars convert back into fewer yen
net = end_in_yen - (1 + borrow)
assert round(net * 100) == -1                       # "about 1% down"

# fill run: add the week's real figures here, each with the source value

print("all checks pass")
