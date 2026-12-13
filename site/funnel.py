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
COVER = {"dcf": ("red", "DCF"), "statements": ("ink", "link"), "why": ("paper", "banking")}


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
    return dict(g["meta"])["LENGTH"]


def cover(g, n):
    tone, word = COVER[g["form"]]
    t = E(g["title"].rstrip(".?"))
    t = t.replace(word, f"<em>{word}</em>", 1)
    end = "<b>?</b>" if g["title"].endswith("?") else "<b>.</b>"
    return (f'<div class="cover book__cover cover--{tone}" aria-hidden="true"><div class="cover__page">'
            f'<p class="cover__top"><span>{E(g["kind"])}</span><span>No. {n:02d}</span></p>'
            f'<p class="cover__title">{t}{end}</p><p class="cover__foot"><span>Investment Banking <em>Interviews</em><b>.</b></span>'
            f'<span>{E(pages_of(g))} · PDF</span></p></div></div>')


def book(g, n):
    sample = "".join(f"<p>{E(x)}</p>" for x in g["sample"])
    inside = (f'<div class="book__inside" role="group" aria-label="Preview of the guide"><p class="book__pg"><span>Preview</span><span>An excerpt</span></p>'
              f'<p class="book__q">{E(g["sample_q"])}</p><div class="book__txt">{sample}</div>'
              f'<p class="book__more">{len(g["inside"])} sections · {E(pages_of(g))}</p></div>')
    return (f'<div class="go__obj"><div class="book" data-book>{inside}{cover(g, n)}</div>'
            f'<button class="go__look" type="button" data-book-btn hidden><span data-open>Look inside</span><span data-close>Close the guide</span></button></div>')


def go_body(G, g, n):
    """G is the gen module. n is the guide's number in the collection (01 to 03)."""
    outs = "".join(f'<li><span class="idx">[{i:02d}]</span><p><b>{E(a)}.</b> {E(b)}</p></li>' for i, (a, b) in enumerate(g["outcomes"], 1))
    assure = "".join(f"<li>{E(x)}</li>" for x in ["Free, no card", "Confirm by email, then download", "Unsubscribe any time"])
    note = "Your email also joins our weekly interview-prep email. We never sell it."
    hero = f"""<section class="go" data-noreveal><div class="wrap go__grid"><div class="go__copy">
<p class="label go__top"><span>[{n:02d}] Free guide</span><span>{E(pages_of(g))} · PDF</span></p>
<h1 data-split>{g['headline'].rstrip('.')}<span class="dot">.</span></h1>
<div class="go__form">{G.kit_form(g['form'], G.CTA_LABEL if g['form'] == 'dcf' else 'Send me the guide', note)}<ul class="assure">{assure}</ul></div>
<ol class="go__out">{outs}</ol></div>
{book(g, n)}</div></section>"""

    toc = "".join(f"<li><span>{E(a)}</span><span>{E(b)}</span></li>" for a, b in g["inside"])
    others = "".join(f'<li><a href="/go/{x["go"][3:]}/"><span class="idx">[{i:02d}]</span><span class="t">{E(x["title"].rstrip("."))}</span><span class="m">{E(pages_of(x))} · Free</span></a></li>'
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
    "crash": dict(h="You're on the <em>list</em>", lead="We'll email you when the Technicals crash course is out, along with our weekly interview-prep email.",
                  steps=[("Open our email", "It should arrive within a few minutes."),
                         ("Confirm if asked", "If the email asks you to confirm, tap the button so the launch email reaches you."),
                         ("Hear when it launches", "One email when it is out, then our weekly prep email.")]),
}


def thanks_body(G, key):
    """key: a FORMS key (dcf, statements, why, brief, crash) or '' for the general page."""
    g = next((x for x in GUIDES if x["form"] == key), None)
    t = THANKS["guide" if (g or not key) else key]
    lead = t["lead"]
    if g:
        lead = f"Your copy of \u201c{g['title'].rstrip('.')}\u201d is on its way. One quick step first."
    steps = "".join(f'<li><span class="num">{i:02d}</span><div><h3>{E(a)}.</h3><p>{E(b)}</p></div></li>' for i, (a, b) in enumerate(t["steps"], 1))
    back = f'<a class="link" href="/go/{g["go"][3:]}/">Wrong address? Try again</a>' if g else '<a class="link" href="/">Back to the home page</a>'
    hero = f"""<section class="ty" data-noreveal><div class="wrap"><p class="label">[01] Almost there</p>
<h1 data-split>{t['h']}<span class="dot">.</span></h1><p class="lead">{E(lead)}</p>
<ol class="ty__steps">{steps}</ol>
<div class="ty__help"><p class="fine">Nothing after ten minutes? Look in Promotions or spam, and move our email to your inbox so the next ones land there.</p>{back}</div></div></section>"""

    (wk, days) = SUPERDAY[0]
    d1, l1, k1 = days[0]
    plan = f"""<section class="alt ty__next"><div class="wrap">{G.s_head(2, "Start day <em>one</em> tonight.", "While the email lands: the free 30-day Superday plan. One short lesson and one task a day, in your browser.", "While you wait")}
<div class="two"><div class="panel"><p class="kicker">Day 01 of 30 · {E(wk)}</p><h3>{E(d1)}</h3><p>{E(l1)}</p><p class="task"><b>Today:</b> {E(k1)}</p>
<div class="actions" style="margin-top:22px"><a class="btn" href="/superday-prep/#day-1">Open the 30-day plan</a></div></div>
<div class="ty__more"><p class="label">Or try this</p><ul class="ix ix--sm"><li><a href="/build-a-dcf/"><span class="idx">[01]</span><span class="t">Build a DCF in six scrolls</span><span class="m">Interactive</span></a></li>
<li><a href="/#question"><span class="idx">[02]</span><span class="t">Today's interview question</span><span class="m">Free</span></a></li>
<li><a href="{INSTAGRAM}"><span class="idx">[03]</span><span class="t">Follow on Instagram</span><span class="m">Daily questions</span></a></li></ul></div></div></div></section>"""
    return hero + plan
