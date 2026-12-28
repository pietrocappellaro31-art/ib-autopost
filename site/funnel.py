"""Funnel pages (W4, 13 Dec 2026): /go/dcf/, /go/statements/, /go/why/ and the /thanks/ pages.
One screen decides: headline, three outcomes taken from the guide's own contents, the Kit form, privacy microcopy,
and the guide as an object that opens on a preview. check() fails the build if an outcome promises something
the guide's contents list does not hold."""
import html

from content import GUIDES, SUPERDAY, INSTAGRAM

E = html.escape

# every outcome must be backed by the guide's own "What's inside" list (case-insensitive substrings)
BACKING = {
    "dcf": [["ninety-second answer"], ["full worked example"], ["eight follow-up"]],
    "statements": [["sixty-second answer", "four links"], ["six \"what happens if\""], ["six follow-up"]],
    "why": [["three-part structure"], ["two worked examples"], ["six follow-up", "worksheet"]],
}


def check():
    for g in GUIDES:
        inside = " ".join(a for a, _ in g["inside"]).lower()
        outs = g["outcomes"]
        assert len(outs) == 3, g["slug"]
        for (title, line), keys in zip(outs, BACKING[g["form"]]):
            for k in keys:
                assert k in inside, (g["slug"], title, k)
            assert "—" not in title + line
        assert g["headline"].count("<em>") == 1, g["headline"]
    return True


def pages_of(g):
    return dict(g["meta"])["Length"]


def cover(g):
    src = f'/img/pv/{g["slug"]}-1'
    return (f'<div class="cover cover--img book__cover" aria-hidden="true"><img class="cover__im cover__page" src="{src}-l.webp" srcset="{src}.webp 480w, {src}-l.webp 1100w" sizes="(max-width: 960px) 340px, 420px" '
            f'width="480" height="680" alt=""></div>')


def book(g, n):
    sample = "".join(f"<p>{E(x)}</p>" for x in g["sample"])
    inside = (f'<div class="book__inside" role="group" aria-label="Preview of the guide"><p class="book__pg"><span>Preview</span><span>An excerpt</span></p>'
              f'<p class="book__q">{E(g["sample_q"])}</p><div class="book__txt">{sample}</div>'
              f'<p class="book__more">{len(g["inside"])} sections · {E(pages_of(g))}</p></div>')
    return (f'<div class="go__obj"><div class="book" data-book>{inside}{cover(g)}</div>'
            f'<button class="go__look" type="button" data-book-btn hidden><span data-open>Look inside</span><span data-close>Close the guide</span></button></div>')


def go_body(G, g, n):
    """G is the gen module. n is the guide's number in the collection (01 to 03)."""
    outs = "".join(f'<li><span class="idx">{i}</span><p><b>{E(a)}.</b> {E(b)}</p></li>' for i, (a, b) in enumerate(g["outcomes"], 1))
    assure = "".join(f"<li>{E(x)}</li>" for x in ["Free, no card", "Confirm by email, then download", "Unsubscribe any time"])
    note = "You also get our weekly prep email. Some emails mention our paid guides. We never sell your address."
    hero = f"""<section class="go" data-noreveal><div class="wrap go__grid"><div class="go__copy">
<p class="label go__top"><span>Free guide</span><span>{E(pages_of(g))} · PDF</span></p>
<h1 data-split>{g['headline'].rstrip('.')}<span class="dot">.</span></h1>
<div class="go__form">{G.kit_form(g['form'], G.CTA_LABEL if g['form'] == 'dcf' else 'Send me the guide', note)}<ul class="assure">{assure}</ul></div>
<ol class="go__out">{outs}</ol></div>
{book(g, n)}</div></section>"""

    toc = "".join(f"<li><span>{E(a)}</span><span>{E(b)}</span></li>" for a, b in g["inside"])
    others = "".join(f'<li><a href="/go/{x["go"][3:]}/"><span class="idx">{i}</span><span class="t">{E(x["title"].rstrip("."))}</span><span class="m">{E(pages_of(x))} · Free</span></a></li>'
                     for i, x in enumerate(GUIDES, 1) if x is not g)
    rest = f"""<section class="alt go__rest"><div class="wrap"><div class="two"><div>{G.s_head(2, "Every <em>page</em>.", "", "What's inside")}
<ul class="toc">{toc}</ul></div><div class="go__again"><p class="kicker">Free · {E(pages_of(g))}</p><h2 class="h3">{E(g['title'])}</h2><p>{E(g['blurb'])}</p>
{G.kit_form(g['form'], G.CTA_LABEL if g['form'] == 'dcf' else 'Send me the guide', note)}
<div class="go__others"><p class="label">The other free starters</p><ul class="ix ix--sm">{others}</ul></div></div></div></div></section>"""
    return hero + rest


THANKS = {
    "guide": dict(h="Check your <em>inbox</em>", lead="Your free guide is on its way. One quick step first.",
                  steps=[("Open our email", "It should arrive within a few minutes."),
                         ("Confirm your address", "Tap the button in the email. It tells us the address is really yours."),
                         ("Get the PDF", "Once you confirm, the guide is yours to download.")]),
    "brief": dict(h="You're on the <em>list</em>", lead="The weekly brief: stories from the financial press, each with the question an interviewer could ask.",
                  steps=[("Open our email", "It should arrive within a few minutes."),
                         ("Confirm if asked", "If the email asks you to confirm, tap the button so the brief reaches you."),
                         ("Read it each week", "One email a week. Every email has an unsubscribe link.")]),
}


def thanks_body(G, key):
    """key: a FORMS key (dcf, statements, why, brief) or '' for the general page."""
    g = next((x for x in GUIDES if x["form"] == key), None)
    t = THANKS["guide" if (g or not key) else key]
    lead = t["lead"]
    if g:
        lead = f"Your copy of \u201c{g['title'].rstrip('.')}\u201d is on its way. One quick step first."
    steps = "".join(f'<li><span class="num">{i:02d}</span><div><h3>{E(a)}.</h3><p>{E(b)}</p></div></li>' for i, (a, b) in enumerate(t["steps"], 1))
    back = f'<a class="link" href="/go/{g["go"][3:]}/">Wrong address? Try again</a>' if g else '<a class="link" href="/">Back to the home page</a>'
    hero = f"""<section class="ty" data-noreveal><div class="wrap"><p class="label">Almost there</p>
<h1 data-split>{t['h']}<span class="dot">.</span></h1><p class="lead">{E(lead)}</p>
<h2 class="vh">What to do now</h2><ol class="ty__steps">{steps}</ol>
<div class="ty__help"><p class="fine">Nothing after ten minutes? Look in Promotions or spam, and move our email to your inbox so the next ones land there.</p>{back}</div></div></section>"""

    (wk, days) = SUPERDAY[0]
    d1, l1, k1 = days[0]
    plan = f"""<section class="alt ty__next"><div class="wrap">{G.s_head(2, "Start day <em>one</em> tonight.", "While the email lands: the free 30-day Superday plan. One short lesson and one task a day, in your browser.", "While you wait")}
<div class="two"><div class="panel"><p class="kicker">Day 01 of 30 · {E(wk)}</p><h3>{E(d1)}</h3><p>{E(l1)}</p><p class="task"><b>Today:</b> {E(k1)}</p>
<div class="actions" style="margin-top:22px"><a class="btn" href="/superday-prep/#day-1">Open the 30-day plan</a></div></div>
<div class="ty__more"><p class="label">Or try this</p><ul class="ix ix--sm"><li><a href="/build-a-dcf/"><span class="idx">1</span><span class="t">Build a DCF in six scrolls</span><span class="m">Interactive</span></a></li>
<li><a href="/#question"><span class="idx">2</span><span class="t">Today's interview question</span><span class="m">Free</span></a></li>
<li><a href="{INSTAGRAM}"><span class="idx">3</span><span class="t">Follow on Instagram</span><span class="m">Daily questions</span></a></li></ul></div></div></div></section>"""
    import pages
    return hero + plan + pages.offer(G, key)


# ---------- the page behind the button in Kit's confirmation email ----------
FILES = {"dcf": "walk-me-through-a-dcf", "three-statements": "how-the-three-statements-link", "why-ib": "why-investment-banking"}
LESSONS = [   # from the welcome emails, docs/email/welcome-sequence.md, which wait for a paid Kit plan
    ("Say it out loud", ["Read one page of the guide. Close it. Say the answer out loud, as if someone had just asked you. Then open it again and see what you left out.",
                         "It feels silly for about two days. It works because an interview tests whether you can explain, and reading only trains you to recognize."],
     "/practice/", "Practice with flashcards"),
    ("Depreciation goes up by $10. What happens?", ["Think of a taxi driver. The car loses $10 of value this year. No money leaves the driver's pocket, but the tax office counts it as a cost, so the tax bill is smaller. The driver has more cash than without it.",
                         "At a 25% tax rate, net income falls $7.50 and cash rises $2.50. If you remember one number, make it the $2.50. It is the tax you did not pay."],
     "/questions/accounts-receivable-goes-up-by-10/", "Try the next one: a customer who has not paid yet"),
    ("The $500 house with $50 in the drawer", ["You buy a house for $500 and find $50 in a kitchen drawer. The house comes with an unpaid loan of $200 that you take over. The real cost is $500 + $200 - $50 = $650.",
                         "In interview words: equity value is what you pay the owners, $500. Enterprise value is what the whole business costs you, $650."],
     "/questions/can-enterprise-value-be-negative/", "Can enterprise value be negative?"),
    ("Why banking, in three sentences", ["First, the moment that got you interested. Second, what you did next, because that is the proof. Third, what an analyst does that you want to do every day.",
                         "It takes about fifteen seconds. Then stop, and let them ask."],
     "/quiz/", "See where you stand with the free quiz"),
]


def guide_body(G, g):
    name = FILES[g["slug"]]
    hero = f"""<section class="ty" data-noreveal><div class="wrap"><p class="label">Thank you for confirming</p>
<h1 data-split>Your guide is <em>ready</em><span class="dot">.</span></h1><p class="lead">{E(g['title'].rstrip('.'))}, {E(pages_of(g))}. Two editions, the same words.</p>
<div class="actions" style="margin-top:28px"><a class="btn" href="/downloads/guides/{name}-phone.pdf" download>Get the phone edition</a><a class="btn ghost" href="/downloads/guides/{name}.pdf" download>Get the A4 edition</a></div>
<div class="ty__help"><p class="fine">The file is a PDF. Keep the confirmation email: its button brings you back here.</p></div></div></section>"""
    cards = "".join(f'<div class="panel"><p class="kicker">Lesson {i} of {len(LESSONS)}</p><h3>{E(t)}</h3>{"".join(f"<p>{E(x)}</p>" for x in ps)}<p><a class="link" href="{h}">{E(c)}</a></p></div>'
                    for i, (t, ps, h, c) in enumerate(LESSONS, 1))
    less = f"""<section class="alt"><div class="wrap">{G.s_head(2, "Four short <em>lessons</em>.", "A minute each. Do one a day, or all of them now.", "While you are here")}<div class="yg">{cards}</div></div></section>"""
    import pages
    return hero + less + pages.offer(G, g["form"])
