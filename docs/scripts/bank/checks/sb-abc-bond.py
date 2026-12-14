"""Numbers check: sb-abc-bond (rates 5% to 6%: a 2-year 5% bond, a 10-year 5% bond, a 10-year zero)."""
from _common import house


def price(rate, years, coupon, face=100.0):
    """Annual coupons, face value at the end."""
    return sum(face * coupon / (1 + rate) ** t for t in range(1, years + 1)) + face / (1 + rate) ** years


bonds = {"A": (2, 0.05), "B": (10, 0.05), "C": (10, 0.0)}
before = {k: price(0.05, y, c) for k, (y, c) in bonds.items()}
after = {k: price(0.06, y, c) for k, (y, c) in bonds.items()}
loss = {k: 1 - after[k] / before[k] for k in bonds}

assert round(before["A"], 2) == 100.0 and round(before["B"], 2) == 100.0   # coupon = yield: priced at par
assert round(before["C"], 2) == 61.39
assert round(after["A"], 2) == 98.17 and round(after["B"], 2) == 92.64 and round(after["C"], 2) == 55.84
assert round(loss["A"] * 100, 1) == 1.8 and loss["A"] < 0.02            # "under two percent"
assert round(loss["B"] * 100, 1) == 7.4                                  # "about seven"
assert round(loss["C"] * 100, 1) == 9.0                                  # "about nine"
assert max(loss, key=loss.get) == "C"                                    # the answer
gain = {k: before[k] / after[k] - 1 for k in bonds}                      # bonus: rates fall back to 5%
assert max(gain, key=gain.get) == "C"
house("sb-abc-bond", "abc-quiz")
