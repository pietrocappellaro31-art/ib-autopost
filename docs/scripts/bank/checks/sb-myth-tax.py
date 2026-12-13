"""Numbers check: sb-myth-tax (21% rate; 30% of ATI cap on interest; interest vs dividends tax saving)."""
from _common import house

rate, cap_share = 0.21, 0.30
ati, interest = 100, 40                                   # $M, our example, no business interest income
cap = ati * cap_share
assert round(cap, 9) == 30 and min(interest, cap) == 30 and round(interest - cap, 9) == 10   # claim 2
assert round(10 * rate, 9) == 2.1                         # claim 3: $10M of interest saves $2.1M
dividend_deduction = 0
assert 10 * dividend_deduction * rate == 0                # $10M of dividends saves $0
assert 10 <= cap                                          # claim 3's interest sits inside the cap
assert min(50, 200 * cap_share) == 50                     # the bonus: cap $60M, all $50M deductible
house("sb-myth-tax", "myth-vs-fact")
