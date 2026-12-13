"""Numbers check: sb-deferred-tax ($10M book vs $30M tax depreciation, 25%: a $5M deferred tax liability)."""
from _common import house

cost, life, tax_y1, rate = 100, 10, 30, 0.25           # $M, our example
book = [cost / life] * life
assert book[0] == 10
diff = tax_y1 - book[0]
assert diff == 20
dtl = diff * rate
assert dtl == 5                                         # the payoff
# the tax schedule deducts the same $100M in total: year 1 $30M, the remaining $70M over years 2 to 10
tax = [tax_y1] + [(cost - tax_y1) / (life - 1)] * (life - 1)
assert abs(sum(tax) - cost) < 1e-9 and abs(sum(book) - cost) < 1e-9
assert tax[1] < book[1]                                 # later the tax deductions run out first
# the liability unwinds to zero by year 10
bal = 0
for t, b in zip(tax, book):
    bal += (t - b) * rate
assert abs(bal) < 1e-9                                  # bonus: $0 more tax in total
assert diff * 0.40 == 8                                 # close: 40% gives $8M
house("sb-deferred-tax")
