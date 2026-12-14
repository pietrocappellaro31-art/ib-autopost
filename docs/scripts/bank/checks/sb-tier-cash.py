"""Numbers check: sb-tier-cash (tier list: 5 numbers ranked by how close they are to cash)."""
from _common import house

revenue, net_income, ebitda, cfo, capex = 500, 40, 100, 70, 30   # $M, our invented company
fcf = cfo - capex
assert fcf == 40                                   # line 2
assert fcf == net_income                           # line 7: the coincidence the script flags
assert revenue > ebitda > cfo > fcf                # the tiles shrink as the costs come off
assert cfo - 60 == 10                              # bonus: capex doubles to $60M
house("sb-tier-cash", "tier-list")
