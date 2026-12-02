"""YouTube #19 (2 Dec 2026), what if: you inherited $20 million tomorrow. Every figure, recomputed."""
import math
E = 20_000_000                     # the estate (our example: the whole estate, one heir, no spouse, no deductions)
EXCL = 15_000_000                  # IRS: basic exclusion amount, decedents dying in 2026
def tentative(x):                  # 26 USC 2001(c), top bracket: $345,800 plus 40% over $1,000,000
    assert x > 1_000_000
    return 345_800 + .40 * (x - 1_000_000)
tax = tentative(E) - tentative(EXCL)
print("estate tax $:", tax, " left $:", E - tax)              # 2,000,000 ; 18,000,000
NET = E - tax
assert tax == 2_000_000 and NET == 18_000_000
med = 87_460                       # Census, 2025 real median household income
for r in (.02, .04, .06):
    print(f"{r:.0%}: ${NET * r:,.0f} a year, {NET * r / med:.1f} median households")   # 360k 4.1 ; 720k 8.2 ; 1.08M 12.3
r = .04
def years(spend, P=NET, r=r):
    if spend <= P * r:
        return math.inf
    return math.log(1 / (1 - r * P / spend)) / math.log(1 + r)   # spending at the start of each year? (end of year: annuity)
for s in (720_000, 1_000_000, 1_500_000, 2_000_000):
    print(f"spend ${s:,}: {years(s):.1f} years  (no growth: {NET / s:.1f})")
# simulate year by year to confirm (withdraw at year end after growth)
def sim(spend, P=NET):
    n = 0
    while P > 0 and n < 500:
        P = P * (1 + r) - spend; n += 1
    return n
print("sim 1M:", sim(1_000_000), "sim 2M:", sim(2_000_000))   # years until it hits zero (the year it runs out)
house = 5_000_000
print("after a $5M house, 4% pays $:", (NET - house) * r)      # 520,000
print("drop $:", NET * r - (NET - house) * r)                  # 200,000
share = NET / 2 / 2 / 2
print("great-grandchild share $:", share, "pays $:", share * r, "vs median", med)   # 2,250,000 ; 90,000
print("days to spend 20M at $1/s:", E / 86400)                  # 231.5
