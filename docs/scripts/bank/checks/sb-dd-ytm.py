"""Numbers check: sb-dd-ytm (a 6% bond bought at $95: your yield isn't 6%)."""
from _common import house

face, c, n = 100, 6, 3


def price(y):
    return sum(c / (1 + y) ** k for k in range(1, n + 1)) + face / (1 + y) ** n


def ytm(p):
    lo, hi = 0.0, 1.0
    for _ in range(200):                    # bisection: price falls as yield rises
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if price(mid) > p else (lo, mid)
    return (lo + hi) / 2


def shortcut(p):
    return (c + (face - p) / n) / ((face + p) / 2)


assert round(c / 95 * 100, 1) == 6.3                     # line 3: current yield
assert round((face - 95) / n, 2) == 1.67                 # line 5
assert round(c + (face - 95) / n, 2) == 7.67             # line 6
assert (95 + face) / 2 == 97.5 and round(shortcut(95) * 100, 1) == 7.9   # line 7 (7.86%)
assert round(ytm(95) * 100, 2) == 7.94                   # line 8: the exact yield
assert ytm(105) < 0.06 and round(shortcut(105) * 100, 1) == 4.2 and round(ytm(105) * 100, 1) == 4.2  # the close
assert abs(ytm(100) - 0.06) < 1e-9 and abs(shortcut(100) - 0.06) < 1e-12   # bonus: at par all three are 6%
house("sb-dd-ytm", "deep-dive-60")
