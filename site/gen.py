"""Build the static site into site/dist. Run: python3 site/gen.py"""
import html, json, os, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from content import *  # noqa

ROOT = Path(__file__).parent
DIST = ROOT / "dist"
E = html.escape

GUIDE_BY = {g["slug"]: g for g in GUIDES}
PROD_BY = {p["key"]: p for p in PRODUCTS}

# old #hash routes -> new paths
HASHMAP = {"home": "/", "library": "/library/", "free-guides": "/free-guides/", "news": "/news/", "start-here": "/start-here/",
           "faq": "/faq/", "refunds": "/refunds/", "terms": "/terms/", "privacy": "/privacy/", "links": "/links/"}
for g in GUIDES:
    HASHMAP[g["hash"]] = f"/guides/{g['slug']}/"
    HASHMAP[g["go"]] = f"/go/{g['go'][3:]}/"
for p in PRODUCTS:
    HASHMAP[p["hash"]] = f"/products/{p['slug']}/"

CSS = """
:root{--paper:#fff;--wash:#F6F5F3;--ink:#0A0A0A;--ink-2:#3A3A3A;--ink-3:#6B6B6B;--line:#DEDCD8;--line-2:#ECEAE6;--red:#D93A12;--red-ink:#B32F0D;--red-soft:#FCEDE8;--note:#FFF4DB;--note-ink:#6B4500;
--display:"Source Serif 4","Source Serif Pro",Georgia,"Times New Roman",serif;--text:"IBM Plex Sans","Segoe UI",system-ui,-apple-system,sans-serif;--max:1140px;--gut:22px}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--wash);color:var(--ink);font:16px/1.6 var(--text)}
a{color:inherit}a:hover{color:var(--red-ink)}
.wrap{max-width:var(--max);margin:0 auto;padding:0 var(--gut)}
header.top{background:var(--paper);border-bottom:1px solid var(--line);position:sticky;top:0;z-index:20}
header.top .wrap{display:flex;align-items:center;gap:20px;height:64px}
.brand{font:700 20px/1 var(--display);text-decoration:none;white-space:nowrap}.brand b{color:var(--red)}
nav.main{display:flex;gap:18px;margin-left:auto;font-size:15px}nav.main a{text-decoration:none;color:var(--ink-2)}
.btn{display:inline-block;white-space:nowrap;background:var(--red);color:#fff;border:0;border-radius:4px;padding:11px 18px;font:600 15px var(--text);text-decoration:none;cursor:pointer}
.btn:hover{background:var(--red-ink);color:#fff}.btn.ghost{background:transparent;color:var(--ink);border:1px solid var(--ink)}
h1,h2,h3{font-family:var(--display);line-height:1.1;margin:0 0 .4em}
h1{font-size:clamp(40px,7vw,72px)}h2{font-size:clamp(28px,4vw,40px)}h3{font-size:22px}
.dot{color:var(--red)}
.lead{font-size:19px;color:var(--ink-2);max-width:620px}
section{padding:56px 0}section.alt{background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.kicker{font:600 12px/1 var(--text);letter-spacing:.12em;text-transform:uppercase;color:var(--red-ink);margin-bottom:12px}
.grid{display:grid;gap:20px;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}
.card{background:var(--paper);border:1px solid var(--line);border-radius:4px;padding:20px;display:flex;flex-direction:column;text-decoration:none}
.card h3{margin-top:6px}.card p{color:var(--ink-2);margin:0 0 12px}.card .meta{margin-top:auto;display:flex;justify-content:space-between;font-size:14px;color:var(--ink-3)}
.tag{display:inline-block;font:600 11px/1 var(--text);letter-spacing:.1em;background:var(--red-soft);color:var(--red-ink);padding:5px 7px;border-radius:3px}
.tag.soon{background:var(--line-2);color:var(--ink-3)}.tag.free{background:#E7F3EA;color:#1F6B35}
.qcard{background:var(--paper);border:1px solid var(--line);border-top:4px solid var(--ink);border-radius:4px;padding:28px;max-width:760px}
.qcard .q{font:700 26px/1.25 var(--display);margin:10px 0 18px}.qcard .ans{display:none;border-top:1px solid var(--line);padding-top:14px;margin-top:6px}
.qcard.open .ans{display:block}.qcard .row{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}
form.sub{display:flex;gap:8px;flex-wrap:wrap;margin:14px 0 6px}form.sub input{flex:1;min-width:220px;padding:12px;border:1px solid var(--ink-3);border-radius:4px;font:16px var(--text)}
.fine{font-size:13px;color:var(--ink-3)}
.panel{background:var(--paper);border:1px solid var(--line);border-radius:4px;padding:26px}
.two{display:grid;gap:32px;grid-template-columns:1.2fr 1fr}@media(max-width:820px){.two{grid-template-columns:1fr}}
.toc{list-style:none;padding:0;margin:0}.toc li{display:flex;justify-content:space-between;gap:12px;padding:10px 0;border-bottom:1px solid var(--line-2)}.toc li span:last-child{color:var(--ink-3);white-space:nowrap}
.sample{background:var(--note);border-left:4px solid var(--note-ink);padding:18px 22px;border-radius:3px}.sample p{margin:.3em 0}
dl.specs{display:grid;grid-template-columns:auto 1fr;gap:6px 18px;font-size:15px}dl.specs dt{font:600 12px/2 var(--text);letter-spacing:.08em;color:var(--ink-3)}dl.specs dd{margin:0}
.crumbs{font-size:14px;color:var(--ink-3);margin-bottom:18px}.crumbs a{color:var(--ink-3)}
.prose{max-width:720px}.prose h2{font-size:26px;margin-top:1.4em}
details{background:var(--paper);border:1px solid var(--line);border-radius:4px;padding:14px 18px;margin-bottom:10px}summary{font-weight:600;cursor:pointer}
.day{display:grid;grid-template-columns:64px 1fr;gap:14px;padding:16px 0;border-bottom:1px solid var(--line-2)}.day .n{font:700 28px/1 var(--display);color:var(--red)}
.day p{margin:.2em 0;color:var(--ink-2)}.day .task{font-size:15px;color:var(--ink)}.day .task b{color:var(--red-ink)}
table.cal{width:100%;border-collapse:collapse;background:var(--paper);border:1px solid var(--line)}table.cal th,table.cal td{text-align:left;padding:14px;border-bottom:1px solid var(--line-2);vertical-align:top;font-size:15px}
table.cal th{font:600 12px var(--text);letter-spacing:.08em;color:var(--ink-3)}
footer{background:var(--ink);color:#d8d6d2;padding:44px 0 90px;font-size:14px}footer a{color:#fff;text-decoration:none}footer .cols{display:flex;flex-wrap:wrap;gap:12px 26px;margin-bottom:18px}
.sticky{display:none}
@media(max-width:820px){.brand{font-size:17px;white-space:normal}nav.main{display:none}header.top .btn{margin-left:auto;padding:9px 14px;font-size:14px}
.sticky{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:30;background:var(--paper);border-top:1px solid var(--line);padding:10px 14px;gap:10px;align-items:center;box-shadow:0 -8px 24px -16px rgba(0,0,0,.4)}
.sticky span{font-size:14px;line-height:1.25;flex:1}.sticky .btn{padding:10px 14px}}
.linkhub{max-width:460px;margin:0 auto;text-align:center}.linkhub a.btn{display:block;margin:10px 0}
"""

REDIRECT_JS = "<script>(function(){var m=%s;var h=(location.hash||'').slice(1);if(h&&m[h]&&m[h]!==location.pathname){location.replace(m[h]);}})();</script>" % json.dumps(HASHMAP)


def kit_form(form, label="Send me the guide", note="You'll get the guide and our weekly interview-prep email. Unsubscribe any time."):
    return (f'<form class="sub" action="{KIT.format(FORMS[form])}" method="post">'
            f'<input type="email" name="email_address" required placeholder="Your email" aria-label="Your email" autocomplete="email">'
            f'<button class="btn" type="submit">{E(label)}</button></form>'
            f'<p class="fine">{E(note)} <a href="/privacy/">Privacy policy</a>.</p>')


def page(path, title, body, desc, sticky=True, noindex=False):
    full = "Investment Banking Interviews" if title is None else f"{title} | Investment Banking Interviews"
    url = SITE + path
    stick = ('<div class="sticky"><span><b>Free:</b> Walk me through a DCF</span>'
             '<a class="btn" href="/go/dcf/">Get the guide</a></div>') if sticky else ""
    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(full)}</title><meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url}">{'<meta name="robots" content="noindex">' if noindex else ''}
<meta property="og:type" content="website"><meta property="og:site_name" content="Investment Banking Interviews">
<meta property="og:title" content="{E(full)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE}/og.png">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600&family=Source+Serif+4:opsz,wght@8..60,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">{REDIRECT_JS}</head><body>
<header class="top"><div class="wrap"><a class="brand" href="/">Investment Banking Interviews<b>.</b></a>
<nav class="main"><a href="/library/">Library</a><a href="/free-guides/">Free guides</a><a href="/superday-prep/">30-day prep</a><a href="/calendar/">Calendar</a><a href="/news/">News</a></nav>
<a class="btn" href="/go/dcf/">Free guide</a></div></header>
<main>{body}</main>
<footer><div class="wrap"><div class="cols"><a href="/library/">Library</a><a href="/free-guides/">Free guides</a><a href="/start-here/">Start here</a>
<a href="/superday-prep/">30-day Superday prep</a><a href="/calendar/">Recruiting calendar</a><a href="/news/">Weekly brief</a><a href="/faq/">FAQ</a>
<a href="/refunds/">Refunds</a><a href="/terms/">Terms</a><a href="/privacy/">Privacy</a><a href="{INSTAGRAM}">Instagram</a></div>
<p>Investment Banking Interviews is independent and is not affiliated with, sponsored by or endorsed by any bank or firm. Educational material, not financial advice.</p></div></footer>
{stick}</body></html>"""
    out = DIST / path.strip("/") / "index.html" if path != "/404.html" else DIST / "404.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc)
    return out


def card(item, href, free):
    tag = '<span class="tag free">FREE</span>' if free else ('<span class="tag free">AVAILABLE</span>' if item.get("buy") else '<span class="tag soon">COMING SOON</span>')
    price = "Free" if free else item["price"]
    return (f'<a class="card" href="{href}"><div><span class="tag">{E(item["tag"])}</span> {tag}</div>'
            f'<h3>{E(item["title"])}</h3><p>{E(item["blurb"])}</p>'
            f'<div class="meta"><span>{E(item["kind"])}</span><span>{E(price)}</span></div></a>')


def guide_cards():
    return "".join(card(g, f"/guides/{g['slug']}/", True) for g in GUIDES)


def product_cards():
    return "".join(card(p, f"/products/{p['slug']}/", False) for p in PRODUCTS)


def qotd():
    data = json.dumps([{"t": t, "q": q, "a": a} for t, q, a in QUESTIONS])
    t, q, a = QUESTIONS[0]
    ans = "".join(f"<p>{E(x)}</p>" for x in a)
    return f"""<div class="qcard" id="qotd"><div class="kicker">Question of the day · <span id="qtag">{E(t)}</span></div>
<div class="q" id="qq">{E(q)}</div><div class="ans" id="qa">{ans}</div>
<div class="row"><button class="btn" id="qshow" type="button">Show the answer</button><button class="btn ghost" id="qnext" type="button">Another question</button></div>
<p class="fine" style="margin-top:14px">New question every day. More like this in <a href="/products/technical-interview-playbook/">The Technical Interview Playbook</a>.</p></div>
<script>(function(){{var Q={data};var d=new Date();var i=Math.floor((Date.UTC(d.getFullYear(),d.getMonth(),d.getDate()))/864e5)%Q.length;
var c=document.getElementById('qotd');function esc(s){{var e=document.createElement('p');e.textContent=s;return e.outerHTML}}
function show(k){{var x=Q[k];document.getElementById('qtag').textContent=x.t;document.getElementById('qq').textContent=x.q;document.getElementById('qa').innerHTML=x.a.map(esc).join('');c.classList.remove('open');document.getElementById('qshow').textContent='Show the answer'}}
show(i);document.getElementById('qshow').onclick=function(){{var o=c.classList.toggle('open');this.textContent=o?'Hide the answer':'Show the answer'}};
document.getElementById('qnext').onclick=function(){{i=(i+1)%Q.length;show(i)}};}})();</script>"""


def build():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    (DIST / "style.css").write_text(CSS)
    g0 = GUIDE_BY["dcf"]

    # home
    routes = [("Undergraduates.", "Going for a first internship or analyst role.", "three-statements", "tech-400"),
              ("Master's and MBA students.", "Recruiting on a short timeline.", "dcf", "crash-course"),
              ("Career switchers.", "Moving into banking from another field.", "why-ib", "behavioral")]
    route_html = "".join(
        f'<div class="card"><h3>{E(a)}</h3><p>{E(b)}</p><p class="fine">FREE GUIDE</p>'
        f'<p><a href="/guides/{g}/">{E(GUIDE_BY[g]["title"].rstrip("."))}</a></p><p class="fine">THEN · {E(PROD_BY[p]["price"])}</p>'
        f'<p><a href="/products/{PROD_BY[p]["slug"]}/">{E(PROD_BY[p]["title"].rstrip("."))}</a></p></div>' for a, b, g, p in routes)
    body = f"""<section><div class="wrap two"><div><h1>Be ready for every question<span class="dot">.</span></h1>
<p class="lead">Guides, question banks and models for investment banking interviews. Try a question before you take anything.</p>
<p><a class="btn" href="/go/dcf/">Get the free DCF guide</a> &nbsp; <a class="btn ghost" href="/superday-prep/">30-day Superday prep</a></p></div>
<div>{qotd()}</div></div></section>
<section class="alt"><div class="wrap two"><div><div class="kicker">This week's free guide</div><h2>{E(g0['title'])}</h2><p class="lead">{E(g0['blurb'])}</p>
{kit_form('dcf')}</div><div class="panel"><div class="kicker">What's inside</div><ul class="toc">{''.join(f'<li><span>{E(a)}</span><span>{E(b)}</span></li>' for a, b in g0['inside'][:5])}</ul></div></div></section>
<section><div class="wrap"><h2>Start with a free guide.</h2><p class="lead">Each one is a short starter on a single topic, yours for an email address.</p>
<div class="grid">{guide_cards()}</div><p style="margin-top:20px"><a href="/free-guides/">All free guides</a></p></div></section>
<section class="alt"><div class="wrap"><h2>Then go deep.</h2><p class="lead">Question banks, a model, templates and a course for the weeks before your interviews. Coming soon: join the weekly email to hear first.</p>
<div class="grid">{product_cards()}</div><p style="margin-top:20px"><a href="/library/">The whole library</a></p></div></section>
<section><div class="wrap"><h2>Pick your starting point.</h2><p class="lead">Three routes into the library. Each begins with a free guide.</p><div class="grid">{route_html}</div></div></section>
<section class="alt"><div class="wrap two"><div><h2>30 days to your Superday.</h2><p class="lead">A free day-by-day plan: technicals, deals, your story and two mock interviews.</p><p><a class="btn" href="/superday-prep/">Open the plan</a></p></div>
<div><h2>Recruiting calendar.</h2><p class="lead">Application dates only from the banks' own careers pages, each linked and dated.</p><p><a class="btn ghost" href="/calendar/">See the calendar</a></p></div></div></section>"""
    page("/", None, body, "Guides, question banks and models for investment banking interviews. Free DCF guide, question of the day and a 30-day Superday plan.")

    # library + free guides
    page("/library/", "Library", f"""<section><div class="wrap"><h1>The library<span class="dot">.</span></h1><p class="lead">Starters are free for an email. Question banks, models, templates and courses are paid and coming soon.</p>
<h2 style="margin-top:30px">Free</h2><div class="grid">{guide_cards()}</div><h2 style="margin-top:40px">Coming soon</h2><div class="grid">{product_cards()}</div></div></section>""",
         "Every free guide and paid resource for investment banking interviews in one place.")
    page("/free-guides/", "Free guides", f"""<section><div class="wrap"><h1>Free guides<span class="dot">.</span></h1><p class="lead">Short starters on a single topic, free for an email address.</p><div class="grid">{guide_cards()}</div></div></section>""",
         "Free investment banking interview guides: DCF, the three statements and why investment banking.")

    # guide pages + go pages
    for g in GUIDES:
        nxt = PROD_BY[g["next"]]
        inside = "".join(f"<li><span>{E(a)}</span><span>{E(b)}</span></li>" for a, b in g["inside"])
        sample = "".join(f"<p>{E(x)}</p>" for x in g["sample"])
        specs = "".join(f"<dt>{E(a)}</dt><dd>{E(b)}</dd>" for a, b in g["meta"])
        body = f"""<section><div class="wrap"><div class="crumbs"><a href="/library/">Library</a> / {E(g['kind'])}</div><div class="two"><div>
<span class="tag">{E(g['tag'])}</span> <span class="tag free">FREE</span><h1 style="margin-top:12px">{E(g['title'])}</h1><p class="lead">{E(g['blurb'])}</p>
{kit_form(g['form'])}</div><div class="panel"><div class="kicker">What's inside</div><ul class="toc">{inside}</ul></div></div></div></section>
<section class="alt"><div class="wrap two"><div><div class="kicker">Sample preview</div><div class="sample"><p><b>{E(g['sample_q'])}</b></p>{sample}</div></div>
<div><dl class="specs">{specs}</dl></div></div></section>
<section><div class="wrap"><div class="kicker">Next step</div><div class="grid">{card(nxt, f"/products/{nxt['slug']}/", False)}</div></div></section>"""
        page(f"/guides/{g['slug']}/", g["title"].rstrip("."), body, g["blurb"])
        go = f"""<section><div class="wrap" style="max-width:640px"><div class="kicker">Free guide from @investmentbankinginterviews</div>
<h1>{E(g['title'])}</h1><p class="lead">{E(g['blurb'])}</p>{kit_form(g['form'])}
<div class="sample" style="margin-top:26px"><p><b>Preview: {E(g['sample_q'])}</b></p>{sample}</div>
<p style="margin-top:26px"><a href="/">See everything on the site</a></p></div></section>"""
        page(f"/go/{g['go'][3:]}/", g["title"].rstrip("."), go, g["blurb"], sticky=False)

    # product pages
    for p in PRODUCTS:
        fg = GUIDE_BY[p["free"]]
        inside = "".join(f"<li><span>{E(a)}</span><span>{E(b)}</span></li>" for a, b in p["inside"])
        specs = "".join(f"<dt>{E(a)}</dt><dd>{E(b)}</dd>" for a, b in p["meta"])
        sample = ""
        if p["sample_q"]:
            sample = f'<div class="kicker">Sample preview</div><div class="sample"><p><b>{E(p["sample_q"])}</b></p>{"".join(f"<p>{E(x)}</p>" for x in p["sample"])}</div>'
        note = "You'll get one email when it's out, plus our weekly interview-prep email. Unsubscribe any time." if p["form"] == "crash" else "You'll get our weekly interview-prep email, which announces every launch. Unsubscribe any time."
        if p.get("buy"):
            status = '<span class="tag free">AVAILABLE</span>'
            action = f'<p><a class="btn" href="{E(p["buy"])}">Buy now · {E(p["price"])}</a></p><p class="fine">Secure checkout through Payhip. Instant PDF download. 14-day refund policy.</p>'
        else:
            status = '<span class="tag soon">COMING SOON</span>'
            action = '<p class="fine">Contents and price are planned and may change before launch.</p>' + kit_form(p['form'], "Tell me when it's out", note)
        freebtn = ''
        if p.get("free_sample"):
            freebtn = f'<p style="margin-top:14px"><a href="{E(p["free_sample"])}" download>Download a free sample (10 questions, PDF)</a></p>'
        body = f"""<section><div class="wrap"><div class="crumbs"><a href="/library/">Library</a> / {E(p['kind'])}</div><div class="two"><div>
<span class="tag">{E(p['tag'])}</span> {status}<h1 style="margin-top:12px">{E(p['title'])}</h1><p class="lead">{E(p['blurb'])}</p>
<p><b style="font-size:22px">{E(p['price'])}</b> · {E(p['kind'])} · {E(p['fmt'])}</p>{action}{freebtn}</div><div class="panel"><div class="kicker">What's inside</div><ul class="toc">{inside}</ul></div></div></div></section>
<section class="alt"><div class="wrap two"><div>{sample}</div><div><dl class="specs">{specs}</dl></div></div></section>
<section><div class="wrap two"><div><h2>Not ready?</h2><p class="lead">Start with the free guide and decide later.</p></div><div class="panel"><span class="tag free">FREE GUIDE</span>
<h3 style="margin-top:10px">{E(fg['title'])}</h3><p>{E(fg['blurb'])}</p>{kit_form(fg['form'])}</div></div></section>"""
        page(f"/products/{p['slug']}/", p["title"].rstrip("."), body, p["blurb"])

    # start here
    sh = [("Undergraduates.", "Going for a first internship or analyst role.", "Learn how the statements link before anything else. Every technical question builds on it.", "three-statements", "tech-400"),
          ("Master's and MBA students.", "Recruiting on a short timeline.", "Valuation comes up early for you. Get the DCF answer tight, then cover the rest fast.", "dcf", "crash-course"),
          ("Career switchers.", "Moving into banking from another field.", "Your story is the first test. Have a clear answer to why banking and why now.", "why-ib", "behavioral")]
    cards = "".join(f'<div class="card"><h3>{E(a)}</h3><p>{E(b)}</p><p>{E(c)}</p><p class="fine">FREE GUIDE</p><p><a href="/guides/{g}/">{E(GUIDE_BY[g]["title"].rstrip("."))}</a></p>'
                    f'<p class="fine">THEN · {E(PROD_BY[p]["price"])}</p><p><a href="/products/{PROD_BY[p]["slug"]}/">{E(PROD_BY[p]["title"].rstrip("."))}</a></p></div>' for a, b, c, g, p in sh)
    page("/start-here/", "Start here", f"""<section><div class="wrap"><h1>Pick your starting point<span class="dot">.</span></h1><p class="lead">Three routes into the library. Each begins with a free guide and names one next step.</p>
<div class="grid">{cards}</div><div class="prose"><h2>How to use the library.</h2><p>Read the free starter for your weakest area first. Say the answers out loud until they take under two minutes.</p>
<p>Then drill questions. Cover the answer, attempt it, check it. Mark what you miss and come back to it the next day.</p>
<p>Four weeks out, follow the <a href="/superday-prep/">30-day Superday plan</a>. In the final week, read the weekly brief so you can talk about the market and a recent deal.</p></div></div></section>""",
         "Where to start preparing for investment banking interviews, by background.")

    # superday prep
    n = 0
    weeks = ""
    for wk, days in SUPERDAY:
        rows = ""
        for t, lesson, task in days:
            n += 1
            rows += f'<div class="day" id="day-{n}"><div class="n">{n}</div><div><h3>{E(t)}</h3><p>{E(lesson)}</p><p class="task"><b>Today:</b> {E(task)}</p></div></div>'
        weeks += f"<h2 style='margin-top:40px'>{E(wk)}</h2>{rows}"
    assert n == 30, n
    page("/superday-prep/", "30-day Superday prep", f"""<section><div class="wrap prose"><div class="kicker">Free plan</div><h1>30 days to your Superday<span class="dot">.</span></h1>
<p class="lead">One short lesson and one task a day. Technicals first, then deals, then performance. Start 30 days before your first interview.</p>
<div class="panel"><b>Want the guides that go with it?</b> Start with the free DCF guide.{kit_form('dcf')}</div>{weeks}</div></section>""",
         "A free 30-day plan to prepare for an investment banking Superday: technicals, valuation, deals, behavioral stories and mock interviews.")

    # calendar
    rows = "".join(f'<tr><td><b>{E(c["firm"])}</b></td><td>{E(c["status"])}<br><span class="fine">{E(c["note"])}</span></td>'
                   f'<td><a href="{E(c["url"])}" rel="nofollow noopener">Official careers page</a><br><span class="fine">Checked {E(CALENDAR_CHECKED)}</span></td></tr>' for c in CALENDAR)
    page("/calendar/", "Recruiting calendar", f"""<section><div class="wrap"><div class="kicker">Summer 2028 analyst recruiting</div><h1>Recruiting calendar<span class="dot">.</span></h1>
<p class="lead">Dates appear here only once a bank publishes them on its own careers page. Every entry links to its source and shows when we checked it. We re-check every week.</p>
<table class="cal"><thead><tr><th>FIRM</th><th>STATUS</th><th>SOURCE</th></tr></thead><tbody>{rows}</tbody></table>
<p class="fine" style="margin-top:14px">Not affiliated with any firm listed. Always confirm dates on the firm's own site before you apply.</p>
<div class="panel" style="margin-top:30px;max-width:640px"><b>Get told when dates go up.</b> The weekly email flags new application windows.{kit_form('brief', 'Send me the weekly email', "You'll get our weekly interview-prep email. Unsubscribe any time.")}</div></div></section>""",
         "Investment banking summer analyst application dates, taken only from the banks' own careers pages.")

    # news
    items = "".join(f'<div class="panel" style="margin-bottom:16px"><div class="kicker">{i + 1} · Sample</div><h3>{E(t)}</h3><p><b>What happened.</b> {E(a)}</p><p><b>Why it matters.</b> {E(b)}</p><p><b>You could be asked.</b> {E(c)}</p></div>'
                    for i, (t, a, b, c) in enumerate(NEWS_SAMPLE))
    page("/news/", "The weekly brief", f"""<section><div class="wrap prose"><h1>The weekly brief<span class="dot">.</span></h1><p class="lead">Five stories from the financial press, each with the question an interviewer could ask about it. This is a sample week showing the format.</p>
{items}<div class="panel"><b>Get the brief by email.</b>{kit_form('brief', 'Send me the brief', "You'll get our weekly interview-prep email. Unsubscribe any time.")}</div></div></section>""",
         "Weekly finance news brief for investment banking interviews, with the question an interviewer could ask.")

    # faq
    faq = "".join(f"<details><summary>{E(q)}</summary>{''.join(f'<p>{a}</p>' for a in ans)}</details>" for q, ans in FAQ)
    page("/faq/", "FAQ", f'<section><div class="wrap prose"><h1>Questions, answered<span class="dot">.</span></h1>{faq}</div></section>', "Delivery, refunds, tax and who the materials are for.")

    # legal (wording kept from the live site; placeholder banners removed, see docs/website/site-rebuild.md)
    page("/refunds/", "Refund policy", f"""<section><div class="wrap prose"><h1>Refund policy<span class="dot">.</span></h1>
<p>Our products are digital and are delivered the moment you pay, so sales are final.</p><h2>When we refund</h2><ul><li>The file is faulty or will not open, and we cannot fix it for you.</li><li>You received the wrong item.</li><li>You bought the same product twice.</li></ul>
<h2>How to ask</h2><p>Write to {EMAIL} within 14 days of your purchase, with the email address you used at checkout. Refunds go back to the original payment method through Payhip.</p>
<h2>Your legal rights</h2><p>This policy does not affect any rights you have by law as a consumer in your country.</p></div></section>""", "Refund policy for Investment Banking Interviews.")
    page("/terms/", "Terms of use", f"""<section><div class="wrap prose"><h1>Terms of use<span class="dot">.</span></h1>
<h2>Who you are dealing with</h2><p>This site is run by Pietro Cappellaro, based in Italy. Purchases are processed by Payhip.</p>
<h2>What you get</h2><p>When you download or buy a product you get a personal licence to use it for your own interview preparation. You may not resell it, share the files or post the contents publicly.</p>
<h2>Education, not advice</h2><p>Everything here is educational. It is not financial, investment, legal or tax advice. We work to keep the material accurate, but we cannot promise it is free of errors.</p>
<h2>No guarantees</h2><p>The materials help you prepare. They do not guarantee an interview, an offer or a job.</p>
<h2>No affiliation</h2><p>We are independent and not affiliated with, sponsored by or endorsed by any bank or firm. Firm names appear for educational reference only.</p>
<h2>Refunds</h2><p>See the <a href="/refunds/">refund policy</a>.</p>
<h2>Liability and law</h2><p>To the extent the law allows, our liability is limited to the amount you paid for the product. These terms are governed by the law of Italy. Nothing here limits rights you have by law as a consumer.</p></div></section>""", "Terms of use for Investment Banking Interviews.")
    page("/privacy/", "Privacy policy", f"""<section><div class="wrap prose"><h1>Privacy policy<span class="dot">.</span></h1>
<h2>Who we are</h2><p>This site is run by Pietro Cappellaro, based in Italy. Contact: {EMAIL}.</p>
<h2>What we collect</h2><ul><li>Your email address, when you ask for a free guide, the weekly email or a "tell me when it's out" notice. Our email provider, Kit, stores it.</li>
<li>Order details, when you buy. Payhip runs the checkout and Stripe or PayPal processes the payment. We see your name, email and what you bought. We never see your card number.</li>
<li>Visit statistics, through Cloudflare Web Analytics, which counts page views without cookies and without identifying you.</li></ul>
<h2>Why we use it</h2><ul><li>To send the guide you asked for and our weekly interview-prep email, which you agreed to when you signed up.</li><li>To deliver what you bought and handle refunds.</li><li>To see which pages are useful.</li></ul>
<h2>Your choices</h2><p>Every email has an unsubscribe link. You can ask us to show, correct or delete the data we hold about you by writing to {EMAIL}. If you are in the UK or EU you also have the right to complain to your data protection authority.</p>
<h2>Who else handles your data</h2><p>Kit (email), Payhip (store and checkout), Stripe and PayPal (payments) and Cloudflare (hosting and analytics). We do not sell your data.</p>
<h2>How long we keep it</h2><p>Your email stays on the list until you unsubscribe. Order records are kept for as long as tax law requires.</p></div></section>""", "Privacy policy for Investment Banking Interviews.")

    # links (Instagram bio)
    page("/links/", "Links", f"""<section><div class="wrap linkhub"><div class="brand" style="font-size:28px">IB<b>.</b></div><h2 style="margin-top:14px">Investment Banking Interviews.</h2>
<p class="fine">@investmentbankinginterviews on Instagram</p><div class="panel" style="text-align:left;margin:18px 0"><span class="tag free">THIS WEEK'S FREE GUIDE</span><h3 style="margin-top:10px">{E(g0['title'])}</h3><p>{E(g0['blurb'])}</p>
<a class="btn" href="/go/dcf/">Get it free</a></div><a class="btn ghost" href="/superday-prep/">30-day Superday prep</a><a class="btn ghost" href="/free-guides/">All free guides</a>
<a class="btn ghost" href="/calendar/">Recruiting calendar</a><a class="btn ghost" href="/library/">The library</a><a class="btn ghost" href="/news/">This week's news</a></div></section>""",
         "Links from @investmentbankinginterviews.", sticky=False)

    # 404: old links land somewhere useful
    page("/404.html", "Page moved", f"""<section><div class="wrap prose"><h1>This page has moved<span class="dot">.</span></h1><p class="lead">The link may be old. Here is where most people are heading:</p>
<div class="grid">{guide_cards()}</div><p style="margin-top:24px"><a class="btn" href="/">Go to the home page</a> &nbsp; <a href="/library/">The library</a> · <a href="/superday-prep/">30-day prep</a></p></div></section>""",
         "Page moved.", noindex=True)

    # redirects for old or guessed paths (Cloudflare Pages _redirects)
    (DIST / "_redirects").write_text("\n".join([
        "/free /free-guides/ 301", "/guide /go/dcf/ 301", "/guides /free-guides/ 301", "/dcf /go/dcf/ 301", "/landing /go/dcf/ 301",
        "/go /go/dcf/ 301", "/products /library/ 301", "/superday /superday-prep/ 301", "/prep /superday-prep/ 301",
        "/statements /go/statements/ 301", "/products/400-technical-questions/ /products/technical-interview-playbook/ 301", "/why /go/why/ 301", "/why-ib /go/why/ 301", ""]))
    if (ROOT / "static").exists():
        shutil.copytree(ROOT / "static", DIST, dirs_exist_ok=True)
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    urls = ["/", "/library/", "/free-guides/", "/start-here/", "/superday-prep/", "/calendar/", "/news/", "/faq/", "/refunds/", "/terms/", "/privacy/"] + \
           [f"/guides/{g['slug']}/" for g in GUIDES] + [f"/products/{p['slug']}/" for p in PRODUCTS]
    (DIST / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
                                      "".join(f"<url><loc>{SITE}{u}</loc></url>" for u in urls) + "</urlset>\n")
    (DIST / "favicon.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="8" fill="#0A0A0A"/>'
                                      '<text x="10" y="44" font-family="Georgia,serif" font-weight="700" font-size="34" fill="#fff">IB</text><circle cx="52" cy="42" r="5" fill="#D93A12"/></svg>')
    og()
    print("built", sum(1 for _ in DIST.rglob("*.html")), "pages")


def og():
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), "#F6F5F3")
    d = ImageDraw.Draw(im)
    serif = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
    sans = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    d.rectangle([0, 0, W, 14], fill="#D93A12")
    d.text((80, 90), "INVESTMENT BANKING INTERVIEWS", font=ImageFont.truetype(sans, 28), fill="#B32F0D")
    f = ImageFont.truetype(serif, 92)
    d.text((80, 170), "Be ready for", font=f, fill="#0A0A0A")
    d.text((80, 285), "every question", font=f, fill="#0A0A0A")
    w = d.textlength("every question", font=f)
    d.text((80 + w, 285), ".", font=f, fill="#D93A12")
    d.text((80, 450), "Free guides · Question of the day · 30-day Superday prep", font=ImageFont.truetype(sans, 30), fill="#3A3A3A")
    d.text((80, 520), "ib-interviews.pages.dev", font=ImageFont.truetype(sans, 30), fill="#6B6B6B")
    im.save(DIST / "og.png", optimize=True)


if __name__ == "__main__":
    build()
