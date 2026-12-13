"""Shared base case for the Q4 DCF checks, so the DCF pages read as one set.

Five-year forecast: EBIT 40, 44, 48, 52, 56; D&A 10, capex 12 and an increase in net working capital of 2 every year;
tax 25%; WACC 10%; terminal growth 3%; exit multiple 8.0x year-5 EBITDA; net debt $100; 20 diluted shares."""
from _bs import TAX

EBIT = [40, 44, 48, 52, 56]
DA, CAPEX, DNWC = 10, 12, 2
WACC, G, EXIT = 0.10, 0.03, 8.0
NET_DEBT, SHARES = 100, 20


def ufcf(ebit, da=DA, capex=CAPEX, dnwc=DNWC, tax=TAX):
    return ebit * (1 - tax) + da - capex - dnwc


UFCF = [ufcf(e) for e in EBIT]
EBITDA5 = EBIT[-1] + DA


def pv_flows(flows, r, mid=False):
    return [f / (1 + r) ** (i + (0.5 if mid else 1)) for i, f in enumerate(flows)]


def tv_gordon(last, r, g):
    return last * (1 + g) / (r - g)


def ev_gordon(r=WACC, g=G, flows=None):
    flows = flows or UFCF
    return sum(pv_flows(flows, r)) + tv_gordon(flows[-1], r, g) / (1 + r) ** len(flows)


def per_share(ev):
    return (ev - NET_DEBT) / SHARES


def rd(x, dp, shown):
    """The number shown on the page equals x rounded to dp places."""
    assert round(x + 1e-12, dp) == shown, f"{x} rounds to {round(x, dp)}, page shows {shown}"
