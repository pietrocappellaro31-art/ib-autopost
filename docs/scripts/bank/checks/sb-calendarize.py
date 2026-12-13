"""Numbers check: sb-calendarize (March year end, FY $100M then $120M: calendar year $115M; 10x not 11.5x)."""
from _common import house


def calendarize(month, fya, nfy):
    """Wall Street Prep: Month x FYA / 12 + (12 - Month) x NFY / 12, Month = the fiscal year-end month."""
    return month * fya / 12 + (12 - month) * nfy / 12


assert 3 * 100 / 12 == 25 and 9 * 120 / 12 == 90          # the two pieces
assert calendarize(3, 100, 120) == 115                     # the payoff
assert (100 + 120) / 2 == 110 != 115                       # the average is the wrong answer for March
assert 1150 / 115 == 10 and 1150 / 100 == 11.5             # the multiple
assert calendarize(6, 100, 120) == 110                     # close: June
assert calendarize(9, 100, 120) == 105                     # bonus: September
assert calendarize(9, 80, 100) == 85                       # Wall Street Prep's example
house("sb-calendarize")
