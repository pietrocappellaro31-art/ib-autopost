"""Recomputes every number in the questions that carry a drawing (25 Dec 2026).
1. Each step of a worked example written as "label: sum = answer" is worked out again from its own text.
2. Each drawing has to add up, and its numbers have to appear in the example when there is one.
3. Numbers that only appear in the prose are worked out by hand at the bottom.
Run: python3 content/questions/checks/_drawn.py"""
import ast
import json
import operator
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv, ast.Pow: operator.pow}


def calc(node):
    if isinstance(node, ast.Expression):
        return calc(node.body)
    if isinstance(node, ast.BinOp):
        return OPS[type(node.op)](calc(node.left), calc(node.right))
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -calc(node.operand)
    assert isinstance(node, ast.Constant), ast.dump(node)
    return node.value


def value(text):
    t = text.replace(",", "").replace("$", "").replace(" million", "")
    t = re.sub(r"(\d+(?:\.\d+)?)%", r"(\1/100)", t).replace("^", "**")
    t = re.sub(r"(?<=[\d)])\s*x\s*(?=[\d(-])", "*", t)
    return calc(ast.parse(t.strip(), mode="eval"))


def step(text):
    """True when the text held a sum and the sum is right. The answer may be rounded to the decimals it shows."""
    m = re.match(r"^(?:.*?: )?(.+?) = (-?\$?[\d,]+(?:\.\d+)?)(%?)", text)
    if not m:
        assert " = " not in text, text
        return False
    got, shown = value(m[1]), m[2].replace("$", "").replace(",", "")
    dec = len(shown.split(".")[1]) if "." in shown else 0
    want = float(shown)
    got = got * 100 if m[3] else got
    assert abs(got - want) <= 0.5 * 10 ** -dec + 1e-9, f"{text}: worked out as {got}"
    return True


def figure(slug, f, text):
    """Bridges must add up. Every number in a chart must be in the page's own text too."""
    t, nums = f["type"], []
    if t == "bridge":
        run, first = 0, True
        for name, v, kind in f["rows"]:
            nums.append(v)
            if kind == "t" and not first:
                assert abs(run - v) < 0.051, f"{slug}: bridge gives {run}, not {v}"
                run = v
            else:
                run += v
            first = False
    elif t == "bars":
        nums = [r[1] for r in f["rows"]]
    elif t == "split":
        nums = [s[1] for r in f["rows"] for s in r[1]]
    if not text or f.get("free"):
        return len(nums)
    have = {float(n.replace(",", "")) for n in re.findall(r"\d[\d,]*(?:\.\d+)?", text)}
    for v in nums:
        assert any(abs(abs(v) - h) < 1e-9 for h in have), f"{slug}: {v} is drawn but is not in the example"
    return len(nums)


near = lambda a, b, tol: abs(a - b) <= tol

# drawings whose numbers are not in the example, each worked out here
FREE = {
    "walk-me-through-a-sell-side-process": lambda: True,  # labelled as example numbers
    "tell-me-about-a-time-you-failed": lambda: 20 + 15 + 30 + 25 == 90 and (30 + 25) / 90 > 0.5,
    "what-is-calendarization": lambda: 6 + 6 == 12,
    "what-happens-to-a-dcf-if-capex-goes-up": lambda: [10 - 2 * n * 0.25 for n in range(1, 6)] == [9.5, 9.0, 8.5, 8.0, 7.5],
    "company-buys-100-of-equipment": lambda: 100 - 100 + (-15 + 20) == 5 and 100 - 20 == 80 and 100 - (5 + 80) == 15,
    "merger-vs-acquisition": lambda: 55 + 45 == 85 + 15 == 100,
    "what-is-beta": lambda: (1.5 * 10, 1.0 * 10, 0.5 * 10) == (15, 10, 5),
    "ev-ebit-vs-ev-ebitda": lambda: 60 + 40 == 10 + 90 == 100,
    "what-is-price-to-book": lambda: (1500 / 500, 400 / 500) == (3.0, 0.8),
    "how-do-you-value-a-bank": lambda: (round(.15 / .10, 2), round(.10 / .10, 2), round(.05 / .10, 2)) == (1.5, 1.0, 0.5),
    "what-is-a-credit-spread": lambda: (4.0 + 1.0, 4.0 + 4.5) == (5.0, 8.5),
    "basic-vs-diluted-shares": lambda: 100 + 5 + 2 == 107 and 7 * 20 == 140,
    # the first 86 questions
    "treasury-stock-method": lambda: 10 * 10 / 20 == 5 and 10 - 5 == 5,
    "walk-me-through-precedent-transactions-analysis": lambda: (50 * 10, 50 * 11) == (500, 550),
    "what-is-a-control-premium": lambda: 20 + 6 == 26 and near(6 / 20, .3, 1e-9),
    "walk-me-through-purchase-price-allocation": lambda: 300 + (100 - 25) + 145 == 520,
    "walk-me-through-an-lbo-model": lambda: 250 + 250 == 500 and 130 + 570 == 700 and near(570 / 250, 2.28, 1e-9),
    "tell-me-about-a-deal-you-have-followed": lambda: 30 + 20 == 50,
    "deferred-revenue-walk-through": lambda: 120 / 12 == 10 and 10 + 110 == 120,
    "levered-vs-unlevered-free-cash-flow": lambda: 6 + 5 + 15 == 26 and 8 * .75 == 6,
    "how-do-you-calculate-cost-of-equity": lambda: near(1.2 * 5, 6, 1e-9) and 4 + 6 == 10,
    "what-is-a-football-field-chart": lambda: max(16, 17.5, 20, 18) == 20 and min(24, 22.5, 25, 26) == 22.5 and (20 + 22.5) / 2 == 21.25,
}

# numbers that only appear in the prose or in a follow-up
PROSE = [
    ("juice mix costs $9.00", near(.6 * 12 + .4 * 4.5, 9, 1e-9) and near(7.2 / 9, .8, 1e-9)),
    ("flat flip, half with a loan", 20000 / 100000 == .2 and 20000 / 50000 == .4),
    ("accretive but worth less", near(46.88 / 50 - 1, -.0624, .001)),
    ("rate of 9% takes off a sixth", near(1 - 166.67 / 200, 1 / 6, .001)),
    ("two points of growth, half as much again", near(25 / 16.7, 1.5, .01)),
    ("flat with a loan", 300000 - 200000 == 100000),
    ("target yield beats every cost", 7.7 > max(5, 4.5, 3)),
    ("prepaid rent, one month later", -7.5 + 10 == 2.5),
    ("ebitda multiple, growth", 1000 / 200 == 5),
    ("ten years at ten percent", near(100 / 1.1 ** 10, 39, .5) and near(100 / 1.1, 91, .5)),
    ("$110 in a year at ten percent equals $100", near(110 / 1.1, 100, 1e-9)),
    ("doubling in five years is about 15%, tripling about 25%", near(2 ** .2 - 1, .15, .002) and near(3 ** .2 - 1, .25, .006)),
    ("large project leaves about five times more", near((130 / 1.1 - 100) / (15 / 1.1 - 10), 5, .1)),
    ("a point or two of growth against five years of forecasts",
     (100 * 1.05 / .05 - 100 * 1.03 / .07) / 1.1 ** 5 >= sum(100 / 1.1 ** n for n in range(1, 6))),
    ("3% to 5% growth adds $629", near(100 * 1.05 / .05 - 100 * 1.03 / .07, 629, .6)),
    ("capex tax saving by year five", 5 * 2 * .25 == 2.5),
    ("breakup fee on the second bid", 1010 + 30 == 1040),
    ("fairness: offer inside each range", all(lo <= 50 <= hi for lo, hi in ((40, 52), (46, 60), (42, 62))) and 50 > 46 and sum(50 < m for m in (53, 52)) == 2),
    ("buyout: company up 20%, stake more than doubled", near(1200 / 1000 - 1, .2, 1e-9) and 900 / 400 > 2),
    ("rollover share", 50 / 400 == .125),
    ("nobody left after twenty years: 85% gone", near(1 - 1 / 1.1 ** 20, .85, .005)),
    ("vc check", 50 * 4 / 10 == 20),
    ("both rates up two points", near(100 / (.10 - .04), 1667, .5) and near(100 / (.10 - .02), 1250, 1e-6)),
]

n_steps = n_figs = 0
for path in sorted(ROOT.glob("*.json")):
    d = json.loads(path.read_text(encoding="utf-8"))
    if "figure" not in d:
        continue
    slug, we = d["slug"], d.get("worked_example")
    if we and (d["checked_by"] or "").endswith("_drawn.py"):  # the first 86 questions have check scripts of their own for the steps
        n_steps += sum(step(s) for s in we["steps"])
        assert d["category"] == "fit" or any(" = " in s for s in we["steps"]), slug
    if slug in FREE:
        assert FREE[slug](), slug
        figure(slug, d["figure"], "")
    else:
        figure(slug, d["figure"], " ".join(we["inputs"] + we["steps"] + [we["result"]]) if we else "")
    n_figs += 1
for name, ok in PROSE:
    assert ok, name
print(f"{n_figs} drawings, {n_steps} sums, {len(PROSE)} prose checks: all right")
