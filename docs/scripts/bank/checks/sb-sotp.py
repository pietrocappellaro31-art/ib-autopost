"""Numbers check: sb-sotp (retail $50M at 6x + software $20M at 20x = $700M on $70M = 10x, not 13x)."""
from _common import house

r_e, r_m, s_e, s_m = 50, 6, 20, 20
assert (r_m + s_m) / 2 == 13                     # the wrong answer
r_v, s_v = r_e * r_m, s_e * s_m
assert (r_v, s_v) == (300, 400)
total, ebitda = r_v + s_v, r_e + s_e
assert (total, ebitda, total / ebitda) == (700, 70, 10)
assert r_e > s_e                                 # "the bigger earner pulls the average" (toward 6x)
# close: software also $50M -> 13x
assert (300 + 50 * 20) / (50 + 50) == 13
# bonus: retail multiple for 12x overall
assert round((12 * 70 - 400) / 50, 6) == 8.8
house("sb-sotp")
