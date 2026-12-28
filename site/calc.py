"""Interactive calculators (28 Dec 2026): /calculators/, a DCF, an LBO and the three statements that move as the visitor moves a slider.
The same model is written twice, here and in static/calc.js. check() proves the reference cases when the site is built, and qa.py compares
what the page prints with expected() for every position of every slider. Simple on purpose: round numbers a person can redo on paper."""
import html
import itertools
import math

import questions as Q

E = html.escape
MINUS = "\u2212"

# key: (name, lowest, highest, step, start, unit, hint)
DCF = {"f": ("Cash flow in year one", 50, 150, 10, 100, "m", "Free cash flow, after tax and investment."),
       "a": ("Added every year", 0, 20, 5, 10, "+m", "How much the cash flow grows, years two to five."),
       "w": ("WACC", 7, 13, .5, 10, "%", "The yearly return investors ask for."),
       "g": ("Growth after year five", 0, 4, .5, 2.5, "%", "Forever, so it has to stay small.")}
NET_DEBT, SHARES = 236, 100
LBO = {"i": ("Price paid", 7, 12, .5, 8, "x", "Times EBITDA of $100m."),
       "d": ("Debt", 2, 6, .5, 5, "x", "Also times EBITDA, at 10% interest."),
       "e": ("EBITDA growth a year", -10, 20, 5, 10, "+m", "Negative means the business shrinks."),
       "o": ("Price at the sale", 6, 12, .5, 8, "x", "Times EBITDA in the final year."),
       "y": ("Years held", 3, 7, 1, 5, "y", "How long before the fund sells.")}
E0, RATE, TAX, DA = 100, .10, .25, 20
AMT = {"m": ("Amount", 10, 100, 10, 10, "$", "Change it and see what scales."), "t": ("Tax rate", 0, 40, 5, 25, "%", "25% is the usual interview number.")}


def r(x, d=0):
    """Round half up the same way as calc.js."""
    m = 10 ** d
    v = math.floor(abs(x) * m + .5 + 1e-7) / m
    return -v if x < 0 and v else v


def usd(x, d=2, sign=False):
    v = r(x, d)
    return ((MINUS if v < 0 else "+" if sign and v > 0 else "") + f"${abs(v):,.{d}f}")


def cents(x, sign=True):
    """$10, but $7.50."""
    return usd(x, 0 if abs(r(x, 2) - r(x)) < 1e-9 else 2, sign)


def pct(x, d=1):
    v = r(x, d)
    return (MINUS if v < 0 else "") + f"{abs(v):.{d}f}%"


# ---------- the models ----------
def dcf(f, a, w, g):
    w, g = w / 100, g / 100
    fc = [f + a * k for k in range(5)]
    pv = [c / (1 + w) ** (k + 1) for k, c in enumerate(fc)]
    tv = fc[-1] * (1 + g) / (w - g)
    ptv = tv / (1 + w) ** 5
    ev = sum(pv) + ptv
    return dict(fc=fc, pv=pv, tv=tv, ptv=ptv, ev=ev, eq=ev - NET_DEBT, px=(ev - NET_DEBT) / SHARES, share=ptv / ev * 100)


def lbo(i, d, e, o, y):
    ev, debt, ebitda, short = i * E0, d * E0, E0, False
    d0, eq = debt, ev - debt
    for _ in range(int(y)):
        ebitda += e
        pre = ebitda - DA - d0 * RATE         # interest on the starting debt every year, as in our paper LBO
        cash = pre - max(pre, 0) * TAX          # depreciation and capex are both 20, so they cancel out
        short = short or cash < -1e-9
        debt -= cash
    out = ebitda * o
    left = out - debt
    gone = left <= 0
    moic = 0 if gone else left / eq
    irr = -100 if gone else (moic ** (1 / y) - 1) * 100
    return dict(ev=ev, d0=d0, eq=eq, ebitda=ebitda, out=out, d1=debt, left=left, gone=gone, short=short, moic=moic, irr=irr,
                growth=(ebitda - E0) * i, multiple=(o - i) * ebitda, paid=d0 - debt, gain=left - eq)


# event: (button, question slug, why, income statement, cash flow, assets, liabilities, equity). Numbers are multiples (k, t): k*A + t*A*tax
EVENTS = {
    "dep": ("Depreciation goes up", "depreciation-goes-up-by-10", "Depreciation lowers profit, but nobody pays it in cash. What you do save is tax, so cash goes up.",
            [("Depreciation", -1, 0), ("Tax", 0, 1)], [("Depreciation, added back", 1, 0)], [("Cash", 0, 1), ("PP&E", -1, 0)], []),
    "sale": ("A sale on credit", "accounts-receivable-goes-up-by-10", "The profit is booked today and taxed today, but the customer has not paid. Profit goes up while cash goes down.",
             [("Revenue", 1, 0), ("Tax", 0, -1)], [("Receivables", -1, 0)], [("Cash", 0, -1), ("Receivables", 1, 0)], []),
    "acc": ("A cost not paid yet", "accrued-expenses-go-up-by-10", "The cost lowers profit now, and the money leaves later. Until then the company owes it, and keeps the tax saving.",
            [("Expense", -1, 0), ("Tax", 0, 1)], [("Accrued expenses", 1, 0)], [("Cash", 0, 1)], [("Accrued expenses", 1, 0)]),
    "inv": ("Buys inventory", "inventory-goes-up-by-10", "Cash turns into goods on a shelf. There is no profit or loss until the goods are sold.",
            [], [("Inventory", -1, 0)], [("Cash", -1, 0), ("Inventory", 1, 0)], []),
    "eq": ("Buys equipment", "company-buys-100-of-equipment", "On the day it buys, cash turns into a machine. The cost reaches profit later, a little each year, as depreciation.",
           [], [("Capital expenditure", -1, 0)], [("Cash", -1, 0), ("PP&E", 1, 0)], []),
    "debt": ("Borrows money", "company-raises-100-of-debt", "Borrowed money is not income. Cash and debt go up together, and only the interest will reach profit.",
             [], [("Debt raised", 1, 0)], [("Cash", 1, 0)], [("Debt", 1, 0)]),
    "adv": ("A customer pays early", "deferred-revenue-walk-through", "The cash is in, but the work is not done, so it is not revenue yet. The company owes the customer a service.",
            [], [("Deferred revenue", 1, 0)], [("Cash", 1, 0)], [("Deferred revenue", 1, 0)]),
    "div": ("Pays a dividend", "what-are-retained-earnings", "A dividend is a payment to the owners, not a cost of doing business. It skips the income statement and comes out of retained earnings.",
            [], [("Dividend paid", -1, 0)], [("Cash", -1, 0)], []),
}


def statements(ev, m, t):
    _, _, _, inc, cf, assets, liab = EVENTS[ev]
    val = lambda row: row[1] * m + row[2] * m * t / 100
    i = [(n[0], val(n)) for n in inc]
    ni = sum(v for _, v in i)
    c = [("Net income", ni)] + [(x[0], val(x)) for x in cf]
    cash = sum(v for _, v in c)
    a, l = [(x[0], val(x)) for x in assets], [(x[0], val(x)) for x in liab]
    re_ = ni - (m if ev == "div" else 0)
    ta, tl = sum(v for _, v in a), sum(v for _, v in l) + re_
    return dict(inc=i, ni=ni, cf=c, cash=cash, assets=a, liab=l + [("Retained earnings", re_)], ta=ta, tl=tl)


# ---------- what the page prints ----------
def show_dcf(*v):
    m = dcf(*v)
    return [usd(m["px"]), usd(m["ev"], 0) + "m", usd(m["eq"], 0) + "m", pct(m["share"], 0)] + [usd(x, 0) for x in m["pv"] + [m["ptv"]]]


def show_lbo(*v):
    m = lbo(*v)
    big = [pct(m["irr"]), f'{r(m["moic"], 1):.1f}x']
    return big + [usd(m[k], 0) + "m" for k in ("d0", "eq")] + [usd(max(m["d1"], 0), 0) + "m", usd(max(m["left"], 0), 0) + "m"] + [usd(m[k], 0, True) + "m" for k in ("growth", "multiple", "paid")]


def show_st(ev, m, t):
    x = statements(ev, m, t)
    return [cents(x["ni"]), cents(x["cash"])] + [f"{n} {cents(v)}" for k in ("inc", "cf", "assets", "liab") for n, v in x[k]] + [cents(x["ta"]), cents(x["tl"])]


def steps(s):
    n = round((s[2] - s[1]) / s[3])
    return [s[1] + s[3] * k for k in range(n + 1)]


def expected():
    grid = lambda S: itertools.product(*(steps(s) for s in S.values()))
    key = lambda v: ",".join(f"{x:g}" if not isinstance(x, str) else x for x in v)
    return {"dcf": {key(v): "|".join(show_dcf(*v)) for v in grid(DCF)}, "lbo": {key(v): "|".join(show_lbo(*v)) for v in grid(LBO)},
            "st": {key((e, *v)): "|".join(show_st(e, *v)) for e in EVENTS for v in grid(AMT)}}


def check():
    near = lambda a, b: abs(a - b) < 1e-6
    base = lambda S: [s[4] for s in S.values()]
    b = dcf(*base(DCF))
    import dcf as chapter
    assert usd(b["px"]) == "$14.00" and b["fc"] == chapter.FCF, "the DCF starts where Build a DCF ends"
    b = lbo(*base(LBO))      # the paper LBO article: 800, 500, 300, debt 275 at exit, equity 925, 3.08x, 25.3%
    assert [b["ev"], b["d0"], b["eq"]] == [800, 500, 300] and near(b["d1"], 275) and near(b["left"], 925) and r(b["moic"], 2) == 3.08 and r(b["irr"], 1) == 25.3
    assert near(b["growth"], 400) and near(b["multiple"], 0) and near(b["paid"], 225)
    for v in itertools.product(*(steps(s) for s in LBO.values())):
        m = lbo(*v)
        assert near(m["growth"] + m["multiple"] + m["paid"], m["gain"]) and m["eq"] >= 100, v
    for v in itertools.product(*(steps(s) for s in DCF.values())):
        assert dcf(*v)["eq"] > 0, v
    d = Q.load()["qs"]
    for e in EVENTS:
        assert EVENTS[e][1] in d, EVENTS[e][1]
        for m, t in itertools.product(*(steps(s) for s in AMT.values())):
            x = statements(e, m, t)
            assert near(x["ta"], x["tl"]) and near(x["cash"], x["assets"][0][1]), (e, m, t)
    x = statements("dep", 10, 25)
    assert (x["ni"], x["cash"], x["ta"]) == (-7.5, 2.5, -7.5)
    x = statements("sale", 10, 25)
    assert (x["ni"], x["cash"], x["ta"]) == (7.5, -2.5, 7.5)


# ---------- the page ----------
def fmt(v, unit):
    if unit == "%":
        return f"{v:g}%"
    if unit == "x":
        return f"{v:.1f}x"
    if unit == "y":
        return f"{v:g} years"
    if unit == "$":
        return f"${v:g}"
    return (MINUS if v < 0 else "+" if unit == "+m" and v > 0 else "") + f"${abs(v):g}m"


def slider(tool, key, s):
    name, lo, hi, step, cur, unit, hint = s
    p = (cur - lo) / (hi - lo) * 100
    return (f'<div class="cs"><label for="c-{tool}-{key}">{E(name)}</label><output for="c-{tool}-{key}">{fmt(cur, unit)}</output>'
            f'<input id="c-{tool}-{key}" type="range" min="{lo:g}" max="{hi:g}" step="{step:g}" value="{cur:g}" data-k="{key}" data-u="{unit}" style="--p:{p:.1f}%">'
            f'<p>{E(hint)}</p></div>')


def tries(rows):
    """A question first, then a button that moves the sliders there."""
    lis = "".join(f'<li><button type="button" data-set="{E(to)}"><span>{E(q)}</span><b>Show me</b></button></li>' for q, to in rows)
    return f'<div class="cx__try"><p class="label">Guess first, then tap</p><ul>{lis}</ul></div>'


def links(rows):
    return '<p class="cx__more">' + "".join(f'<a class="link" href="{h}">{E(t)}</a>' for h, t in rows) + "</p>"


def body(G):
    import products
    check()
    qs = Q.load()["qs"]
    b, p = show_dcf(*[s[4] for s in DCF.values()]), dcf(*[s[4] for s in DCF.values()])
    top = max(p["pv"] + [p["ptv"]])
    cols = "".join(f'<li{" class=\"is-tv\"" if k == 5 else ""}><b>{b[4 + k]}</b><i style="height:{x / top * 100:.1f}%"></i><span>{"After" if k == 5 else f"Yr {k + 1}"}</span></li>' for k, x in enumerate(p["pv"] + [p["ptv"]]))
    d_out = (f'<div class="cx__out"><p class="cx__l">Value of one share</p><p class="cx__n" data-o="0" aria-live="polite">{b[0]}</p>'
             f'<ol class="cx__cols" aria-label="What each year is worth today, in $ millions" data-cols>{cols}</ol><p class="cx__cap">What each year is worth today, $m. The last bar is every year after five.</p></div>')
    d_in = "".join(slider("d", k, s) for k, s in DCF.items())
    d_tot = (f'<dl class="cx__dl"><div><dt>Enterprise value</dt><dd data-o="1">{b[1]}</dd></div><div><dt>Less net debt</dt><dd>{MINUS}${NET_DEBT}m</dd></div>'
             f'<div><dt>Equity value</dt><dd data-o="2">{b[2]}</dd></div><div><dt>Comes from after year five</dt><dd data-o="3">{b[3]}</dd></div></dl>')
    s1 = f"""<section id="dcf" class="cx-s"><div class="wrap">{G.s_head(1, "What is a company <em>worth</em>?", "Move one slider. A higher WACC shrinks every bar, and the last one most.", "The DCF")}
<div class="cx" data-calc="dcf">{d_out}<div class="cx__in">{d_in}<button class="link" type="button" data-reset>Start again</button></div>
<div class="cx__why" data-why aria-live="polite"><p class="label">Why it moved</p><p data-w>Nothing has moved yet. At these numbers one share is worth {b[0]}.</p></div>{d_tot}
{tries([("WACC goes from 10% to 11%. Does the share lose more or less than a tenth of its value?", "w=11"), ("Growth after year five goes from 2.5% to 3.5%. How far does the price move?", "g=3.5"), ("Year one brings in 10% more cash, $110m. Does the share gain 10% too?", "f=110")])}</div>
{links([("/build-a-dcf/", "Build it step by step"), (Q.href("what-happens-to-a-dcf-if-the-discount-rate-goes-up"), "How to say it in an interview")])}</div></section>"""

    b = show_lbo(*[s[4] for s in LBO.values()])
    m = lbo(*[s[4] for s in LBO.values()])
    big = max(m["ev"], max(m["d1"], 0) + max(m["left"], 0))
    def bar(t, de, eq, i):
        return (f'<li><p>{t}</p><span class="cx__bar"><i class="is-d" data-b="{i}" style="width:{de / big * 100:.1f}%"></i><i class="is-e" data-b="{i + 1}" style="width:{eq / big * 100:.1f}%"></i></span>'
                f'<p class="cx__k"><span><i class="is-d"></i>Debt <b data-o="{2 + i}">{b[2 + i]}</b></span><span><i class="is-e"></i>The fund <b data-o="{3 + i}">{b[3 + i]}</b></span></p></li>')
    l_out = (f'<div class="cx__out"><div class="cx__pair"><div><p class="cx__l">Return a year (IRR)</p><p class="cx__n" data-o="0" aria-live="polite">{b[0]}</p></div><div><p class="cx__l">Money back</p><p class="cx__n" data-o="1">{b[1]}</p></div></div>'
             f'<ul class="cx__bars">{bar("Day one", m["d0"], m["eq"], 0)}{bar("At the sale", m["d1"], m["left"], 2)}</ul></div>')
    mx = max(abs(m[k]) for k in ("growth", "multiple", "paid"))
    att = "".join(f'<li><span>{t}</span><span class="cx__at"><i data-a="{i}" style="width:{abs(m[k]) / mx * 100:.1f}%"></i></span><b data-o="{6 + i}">{b[6 + i]}</b></li>'
                  for i, (t, k) in enumerate((("Bigger profits", "growth"), ("A higher multiple", "multiple"), ("Cash the company made", "paid"))))
    s2 = f"""<section id="lbo" class="cx-s alt"><div class="wrap">{G.s_head(2, "How does a fund make <em>money</em>?", "It buys with a lot of debt, lets the business pay the debt down, and sells. Watch who owns what at the end.", "The LBO")}
<div class="cx" data-calc="lbo">{l_out}<div class="cx__in">{"".join(slider("l", k, s) for k, s in LBO.items())}<button class="link" type="button" data-reset>Start again</button></div>
<div class="cx__why" data-why aria-live="polite"><p class="label">Why it moved</p><p data-w>Nothing has moved yet. The fund puts in {b[3]} and gets {b[5]} back after five years.</p></div>
<div class="cx__att"><p class="label">Where the gain comes from</p><ul>{att}</ul></div>
{tries([("The fund borrows 6x, not 5x. Same company. Does the return go up?", "d=6"), ("Now the same 6x of debt, but EBITDA falls $10m a year. What is left for the fund?", "d=6;e=-10"), ("The fund pays 10x and still sells at 8x. Is it still a good deal?", "i=10")])}</div>
{links([("/guides/articles/paper-lbo/", "Do it on paper, step by step"), (Q.href("what-drives-returns-in-an-lbo"), "How to say it in an interview")])}</div></section>"""

    x = statements("dep", 10, 25)
    chips = "".join(f'<label><input type="radio" name="ev" value="{k}"{" checked" if k == "dep" else ""} data-h="{e[1]}"><span>{E(e[0])}</span></label>' for k, e in EVENTS.items())
    def rows(l, total=None):
        out = "".join(f'<li><span>{E(n)}</span><b>{cents(v)}</b></li>' for n, v in l)
        return out + (f'<li class="is-t"><span>{total[0]}</span><b>{cents(total[1])}</b></li>' if total else "")
    s3 = f"""<section id="statements" class="cx-s"><div class="wrap">{G.s_head(3, "What moves, and <em>where</em>?", "Pick what happens. All three statements answer at once, and the balance sheet always balances.", "The three statements")}
<div class="cx cx--st" data-calc="st"><fieldset class="cx__ev"><legend class="vh">What happens</legend>{chips}</fieldset><div class="cx__in">{"".join(slider("s", k, s) for k, s in AMT.items())}</div>
<div class="cx__st" aria-live="polite"><article><p class="cx__num">1</p><h3>Income statement</h3><ul data-l="inc">{rows(x["inc"], ("Net income", x["ni"]))}</ul></article>
<article><p class="cx__num">2</p><h3>Cash flow</h3><ul data-l="cf">{rows(x["cf"], ("Change in cash", x["cash"]))}</ul></article>
<article><p class="cx__num">3</p><h3>Balance sheet</h3><ul data-l="as">{rows(x["assets"], ("Assets", x["ta"]))}</ul><ul data-l="li">{rows(x["liab"], ("Liabilities and equity", x["tl"]))}</ul></article></div>
<div class="cx__why"><p class="label">Why</p><p data-w>{E(EVENTS["dep"][2])}</p><a class="link" data-q href="{Q.href(EVENTS["dep"][1])}">Hear how to say it in an interview</a></div></div></div></section>"""
    s3 = s3.replace("Hear how to say it", "How to say it")

    assert all(s in qs for s in ("what-drives-returns-in-an-lbo", "what-happens-to-a-dcf-if-the-discount-rate-goes-up"))
    hero = ('<section class="phb s--night cx-h" data-noreveal><div class="wrap"><p class="label">Calculators · Free, no sign-up</p>'
            '<h1 data-split>Move a number. <em>See why</em><span class="dot">.</span></h1><p class="lead">Three small models you can play with on your phone. Guess what happens, move the slider, then read the reason.</p>'
            '<nav class="cx-nav" aria-label="Calculators"><a href="#dcf"><b>DCF</b><span>What a company is worth</span></a><a href="#lbo"><b>LBO</b><span>How a fund makes money</span></a><a href="#statements"><b>Three statements</b><span>What moves, and where</span></a></nav>'
            '<noscript><p>The sliders need JavaScript. The numbers below show the starting point of each model.</p></noscript></div></section>')
    note = ('<section class="cx-note"><div class="wrap"><p class="fine">These are made-up companies with round numbers, for practice only. They leave out a lot, such as fees, working capital and changing tax. '
            'In the LBO, EBITDA starts at $100m, tax is 25%, depreciation and capital spending are $20m a year each, and interest is charged on the starting debt every year. All spare cash pays down debt, and stays in the company once the debt is gone. If a year brings in too little cash, the gap is added to the debt. '
            'Nothing you move here leaves your browser. Not financial advice.</p></div></section>')
    offer = products.offer_section("lbo", label="When you want to build the whole model")
    return hero + s1 + s2 + offer + s3 + note + G.cta_band("statements", 4) + Q.crumbs_ld(G, [("Home", "/"), ("Calculators", "/calculators/")])


def teaser():
    hs = (28, 31, 34, 37, 40, 96)
    bars = "".join(f'<i style="height:{h}%"></i>' for h in hs)
    return (f'<a class="pr-t cx-t" href="/calculators/"><span class="cx-t__p" aria-hidden="true"><span class="cx-t__b">{bars}</span><span class="cx-t__s"><i></i></span></span>'
            f'<span class="pr-t__b"><span class="kicker">Calculators, free</span><b>Move a number and see what happens.</b>'
            f'<span>A DCF, an LBO and the three statements, simple enough for a phone.</span><span class="link">Try one</span></span></a>')
