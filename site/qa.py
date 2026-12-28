"""QA for the built site (site/dist). Run: python3 site/gen.py && python3 site/qa.py [--shots DIR] [--only /path/,/path/]
Checks every page at 390x844 and 1440x900: console and page errors, failed requests, horizontal overflow,
internal links resolve, Kit form ids, page weight (HTML+CSS+JS, fonts excluded), no em dashes,
and reduced motion (nothing left hidden, marquee still). Exit code 1 on any failure."""
import argparse, functools, http.server, json, re, sys, threading
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).parent
DIST = ROOT / "dist"
sys.path.insert(0, str(ROOT))
from content import FORMS, GUIDES, PRODUCTS, SITE  # noqa: E402
import dcf  # noqa: E402
import products  # noqa: E402
import questions  # noqa: E402

BUDGET = 150 * 1024
VIEWPORTS = [(390, 844), (1440, 900)]


def pages():
    out = []
    for f in sorted(DIST.rglob("*.html")):
        rel = f.relative_to(DIST).as_posix()
        out.append("/404.html" if rel == "404.html" else "/" + rel[: -len("index.html")])
    return out


def resolves(href):
    path = href.split("#")[0].split("?")[0]
    if not path:
        return True
    t = DIST / path.lstrip("/")
    return (t.is_file()) or (t / "index.html").is_file()


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a):
            pass
    h = functools.partial(Quiet, directory=str(DIST))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}"


def scroll_through(pg):
    pg.evaluate("""async () => { const h = () => document.documentElement.scrollHeight;
      for (let y = 0; y < h(); y += Math.round(innerHeight * .7)) { scrollTo(0, y); await new Promise(r => setTimeout(r, 90)); }
      scrollTo(0, 0); await new Promise(r => setTimeout(r, 300)); }""")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--shots", default="")
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    shots = Path(a.shots) if a.shots else None
    if shots:
        shots.mkdir(parents=True, exist_ok=True)
    todo = [p for p in pages() if not a.only or p in a.only.split(",")]
    fails, report = [], {}
    css = (DIST / "site.css").stat().st_size
    js = (DIST / "site.js").stat().st_size
    srv, base = serve()
    kit_ids = {str(v) for v in FORMS.values()}
    go_expect = {f"/go/{g['go'][3:]}/": str(FORMS[g["form"]]) for g in GUIDES}
    with sync_playwright() as p:
        br = p.chromium.launch()
        for path in todo:
            f = DIST / ("404.html" if path == "/404.html" else path.lstrip("/") + "index.html")
            txt = f.read_text()
            extra = sum((DIST / c).stat().st_size for c in re.findall(r'<link rel="stylesheet" href="/([\w.-]+\.css)\?', txt) if c != "site.css")
            extra += sum((DIST / s).stat().st_size for s in re.findall(r'<script src="/([\w.-]+\.js)\?', txt) if s != "site.js")
            weight = len(txt.encode()) + css + js + extra
            if weight > BUDGET:
                fails.append(f"{path}: weight {weight} > {BUDGET}")
            if "—" in txt:
                fails.append(f"{path}: em dash in HTML")
            for href in set(re.findall(r'href="(/[^"]*)"', txt)):
                if not resolves(href):
                    fails.append(f"{path}: broken link {href}")
            for act, kid in re.findall(r'<form class="sub" action="([^"]+)" method="post" data-kit="(\d+)"', txt):
                if kid not in kit_ids or act != f"https://app.kit.com/forms/{kid}/subscriptions":
                    fails.append(f"{path}: bad Kit form {act}")
            if path in go_expect and f'data-kit="{go_expect[path]}"' not in txt:
                fails.append(f"{path}: landing page form is not Kit {go_expect[path]}")
            for vw, vh in VIEWPORTS:
                ctx = br.new_context(viewport={"width": vw, "height": vh}, device_scale_factor=1)
                pg = ctx.new_page()
                errs = []
                pg.on("console", lambda m, e=errs: e.append(m.text) if m.type == "error" else None)
                pg.on("pageerror", lambda x, e=errs: e.append(str(x)))
                pg.on("requestfailed", lambda r, e=errs: e.append("failed " + r.url) if r.url.startswith(base) else None)
                pg.route(re.compile(r"^(?!http://127\.0\.0\.1).*"), lambda r: r.abort())  # stay offline
                pg.goto(base + (path if path != "/404.html" else "/404.html"), wait_until="load")
                pg.wait_for_timeout(400)
                scroll_through(pg)
                pg.wait_for_timeout(1300)
                over = pg.evaluate("document.documentElement.scrollWidth - innerWidth")
                if over > 0:
                    fails.append(f"{path} @{vw}: horizontal overflow {over}px")
                hidden = pg.evaluate("""[...document.querySelectorAll('[data-reveal],[data-split]')].filter(e => getComputedStyle(e).opacity < 0.99 || getComputedStyle(e).visibility === 'hidden').length""")
                if hidden:
                    fails.append(f"{path} @{vw}: {hidden} elements still hidden after scrolling")
                errs = [e for e in errs if "net::ERR_FAILED" not in e or base in e]
                if errs:
                    fails.append(f"{path} @{vw}: console {errs[:3]}")
                if shots:
                    name = (path.strip("/").replace("/", "_") or "home").replace(".html", "")
                    pg.screenshot(path=str(shots / f"{name}-{vw}.png"), full_page=True)
                ctx.close()
            report[path] = weight
        # the calculators print exactly what site/calc.py computes, for every position of every slider
        if "/calculators/" in todo:
            import calc
            ctx = br.new_context(viewport={"width": 390, "height": 844})
            pg = ctx.new_page()
            pg.goto(base + "/calculators/", wait_until="load")
            for kind, table in calc.expected().items():
                bad = pg.evaluate("""([kind, table]) => { const f = window.__calcSpec[kind], K = {dcf: "fawg", lbo: "ideoy"}[kind], bad = [];
                  for (const k in table) { const p = k.split(","), v = {}; if (K) p.forEach((x, i) => v[K[i]] = +x);
                    const got = (K ? f(v) : f(p[0], +p[1], +p[2])).join("|"); if (got !== table[k]) bad.push(k + ": " + got + " != " + table[k]); } return bad; }""", [kind, table])
                print(f"calculators {kind}: {len(table)} positions compared")
                if bad:
                    fails.append(f"/calculators/ {kind}: {len(bad)} positions differ, first {bad[0]}")
            # what the page shows after a real move of a slider and a tap on a guess
            pg.evaluate("(() => { const i = document.querySelector('#c-d-w'); i.value = 11; i.dispatchEvent(new Event('input', {bubbles: true})); })()")
            want = calc.show_dcf(100, 10, 11, 2.5)[0]
            if pg.inner_text("[data-calc=dcf] [data-o='0']") != want or want not in pg.inner_text("[data-calc=dcf] [data-w]"):
                fails.append("/calculators/: the DCF slider does not move the page")
            pg.click("[data-calc=lbo] [data-set='d=6']")
            if pg.inner_text("[data-calc=lbo] [data-o='0']") != calc.show_lbo(8, 6, 10, 8, 5)[0]:
                fails.append("/calculators/: the LBO guess does not move the page")
            ctx.close()
        # the question of the day: the same question in the page's script and in site/today.py, for a full cycle; the picture is drawn
        if "/today/" in todo:
            import datetime, today
            its = today.items()
            for tz in ("Asia/Tokyo", "America/New_York"):
                ctx = br.new_context(viewport={"width": 390, "height": 844}, timezone_id=tz)
                pg = ctx.new_page()
                pg.goto(base + "/today/", wait_until="load")
                pg.wait_for_function("document.querySelector('.td__sh') && !document.querySelector('.td__sh').hidden")
                n = pg.evaluate("window.__today.day")
                here = pg.evaluate("(() => { const d = new Date(); return [d.getFullYear(), d.getMonth() + 1, d.getDate()] })()")
                if n != today.day_no(datetime.date(*here)) or pg.inner_text("[data-q]") != its[n % len(its)]["q"]:
                    fails.append(f"/today/ {tz}: wrong question for day {n}")
                got = pg.evaluate("Promise.all(Array.from({length: 140}, (_, i) => window.__today.load(window.__today.day + i).then(x => x.s)))")
                if got != [its[(n + i) % len(its)]["s"] for i in range(140)]:
                    fails.append(f"/today/ {tz}: the order of the questions differs")
                size = pg.evaluate("(() => { document.querySelector('.td__sh [data-pic]').click(); const i = document.querySelector('.td__pic img'); return i.decode().then(() => [i.naturalWidth, i.naturalHeight, document.querySelector('.td__pic').hidden]) })()")
                if size != [1080, 1920, False]:
                    fails.append(f"/today/ {tz}: story picture {size}")
                ctx.close()
        # W3: the JS model on /build-a-dcf/ must print exactly what site/dcf.py computes, for every step and lever position
        if "/build-a-dcf/" in todo:
            for vw, vh in VIEWPORTS:
                ctx = br.new_context(viewport={"width": vw, "height": vh})
                pg = ctx.new_page()
                pg.goto(base + "/build-a-dcf/", wait_until="load")
                pg.wait_for_timeout(300)
                get = "() => [document.querySelector('[data-bd-f]').textContent, document.querySelector('[data-bd-l]').textContent, document.querySelector('[data-bd-v]').textContent]"
                for s_, exp in dcf.expected_steps().items():
                    pg.evaluate(f"window.__bd.go({s_})")
                    got = tuple(pg.evaluate(get))
                    if got != exp:
                        fails.append(f"/build-a-dcf/ @{vw} step {s_}: {got} != {exp}")
                # real scrolling: each chapter card at mid-screen activates its step
                for i in range(1, 7):
                    pg.evaluate(f"document.querySelector('#ch-{i} .bd__card').scrollIntoView({{block: 'center'}})")
                    pg.wait_for_timeout(250)
                    pg.evaluate("scrollBy(0, 2)")
                    pg.wait_for_timeout(250)
                    s_ = pg.evaluate("document.querySelector('.bd').getAttribute('data-s')")
                    if s_ != str(i):
                        fails.append(f"/build-a-dcf/ @{vw}: chapter {i} on screen but stage shows step {s_}")
                gd = dcf.grid()
                for (wa, gr), px in gd.items():
                    for key, val in (("w", wa), ("g", gr)):
                        pg.evaluate(f"(() => {{ const i = document.querySelector('[data-lever=\"{key}\"]'); i.value = '{val * 100:g}'; i.dispatchEvent(new Event('input', {{bubbles: true}})); }})()")
                    got = pg.evaluate(get)
                    cell = pg.evaluate("(document.querySelector('[data-sens] td.is-cur button') || {}).textContent")
                    exp = dcf.expected_steps(wa, gr)[6]
                    if tuple(got) != exp or cell != px or got[2] != "$" + px:
                        fails.append(f"/build-a-dcf/ @{vw} levers {wa}/{gr}: {got} cell {cell} != {exp} {px}")
                        break
                pg.click("[data-sens] button[data-w='9'][data-g='3']")
                st = pg.evaluate("[document.querySelector('[data-lever=w]').value, document.querySelector('[data-lever=g]').value, document.querySelector('[data-bd-v]').textContent]")
                if st[:2] != ["9", "3"]:
                    fails.append(f"/build-a-dcf/ @{vw}: table click did not set the levers {st}")
                ctx.close()
        # W4: funnel pages decide on one screen, the book opens, and a sign-up lands on our thank-you page
        for g in GUIDES:
            path, key = f"/go/{g['go'][3:]}/", g["form"]
            if path not in todo:
                continue
            for vw, vh in VIEWPORTS:
                ctx = br.new_context(viewport={"width": vw, "height": vh})
                pg = ctx.new_page()
                pg.route(re.compile(r"^(?!http://127\.0\.0\.1).*"), lambda r: r.abort())
                pg.goto(base + path, wait_until="load")
                pg.wait_for_timeout(300)
                r = pg.evaluate("""(() => { const b = document.querySelector('.go form.sub button').getBoundingClientRect(), i = document.querySelector('.book__inside');
                  return {btn: Math.round(b.bottom), over: i.scrollHeight - i.clientHeight}; })()""")
                if r["btn"] > vh:
                    fails.append(f"{path} @{vw}: sign-up button below the fold ({r['btn']}px)")
                if r["over"] > 0:
                    fails.append(f"{path} @{vw}: preview page overflows by {r['over']}px")
                pg.click("[data-book-btn]")
                if not pg.evaluate("document.querySelector('[data-book]').classList.contains('is-open')"):
                    fails.append(f"{path} @{vw}: Look inside did not open the guide")
                ctx.close()
            for status, expect in (("success", f"/thanks/{key}/"), ("quarantined", "kit")):
                ctx = br.new_context(viewport={"width": 390, "height": 844})
                pg = ctx.new_page()
                seen = []
                def kit(route, req, status=status, seen=seen):
                    seen.append(req.resource_type)
                    if req.resource_type == "document":   # the fallback: a normal post, Kit shows its own page
                        return route.fulfill(status=200, content_type="text/html", body="<p>kit page</p>")
                    route.fulfill(status=200, content_type="application/json", headers={"Access-Control-Allow-Origin": "*"},
                                  body=json.dumps({"status": status}))
                pg.route(f"https://app.kit.com/forms/{FORMS[key]}/subscriptions", kit)
                pg.route(re.compile(r"^(?!http://127\.0\.0\.1|https://app\.kit\.com).*"), lambda r: r.abort())
                pg.goto(base + path, wait_until="load")
                pg.fill(".go form.sub input", "test@example.com")
                pg.click(".go form.sub button")
                pg.wait_for_timeout(1500)
                url = pg.url
                ok = url.startswith(base + expect) if expect != "kit" else url.startswith("https://app.kit.com/") and "document" in seen
                if not ok:
                    fails.append(f"{path}: Kit says {status}, page went to {url} (requests {seen})")
                ctx.close()
        # W5: product pages. The panel stays on screen on desktop, the preview opens full size, tiles open,
        # the Playbook counter equals the question files, and each notify form goes to the right Kit form.
        pb = products.playbook()
        for it in GUIDES + PRODUCTS:
            path = products.href(it)
            if path not in todo:
                continue
            txt = (DIST / path.lstrip("/") / "index.html").read_text()
            want = str(FORMS[it["form"]])
            if it.get("buy"):   # on sale: the panel sells, with no sign-up form in the way
                if f'<a class="btn" href="{it["buy"]}"' not in txt:
                    fails.append(f"{path}: no Buy button")
            elif f'id="notify"' not in txt or not re.search(r'<aside class="pd__panel" id="notify".*?data-kit="' + want + '"', txt, re.S):
                fails.append(f"{path}: panel form is not Kit {want}")
            for vw, vh in VIEWPORTS:
                ctx = br.new_context(viewport={"width": vw, "height": vh})
                pg = ctx.new_page()
                pg.route(re.compile(r"^(?!http://127\.0\.0\.1).*"), lambda r: r.abort())
                pg.goto(base + path, wait_until="load")
                pg.wait_for_timeout(300)
                if vw > 960:
                    pg.evaluate("document.querySelector('.pd__rest .pd__b:nth-last-child(2)').scrollIntoView({block:'center'})")
                    pg.wait_for_timeout(500)
                    top = pg.evaluate("document.querySelector('.pd__card').getBoundingClientRect().top")
                    if not (0 <= top < vh * 0.4):
                        fails.append(f"{path} @{vw}: price panel not held on screen (top {top:.0f})")
                if pg.query_selector("[data-gal] .gal__i"):
                    pg.evaluate("document.querySelector('[data-gal]').scrollIntoView({block:'center'})")
                    pg.wait_for_timeout(300)
                    pg.click("[data-gal] .gal__i")
                    pg.wait_for_timeout(400)
                    r = pg.evaluate("(() => { const d = document.querySelector('dialog.lb'); const i = d && d.querySelector('img'); return {open: !!(d && d.open), ok: !!(i && i.complete && i.naturalWidth > 900)}; })()")
                    pg.keyboard.press("ArrowRight")
                    pg.wait_for_timeout(300)
                    n = pg.evaluate("document.querySelector('dialog.lb [data-n]').textContent")
                    pg.keyboard.press("Escape")
                    pg.wait_for_timeout(200)
                    closed = pg.evaluate("!document.querySelector('dialog.lb').open")
                    if not (r["open"] and r["ok"] and n.startswith("02") and closed):
                        fails.append(f"{path} @{vw}: lightbox {r} page {n} closed {closed}")
                t = pg.query_selector("details.tile:not([open]) summary")
                if t:
                    t.scroll_into_view_if_needed()
                    t.click()
                    pg.wait_for_timeout(200)
                    if not pg.evaluate("document.querySelectorAll('details.tile[open]').length >= 2"):
                        fails.append(f"{path} @{vw}: tile did not open")
                ctx.close()
        # W6: question bank. Every question has a page with valid FAQ JSON-LD and the right guide form, the sitemap lists them,
        # the index filter finds and hides, the practice cover hides and shows, and the desktop panel stays on screen.
        qd = questions.load()
        sm = (DIST / "sitemap.xml").read_text()
        for r in questions.routes():
            f = DIST / r.lstrip("/") / "index.html"
            if not f.is_file():
                fails.append(f"missing {r}")
                continue
            if f"<loc>{SITE}{r}</loc>" not in sm:
                fails.append(f"{r}: not in the sitemap")
            if r in todo:
                txt = f.read_text()
                for blob in re.findall(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S):
                    try:
                        json.loads(blob)
                    except ValueError:
                        fails.append(f"{r}: JSON-LD does not parse")
        for slug, q in qd["qs"].items():
            r = questions.href(slug)
            if r not in todo:
                continue
            txt = (DIST / r.lstrip("/") / "index.html").read_text()
            if not re.search(r'<aside class="qp__panel".*?data-kit="' + str(FORMS[q["guide"]]) + '"', txt, re.S):
                fails.append(f"{r}: panel form is not the {q['guide']} guide")
            if '"@type": "FAQPage"' not in txt:
                fails.append(f"{r}: no FAQPage JSON-LD")
        if "/questions/" in todo:
            for vw, vh in VIEWPORTS:
                ctx = br.new_context(viewport={"width": vw, "height": vh})
                pg = ctx.new_page()
                pg.goto(base + "/questions/", wait_until="load")
                pg.fill("[data-qs-in]", "goodwill")
                pg.wait_for_timeout(100)
                vis = pg.evaluate("[...document.querySelectorAll('[data-qg] li')].filter(l => l.offsetParent).map(l => l.textContent)")
                n = pg.evaluate("document.querySelector('[data-qs-n]').textContent")
                exp = [q for q in qd["qs"].values() if "goodwill" in q["question"].lower()]
                if len(vis) != len(exp) or not exp or n != f"{len(exp)} match" + ("" if len(exp) == 1 else "es"):
                    fails.append(f"/questions/ @{vw}: filter 'goodwill' shows {len(vis)} ({n}), expected {len(exp)}")
                pg.fill("[data-qs-in]", "zzqqxx")
                pg.wait_for_timeout(100)
                if pg.evaluate("document.querySelector('[data-qs-none]').hidden") or pg.evaluate("[...document.querySelectorAll('[data-qg]')].some(g => g.offsetParent)"):
                    fails.append(f"/questions/ @{vw}: no-match state wrong")
                pg.fill("[data-qs-in]", "")
                pg.wait_for_timeout(100)
                if pg.evaluate("[...document.querySelectorAll('[data-qg] li')].filter(l => l.offsetParent).length") != len(qd["qs"]):
                    fails.append(f"/questions/ @{vw}: clearing the filter does not show every question")
                ctx.close()
        qp = "/questions/walk-me-through-a-dcf/"
        if qp in todo:
            for vw, vh in VIEWPORTS:
                ctx = br.new_context(viewport={"width": vw, "height": vh})
                pg = ctx.new_page()
                pg.goto(base + qp, wait_until="load")
                pg.click("[data-practice-hide]")
                cov = pg.evaluate("getComputedStyle(document.querySelector('.qp__say > p')).filter")
                pg.click("[data-practice-show]")
                un = pg.evaluate("document.querySelector('[data-practice]').classList.contains('is-cover')")
                if "blur" not in cov or un:
                    fails.append(f"{qp} @{vw}: practice cover {cov} / still covered {un}")
                if vw > 960:
                    pg.evaluate("document.querySelector('#next').scrollIntoView({block:'start'})")
                    pg.wait_for_timeout(500)
                    top = pg.evaluate("document.querySelector('.qp__card').getBoundingClientRect().top")
                    on = pg.evaluate("(document.querySelector('.qp__toc a.is-on') || {}).textContent")
                    if not (0 <= top < vh * 0.4) or on != "Follow-ups":
                        fails.append(f"{qp} @{vw}: panel top {top:.0f}, contents marks {on}")
                ctx.close()
        # W7: the 30-day plan. Progress is saved and survives a reload, "Done, next" moves on, the Superday date dates
        # every day (day 29 is the date itself), links to #day-n open that day, reset asks twice, and print and no-JS show every day.
        if "/superday-prep/" in todo:
            import plan
            txt = (DIST / "superday-prep" / "index.html").read_text()
            for n in range(1, 31):
                if f'id="day-{n}"' not in txt:
                    fails.append(f"/superday-prep/: no day {n}")
            for vw, vh in VIEWPORTS:
                ctx = br.new_context(viewport={"width": vw, "height": vh})
                pg = ctx.new_page()
                pg.route(re.compile(r"^(?!http://127\.0\.0\.1).*"), lambda r: r.abort())
                pg.goto(base + "/superday-prep/", wait_until="load")
                pg.wait_for_timeout(300)
                r = pg.evaluate("({open: [...document.querySelectorAll('.sp-day.is-open')].map(e => e.id), dial: document.querySelectorAll('[data-dial] .dl__t').length, cells: document.querySelectorAll('.tk [data-cell]').length})")
                if r["open"] != ["day-1"] or r["dial"] != 30 * len(pg.query_selector_all("[data-dial]")) or r["cells"] != 30:
                    fails.append(f"/superday-prep/ @{vw}: start state {r}")
                pg.evaluate("document.querySelector('#day-1').scrollIntoView({block:'center'})")
                pg.click("#day-1 [data-done-next]")
                pg.wait_for_timeout(1200)
                st = pg.evaluate("window.__plan.state()")
                r = pg.evaluate("({open: document.querySelector('#day-2').classList.contains('is-open'), closed: !document.querySelector('#day-1').classList.contains('is-open'), n: document.querySelector('.dl__v').textContent, top: Math.round(document.querySelector('#day-2').getBoundingClientRect().top)})")
                if st["done"] != [1] or not (r["open"] and r["closed"]) or r["n"] != "01" or not (0 <= r["top"] < vh * 0.5):
                    fails.append(f"/superday-prep/ @{vw}: done-next {st} {r}")
                pg.click("#day-5 [data-done]")
                pg.reload(wait_until="load")
                pg.wait_for_timeout(300)
                r = pg.evaluate("({done: window.__plan.state().done, pressed: document.querySelector('#day-5 [data-done]').getAttribute('aria-pressed'), cur: document.querySelector('.sp-day.is-cur').id, open: [...document.querySelectorAll('.sp-day.is-open')].map(e => e.id), btn: document.querySelector('[data-resume]').textContent})")
                if r != {"done": [1, 5], "pressed": "true", "cur": "day-2", "open": ["day-2"], "btn": "Go to Day 02"}:
                    fails.append(f"/superday-prep/ @{vw}: after reload {r}")
                pg.evaluate("(() => { const i = document.querySelector('[data-date]'); i.value = '2027-03-05'; i.dispatchEvent(new Event('change')); })()")
                r = pg.evaluate(f"[document.querySelector('[data-date-of=\"{plan.sd_day()}\"]').textContent, document.querySelector('[data-date-of=\"1\"]').textContent, document.querySelector('[data-date-of=\"30\"]').textContent]")
                from datetime import date as _d, timedelta as _td
                _f = lambda x: x.strftime("%a ") + str(x.day) + x.strftime(" %b")
                exp = [_f(_d(2027, 3, 5) + _td(days=n - plan.sd_day())) for n in (plan.sd_day(), 1, 30)]
                if r != exp:
                    fails.append(f"/superday-prep/ @{vw}: dates {r}")
                bad = pg.evaluate('''(() => { const D = 864e5, s = window.__plan.schedule, t0 = Date.UTC(2027, 0, 10), bad = [];
                  for (let L = 0; L <= 40; L++) { const p = s(t0, t0 + L * D), ns = Object.keys(p.at).map(Number).filter(n => n < 29), by = {};
                    ns.forEach((n, i) => { by[p.at[n]] = (by[p.at[n]] || 0) + 1; if (i && p.at[n] < p.at[ns[i - 1]]) bad.push(L + ' order'); if (L && (p.at[n] < t0 || p.at[n] >= t0 + L * D)) bad.push(L + ' range ' + n); });
                    const most = Math.max(...Object.values(by));
                    if (most > (L <= 3 ? 3 : 2) || (L >= 28 && most > 1)) bad.push(L + ' too many ' + most);
                    if (L >= 14 && p.skip.length) bad.push(L + ' skips');
                    if (ns.length + p.skip.length !== 28 || !ns.includes(28)) bad.push(L + ' count'); }
                  return bad; })()''')
                if bad:
                    fails.append(f"/superday-prep/ @{vw}: planner {bad[:6]}")
                pg.click("a.btn[data-resume]")
                pg.wait_for_timeout(900)
                pg.evaluate("document.querySelector('[data-date-clear]').click()")
                pg.goto(base + "/superday-prep/#day-12", wait_until="load")
                pg.wait_for_timeout(700)
                r = pg.evaluate("({open: document.querySelector('#day-12').classList.contains('is-open'), top: Math.round(document.querySelector('#day-12').getBoundingClientRect().top)})")
                if not r["open"] or not (0 <= r["top"] < vh * 0.5):
                    fails.append(f"/superday-prep/ @{vw}: #day-12 link {r}")
                rs = "document.querySelector('[data-reset]')"
                pg.evaluate(rs + ".click()")
                once = pg.evaluate("window.__plan.state().done.length")
                pg.evaluate(rs + ".click()")
                twice = pg.evaluate("window.__plan.state().done.length")
                if once != 2 or twice != 0:
                    fails.append(f"/superday-prep/ @{vw}: reset {once} then {twice}")
                pg.emulate_media(media="print")
                pg.evaluate("window.dispatchEvent(new Event('beforeprint'))")
                shown = pg.evaluate("[...document.querySelectorAll('.sp-day__in')].filter(e => e.getBoundingClientRect().height > 20 && getComputedStyle(e).visibility === 'visible').length")
                if shown != 30:
                    fails.append(f"/superday-prep/ @{vw}: print shows {shown} of 30 days")
                ctx.close()
            ctx = br.new_context(viewport={"width": 390, "height": 844}, java_script_enabled=False)
            pg = ctx.new_page()
            pg.goto(base + "/superday-prep/", wait_until="load")
            shown = pg.evaluate("[...document.querySelectorAll('.sp-day__in')].filter(e => e.getBoundingClientRect().height > 20).length")
            if shown != 30:
                fails.append(f"/superday-prep/ no JS: {shown} of 30 days readable")
            ctx.close()
        for k in FORMS:
            if not (DIST / "thanks" / k / "index.html").is_file():
                fails.append(f"missing /thanks/{k}/")
        # W8, W12a: the mock interview deals new questions that all have pages, every article's contents links land, thank-you pages carry the offer,
        # and a draft build is marked and closed to crawlers on every page
        if "/mock-interviews/" in todo:
            ctx = br.new_context(viewport={"width": 390, "height": 844})
            pg = ctx.new_page()
            pg.goto(base + "/mock-interviews/", wait_until="load")
            get = "[...document.querySelectorAll('.mk__q')].map(a => [a.textContent, a.getAttribute('href')])"
            before = pg.evaluate(get)
            for _ in range(5):
                pg.evaluate("document.querySelector('[data-mk-new]').click()")
                now = pg.evaluate(get)
                if len(now) != 7 or now[2] == before[2] or not all(resolves(h) for _, h in now):
                    fails.append(f"/mock-interviews/: deal {now}")
                before = now
            ctx.close()
        draft = "Disallow: /" in (DIST / "robots.txt").read_text()
        for path in todo:
            txt = (DIST / ("404.html" if path == "/404.html" else path.lstrip("/") + "index.html")).read_text()
            ids = set(re.findall(r'id="([^"]+)"', txt))
            for x in set(re.findall(r'href="#([^"]+)"', txt)):
                if x not in ids:
                    fails.append(f"{path}: #{x} goes nowhere")
            if draft != ('class="draft"' in txt) or (draft and 'content="noindex"' not in txt):
                fails.append(f"{path}: draft mark or noindex is wrong")
            m = re.search(r'og:image" content="' + re.escape(SITE) + r'([^"]+)"', txt)
            if not m or not (DIST / m.group(1).lstrip("/")).is_file():
                fails.append(f"{path}: share image missing")
            for blob in re.findall(r'<script type="application/ld\+json">(.*?)</script>', txt, re.S):
                json.loads(blob)
            if path.startswith("/thanks/") and path != "/thanks/order/" and "ty__offer" not in txt:
                fails.append(f"{path}: no offer")
        # reduced motion: nothing hidden on load, marquee still, words not split
        ctx = br.new_context(viewport={"width": 390, "height": 844}, reduced_motion="reduce")
        pg = ctx.new_page()
        for path in [x for x in ("/", "/system/", "/build-a-dcf/", "/go/dcf/", "/thanks/dcf/", "/library/", "/products/technical-interview-playbook/", "/questions/", "/questions/dcf/", "/questions/walk-me-through-a-dcf/", "/superday-prep/") if x in todo]:
            pg.goto(base + path, wait_until="load")
            pg.wait_for_timeout(300)
            r = pg.evaluate("""({hidden:[...document.querySelectorAll('[data-reveal],[data-split]')].filter(e=>getComputedStyle(e).opacity<0.99||getComputedStyle(e).visibility==='hidden').length,
              marquee:[...document.querySelectorAll('.marquee__track')].map(t=>getComputedStyle(t).animationName),
              split:document.querySelectorAll('.w').length, cursor:document.documentElement.classList.contains('has-cursor')})""")
            if r["hidden"] or any(m != "none" for m in r["marquee"]) or r["split"] or r["cursor"]:
                fails.append(f"{path} reduced motion: {r}")
        ctx.close()
        # the Stop animations button: every moving page finished and still, remembered from page to page, and it turns back on
        if "/accessibility/" in todo:
            ctx = br.new_context(viewport={"width": 390, "height": 844})
            pg = ctx.new_page()
            pg.goto(base + "/accessibility/", wait_until="load")
            pg.locator("footer [data-still]").click()
            pg.wait_for_timeout(500)
            for path in ("/", "/build-a-dcf/", "/calculators/", "/practice/", "/questions/depreciation-goes-up-by-10/"):
                pg.goto(base + path, wait_until="load")
                pg.wait_for_timeout(300)
                r = pg.evaluate("""[document.getAnimations().filter(a=>a.playState==='running').length,
                  [...document.querySelectorAll('[data-reveal],[data-split]')].filter(e=>getComputedStyle(e).opacity<.99||getComputedStyle(e).visibility==='hidden').length,
                  document.querySelectorAll('.mv-again').length]""")
                if r != [0, 0, 0]:
                    fails.append(f"{path}: animations stopped, but running, hidden, replay buttons = {r}")
            pg.locator("footer [data-still]").click()
            pg.wait_for_timeout(500)
            if pg.evaluate("document.documentElement.classList.contains('still')"):
                fails.append("animations do not turn back on")
            # the withdrawal form: a gap is named, two steps, and the draft says that nothing was sent
            pg.goto(base + "/cancel/", wait_until="load")
            pg.click("[data-withdraw] [type=submit]")
            if "name" not in pg.inner_text("[data-withdraw] form [data-e]") or pg.is_visible('[data-step="2"]'):
                fails.append("/cancel/: an empty form goes on")
            pg.fill("#wd-n", "Test Person")
            pg.fill("#wd-e", "test@example.com")
            pg.select_option("#wd-p", index=1)
            pg.click("[data-withdraw] [type=submit]")
            if pg.inner_text("[data-ok]") != "Confirm withdrawal" or "test@example.com" not in pg.inner_text('[data-step="2"] dl'):
                fails.append("/cancel/: the check step is wrong")
            if pg.locator("[data-draft]").count():
                pg.click("[data-ok]")
                if "Nothing was sent" not in pg.inner_text('[data-step="3"]'):
                    fails.append("/cancel/: the draft must say that nothing was sent")
            ctx.close()
        # moving drawings: whatever plays must end as the plain page, step by step must work by hand, and with reduced motion nothing starts hidden
        import walks
        shown = """(sel)=>[...document.querySelectorAll(sel)].filter(e=>{const s=getComputedStyle(e);return s.opacity<.99||s.visibility==='hidden'||(s.transform!=='none'&&s.transform!=='matrix(1, 0, 0, 1, 0, 0)')}).length"""
        parts = "figure.fg li,figure.fg .fg-n,figure.fg .fg-t i,figure.fg .fg-s,figure.fg b,.tw [data-s],.tw__bars i"
        for path in [x for x in todo if x == "/" or x.startswith("/questions/") and (x.strip("/").split("/")[-1] in walks.W or x.endswith(("dcf-projection-period/", "ev-of-negative-equity-company/")))]:
            for rm in ("no-preference", "reduce"):
                ctx = br.new_context(viewport={"width": 390, "height": 844}, reduced_motion=rm)
                pg = ctx.new_page()
                pg.goto(base + path, wait_until="load")
                if rm == "reduce":
                    pg.wait_for_timeout(200)
                    if pg.evaluate(shown, parts) or pg.locator(".mv-again").count():
                        fails.append(f"{path}: reduced motion still plays")
                for box in pg.locator("figure.fg,[data-seq]").all() if rm != "reduce" else []:
                    box.scroll_into_view_if_needed()
                    pg.wait_for_timeout(700)
                    box.locator(".mv-again").click()  # replay in the middle of the first run must not leave anything behind
                    pg.wait_for_timeout(200)
                if rm != "reduce":
                    pg.wait_for_timeout(6600)
                    if n := pg.evaluate(shown, parts):
                        fails.append(f"{path}: {n} parts of a drawing never arrive")
                for wk in pg.locator("[data-walk]").all():
                    w = walks.W[path.strip("/").split("/")[-1]]
                    while wk.locator("[data-back]").is_enabled():
                        wk.locator("[data-back]").click()
                    for k, (show, _, cap) in enumerate(w["steps"], 1):
                        got = wk.evaluate("e=>[e.querySelector('.wk__c .is-on').textContent,[...e.querySelectorAll('.is-now')].map(x=>x.dataset.i).sort().join(' '),e.querySelector('[data-n]').textContent]")
                        if got != [cap, " ".join(sorted(show.split())), f"{k} of {len(w['steps'])}"]:
                            fails.append(f"{path} step {k}: {got}")
                        if k < len(w["steps"]):
                            wk.locator("[data-next]").click()
                    pg.wait_for_timeout(1300)
                    if wk.locator(".wk__s li:not(.is-in)").count() or wk.locator(".wk__f").count() or wk.locator("[data-next]").is_enabled():
                        fails.append(f"{path}: the last step is not the finished picture")
                ctx.close()
        br.close()
    srv.shutdown()
    print(json.dumps({"pages": len(todo), "max_weight": max(report.values()) if report else 0, "fails": fails}, indent=1))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
