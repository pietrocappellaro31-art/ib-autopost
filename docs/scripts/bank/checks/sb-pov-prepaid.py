"""Numbers check: sb-pov-prepaid ($12M of insurance for 12 months: $1M of expense a month, the rest an asset)."""
from _common import house

paid, months = 12, 12                 # $M, our example
per_month = paid / months
assert per_month == 1                 # step 3 and the payoff
left = [paid - per_month * m for m in range(months + 1)]
assert left[1] == 11                  # the asset after month 1 (line 5's scene)
assert left[3] == 9                   # the close
assert left[8] == 4                   # the bonus
assert left[12] == 0                  # fully expensed by year end
assert sum([per_month] * months) == paid
house("sb-pov-prepaid", "pov-interview")
