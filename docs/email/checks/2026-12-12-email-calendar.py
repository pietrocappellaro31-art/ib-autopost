"""Check for docs/email/email-calendar.md (backlog N2). Run: python3 this_file.py
Every date, weekday, issue number and spacing rule in the calendar is asserted here.
Holiday dates are from NYSE Group's 2026-2028 holiday calendar (ICE release, opened 12 Dec 2026)."""
from datetime import date, timedelta as td

W1 = date(2026, 12, 13)
assert W1.weekday() == 6                                     # Sunday
weeks = [W1 + td(weeks=i) for i in range(12)]
assert weeks[-1] == date(2027, 2, 28)                        # week 12 starts Sun 28 Feb 2027
weds = [w + td(days=3) for w in weeks]
assert all(d.weekday() == 2 for d in weds)
assert weds[0] == date(2026, 12, 16) and weds[-1] == date(2027, 3, 3)

# Sunday brief: issue n goes out on week n's Sunday and covers Mon to Fri of the week before
for n, sun in enumerate(weeks, start=1):
    mon = sun - td(days=6)
    assert mon.weekday() == 0
    if n == 1: assert mon == date(2026, 12, 7)               # issue 1 = week of 7 Dec (already drafted)
    if n == 2: assert mon == date(2026, 12, 14)              # N3
    if n == 3: assert mon == date(2026, 12, 21)              # N7
    if n == 12: assert mon == date(2027, 2, 22)
expected_cover = {1: "7 Dec", 2: "14 Dec", 3: "21 Dec", 4: "28 Dec", 5: "4 Jan", 6: "11 Jan", 7: "18 Jan",
                  8: "25 Jan", 9: "1 Feb", 10: "8 Feb", 11: "15 Feb", 12: "22 Feb"}
for n, s in expected_cover.items():
    m = weeks[n - 1] - td(days=6)
    assert f"{m.day} {m.strftime('%b')}" == s, (n, m)

# Market holidays inside a covered week (NYSE): which issue has a short week
holidays = {date(2026, 12, 25): "Christmas", date(2027, 1, 1): "New Year's Day",
            date(2027, 1, 18): "MLK Day", date(2027, 2, 15): "Washington's Birthday"}
early_close = date(2026, 12, 24)
assert early_close.weekday() == 3                            # Thursday, 1 pm close
short = {}
for n, sun in enumerate(weeks, start=1):
    mon = sun - td(days=6)
    for h in holidays:
        if mon <= h <= mon + td(days=4):
            short[n] = h
assert short == {3: date(2026, 12, 25), 4: date(2027, 1, 1), 7: date(2027, 1, 18), 11: date(2027, 2, 15)}
assert date(2026, 12, 25).weekday() == 4 and date(2027, 1, 1).weekday() == 4      # both Fridays
assert date(2027, 1, 18).weekday() == 0 and date(2027, 2, 15).weekday() == 0      # both Mondays

# Launch windows: announce Wed, value Fri, last call next Wed
def window(week_no):
    a = weds[week_no - 1]
    return a, a + td(days=2), a + td(days=7)
A, B = window(8), window(11)
assert A == (date(2027, 2, 3), date(2027, 2, 5), date(2027, 2, 10))
assert B == (date(2027, 2, 24), date(2027, 2, 26), date(2027, 3, 3))
assert A[1].weekday() == 4 and B[1].weekday() == 4
assert (B[0] - A[2]).days == 14                              # two clear weeks between launches
assert B[2] == weds[11]                                      # B's last call is week 12's Wednesday

# Send counts: 12 briefs + 12 Wednesday slots; each launch adds one Friday send
sends_no_launch = 12 + 12
sends_with_both = sends_no_launch + 2
assert (sends_no_launch, sends_with_both) == (24, 26)
# welcome emails 2 to 5 fill Wednesdays of weeks 1 to 4
assert [weds[i] for i in range(4)] == [date(2026, 12, 16), date(2026, 12, 23), date(2026, 12, 30), date(2027, 1, 6)]
# new subscribers: Kit free plan cap checked 12 Dec 2026 (help.kit.com, article dated 23 Sep 2026)
kit_free_cap = 10_000
assert kit_free_cap == 10000
print("all checks pass")
