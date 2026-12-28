"""Home page (W2, 13 Dec 2026; reordered 25 Dec 2026): the motto shown on one question, products, quiz, guide with the "deal room" scene.
Every number in the scene comes from hero_dcf(), which checks itself two ways before the page is built."""
import html
import json

from content import FAQ, GUIDES, MOTTO, PRODUCTS, SUPERDAY

E = html.escape


# ---------- the worked DCF behind the hero scene (illustrative, $m) ----------
def hero_dcf():
    fcf = [100, 110, 120, 130, 140]
    wacc, g, net_debt, shares = 0.10, 0.025, 236, 100
    pv = [x / (1 + wacc) ** (t + 1) for t, x in enumerate(fcf)]
    tv = fcf[-1] * (1 + g) / (wacc - g)                    # Gordon growth on year-5 cash flow
    pv_tv = tv / (1 + wacc) ** len(fcf)
    ev = sum(pv) + pv_tv
    eq = ev - net_debt
    px = eq / shares
    # check 1: the perpetuity equals the long explicit sum of the growing cash flows after year 5
    explicit = sum(fcf[-1] * (1 + g) ** k / (1 + wacc) ** (len(fcf) + k) for k in range(1, 4000))
    assert abs(explicit - pv_tv) < 1e-6, (explicit, pv_tv)
    # check 2: the figures on screen are whole $m and must add up as shown
    r_pv, r_tv, r_ev, r_eq = [round(x) for x in pv], round(pv_tv), round(ev), round(eq)
    assert sum(r_pv) + r_tv == r_ev, (r_pv, r_tv, r_ev)
    assert r_ev - net_debt == r_eq and f"{px:.2f}" == f"{r_eq / shares:.2f}", (r_ev, r_eq, px)
    assert (r_pv, r_tv, round(tv), r_ev, r_eq, f"{px:.2f}") == ([91, 91, 90, 89, 87], 1188, 1913, 1636, 1400, "14.00")
    share = round(pv_tv / ev * 100)
    assert share == 73, share
    return dict(fcf=fcf, wacc=wacc, g=g, net_debt=net_debt, shares=shares, pv=r_pv, tv=round(tv), pv_tv=r_tv,
                ev=r_ev, eq=r_eq, px=f"{px:.2f}", tv_share=share)


def fm(n):
    return f"{n:,}"


def deal_scene():
    d = hero_dcf()
    SCALE = 2000  # every bar height is a share of $2,000m
    cols, base = [], 0
    for i, (f, p) in enumerate(zip(d["fcf"], d["pv"]), 1):
        cols.append(dict(k=f"Y{i}", lab=f"Year {i}", raw=f, val=p, base=base, cls="y"))
        base += p
    cols.append(dict(k="TV", lab="Terminal value", raw=d["tv"], val=d["pv_tv"], base=base, cls="tv"))
    cols.append(dict(k="EV", lab="Enterprise value", raw=0, val=d["ev"], base=0, cls="ev"))
    cols.append(dict(k="Debt", lab="Less net debt", raw=0, val=d["net_debt"], base=d["eq"], cls="debt", minus=True))
    cols.append(dict(k="Equity", lab="Equity value", raw=0, val=d["eq"], base=0, cls="eq"))
    pct = lambda v: f"{v / SCALE * 100:.2f}"
    html_cols = ""
    for c in cols:
        v = ("-" if c.get("minus") else "") + fm(c["val"])
        ghost = f'<i class="gh" style="--h:{pct(c["raw"])}"></i>' if c["raw"] else ""
        html_cols += (f'<div class="wf__c wf__c--{c["cls"]}" data-raw="{c["raw"]}" data-val="{c["val"]}" data-base="{c["base"]}"'
                      f'{" data-minus" if c.get("minus") else ""}><div class="wf__plot">{ghost}'
                      f'<i class="bar" style="--b:{pct(c["base"])};--h:{pct(c["val"])}"><b class="v">{v}</b></i></div>'
                      f'<span class="wf__k" title="{E(c["lab"])}">{E(c["k"])}</span></div>')
    steps = [("Project free cash flow", f"Five years of unlevered free cash flow, ${d['fcf'][0]}m rising to ${d['fcf'][-1]}m."),
             ("Add a terminal value", f"Year-5 cash flow grown at {d['g'] * 100:.1f}% forever: ${fm(d['tv'])}m."),
             ("Discount at WACC", f"Everything brought back to today at {d['wacc'] * 100:.0f}%. The terminal value falls to ${fm(d['pv_tv'])}m."),
             ("Sum to enterprise value", f"${fm(sum(d['pv']))}m of discounted cash flow plus ${fm(d['pv_tv'])}m of terminal value: ${fm(d['ev'])}m."),
             ("Bridge to a share price", f"Less ${d['net_debt']}m of net debt is ${fm(d['eq'])}m of equity, over {d['shares']}m shares.")]
    ol = "".join(f'<li data-s="{i}"><span class="idx">{i}</span><span><b>{E(a)}</b><small>{E(b)}</small></span></li>' for i, (a, b) in enumerate(steps, 1))
    q = "Walk me through a DCF."
    return f"""<div class="deal" data-scene data-scale="{SCALE}" role="figure" aria-label="An illustrative DCF answer: five years of free cash flow and a terminal value, discounted at {d['wacc'] * 100:.0f}%, sum to an enterprise value of ${fm(d['ev'])}m; less ${d['net_debt']}m of net debt gives ${fm(d['eq'])}m of equity, or ${d['px']} per share.">
<div class="wrap"><div class="deal__bar"><span class="idx"><i class="live"></i>The deal room</span><span class="idx deal__meta">Illustrative · $m · WACC {d['wacc'] * 100:.0f}% · g {d['g'] * 100:.1f}%</span>
<button class="deal__replay" type="button" hidden>Replay</button></div>
<div class="deal__body"><div class="deal__q"><p class="label">The interviewer asks</p><p class="deal__type" data-type="{E(q)}"><span>{E(q)}</span><i class="caret" aria-hidden="true"></i></p>
<ol class="deal__steps">{ol}</ol></div>
<div class="deal__chart" aria-hidden="true"><div class="wf">{html_cols}</div></div>
<div class="deal__out"><p class="label">Value per share</p><p class="num deal__px" data-to="{d['px']}">${d['px']}</p>
<p class="deal__note">Terminal value is <b>{d['tv_share']}%</b> of the enterprise value. Expect the follow-up.</p>
<div class="deal__links"><a class="link" href="/build-a-dcf/">Build it yourself</a></div></div></div></div></div>"""


# ---------- one question, two ways (the motto, shown) ----------
def two_ways():
    paid, cash = 500_000, 50_000
    house = paid - cash
    assert house == 450_000 and cash / paid == 0.10
    d = lambda n: f"${n:,}"
    pic = """<svg viewBox="0 0 220 150" aria-hidden="true" data-s="500"><path class="g" pathLength="1" d="M8 140h204"/><path class="h" pathLength="1" d="M34 68v72h152V68"/><path class="h" pathLength="1" d="M20 78 110 16l90 62"/>
<path class="h" pathLength="1" d="M52 140V96h30v44"/><rect class="s" x="112" y="88" width="52" height="44" rx="6"/><circle class="k" cx="138" cy="110" r="10"/><path class="k" pathLength="1" d="M138 104v12M132 110h12"/></svg>"""
    return f"""<div class="tw" id="two-ways"><p class="tw__q"><span class="label">The interviewer asks</span>Why do you subtract cash to get to enterprise value?</p>
<div class="tw__g"><div class="tw__c tw__c--mem" data-seq="the memorized answer"><p class="tw__k">Memorized</p><blockquote>Because that is the formula.</blockquote><p class="tw__fx" data-s="900">Equity value <i>+</i> debt <i>−</i> cash</p>
<div class="tw__f" data-s="2000"><p class="label">Then the follow-up: what if the company has no debt?</p><p class="tw__a" data-s="3400">You… still subtract it? I think.</p></div></div>
<div class="tw__c tw__c--und" data-seq="the understood answer"><p class="tw__k">Understood</p><blockquote>Because whoever buys the company gets its cash too, so the business itself costs less than the price.</blockquote>
<div class="tw__ex"><div class="tw__pic">{pic}</div><p data-s="900"><b>Picture a house.</b> You pay {d(paid)}. Inside is a safe with {d(cash)} in it, and it is yours now. The house itself cost you {d(house)}.</p></div>
<div class="tw__bars" role="img" aria-label="{d(paid)} paid equals {d(house)} for the house plus {d(cash)} of cash you get back"><p data-s="1900"><span>You pay</span><b>{d(paid)}</b></p><i class="full" data-s="1900"></i>
<div class="tw__split" data-s="2600"><i style="flex:{house // 1000}"></i><i class="r" style="flex:{cash // 1000}"></i></div><p data-s="3000"><span>The house <b>{d(house)}</b></span><span class="r">Cash back <b>{d(cash)}</b></span></p></div>
<div class="tw__f" data-s="3900"><p class="label">Then the follow-up: what if the company has no debt?</p><p class="tw__a" data-s="4700">Same answer. The buyer still gets the cash.</p></div></div></div></div>"""


# ---------- the products, with a cover and a real page of each ----------
SHELF = [("tech-400", "cover", 3, "650 questions, each one explained, with pictures and plain examples."),
         ("behavioral", 1, 3, "180 questions about you, with sample answers and three full interviews."),
         ("lbo", 1, 4, "Three LBOs to take apart, then rebuild from a blank sheet."),
         ("resume", 1, 2, "A one-page resume, four finished examples and twenty emails.")]


def shelf(G):
    import products
    from content import BUNDLE_KEY
    assert [k for k, *_ in SHELF] == [p["key"] for p in products.IN_BUNDLE], "the shelf must show exactly what the bundle holds"
    cards = ""
    for key, front, page, line in SHELF:
        p = G.PROD_BY[key]
        src = lambda n: f'/img/pv/{p["slug"]}-{n}.webp'
        state = "Available" if p.get("buy") else products.READY
        cards += (f'<li><a class="sh" href="/products/{p["slug"]}/"><span class="sh__st" aria-hidden="true"><img class="sh__p" src="{src(page)}" width="480" height="680" loading="lazy" decoding="async" alt="">'
                  f'<img class="sh__c" src="{src(front)}" width="480" height="680" loading="lazy" decoding="async" alt=""></span>'
                  f'<span class="sh__b"><b>{E(p["title"].rstrip("."))}</b><span>{E(line)}</span><span class="sh__m"><strong>{E(p["price"])}</strong><em>{state}</em></span></span></a></li>')
    b = G.PROD_BY[BUNDLE_KEY]
    total, save = products.bundle_sum(), products.bundle_saving()
    assert total - save == int(b["price"].strip("$")), (total, save)
    return (f'<ul class="shs" aria-label="The products">{cards}</ul><div class="shb"><div><h3>All {products.NUM[len(products.IN_BUNDLE)]} for {E(b["price"])}<span class="dot">.</span></h3>'
            f'<p>One by one they cost ${total}. Start with one if you prefer: you only pay the difference later.</p></div>'
            f'<div class="actions"><a class="btn" href="/products/{b["slug"]}/">See the bundle</a><a class="link" href="/library/#which">Which one do I need?</a></div></div>')


WEEKS = ["Foundations", "Valuation", "Deals", "Performance", "Final days"]


def plan_teaser():
    n, li = 0, ""
    for name, (_, days) in zip(WEEKS, SUPERDAY):
        a, n = n + 1, n + len(days)
        li += f'<li><b>{E(name)}</b><span>{a} to {n}</span></li>'
    assert n == 30 and len(WEEKS) == len(SUPERDAY), n
    return f'<div class="panel pt"><p class="kicker">The 30-day plan</p><h3>Thirty days to your Superday.</h3><p>One short lesson and one task a day, in your browser. Less time than that? It fits itself to your date.</p><ol>{li}</ol><form class="pt__f" data-on><label for="on-date">My interview is on</label><div><input id="on-date" type="date" required><button class="btn" type="submit">Fit the plan</button></div></form><a class="link" href="/superday-prep/">Or open all 30 days</a></div>'


def body(G):
    """G is the gen module: s_head, kit_form, cta_band, CTA_LABEL, CTA_HREF, GUIDE_BY, PROD_BY.
    Order (25 Dec 2026): the motto shown on one question, the products, the readiness quiz, the free guide, daily practice, FAQ."""
    import articles
    import photos
    import calc
    import practice
    import today
    import questions
    import quiz
    g0 = G.GUIDE_BY["dcf"]
    pages = dict(g0["meta"])["Length"]
    pb = G.PROD_BY["tech-400"]
    pb_q = sum(int(n.split()[0]) for _, n in pb["inside"])
    assert pb_q == 650 and "650" in pb["blurb"], pb_q
    on_sale = any(p.get("buy") for p in PRODUCTS)
    head, tail = MOTTO.rstrip(".").rsplit(" ", 1)

    hero = f"""<section class="hero hero--home" data-noreveal><div class="hh phb s--night">{photos.back("earth", "phb__i--earth")}<div class="wrap"><div class="hero__top"><p class="label">Investment banking interview preparation</p>
<p class="label hero__ind">Independent, not affiliated with any bank</p></div>
<div class="hero__grid"><h1 data-split>{E(head)} <em>{E(tail)}</em><span class="dot">.</span></h1>
<div class="hero__side"><p class="lead">Anyone can learn an answer by heart. The follow-up shows who understood it. Here every answer comes with the reason, a picture or a plain example.</p>
<div class="actions"><a class="btn" href="{G.CTA_HREF}">{G.CTA_LABEL}</a><a class="link" href="/quiz/">Test yourself in two minutes</a></div>
<ul class="assure"><li>Free {E(pages.replace(" pages", "-page"))} PDF</li><li>No card</li><li>Unsubscribe any time</li></ul></div></div></div></div>
<div class="wrap">{two_ways()}</div></section>"""

    s1 = f"""<section class="alt shelf"><div class="wrap">{G.s_head(1, "Open one. <em>See</em> how it explains.", "Real covers, real pages." + ("" if on_sale else " All finished, on sale soon. The weekly email hears first."), "The library")}
{shelf(G)}</div></section>"""

    s2 = f"""<section class="qzt"><div class="wrap">{quiz.teaser()}</div></section>"""

    s6 = f"""<section class="who"><div class="wrap"><a class="who__c" href="/who-does-what/">{photos.pic("towers", False)}<div><p class="kicker">Start with the big picture</p>
<h2>Who does what in a deal?</h2><p>A bank, a fund, a lender and an exchange. Follow one company through all four, in five minutes.</p><span class="link">Follow the deal</span></div></a></div></section>"""

    s7 = f"""<section class="alt cities"><div class="wrap">{G.s_head(6, "Where do you want to <em>work</em>?", "New York hires about 18 months ahead, London about nine. Know the rules of the place you want.", "Banks and cities")}
{articles.places("/banks-and-cities/")}</div></section>"""

    s3 = f"""<section class="alt fg"><div class="wrap">{G.s_head(3, "Answer the DCF in <em>ninety</em> seconds.", "Watch the answer build itself. The free guide has every step, a full worked example and the follow-ups.", "The free guide")}</div>
{deal_scene()}<div class="wrap"><div class="fg__g"><div>{photos.pic("study-library")}</div><div><h3>Get all {E(pages)}, free.</h3><p class="fg__p">Every step, written out to say aloud.</p>{G.kit_form('dcf')}<a class="link" href="/free-guides/">Two more free guides</a></div></div></div></section>"""

    qb = questions.stats()
    s4 = f"""<section id="question"><div class="wrap">{G.s_head(4, "A little, <em>every</em> day.", "Say your answer out loud before you open ours.", "Free practice")}
<div class="two qrow"><div>{today.card(G.SITE)}</div>{plan_teaser()}</div>
{practice.teaser()}
{calc.teaser()}
<div class="actions fp"><a class="link" href="/questions/">All {qb['questions']} questions, free</a><a class="link" href="{E(pb['free_sample'])}" download>Playbook sample, ten questions</a></div></div></section>"""

    picks = [FAQ[i] for i in (3, 1, 7)]
    tiles = "".join(f"<details><summary>{E(q)}</summary>{''.join(f'<p>{a}</p>' for a in ans)}</details>" for q, ans in picks)
    s5 = f"""<section class="faqs"><div class="wrap"><div class="two"><div>{G.s_head(5, "Before you <em>ask</em>.", "", "FAQ")}</div>
<div>{tiles}<a class="link faqs__all" href="/faq/">Every question, answered</a></div></div></div></section>"""

    import re
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": " ".join(re.sub(r"<[^>]+>", "", a) for a in ans)}} for q, ans in picks]}
    jsonld = f'<script type="application/ld+json">{json.dumps(ld)}</script>'
    return hero + s1 + s2 + s4 + s7 + s6 + s3 + s5 + jsonld
