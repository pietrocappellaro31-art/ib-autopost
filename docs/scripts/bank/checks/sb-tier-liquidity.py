"""Numbers check: sb-tier-liquidity (tier list: 5 assets ranked by how fast they become cash)."""
from _common import house

order = ["cash", "marketable securities", "receivables", "inventory", "fixed assets"]   # AccountingTools' order
tiers = {"cash": "S", "marketable securities": "A", "receivables": "B", "inventory": "C", "fixed assets": "C"}
rank = "SABC"
assert [rank.index(tiers[a]) for a in order] == sorted(rank.index(tiers[a]) for a in order)  # tiers follow the order
assert len(order) == 5                                      # the hook's 5
current = [a for a in order if a != "fixed assets"]
assert len(current) == 4                                    # bonus: four of five are current
house("sb-tier-liquidity", "tier-list")
