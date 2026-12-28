"""W7: the 30-day Superday plan (/superday-prep/), 14 Dec 2026.

gen.py calls plan.check() then plan.body(G). Words come from content.SUPERDAY; this module adds the dial, the route, the
day cards (open on demand, all open without JS and in print), progress saved in the browser (site/static/plan.js), the
Superday date that dates every day, practice links into the question bank, and the matching free guide after weeks 1, 2
and 4. check() fails the build if a practice link points at a question or page that does not exist, a week offer names a
guide that is not in GUIDES, or the day the dates hang on is not the Superday itself."""
import html
from content import SUPERDAY, GUIDES

E = html.escape
NAMES = ["Foundations", "Valuation", "Deals", "Performance", "Final days"]
HEADS = ["Week 1, <em>foundations</em>.", "Week 2, <em>valuation</em>.", "Week 3, <em>deals</em>.", "Week 4, <em>performance</em>.",
         "The final <em>days</em>."]
SD_TITLE = "Superday"  # the day every date is counted from

# practice: question-bank slugs (q:) or site paths (p:), per day, in plan order. Checked by check().
PRACTICE = {
    1: ["p:/start-here/", "p:/calendar/"],
    2: ["q:walk-me-through-your-resume"],
    3: ["q:why-investment-banking", "q:why-our-firm", "q:why-investment-banking-and-not-consulting"],
    4: ["q:how-are-the-three-financial-statements-linked", "q:walk-me-through-the-three-financial-statements"],
    5: ["q:depreciation-goes-up-by-10", "q:inventory-goes-up-by-10", "q:company-raises-100-of-debt"],
    6: ["q:asset-write-down-of-10", "q:stock-based-compensation-walk-through", "q:deferred-revenue-walk-through"],
    7: ["p:/questions/accounting/"],
    8: ["q:enterprise-value-vs-equity-value", "q:how-do-you-get-from-equity-value-to-enterprise-value"],
    9: ["q:which-multiples-use-enterprise-value", "q:pe-vs-ev-ebitda"],
    10: ["q:walk-me-through-comparable-companies-analysis", "q:how-do-you-choose-comparable-companies"],
    11: ["q:walk-me-through-precedent-transactions-analysis", "q:what-is-a-control-premium"],
    12: ["q:walk-me-through-a-dcf", "p:/build-a-dcf/"],
    13: ["q:how-do-you-calculate-wacc", "q:how-do-you-calculate-cost-of-equity", "q:perpetuity-growth-vs-exit-multiple-method"],
    14: ["p:/questions/valuation/", "p:/questions/dcf/"],
    15: ["q:why-do-companies-make-acquisitions", "q:cash-vs-stock-in-an-acquisition"],
    16: ["q:what-makes-a-deal-accretive-or-dilutive", "q:walk-me-through-a-merger-model"],
    17: ["q:walk-me-through-an-lbo-model", "q:what-drives-returns-in-an-lbo", "q:why-do-private-equity-firms-use-debt-in-an-lbo"],
    18: ["q:walk-me-through-a-paper-lbo", "q:how-do-you-estimate-irr-in-your-head"],
    19: ["q:tell-me-about-a-deal-you-have-followed"],
    20: ["q:what-is-going-on-in-the-markets", "p:/news/"],
    21: ["p:/questions/"],
    22: ["q:tell-me-about-a-time-you-worked-in-a-team", "q:what-are-your-strengths-and-weaknesses"],
    23: ["q:do-you-have-any-questions-for-us"],
    24: ["q:walk-me-through-your-resume", "q:why-investment-banking"],
    25: ["p:/questions/fit/"],
    26: ["p:/questions/"],
    28: ["q:walk-me-through-your-resume"],
}
PAGE_NAMES = {"/start-here/": "Start here: pick your route", "/calendar/": "The recruiting calendar", "/build-a-dcf/": "Build a DCF in six scrolls",
              "/news/": "The weekly brief", "/questions/": "The whole question bank, mixed"}
KCLS = {"Question": "", "Topic": ' class="is-t"', "Page": ' class="is-p"'}
# the free guide that goes with a week (index into SUPERDAY), shown after that week's last day
OFFERS = {0: ("statements", "Days 04 to 06 in one PDF."), 1: ("dcf", "Days 12 and 13 in one PDF."), 3: ("why", "Days 02 and 03, done properly.")}


def days():
    out, n = [], 0
    for wi, (_, ds) in enumerate(SUPERDAY):
        for t, lesson, task in ds:
            n += 1
            out.append(dict(n=n, w=wi, t=t, lesson=lesson, task=task))
    return out


def sd_day():
    return next(d["n"] for d in days() if d["t"] == SD_TITLE)


def check():
    import questions
    qs = questions.load()["qs"]
    cats = {questions.cat_href(c) for c in questions.cats()}
    ds = days()
    assert len(ds) == 30 and len(SUPERDAY) == len(NAMES) == len(HEADS), (len(ds), len(SUPERDAY))
    assert [d["t"] for d in ds].count(SD_TITLE) == 1, "exactly one day must be the Superday"
    assert sd_day() == 29 and ds[-1]["t"] == "Follow-up", "dates assume Superday is day 29 and the follow-up day 30"
    pages = {"/start-here/", "/calendar/", "/build-a-dcf/", "/news/", "/questions/"} | cats
    for n, links in PRACTICE.items():
        assert 1 <= n <= 30, n
        for x in links:
            kind, v = x.split(":", 1)
            if kind == "q":
                assert v in qs, f"day {n}: no question {v}"
            else:
                assert v in pages, f"day {n}: no page {v}"
    forms = {g["form"] for g in GUIDES}
    assert set(k for k, _ in OFFERS.values()) <= forms, OFFERS
    for d in ds:
        for s in (d["t"], d["lesson"], d["task"]):
            assert "\u2014" not in s, f"em dash on day {d['n']}"
    return {"days": len(ds), "links": sum(len(v) for v in PRACTICE.values())}


def practice(n):
    import questions
    qs = questions.load()["qs"]
    cats = {questions.cat_href(c): c["name"] for c in questions.cats()}
    out = []
    for x in PRACTICE.get(n, []):
        kind, v = x.split(":", 1)
        if kind == "q":
            out.append((questions.href(v), qs[v]["question"], "Question"))
        else:
            name = PAGE_NAMES.get(v) or f"Every {cats[v]} question"
            out.append((v, name, "Page" if v in PAGE_NAMES else "Topic"))
    return out


def dial(cls=""):
    """A watch bezel of thirty days. site/static/plan.js draws the ticks, numerals and hand (the dial only means something
    with saved progress, so without JS it is not shown); the count in the middle is in the HTML."""
    return (f'<div class="dl {cls}" data-dial aria-hidden="true"><div class="dl__c"><span class="dl__v" data-done-n>00</span>'
            f'<span class="dl__l">of 30 done</span></div></div>')


def body(G):
    ds = days()
    sd = sd_day()

    hero = f"""<section class="hero sp-hero" data-noreveal><div class="wrap"><div class="hero__top"><p class="label">The free 30-day plan</p>
<p class="label hero__ind">Free · In your browser · No sign-up</p></div>
<div class="sp-hero__grid"><div class="sp-hero__txt"><h1 data-split>Thirty days to your <em>Superday</em><span class="dot">.</span></h1>
<p class="lead">One short lesson and one task a day. Technicals first, then deals, then performance. Less than thirty days? Enter your date and it keeps what matters most.</p>
<div class="actions"><a class="btn" href="#day-1" data-resume>Start with Day 01</a><button class="link sp-js" type="button" data-print>Print the plan</button></div>
<ul class="assure"><li>30 lessons, 30 tasks</li><li class="sp-js">Progress saved on this device</li><li>Free, no sign-up</li></ul>
<form class="sp-date sp-js" data-date-form onsubmit="return false"><label for="sp-date"><span class="label">My interview is on</span>
<span class="fine">Even if it is next week. The plan fits itself to the days you have left.</span></label>
<div class="sp-date__row"><input id="sp-date" type="date" data-date><button class="link" type="button" data-date-clear hidden>Clear</button></div></form>
<p class="sp-print-date" data-print-date></p></div>
<div class="sp-hero__dial">{dial("dl--hero")}<p class="sp-status" data-status aria-live="polite">Next: Day 01, {E(ds[0]["t"])}.</p></div></div></div></section>"""

    planner = """<section class="pl" data-planner data-noreveal hidden><div class="wrap"><div class="pl__c"><p class="label">Your plan</p><h2 data-pl-h></h2><p class="pl__p" data-pl-p></p>
<ol class="pl__r" data-pl-rows></ol><button class="link" type="button" data-pl-more hidden>Show every day</button></div></div></section>"""
    hero += planner

    # [01] the route: five phases drawn to scale, and how to use it
    phases = ""
    for wi, (wk, dd) in enumerate(SUPERDAY):
        a = sum(len(x[1]) for x in SUPERDAY[:wi]) + 1
        b = a + len(dd) - 1
        cells = "".join(f'<i data-cell="{n}"></i>' for n in range(a, b + 1))
        phases += (f'<li class="rt__p rt__p--w{wi + 1}" style="--n:{len(dd)}"><a class="rt__h" href="#week-{wi + 1}"><span class="idx">{"W" + str(wi + 1) if wi < 4 else "FD"}</span>'
                   f'<span class="rt__t">{E(NAMES[wi])}</span><span class="rt__d">Days {a:02d} to {b:02d}</span></a><div class="rt__cells">{cells}</div>'
                   f'<p class="rt__k sp-js"><span data-wk-n="{wi + 1}">0</span> / {len(dd)} done</p></li>')
    rules = [("Start thirty days out.", "Day 01 is a month before your first interview. Enter your interview date above. With less time, the plan keeps the lessons that matter most and doubles up."),
             ("Say it out loud.", "Every task ends in something you say or write. Reading an answer is not the same as giving it."),
             ("Mark it done.", "Tick each day when the task is finished. Your progress stays on this device, and the plan opens where you left off.")]
    rl = "".join(f'<li><span class="idx">{i:02d}</span><h3>{E(a)}</h3><p>{E(b)}</p></li>' for i, (a, b) in enumerate(rules, 1))
    s1 = f"""<section class="sp-route"><div class="wrap">{G.s_head(1, "Four weeks, then the <em>day</em>.", "The plan moves from what you must know to what you must do. Each block below is a day, drawn to scale.", "The route")}
<ol class="rt">{phases}</ol><ol class="sp-rules">{rl}</ol></div></section>"""

    # [02] the days
    weeks, aside_w = "", ""
    for wi, (wk, dd) in enumerate(SUPERDAY):
        cards = ""
        for d in [x for x in ds if x["w"] == wi]:
            n = d["n"]
            pr = practice(n)
            prl = "".join(f'<li><a href="{h}"{KCLS[k]}>{E(t)}</a></li>' for h, t, k in pr)  # the kind label is CSS (::before)
            prh = f'<div class="sp-day__pr"><p class="label">Practice it</p><ul>{prl}</ul></div>' if pr else ""
            sdc = " sp-day--sd" if n == sd else ""
            # the done toggle, the date and status line and the "Done, next day" button are added by plan.js
            cards += (f'<article class="sp-day{sdc}" id="day-{n}" data-w="{wi + 1}"><h3><button class="sp-day__btn" type="button" aria-expanded="true" aria-controls="b{n}">'
                      f'<span class="sp-day__n">{n:02d}</span><span class="sp-day__t">{E(d["t"])}</span><i class="sp-day__ch"></i></button></h3>'
                      f'<div class="sp-day__b" id="b{n}"><div class="sp-day__in"><p class="sp-day__l">{E(d["lesson"])}</p>'
                      f'<p class="sp-day__task"><b>Today</b> {E(d["task"])}</p>{prh}</div></div></article>')
        a = ds[[x["w"] for x in ds].index(wi)]["n"]
        b = a + len(dd) - 1
        offer = ""
        if wi in OFFERS:
            import questions
            key, line = OFFERS[wi]
            g = next(x for x in GUIDES if x["form"] == key)
            cv, no = questions.cover(G, key)
            pages = dict(g["meta"])["Length"]
            offer = (f'<aside class="sp-offer" aria-label="{E(g["title"].rstrip("."))}: free guide"><div class="sp-offer__cv" aria-hidden="true">{cv}</div><div class="sp-offer__tx">'
                     f'<p class="label"><span class="tag free">Free guide</span> <span>Goes with {E(NAMES[wi].lower() if wi < 4 else "the final days")}</span></p>'
                     f'<h3>{E(g["title"])}</h3><p>{E(line)} {E(g["blurb"])}</p>'
                     f'{G.kit_form(key, G.CTA_LABEL, f"Free {pages.replace(' pages', '-page')} PDF. You also get our weekly prep email. Some emails mention our paid guides. Unsubscribe any time.")}</div></aside>')
        weeks += (f'<div class="sp-week" id="week-{wi + 1}" data-week="{wi + 1}"><div class="sp-week__h"><p class="label">'
                  f'Days {a:02d} to {b:02d}<span class="sp-js"> · <span data-wk-n="{wi + 1}">0</span> / {len(dd)} done</span></p><h2>{HEADS[wi]}</h2></div>'
                  f'<div class="sp-days">{cards}</div>{offer}</div>')
        aside_w += (f'<li><a href="#week-{wi + 1}" data-wk-link="{wi + 1}"><span class="idx">{"W" + str(wi + 1) if wi < 4 else "FD"}</span><span>{E(NAMES[wi])}</span>'
                    f'<span class="sp-aside__k"><span data-wk-n="{wi + 1}">0</span>/{len(dd)}</span><i style="--n:{len(dd)}" data-wk-bar="{wi + 1}"></i></a></li>')

    aside = (f'<aside class="sp-aside sp-js" aria-label="Your progress"><div class="sp-aside__in">{dial("dl--side")}'
             f'<p class="sp-aside__v"><span class="label">In view</span><span data-view>Day 01</span></p><ul class="sp-aside__w">{aside_w}</ul>'
             f'<div class="sp-aside__act"><button class="link" type="button" data-print>Print</button><button class="link" type="button" data-reset>Reset progress</button></div></div></aside>')
    s2 = f"""<section class="sp-plan alt" id="plan"><div class="sp-track sp-js" aria-label="Progress" role="navigation"><div class="wrap"><div class="tk" data-track></div>
<p class="tk__l"><span data-view>Day 01</span> · <span data-done-n>0</span>/30</p></div></div>
<div class="wrap">{G.s_head(2, "The thirty <em>days</em>.", "Open a day, read the lesson, do the task, then mark it done. The plan opens on your next day each time you come back.", "The plan")}
<div class="sp-grid">{aside}<div class="sp-weeks">{weeks}</div></div></div>
<div class="sp-print-foot"><p>Investment Banking Interviews · ib-interviews.pages.dev/superday-prep/ · Independent, not affiliated with any bank.</p></div></section>"""

    import products
    return hero + s1 + s2 + products.offer_section("tech-400", label="More practice for each day")
