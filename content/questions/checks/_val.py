"""Shared helper for the Q3 valuation checks: percentiles (linear interpolation) and the common target."""
from _bs import close


def pct(xs, p):
    xs = sorted(xs)
    k = (len(xs) - 1) * p
    lo = int(k)
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)


# Common target used across the Q3 pages
EBITDA, NET_DEBT, SHARES = 50, 100, 20


def per_share(ev):
    return (ev - NET_DEBT) / SHARES
