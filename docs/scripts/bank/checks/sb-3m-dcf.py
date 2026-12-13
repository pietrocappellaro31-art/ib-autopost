"""Numbers check: sb-3m-dcf ($1B terminal value in year 5 at 10%: about $621M today; $379M invented if undiscounted)."""
from _common import house

tv, r, n = 1000, 0.10, 5                              # $M, our example, end-of-year discounting
pv = tv / (1 + r) ** n
assert round(pv) == 621                               # line 5
assert round(tv - pv) == 379                          # line 6, the hook's $379M
steps = [round(tv / (1 + r) ** k) for k in range(1, 6)]
assert steps == [909, 826, 751, 683, 621], steps      # the shrinking block in line 5's scene
assert round(tv / 1.08 ** 5) == 681                   # the bonus
house("sb-3m-dcf", "three-mistakes")
