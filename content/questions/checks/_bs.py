"""Shared helper for the question checks: a tiny three-statement delta checker."""
TAX = 0.25


def close(a, b, tol=1e-9):
    return abs(a - b) < tol


def balance(assets, liabilities, equity, label):
    """assets, liabilities, equity: dicts of balance sheet changes."""
    a, l, e = sum(assets.values()), sum(liabilities.values()), sum(equity.values())
    assert close(a, l + e), f"{label}: assets {a} != liabilities {l} + equity {e}"
    return a
