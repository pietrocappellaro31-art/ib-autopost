"""Text checks on the built guides: no em dashes, example word counts match their labels, no Pietro-as-banker claims."""
import html, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
ok = True
for slug in ("dcf", "three-statements", "why-ib"):
    s = (ROOT / "products" / slug / "source.html").read_text()
    text = html.unescape(re.sub("<[^>]+>", " ", s))
    if "—" in text: print(slug, "EM DASH"); ok = False
    for bad in ("as a banker", "I worked at", "former banker", "our bankers"):
        if re.search(r"\b" + re.escape(bad.lower()) + r"\b", text.lower()): print(slug, "banned phrase:", bad); ok = False
    if slug == "why-ib":
        ex = [html.unescape(re.sub("<[^>]+>", "", q)) for q in re.findall(r'<p class="script"[^>]*>(.*?)</p>', s, re.S)]
        labels = [int(x) for x in re.findall(r"(?:society|conversations)\. About (\d+) words", text)]
        assert len(labels) == len(ex) == 2, (labels, len(ex))
        for e, lab in zip(ex, labels):
            n = len(e.split())
            if abs(n - lab) > 5: print("word count", n, "labelled", lab); ok = False
print("TEXT OK" if ok else "TEXT FAIL")
