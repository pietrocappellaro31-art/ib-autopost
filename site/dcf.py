"""Build a DCF in six scrolls (W3, 13 Dec 2026): /build-a-dcf/.

A scroll-driven chapter on a night stage: cash flows, terminal value, discounting, enterprise value, the bridge to a
share price, then WACC and growth levers that re-run the model live, a sensitivity table and the free guide form.

Every number is computed here and checked before the page is built: the base case must equal the home page scene
(home.hero_dcf), the perpetuity must equal the long explicit sum, rounded parts must add up as shown, and the table must
move the right way. qa.py then drives the page in Chromium and checks that the JS model prints exactly the strings
expected_steps() and grid() print here, step by step and for every lever position."""
import html
import json
import math

from content import GUIDES

E = html.escape

FCF = [100, 110, 120, 130, 140]      # illustrative unlevered free cash flow, $m
NET_DEBT, SHARES = 236, 100          # $m, m shares
WACC, G = 0.10, 0.025                # base case
WACCS = [round(0.08 + 0.005 * i, 3) for i in range(9)]    # 8.0% to 12.0%
GS = [round(0.015 + 0.005 * i, 3) for i in range(5)]      # 1.5% to 3.5%
MINUS = "−"                     # the minus sign, never a dash


def rnd(x):
    """Round half up, the same as JS Math.round for positive numbers."""
    return math.floor(x + 0.5)


def fm(x):
    return f"{rnd(x):,}"


def pc(x):
    return f"{x * 100:.1f}%"


def model(wacc, g):
    pv = [f / (1 + wacc) ** (t + 1) for t, f in enumerate(FCF)]
    tv = FCF[-1] * (1 + g) / (wacc - g)
    pv_tv = tv / (1 + wacc) ** len(FCF)
    ev = sum(pv) + pv_tv
    eq = ev - NET_DEBT
    return dict(pv=pv, df=[1 / (1 + wacc) ** (t + 1) for t in range(len(FCF))], tv=tv, pv_tv=pv_tv,
                sum_pv=sum(pv), ev=ev, eq=eq, px=eq / SHARES, share=pv_tv / ev)


def expected_steps(wacc=WACC, g=G):
    """The formula line and the readout the stage shows at each step. The JS builds the same strings."""
    m = model(wacc, g)
    fl = " · ".join(str(f) for f in FCF)
    out = {
        1: (f"FCF {fl} = {fm(sum(FCF))} over five years", "Five years of cash flow", f"${fm(sum(FCF))}m"),
        2: (f"TV = {FCF[-1]} × (1 + {pc(g)}) ÷ ({pc(wacc)} {MINUS} {pc(g)}) = {fm(m['tv'])}", "Terminal value", f"${fm(m['tv'])}m"),
        3: (f"PV = FCF ÷ (1 + {pc(wacc)})^t · TV today = {fm(m['tv'])} × {m['df'][-1]:.3f} = {fm(m['pv_tv'])}",
            "Terminal value today", f"${fm(m['pv_tv'])}m"),
        4: (f"EV = {fm(m['sum_pv'])} + {fm(m['pv_tv'])} = {fm(m['ev'])} · terminal value {rnd(m['share'] * 100)}% of EV",
            "Enterprise value", f"${fm(m['ev'])}m"),
        5: (f"Equity = {fm(m['ev'])} {MINUS} {NET_DEBT} = {fm(m['eq'])} · ÷ {SHARES}m shares = ${m['px']:.2f}",
            "Value per share", f"${m['px']:.2f}"),
        6: (f"WACC {pc(wacc)} · g {pc(g)} · EV {fm(m['ev'])} · equity {fm(m['eq'])} · TV {rnd(m['share'] * 100)}% of EV",
            "Value per share", f"${m['px']:.2f}"),
    }
    return out


def grid():
    return {(w, g): f"{model(w, g)['px']:.2f}" for w in WACCS for g in GS}


def check():
    """Fail the build if any number on the page is wrong."""
    import home
    h = home.hero_dcf()
    m = model(WACC, G)
    # 1. the same company as the home page scene
    assert (h["fcf"], h["wacc"], h["g"], h["net_debt"], h["shares"]) == (FCF, WACC, G, NET_DEBT, SHARES)
    assert [rnd(x) for x in m["pv"]] == h["pv"] and rnd(m["tv"]) == h["tv"] and rnd(m["pv_tv"]) == h["pv_tv"]
    assert rnd(m["ev"]) == h["ev"] and rnd(m["eq"]) == h["eq"] and f"{m['px']:.2f}" == h["px"] == "14.00"
    # 2. rounded parts on the stage add up as written
    assert rnd(m["sum_pv"]) == sum(rnd(x) for x in m["pv"]) == 448, m["sum_pv"]
    assert rnd(m["sum_pv"]) + rnd(m["pv_tv"]) == rnd(m["ev"]) == 1636
    assert rnd(m["ev"]) - NET_DEBT == rnd(m["eq"]) == 1400
    assert rnd(m["tv"]) * round(m["df"][-1], 3) - rnd(m["pv_tv"]) < 0.5      # 1,913 x 0.621 = 1,188
    assert [f"{x:.3f}" for x in m["df"]] == ["0.909", "0.826", "0.751", "0.683", "0.621"]
    # 3. every cell of the table: perpetuity equals the explicit sum, WACC above growth, price moves the right way
    gd = grid()
    for w in WACCS:
        for g in GS:
            assert w > g
            mm = model(w, g)
            explicit = sum(FCF[-1] * (1 + g) ** k / (1 + w) ** (len(FCF) + k) for k in range(1, 6000))
            assert abs(explicit - mm["pv_tv"]) < 1e-6, (w, g)
    for i, w in enumerate(WACCS):
        row = [float(gd[(w, g)]) for g in GS]
        assert row == sorted(row) and len(set(row)) == len(row), row             # higher growth, higher price
        if i:
            assert all(float(gd[(w, g)]) < float(gd[(WACCS[i - 1], g)]) for g in GS)  # higher WACC, lower price
    assert gd[(0.10, 0.025)] == "14.00" and gd[(0.08, 0.035)] == "24.28" and gd[(0.12, 0.015)] == "9.56"
    lo, hi = gd[(0.11, 0.025)], gd[(0.09, 0.025)]
    assert (lo, hi) == ("12.02", "16.59"), (lo, hi)
    assert rnd(m["share"] * 100) == 73 and "73%" in FOLLOWUPS[1][1][0]
    return m, gd


# ---------------- markup ----------------
SCALE = 2000


def stage(m):
    """The stage in its final no-JS state (step 5 at scale $2,000m): the HTML always holds the finished chart."""
    p = lambda v: f"{v / SCALE * 100:.2f}"
    cols, base = [], 0
    for i, f in enumerate(FCF):
        cols.append((f"Y{i + 1}", f"Year {i + 1}", "y", base, m["pv"][i], f, f"×{m['df'][i]:.3f}"))
        base += m["pv"][i]
    cols.append(("TV", "Terminal value", "tv", base, m["pv_tv"], m["tv"], f"×{m['df'][-1]:.3f}"))
    cols.append(("EV", "Enterprise value", "ev", 0, m["ev"], 0, ""))
    cols.append(("Debt", "Less net debt", "debt", m["eq"], NET_DEBT, 0, ""))
    cols.append(("Eq", "Equity value", "eq", 0, m["eq"], 0, ""))
    out = ""
    for k, lab, cls, b, h, raw, df in cols:
        v = (MINUS if cls == "debt" else "") + fm(h)
        gh = f'<i class="gh" style="--h:{p(raw)}"></i>' if raw else ""
        out += (f'<div class="bd__c bd__c--{cls}"><div class="bd__plot">{gh}<i class="bar" style="--b:{p(b)};--h:{p(h)}"><b class="v">{v}</b></i></div>'
                f'<span class="bd__k" title="{E(lab)}">{E(k)}</span><span class="bd__df">{E(df)}</span></div>')
    f5, l5, v5 = expected_steps()[5]
    rail = "".join(f'<i style="--on:{1 if i < 5 else 0}"></i>' for i in range(6))
    return (f'<div class="bd__stage" aria-hidden="true"><div class="bd__bar"><span class="idx"><i class="live"></i>Illustrative company · $m</span>'
            f'<span class="counter"><b data-bd-n>05</b> / 06</span></div><div class="bd__rail" data-bd-rail>{rail}</div>'
            f'<div class="bd__chart"><span class="bd__axis" data-bd-axis>{SCALE:,}</span><div class="bd__wf">{out}</div></div>'
            f'<div class="bd__foot"><p class="bd__f" data-bd-f>{E(f5)}</p><div class="bd__out"><p class="label" data-bd-l>{E(l5)}</p>'
            f'<p class="num bd__big" data-bd-v>{E(v5)}</p></div></div></div>')


def lever(key, name, vals, cur, hint):
    lo, hi = vals[0] * 100, vals[-1] * 100
    marks = "".join(f"<span>{v * 100:g}%</span>" for v in (vals[0], vals[len(vals) // 2], vals[-1]))
    return (f'<label class="lever"><span class="lever__top"><span class="lever__n">{E(name)}</span><output data-o="{key}">{pc(cur)}</output></span>'
            f'<input type="range" min="{lo:g}" max="{hi:g}" step="0.5" value="{cur * 100:g}" data-lever="{key}" aria-label="{E(name)}, percent">'
            f'<span class="lever__marks" aria-hidden="true">{marks}</span><span class="lever__hint">{E(hint)}</span></label>')


def chapters(m, gd):
    tvx = expected_steps()
    ch = [
        ("Project the <em>cash</em> flows.",
         f"Start with unlevered free cash flow: the cash the business generates after tax and reinvestment, before anyone "
         f"is paid interest. Our company makes ${FCF[0]}m next year, rising to ${FCF[-1]}m in year five.",
         "Unlevered free cash flow = EBIT × (1 − tax rate) + D&amp;A − capex − increase in working capital."),
        ("Add a <em>terminal</em> value.",
         f"The company does not stop after year five. Grow the year-5 cash flow at {pc(G)} a year forever and value that "
         f"whole stream in one step: ${fm(m['tv'])}m. Watch the first five years shrink beside it.",
         f"Gordon growth: next year's cash flow ÷ (WACC − g). Growth must stay below WACC."),
        ("Discount to <em>today</em>.",
         f"A dollar in five years is worth less than a dollar now. Divide each year's cash flow by (1 + WACC) to the power "
         f"of its year. At {pc(WACC)}, the ${fm(m['tv'])}m terminal value is worth ${fm(m['pv_tv'])}m today.",
         "The terminal value is discounted by year 5's factor, because it is measured at the end of year 5."),
        ("Sum to <em>enterprise</em> value.",
         f"${fm(m['sum_pv'])}m from the five years plus ${fm(m['pv_tv'])}m of terminal value: an enterprise value of "
         f"${fm(m['ev'])}m. {rnd(m['share'] * 100)}% of it comes from the terminal value.",
         "Expect the follow-up: why is so much of the value in the terminal value?"),
        ("Bridge to a <em>share</em> price.",
         f"Enterprise value belongs to lenders and shareholders together. Take away ${NET_DEBT}m of net debt and "
         f"${fm(m['eq'])}m is left for equity. Over {SHARES}m shares, that is ${m['px']:.2f} a share.",
         "Net debt = debt − cash. Use diluted shares in a real model."),
    ]
    out = ""
    for i, (h, p, note) in enumerate(ch, 1):
        out += (f'<article class="bd__ch" id="ch-{i}" data-step="{i}"><div class="bd__card"><p class="bd__ix"><span>[{i:02d}]</span> Chapter {i} of 6</p>'
                f'<h2>{h}</h2><p>{E(p)}</p><p class="bd__note">{note}</p></div></article>')
    levers = (lever("w", "WACC", WACCS, WACC, "The return investors demand. Higher means a lower price.") +
              lever("g", "Growth, g", GS, G, "Long-run growth forever. Small moves matter."))
    lo, hi = gd[(0.11, 0.025)], gd[(0.09, 0.025)]
    out += (f'<article class="bd__ch bd__ch--6" id="ch-6" data-step="6"><div class="bd__card"><p class="bd__ix"><span>[06]</span> Chapter 6 of 6</p>'
            f'<h2>Now move the <em>levers</em>.</h2><p>WACC and growth are judgment calls, and the price is very sensitive to both. '
            f'One point of WACC either way takes ${m["px"]:.2f} to ${hi} at 9% or ${lo} at 11%.</p>'
            f'<div class="levers" data-levers>{levers}<button class="lever__reset" type="button" data-reset>Reset to {pc(WACC)} and {pc(G)}</button></div>'
            f'<p class="bd__more"><a class="link" href="#table">See every combination</a></p></div></article>')
    return out


def table(gd):
    head = "".join(f"<th scope=\"col\">{pc(g)}</th>" for g in GS)
    rows = ""
    for w in WACCS:
        cells = ""
        for g in GS:
            base = ' class="is-base"' if (w, g) == (WACC, G) else ""
            cells += (f'<td{base}><button type="button" data-w="{w * 100:g}" data-g="{g * 100:g}" '
                      f'aria-label="WACC {pc(w)}, growth {pc(g)}: ${gd[(w, g)]} a share">{gd[(w, g)]}</button></td>')
        rows += f'<tr><th scope="row">{pc(w)}</th>{cells}</tr>'
    return (f'<div class="sens"><p class="sens__axis"><span class="idx">Terminal growth</span></p><div class="tbl"><table class="sens__t" data-sens>'
            f'<caption class="vh">Value per share in dollars by WACC (rows) and terminal growth (columns)</caption>'
            f'<thead><tr><th scope="col"><span class="idx">WACC</span></th>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
            f'<p class="fine sens__key"><span><i class="k k--base"></i>Base case, {pc(WACC)} and {pc(G)}</span><span><i class="k k--cur"></i>Your levers. Tap any cell to set them.</span></p></div>')


FOLLOWUPS = [
    ("Why unlevered free cash flow?",
     ["Because a DCF of the whole business values it for lenders and shareholders together. Unlevered cash flow is "
      "before interest, so it is the cash available to both. That is also why it is discounted at WACC, the blended cost "
      "of both kinds of capital."]),
    ("Why is most of the value in the terminal value?",
     ["Because it covers every year after the forecast, forever. In this example it is 73% of enterprise value. That is "
      "why small changes in WACC or growth move the price so much, as the levers above show."]),
    ("Perpetuity growth or exit multiple?",
     ["Both are used. The perpetuity growth method grows the last cash flow forever, as here. The exit multiple method "
      "applies a multiple, such as EV/EBITDA, to the final year. A good answer names both and uses one to sanity-check "
      "the other."]),
    ("Why must growth stay below WACC?",
     ["The formula divides by WACC minus growth. If growth reached WACC the value would be infinite, and above it the "
      "result turns negative and means nothing. Long-run growth is usually kept at or below the long-run growth of the "
      "economy."]),
]


def body(G_):
    """G_ is the gen module (s_head, kit_form)."""
    m, gd = check()
    import home
    g0 = next(g for g in GUIDES if g["form"] == "dcf")
    pages = dict(g0["meta"])["LENGTH"]
    names = ["Project the cash flows", "Add a terminal value", "Discount to today", "Sum to enterprise value",
             "Bridge to a share price", "Move the levers"]
    idx = "".join(f'<li><a href="#ch-{i}"><span class="idx">[{i:02d}]</span><span class="t">{E(n)}</span></a></li>' for i, n in enumerate(names, 1))
    data = json.dumps(dict(fcf=FCF, nd=NET_DEBT, sh=SHARES, w=WACC, g=G, scale=SCALE))

    hero = f"""<section class="hero bd-hero" data-noreveal><div class="wrap"><p class="label">[00] Interactive · Valuation</p>
<div class="bd-hero__grid"><h1 data-split>Build a DCF in <em>six</em> scrolls<span class="dot">.</span></h1>
<div><p class="lead">Scroll, and a valuation assembles in front of you: cash flows, a terminal value, discounting, enterprise value, then a share price. At the end, the levers are yours.</p>
<ul class="assure"><li>Illustrative company</li><li>Every number checked</li><li>About three minutes</li></ul></div></div>
<ol class="bd-hero__ix">{idx}</ol><a class="bd-cue" href="#ch-1"><i aria-hidden="true"></i>Scroll to begin</a></div></section>"""

    scrolly = f"""<section class="s--night bd" id="build" data-bd='{data}' data-noreveal aria-label="Build a DCF, six chapters"><div class="wrap bd__grid">
<div class="bd__chs">{chapters(m, gd)}</div><div class="bd__sticky">{stage(m)}</div></div></section>"""

    sens = f"""<section class="alt" id="table"><div class="wrap">{G_.s_head(7, "Every answer at <em>once</em>.", "The same company at every pair of assumptions. Value per share in dollars. A DCF is usually shown with a table like this, because no one knows WACC or growth exactly.", "Sensitivity table")}
{table(gd)}</div></section>"""

    tiles = "".join(f"<details><summary>{E(q)}</summary>{''.join(f'<p>{E(a)}</p>' for a in ans)}</details>" for q, ans in FOLLOWUPS)
    fu = f"""<section><div class="wrap"><div class="two"><div>{G_.s_head(8, "The follow-ups come <em>next</em>.", "", "Expect these")}</div><div>{tiles}</div></div></div></section>"""

    toc = "".join(f'<li><span>{E(a)}</span><span>{E(b)}</span></li>' for a, b in g0["inside"][:4])
    close = f"""<section class="s--paper2 bd-close" id="guide"><div class="wrap">{G_.s_head(9, "Now say it in <em>ninety</em> seconds.", "You have built it. The free guide turns it into the answer interviewers expect, with a worked example and the follow-ups that come next.", "The free guide")}
<div class="two offer__grid"><div class="offer__obj">{home.guide_cover(g0)}</div><div><p class="kicker">Free PDF · {E(pages)}</p><ul class="toc">{toc}</ul>
{G_.kit_form('dcf')}<ul class="assure" style="margin-top:18px"><li>Free {E(pages.replace(' pages', '-page'))} PDF</li><li>No card</li><li>Unsubscribe any time</li></ul>
<p style="margin-top:36px"><a class="link" href="/#qotd">Practice with today's question</a></p></div></div></div></section>"""

    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": " ".join(a)}} for q, a in FOLLOWUPS]}
    return hero + scrolly + sens + fu + close + f'<script type="application/ld+json">{json.dumps(ld)}</script>'
