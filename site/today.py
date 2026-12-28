"""Question of the day (28 Dec 2026): the card on the home page and /today/, with the last six days under it.
All 136 questions take turns, topics mixed, so a visitor who comes every day waits 136 days for a repeat. The day is counted in the
visitor's own time zone by static/today.js, which reads a small file of fourteen questions (/today/1.json to /today/10.json).
The page itself holds the question of the day it was built, so it also works without JavaScript."""
import html
import json
from datetime import date, timedelta

import questions as Q

E = html.escape
PER = 14


def order():
    """Every question once, each topic spread evenly over the whole cycle, never the same topic two days running."""
    keyed = []
    for ci, c in enumerate(Q.cats()):
        n = len(c["order"])
        keyed += [((i + .5) / n + ci * 1e-4, c["key"], s) for i, s in enumerate(c["order"])]
    left, out = sorted(keyed), []
    while left:
        i = next((i for i, x in enumerate(left) if not out or x[1] != out[-1][1]), 0)
        out.append(left.pop(i))
    assert all(a[1] != b[1] for a, b in zip(out, out[1:] + out[:1])), "the same topic two days running"
    assert len(out) == len({x[2] for x in out}) == Q.stats()["questions"]
    return [x[2] for x in out]


def items():
    d = Q.load()
    return [{"s": s, "t": d["cat_of"][s]["name"], "q": d["qs"][s]["question"], "a": d["qs"][s]["short_answer"], "e": d["qs"][s].get("everyday", "")} for s in order()]


def day_no(d):
    """Days since 1 January 1970, the same count as today.js."""
    return d.toordinal() - date(1970, 1, 1).toordinal()


def pick(d):
    its = items()
    return its[day_no(d) % len(its)]


def card(site, big=False):
    now = date.today()
    x, n = pick(now), len(order())
    h = "h2" if big else "h3"
    when = f"{now:%A}, {now:%B} {now.day}"
    return f"""<div class="td{' td--big' if big else ''}" id="qotd" data-today data-n="{n}" data-per="{PER}" data-site="{site}"><a href="/today/1.json" data-src hidden tabindex="-1" aria-hidden="true">Questions</a>
<p class="td__top"><span class="kicker">Question of the day</span><span class="td__d" data-date>{when}</span></p><p class="td__t" data-t>{E(x["t"])}</p>
<{h} class="td__q" data-q>{E(x["q"])}</{h}>
<details class="td__a" data-open><summary><span class="btn">Show the answer</span></summary><div class="td__in"><p class="label">What you could say</p><p data-a>{E(x["a"])}</p>
<div class="td__e" data-ebox><p class="label">In plain words</p><p data-e>{E(x["e"])}</p></div><p class="td__l"><a class="link" data-full href="{Q.href(x["s"])}">See the drawing and the follow-ups</a><button class="link" type="button" data-keep hidden>Add it to my flashcards</button></p></div></details>
<div class="td__sh" hidden><button class="btn ghost" type="button" data-pic="q">Picture for Stories</button><p class="td__run" data-run aria-live="polite"></p></div>
<div class="td__pic" data-box hidden><img alt="" width="270" height="480"><div><div class="td__two" role="group" aria-label="Which picture"><button type="button" data-pic="q" aria-pressed="true">The question</button><button type="button" data-pic="a" aria-pressed="false">The answer</button></div>
<button class="btn" type="button" data-send hidden>Share</button> <a class="btn ghost" data-save download="question-of-the-day.png">Save the picture</a><p class="fine">Post the question first and the answer an hour later. On a phone you can also press and hold the picture to save it.</p></div></div></div>"""


def body(G):
    now = date.today()
    rows = ""
    for k in range(1, 7):
        d = now - timedelta(days=k)
        x = pick(d)
        rows += f'<li><a href="{Q.href(x["s"])}"><span class="idx">{d:%b} {d.day}</span><span class="t">{E(x["q"])}</span><span class="m"><span>{E(x["t"])}</span></span></a></li>'
    return (f'<section class="td-s" data-noreveal><div class="wrap"><h1 class="vh">Question of the day</h1>{card(G.SITE, True)}</div></section>'
            f'<section class="alt"><div class="wrap">{G.s_head(1, "Missed a <em>day</em>?", "The last six, each with its drawing and the follow-ups.", "Earlier this week")}<ul class="qx qx--sm" data-past>{rows}</ul>'
            f'<div class="actions" style="margin-top:28px"><a class="btn" href="/practice/">Practice ten at once</a><a class="link" href="/calculators/">Or move the numbers yourself</a></div></div></section>'
            + G.cta_band("dcf", 2) + Q.crumbs_ld(G, [("Home", "/"), ("Question of the day", "/today/")]))


def write(dist):
    its = items()
    (dist / "today").mkdir(exist_ok=True)
    for i in range(0, len(its), PER):
        (dist / "today" / f"{i // PER + 1}.json").write_text(json.dumps(its[i:i + PER], ensure_ascii=False, separators=(",", ":")))
