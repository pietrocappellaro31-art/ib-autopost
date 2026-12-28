"""Practice mode (26 Dec 2026): /practice/, flashcards of every question in the bank, in rounds of ten.
The cards are one JSON file, /practice-cards.json, written here and fetched by static/practice.js when the page opens.
What the visitor marks stays in their browser (localStorage "ibi-practice"). Without JavaScript the page is a list of the topics."""
import html
import json

import photos
import questions as Q

E = html.escape
ROUND = 10
GAPS = (2, 5, 14)  # days until a card returns: known once, twice, three times or more. A missed card is due at once.


def cards():
    d = Q.load()
    out = []
    for c in Q.cats():
        for s in c["order"]:
            q = d["qs"][s]
            out.append({"s": s, "c": c["key"], "q": q["question"], "a": q["short_answer"], "e": q.get("everyday", "")})
    assert len(out) == len(d["qs"]) == len({x["s"] for x in out}), "every question is one card, once"
    return out


def teaser():
    n = Q.stats()["questions"]
    return (f'<a class="pr-t" href="/practice/"><span class="pr-t__c" aria-hidden="true"><i></i><i></i><b>Why do you subtract cash?</b></span>'
            f'<span class="pr-t__b"><span class="kicker">Practice mode, free</span><b>{n} flashcards for the bus, the queue and the sofa.</b>'
            f'<span>Ten at a time. The ones you miss come back until you know them.</span><span class="link">Start a round</span></span></a>')


def body(G):
    import products
    cs, cats = cards(), Q.cats()
    n = len(cs)
    chips = f'<label class="pr__chip"><input type="radio" name="topic" value="all" checked><span><b>All topics</b><small data-of="all">{n} cards</small></span></label>'
    chips += "".join(f'<label class="pr__chip"><input type="radio" name="topic" value="{c["key"]}"><span><b>{E(c["name"])}</b><small data-of="{c["key"]}">{len(c["order"])} cards</small></span></label>' for c in cats)
    offers = "".join(f'<div data-offer="{c["key"]}" hidden>{products.offer_card(*products.TOPIC[c["key"]], label="For the topic you missed most")}</div>' for c in cats if c["key"] not in ("valuation",))
    offers += f'<div data-offer="all" hidden>{products.offer_card("tech-400", 0, label="When 136 are not enough")}</div>'
    assert n == 136, "the label above names the number of cards"
    how = [("Say it out loud first", "Then turn the card. Reading an answer feels like knowing it, and an interviewer will notice the difference."),
           ("Be strict with yourself", "If you had the number but not the reason, mark it as missed. The follow-up asks for the reason."),
           ("Come back tomorrow", "Missed cards return at once. Cards you know return after two days, then five, then two weeks.")]
    assert GAPS == (2, 5, 14)
    steps = "".join(f'<li><span class="num">{i:02d}</span><p><b>{E(a)}.</b> {E(b)}</p></li>' for i, (a, b) in enumerate(how, 1))
    topics = "".join(f'<li><a href="{Q.cat_href(c)}"><span class="idx">{i}</span><span class="t">{E(c["heading"])}</span><span class="m"><span>{len(c["order"])} questions</span></span></a></li>' for i, c in enumerate(cats, 1))
    tool = (f'<div class="pr" data-practice data-round="{ROUND}" data-gaps="{" ".join(map(str, GAPS))}"><a class="pr__src" href="/practice-cards.json" data-cards hidden tabindex="-1" aria-hidden="true">Cards</a>'
            f'<div class="pr__start"><p class="pr__stat" data-stat aria-live="polite">Pick a topic, or mix them all.</p><fieldset><legend class="vh">Topic</legend>{chips}</fieldset>'
            f'<div class="actions"><button class="btn" type="button" data-go disabled>Start ten cards</button><button class="btn ghost" type="button" data-missed hidden></button></div>'
            f'<noscript><p>The cards need JavaScript. Every question and answer is also on its own page: pick a topic below.</p></noscript></div>'
            f'<div class="pr__run" hidden><div class="pr__top"><p class="pr__n" aria-live="polite"></p><button class="link" type="button" data-stop>Stop here</button></div><div class="pr__bar"><i></i></div>'
            f'<article class="pr__card"><p class="kicker" data-topic></p><h2 data-q tabindex="-1"></h2><div class="pr__a" data-a hidden tabindex="-1"><p class="label">What you could say</p><p class="pr__say" data-say></p>'
            f'<div class="pr__ex" data-exb><p class="label">In plain words</p><p data-ex></p></div><a class="link" data-link target="_blank" rel="noopener">See the drawing and the follow-ups</a></div></article>'
            f'<div class="pr__do"><button class="btn" type="button" data-show>Show the answer</button><button class="btn ghost" type="button" data-miss hidden>I missed it</button><button class="btn" type="button" data-know hidden>I knew it</button></div>'
            f'<p class="fine pr__keys">On a keyboard: space to turn the card, 1 if you missed it, 2 if you knew it.</p></div>'
            f'<div class="pr__end" hidden tabindex="-1"><p class="label">This round</p><p class="h1" data-score></p><p class="lead" data-line></p><ul class="pr__list" data-list></ul>'
            f'<div class="actions"><button class="btn" type="button" data-again></button><button class="link" type="button" data-topics>Choose a topic</button></div><div class="pr__of">{offers}</div></div></div>')
    return (f'<section class="phb s--night phb--tool phb--who" data-noreveal>{photos.back("study-night", "phb__i--study-night")}<div class="wrap"><p class="label">Practice mode · Free, no sign-up</p>'
            f'<h1 data-split>Ten cards. <em>Out loud</em><span class="dot">.</span></h1><p class="lead">All {n} free questions as flashcards. Mark what you missed, and it comes back until you know it.</p></div></section>'
            f'<section class="pr-s" data-noreveal><div class="wrap">{tool}<p class="fine pr__priv">Your marks stay in this browser. We never see them. <button class="link" type="button" data-clear hidden>Clear my marks</button></p></div></section>'
            f'<section class="alt"><div class="wrap">{G.s_head(1, "How to use the <em>cards</em>.", "", "Method")}<ol class="how3">{steps}</ol></div></section>'
            f'<section><div class="wrap">{G.s_head(2, "Prefer to <em>read</em>?", "The same questions, with drawings, worked examples and follow-ups.", "By topic")}<ul class="qx qx--sm">{topics}</ul></div></section>'
            + Q.band(G, "dcf", 3) + Q.crumbs_ld(G, [("Home", "/"), ("Practice", "/practice/")]))


def write(dist):
    (dist / "practice-cards.json").write_text(json.dumps(cards(), ensure_ascii=False, separators=(",", ":")))
