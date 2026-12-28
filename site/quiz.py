"""Readiness quiz (25 Dec 2026): ten taps, an explanation after each, then the weak topics with the page that explains
each one, the free guide that fits and the product that fits. Nothing is stored or sent. Without JavaScript the page is a
readable list of questions with their answers.
RULES for the result live in static/quiz.js and use the data attributes written here."""
import html

import photos
import questions as Q

E = html.escape

TOPICS = [("accounting", "Accounting", "statements", 1), ("ev", "Enterprise value", "dcf", 2), ("dcf", "DCF", "dcf", 3), ("ma", "Mergers", "dcf", 4), ("lbo", "LBO", "dcf", 5)]


def _numbers():
    dep, tax = 10, .25
    assert dep * tax == 2.5
    assert 1000 + 300 - 100 == 1200
    assert round((200 / 100) ** (1 / 5) - 1, 3) == .149
    buyer_pe, target_pe = 20, 10                      # $20 of new stock buys $2 of earnings and costs $1 of the buyer's own
    assert 20 / target_pe == 2 and 20 / buyer_pe == 1


_numbers()

# kind, topic, question, options, index of the right one, why, question page
STAGE = ("Where are you right now?", [("apply", "Still applying"), ("first", "A first round is coming"), ("final", "A final round is coming"), ("model", "I have a modeling test")])
SHORT = {"depreciation-goes-up-by-10": "Depreciation up $10",
         "company-raises-100-of-debt-effect-on-enterprise-value": "Raising debt",
         "what-happens-to-a-dcf-if-the-discount-rate-goes-up": "A higher discount rate",
         "cash-vs-accrual-accounting": "Cash or accrual",
         "what-makes-a-deal-accretive-or-dilutive": "Accretion and dilution",
         "how-do-you-get-from-equity-value-to-enterprise-value": "From equity value to EV",
         "levered-vs-unlevered-free-cash-flow": "Levered or unlevered",
         "how-do-you-estimate-irr-in-your-head": "IRR in your head"}
SCORED = [
    ("accounting", "Depreciation goes up by $10. The tax rate is 25%. What happens to cash?",
     ["It falls by $10", "It falls by $7.50", "It goes up by $2.50", "Nothing"], 2,
     "Depreciation is a cost on paper, so no money leaves. It does lower profit, and with it the tax bill, by $2.50. That saving is the only cash that moves.", "depreciation-goes-up-by-10"),
    ("ev", "A company borrows $100 and keeps the cash. What happens to its enterprise value?",
     ["Nothing", "It goes up by $100", "It falls by $100", "It depends on the interest rate"], 0,
     "Debt is up $100 and cash is up $100, so they cancel. If you take a loan and leave the money in a drawer, your house is not worth more.", "company-raises-100-of-debt-effect-on-enterprise-value"),
    ("dcf", "The discount rate goes up. What happens to the value in a DCF?",
     ["It goes up", "It stays the same", "Only the terminal value moves", "It falls"], 3,
     "A higher rate means you ask for more in return for waiting, so every future dollar is worth less today. The years furthest away lose the most.", "what-happens-to-a-dcf-if-the-discount-rate-goes-up"),
    ("accounting", "A company sells $100 of goods, and the customer will pay next month. What happens to cash today?",
     ["It goes up by $100", "Nothing", "It falls by $100", "It goes up by the profit"], 1,
     "The sale counts as revenue today, but the money has not arrived. The $100 waits in accounts receivable. A café that puts your coffee on a tab has made a sale, and its till has not moved.", "cash-vs-accrual-accounting"),
    ("ma", "A buyer trades at 20 times earnings. It pays 10 times earnings for a target, all in its own stock. Before synergies, what happens to its earnings per share?",
     ["They fall", "They stay the same", "They go up", "You cannot tell"], 2,
     "For every $20 of stock it issues, the buyer gets $2 of earnings and gives up $1 of its own. It pays with something expensive for something cheap.", "what-makes-a-deal-accretive-or-dilutive"),
    ("ev", "Equity value is $1,000, debt is $300 and cash is $100. What is enterprise value?",
     ["$1,400", "$1,200", "$800", "$1,300"], 1,
     "$1,000 plus $300 of debt the buyer takes on, minus $100 of cash the buyer receives. That leaves $1,200 for the business itself.", "how-do-you-get-from-equity-value-to-enterprise-value"),
    ("dcf", "You discount unlevered free cash flow at WACC. What do you get?",
     ["Equity value", "The share price", "Net income", "Enterprise value"], 3,
     "Unlevered cash flow is there for lenders and shareholders alike, and WACC blends what both of them ask for. So the answer is the value of the whole business. Take off net debt to reach equity.", "levered-vs-unlevered-free-cash-flow"),
    ("lbo", "A fund puts in $100 and gets back $200 five years later. Roughly what is the IRR?",
     ["15%", "20%", "40%", "100%"], 0,
     "It doubled. Divide 72 by the five years and you get about 14%, and the exact figure is 14.9%. It is not 20%, because each year also earns on the gains before it.", "how-do-you-estimate-irr-in-your-head"),
]
STORY = ("Could you tell your own story in two minutes, right now, without notes?", [("yes", "Yes, I have practiced it"), ("some", "More or less"), ("no", "Not yet")])
N = len(SCORED) + 2


def _opts(items, cls="qz__o"):
    return f'<div class="{cls}">' + "".join(f'<button type="button" data-v="{E(str(v))}">{E(t)}</button>' for v, t in items) + "</div>"


def teaser():
    """Home page: the first scored question, live. A tap opens the quiz with that answer already given."""
    _, q, opts, _, _, _ = SCORED[0]
    links = "".join(f'<a href="/quiz/#a{i}">{E(t)}</a>' for i, t in enumerate(opts))
    return (f'<div class="qzt__g"><div class="s-head"><p class="label">The two-minute check</p><h2>How ready are <em>you</em>?</h2>'
            f'<p class="lead">Ten quick questions, and the reason behind every answer. You finish knowing what to study first.</p>{photos.pic("study-window")}</div>'
            f'<div class="qzt__c"><p class="kicker">Start here</p><p class="qzt__q">{E(q)}</p><div class="qz__o">{links}</div><p class="fine">No email needed. We don\'t save your answers.</p></div></div>')


def body(G):
    import products
    qs = Q.load()["qs"]
    assert all(s[5] in qs for s in SCORED), [s[5] for s in SCORED if s[5] not in qs]
    assert {s[0] for s in SCORED} == {t[0] for t in TOPICS} and all(0 <= s[3] < len(s[2]) for s in SCORED)
    items = "".join(f'<li class="qz__q" data-topic="{t}" data-right="{r}" data-href="{Q.href(slug)}" data-short="{E(SHORT[slug])}"><h2>{E(q)}</h2>{_opts(enumerate(opts))}'
                    f'<div class="qz__why" tabindex="-1"><p class="qz__v" hidden></p><p class="qz__r"><b>{E(opts[r])}.</b> {E(why)}</p></div></li>' for t, q, opts, r, why, slug in SCORED)
    stage = f'<li class="qz__q" data-ask="stage"><h2>{E(STAGE[0])}</h2>{_opts(STAGE[1])}</li>'
    story = f'<li class="qz__q" data-ask="story"><h2>{E(STORY[0])}</h2>{_opts(STORY[1])}</li>'
    rows = "".join(f'<li data-row="{k}"><b>{E(n)}</b><span class="qz__s"></span><span class="qz__l"></span></li>' for k, n, _, _ in TOPICS)
    form = lambda f, h, p: f'<div data-guide="{f}" hidden><p class="label">Your free guide</p><h2>{h}</h2><p>{p}</p>{G.kit_form(f, "Send me the guide")}</div>'
    guides = (form("statements", "How the three statements link.", "Seven pages. Fix this first: every other topic stands on it.")
              + form("dcf", "Walk me through a DCF.", "Nine pages: the answer to say out loud, a worked example and the follow-ups.")
              + form("why", "Why investment banking?", "Six pages to turn your own story into an answer."))
    for g, n in (("statements", "11 pages"), ("dcf", "14 pages"), ("why", "9 pages")):
        assert dict(next(x for x in G.GUIDES if x["form"] == g)["meta"])["Length"] == n, g
    lab = "What fits your result"
    offers = "".join(f'<div data-offer="{k}" hidden>{products.offer_card("tech-400", ch, label=lab)}</div>' for k, _, _, ch in TOPICS)
    offers += "".join(f'<div data-offer="{k}" hidden>{products.offer_card(k, label=lab)}</div>' for k in ("behavioral", "resume"))
    offers += f'<div data-offer="model" hidden>{products.offer_card("lbo", label=lab)}</div>'
    ids = " ".join(f"{k}:{f}" for k, _, f, _ in TOPICS)
    return (f'<section class="qz" data-noreveal data-quiz data-topics="{ids}"><div class="wrap"><div class="qz__top"><p class="label">The two-minute check</p>'
            f'<h1>How ready are you<span class="dot">?</span></h1><p class="lead">Ten quick questions. After each one you see why.</p></div>'
            f'<div class="qz__bar" hidden><div class="qz__track"><i></i></div><p class="qz__n" aria-live="polite">Question 1 of {N}</p></div>'
            f'<ol class="qz__list">{stage}{items}{story}</ol><div class="qz__nav" hidden><button class="btn" type="button" data-next>Next question</button></div>'
            f'<div class="qz__res" hidden tabindex="-1"><p class="label">Your result</p><p class="h1 qz__h"></p><p class="lead qz__line"></p><ul class="qz__rows">{rows}</ul>'
            f'<p class="fine">Eight questions show where to start. They can\'t predict an interview.</p><div class="qz__sh" data-site="{G.SITE}"><div><h2>Can your friends beat it?</h2><p>Make a picture of your score for your Story. It shows the score, not what you missed.</p>'
            f'<button class="btn" type="button" data-share>Make my score card</button></div><div class="qz__card" hidden><img alt="" width="270" height="480"><div class="qz__cb"><button class="btn" type="button" data-send hidden>Share</button><a class="btn ghost" data-save download="my-interview-score.png">Save the picture</a><p class="fine">On a phone you can also press and hold the picture to save it.</p></div></div></div>'
            f'<div class="qz__two"><div class="panel qz__g">{guides}</div><div class="qz__of">{offers}</div></div>'
            f'<div class="actions"><button class="btn ghost" type="button" data-again>Take it again</button><a class="link" href="/practice/">Practice with flashcards</a><a class="link" href="/superday-prep/">Follow the 30-day plan</a></div></div>'
            f'<p class="fine qz__priv">No email needed for your result. Your answers stay on this page and are gone when you close it.</p></div></section>')
