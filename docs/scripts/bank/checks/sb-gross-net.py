"""Numbers check: sb-gross-net ($100M sold, $10M kept: agent revenue $10M, principal $100M; at 3x sales $30M vs $300M)."""
from _common import house

sold, kept = 100, 10
agent, principal = kept, sold
assert (agent, principal) == (10, 100)
assert principal - kept == 90                         # caption: $90M of cost below the principal's revenue
assert 3 * agent == 30 and 3 * principal == 300       # the payoff
assert round(0.15 * 200) == 30                        # close: agent revenue is the fee
house("sb-gross-net")
