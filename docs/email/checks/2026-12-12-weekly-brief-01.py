"""Number check for docs/email/issues/2026-12-12-weekly-brief-01.md.
Every figure in the issue is either copied from a linked source (asserted against the
value read in that source on 12 Dec 2026) or derived here. Run: python3 this_file.py"""
from math import isclose

# 1 Fed (federalreserve.gov statement 9 Dec 2026, SEP table, BEA 25 Nov 2026)
new_lo, new_hi, step = 4.00, 4.25, 0.25
old_lo, old_hi = new_lo - step, new_hi - step
assert (old_lo, old_hi) == (3.75, 4.00)                 # "from 3.75% to 4%"
mid_2026 = (new_lo + new_hi) / 2                        # 4.125, SEP median 2026 shown as 4.1
assert round(mid_2026, 1) == 4.1
sep_2027 = 4.6
hikes_2027 = (sep_2027 - 4.1) / step                    # 0.5 / 0.25 = 2 more quarter-point hikes
assert isclose(hikes_2027, 2.0)
pce, target = 3.8, 2.0
assert isclose(pce / target, 1.9)                        # "almost double the 2% goal"
# illustrative DCF terminal value: FCF 100, g 2%, WACC 8.00% vs 8.25%
fcf, g = 100, 0.02
tv_a = fcf * (1 + g) / (0.08 - g)
tv_b = fcf * (1 + g) / (0.0825 - g)
assert round(tv_a) == 1700 and round(tv_b) == 1632
assert round((tv_b / tv_a - 1) * 100) == -4             # "about 4% lower"

# 2 Verizon (verizon.com release 7 Dec 2026)
fidium, spectrum, mult = 6.5, 1.5, 9.5
assert fidium + spectrum == 8.0                          # "about $8bn in all"
implied_ebitda_m = fidium / mult * 1000
assert round(implied_ebitda_m, -1) == 680                # "roughly $680m", our arithmetic

# 3 NYT / Letterboxd (TechCrunch 7 Dec 2026)
price, athletic = 330, 550
members_now, members_2021 = 35, 3
assert price < athletic                                  # largest since The Athletic
assert round(members_now / members_2021) == 12           # "about twelve times"

# 4 BMS / Halia (BioPharma Dive 10 Dec 2026)
upfront_bn, eliquis_bn = 1.8, 14
assert upfront_bn < eliquis_bn

# 5 Bank of Canada (bankofcanada.ca 9 Dec 2026)
boc_new, boc_step = 2.75, 0.25
assert boc_new - boc_step == 2.50
cpi, cpi_ex_gas, boc_target = 3.1, 2.2, 2.0
assert cpi > cpi_ex_gas > boc_target                     # headline above the 2% target, ex-gasoline close to it
print("all checks pass")
