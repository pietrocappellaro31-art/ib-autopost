"""Home page (W2, 13 Dec 2026): the cinematic hero with the "deal room" scene, then [01] to [06].
Every number in the scene comes from hero_dcf(), which checks itself two ways before the page is built."""
import html
import json

from content import FAQ, GUIDES, PRODUCTS, QUESTIONS, SUPERDAY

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
    ol = "".join(f'<li data-s="{i}"><span class="idx">0{i}</span><span><b>{E(a)}</b><small>{E(b)}</small></span></li>' for i, (a, b) in enumerate(steps, 1))
    q = "Walk me through a DCF."
    return f"""<div class="deal" data-scene data-scale="{SCALE}" role="figure" aria-label="An illustrative DCF answer: five years of free cash flow and a terminal value, discounted at {d['wacc'] * 100:.0f}%, sum to an enterprise value of ${fm(d['ev'])}m; less ${d['net_debt']}m of net debt gives ${fm(d['eq'])}m of equity, or ${d['px']} per share.">
<div class="wrap"><div class="deal__bar"><span class="idx"><i class="live"></i>The deal room</span><span class="idx deal__meta">Illustrative · $m · WACC {d['wacc'] * 100:.0f}% · g {d['g'] * 100:.1f}%</span>
<button class="deal__replay" type="button" hidden>Replay</button></div>
<div class="deal__body"><div class="deal__q"><p class="label">The interviewer asks</p><p class="deal__type" data-type="{E(q)}"><span>{E(q)}</span><i class="caret" aria-hidden="true"></i></p>
<ol class="deal__steps">{ol}</ol></div>
<div class="deal__chart" aria-hidden="true"><div class="wf">{html_cols}</div></div>
<div class="deal__out"><p class="label">Value per share</p><p class="num deal__px" data-to="{d['px']}">${d['px']}</p>
<p class="deal__note">Terminal value is <b>{d['tv_share']}%</b> of the enterprise value. Expect the follow-up.</p>
<div class="deal__links"><a class="link" href="/go/dcf/">The full answer, free</a><a class="link" href="/build-a-dcf/">Build it yourself</a></div></div></div></div></div>"""


def guide_cover(g):
    pages = dict(g["meta"])["LENGTH"]
    t = E(g["title"].rstrip(".")).replace("DCF", "<em>DCF</em>")
    return (f'<div class="cover" aria-hidden="true" data-parallax="0.05"><i class="cover__sheet"></i><i class="cover__sheet"></i>'
            f'<div class="cover__page"><p class="cover__top"><span>{E(g["kind"])}</span><span>No. 01</span></p>'
            f'<p class="cover__title">{t}<b>.</b></p><p class="cover__foot"><span>Investment Banking <em>Interviews</em><b>.</b></span><span>{E(pages)} · PDF</span></p></div></div>')


def plan_grid():
    n, rows, first = 0, "", None
    names = ["Foundations", "Valuation", "Deals", "Performance", "Final days"]
    for wi, (wk, days) in enumerate(SUPERDAY):
        tiles = ""
        for t, lesson, task in days:
            n += 1
            first = first or (n, t, lesson, task)
            tiles += (f'<a class="pg__d pg__d--w{wi + 1}" href="/superday-prep/#day-{n}" data-day="{n}" data-t="{E(t)}" data-l="{E(lesson)}" data-k="{E(task)}"'
                      f' aria-label="Day {n}: {E(t)}"><span>{n:02d}</span></a>')
        rows += f'<div class="pg__w"><p class="pg__wl"><span class="idx">W{wi + 1}</span>{E(names[wi])}</p><div class="pg__row">{tiles}</div></div>'
    assert n == 30, n
    fn, ft, fl, fk = first
    read = (f'<div class="panel pg__read" aria-live="polite"><p class="kicker"><span data-pg="n">Day {fn:02d}</span> of 30</p>'
            f'<h3 data-pg="t">{E(ft)}</h3><p data-pg="l">{E(fl)}</p><p class="task"><b>Today</b> <span data-pg="k">{E(fk)}</span></p></div>')
    return f'<div class="pg" data-plan>{rows}</div>', read


def body(G):
    """G is the gen module: s_head, kit_form, cta_band, qotd, marquee, CTA_LABEL, CTA_HREF, GUIDE_BY, PROD_BY."""
    g0 = G.GUIDE_BY["dcf"]
    pages = dict(g0["meta"])["LENGTH"]
    pb = G.PROD_BY["tech-400"]
    pb_q = sum(int(n.split()[0]) for _, n in pb["inside"])
    assert pb_q == 605 and "605" in pb["blurb"], pb_q
    plan_days = sum(len(days) for _, days in SUPERDAY)
    assert plan_days == 30, plan_days
    stats = [(pb_q, "Questions in the Playbook, coming soon"), (plan_days, "Days in the free Superday plan"),
             (len(QUESTIONS), "Worked questions of the day"), (len(GUIDES), "Free starter guides")]
    stats_html = "".join(f'<div class="stat"><span class="num" data-count="{n}">{n}</span><p class="label">{E(l)}</p></div>' for n, l in stats)

    hero = f"""<section class="hero hero--home" data-noreveal><div class="wrap"><div class="hero__top"><p class="label">[00] Investment banking interview preparation</p>
<p class="label hero__ind">Independent · Not affiliated with any bank</p></div>
<div class="hero__grid"><h1 data-split>Be ready for <em>every</em> question<span class="dot">.</span></h1>
<div class="hero__side"><p class="lead">Guides, question banks and a 30-day plan for investment banking interviews. Watch a DCF answer build itself below.</p>
<div class="actions"><a class="btn" href="{G.CTA_HREF}">{G.CTA_LABEL}</a><a class="link" href="#qotd">Try today's question</a></div>
<ul class="assure"><li>Free {E(pages.replace(" pages", "-page"))} PDF</li><li>No card</li><li>Unsubscribe any time</li></ul></div></div></div>
{deal_scene()}</section>"""

    import questions
    qb = questions.stats()
    s1 = f"""<section id="question"><div class="wrap">{G.s_head(1, "One question, <em>every</em> day.", "Say your answer out loud first, then open the model answer. A new question comes up each day.", "Question of the day")}
<div class="two qrow"><div>{G.qotd()}</div><div class="qside"><p class="kicker">Ten more, free</p><h3>The Playbook sample.</h3>
<p>Ten questions from The Technical Interview Playbook with model answers, as a PDF. No sign-up needed.</p>
<a class="link" href="{E(pb['free_sample'])}" download>Download the free sample</a>
<p class="fine" style="margin-top:28px">The full Playbook ({pb_q} questions, {E(pb['price'])}) is coming soon.</p>
<div class="qside__bank"><p class="kicker">{qb['questions']} more, on this site</p><h3>The question bank.</h3>
<p>Answers to say in the room, worked examples and the follow-ups, across {qb['topics']} topics. Free, no sign-up.</p>
<a class="link" href="/questions/">Browse the questions</a></div></div></div></div></section>
{G.marquee([q for _, q, _ in QUESTIONS])}"""

    toc = "".join(f'<li><span>{E(a)}</span><span>{E(b)}</span></li>' for a, b in g0["inside"][:6])
    others = "".join(f'<li><a href="/guides/{g["slug"]}/"><span class="idx">[{i:02d}]</span><span class="t">{E(g["title"].rstrip("."))}</span><span class="m">{E(dict(g["meta"])["LENGTH"])}</span></a></li>'
                     for i, g in enumerate(GUIDES[1:], 2))
    s2 = f"""<section class="alt offer"><div class="wrap">{G.s_head(2, "Answer the DCF in <em>ninety</em> seconds.", E(g0['blurb']), "The free guide")}
<div class="two offer__grid"><div class="offer__obj">{guide_cover(g0)}</div>
<div><p class="kicker">Free PDF · {E(pages)}</p><ul class="toc">{toc}</ul><p class="fine" style="margin-top:12px">And {len(g0['inside']) - 6} more pages: the follow-ups and the whole answer on one page.</p>
{G.kit_form('dcf')}<div class="offer__more"><p class="label">Two more free starters</p><ul class="ix ix--sm">{others}</ul></div></div></div></div></section>"""

    grid, read = plan_grid()
    s3 = f"""<section class="plan"><div class="wrap">{G.s_head(3, "Thirty days to your <em>Superday</em>.", "One short lesson and one task a day. Technicals first, then deals, then performance. Free, in your browser.", "The 30-day plan")}
<div class="two plan__grid"><div>{grid}<p class="fine pg__hint">Hover or tap a day to preview it.</p></div><div>{read}
<div class="actions" style="margin-top:24px"><a class="btn" href="/superday-prep/">Open the plan</a></div></div></div></div></section>"""

    rows = "".join(f'<li><a href="/products/{p["slug"]}/"><span class="idx">[{i:02d}]</span><span class="t">{E(p["title"].rstrip("."))}</span>'
                   f'<span class="m">{E(p["kind"])} · {E(p["price"])}<em>{"Available" if p.get("buy") else "Coming soon"}</em></span></a></li>'
                   for i, p in enumerate(PRODUCTS, 1))
    s4 = f"""<section class="s--paper2 lib"><div class="wrap">{G.s_head(4, "Then go <em>deep</em>.", "Question banks, a model, templates and a course for the weeks before your interviews. None is on sale yet: the weekly email hears first.", "The library")}
<div class="stats">{stats_html}</div><ul class="ix lib__ix">{rows}</ul>
<div class="actions" style="margin-top:40px"><a class="link" href="/library/">The whole library</a><a class="link" href="/start-here/">Not sure where to start?</a></div></div></section>"""

    picks = [FAQ[i] for i in (0, 3, 5, 1, 7)]
    tiles = "".join(f"<details><summary>{E(q)}</summary>{''.join(f'<p>{a}</p>' for a in ans)}</details>" for q, ans in picks)
    s5 = f"""<section class="faqs"><div class="wrap"><div class="two"><div>{G.s_head(5, "Before you <em>ask</em>.", "", "FAQ")}<a class="link" href="/faq/">Every question, answered</a></div>
<div>{tiles}</div></div></div></section>"""

    import re
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": " ".join(re.sub(r"<[^>]+>", "", a) for a in ans)}} for q, ans in picks]}
    jsonld = f'<script type="application/ld+json">{json.dumps(ld)}</script>'
    return hero + s1 + s2 + s3 + s4 + s5 + G.cta_band("dcf", 6) + jsonld
