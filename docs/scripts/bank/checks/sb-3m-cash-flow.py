"""Numbers check: sb-3m-cash-flow (NI 30, D&A 10, receivables +5, capex 20: CFO 35, FCF 15)."""
from _common import house

ni, da, ar_up, capex = 30, 10, 5, 20               # $M, our example
assert ni - ar_up == 25                            # mistake 3: no D&A add-back
assert ni + da + ar_up == 45                       # mistake 2: the wrong sign
cfo = ni + da - ar_up
assert cfo == 35                                   # line 5
assert cfo - capex == 15                           # mistake 1 fixed: free cash flow
assert ni + da + 5 - capex == 25                   # the bonus: receivables fall $5M
house("sb-3m-cash-flow", "three-mistakes")
