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
from content import FORMS, GUIDES  # noqa: E402
import dcf  # noqa: E402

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
            weight = len(txt.encode()) + css + js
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
        # reduced motion: nothing hidden on load, marquee still, words not split
        ctx = br.new_context(viewport={"width": 390, "height": 844}, reduced_motion="reduce")
        pg = ctx.new_page()
        for path in [x for x in ("/", "/system/", "/build-a-dcf/") if x in todo]:
            pg.goto(base + path, wait_until="load")
            pg.wait_for_timeout(300)
            r = pg.evaluate("""({hidden:[...document.querySelectorAll('[data-reveal],[data-split]')].filter(e=>getComputedStyle(e).opacity<0.99||getComputedStyle(e).visibility==='hidden').length,
              marquee:[...document.querySelectorAll('.marquee__track')].map(t=>getComputedStyle(t).animationName),
              split:document.querySelectorAll('.w').length, cursor:document.documentElement.classList.contains('has-cursor')})""")
            if r["hidden"] or any(m != "none" for m in r["marquee"]) or r["split"] or r["cursor"]:
                fails.append(f"{path} reduced motion: {r}")
        ctx.close()
        br.close()
    srv.shutdown()
    print(json.dumps({"pages": len(todo), "max_weight": max(report.values()) if report else 0, "fails": fails}, indent=1))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
