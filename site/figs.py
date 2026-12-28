"""Drawings for the question pages. A question's `figure` field names one of seven simple types; this turns it into HTML.
All words and numbers are real text (no picture files), so they stay sharp, can be read aloud and fit a phone.
The numbers are checked by content/questions/checks/_drawn.py."""
from html import escape as E


def fmt(v, f, sign=False):
    dec = f.get("dec", 0)
    n = f"{abs(v):,.{dec}f}"
    if dec == 2 and n.endswith(".00") and not f.get("fixed"):
        n = n[:-3]
    return ("-" if v < 0 else "+" if sign else "") + f.get("pre", "") + n + f.get("suf", "")


def pct(x):
    return f"{x * 100:.2f}".rstrip("0").rstrip(".") + "%"


def bars(f):
    top = max(r[1] for r in f["rows"])
    return '<ul class="fg-bars">' + "".join(
        f'<li><span class="fg-l">{E(n)}</span><span class="fg-t"><i class="k-{k}" style="width:{pct(max(v / top, .012))}"></i></span><b>{fmt(v, f)}</b></li>'
        for n, v, k in f["rows"]) + "</ul>"


def bridge(f):
    run, parts, lows, highs = 0, [], [0], [0]
    for i, (n, v, kind) in enumerate(f["rows"]):
        if kind == "t":
            a, z, run = 0, v, v
        else:
            a, z = run, run + v
            run = z
        parts.append((n, v, kind, min(a, z), max(a, z)))
        lows.append(min(a, z)), highs.append(max(a, z))
    lo, hi = min(lows), max(highs)
    w = hi - lo
    out = []
    for n, v, kind, a, z in parts:
        k = "k" if kind == "t" else ("r" if v < 0 else "g")
        out.append(f'<li class="{"is-t" if kind == "t" else ""}"><span class="fg-l">{E(n)}</span><span class="fg-t"><i class="k-{k}" style="left:{pct((a - lo) / w)};width:{pct(max((z - a) / w, .006))}"></i></span>'
                   f'<b>{fmt(v, f, kind != "t")}</b></li>')
    return f'<ul class="fg-bars fg-bridge" style="--z:{pct(-lo / w)}">' + "".join(out) + "</ul>"


def split(f):
    top = max(sum(s[1] for s in segs) for _, segs in f["rows"])
    out = []
    for name, segs in f["rows"]:
        tot = sum(s[1] for s in segs)
        bar = "".join(f'<i class="k-{k}" style="flex:{v} 0 0"></i>' for _, v, k in segs)
        key = "".join(f'<span><i class="k-{k}"></i>{E(n)} <b>{fmt(v, f)}</b></span>' for n, v, k in segs)
        out.append(f'<li><p class="fg-l">{E(name)}</p><span class="fg-s" style="width:{pct(tot / top)}">{bar}</span><p class="fg-k">{key}</p></li>')
    return '<ul class="fg-split">' + "".join(out) + "</ul>"


def flow(f):
    return '<ol class="fg-flow">' + "".join(f"<li><b>{E(h)}</b><span>{E(t)}</span></li>" for h, t in f["steps"]) + "</ol>"


def two(f):
    def side(x, c):
        return f'<div class="{c}"><b>{E(x[0])}</b><ul>' + "".join(f"<li>{E(t)}</li>" for t in x[1]) + "</ul></div>"
    return f'<div class="fg-two">{side(f["left"], "")}{side(f["right"], "is-r")}</div>'


def rng(f):
    lo, hi = f["lo"], f["hi"]
    p = lambda v: pct((v - lo) / (hi - lo))
    rows = "".join(f'<li><p class="fg-l">{E(n)} <b>{fmt(a, f)} to {fmt(z, f)}</b></p><span class="fg-t"><i class="k-g" style="left:{p(a)};width:{pct((z - a) / (hi - lo))}"></i>'
                   f'<em style="left:{p(f["at"])}"></em></span></li>' for n, a, z in f["rows"])
    return f'<ul class="fg-range">{rows}</ul><p class="fg-k"><span><i class="k-r"></i>{E(f.get("mark", "The offer"))} <b>{fmt(f["at"], f)}</b></span></p>'


def curve(f):
    vals = [v for _, vs, _ in f["lines"] for v in vs]
    lo, hi = min(vals) - .4, max(vals) + .4
    n = len(f["xs"])
    xy = lambda i, v: (18 + i * (324 / (n - 1)), 150 - (v - lo) / (hi - lo) * 136)
    out = []
    for name, vs, k in f["lines"]:
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (xy(i, v) for i, v in enumerate(vs)))
        dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.5"/>' for x, y in (xy(i, v) for i, v in enumerate(vs)))
        out.append(f'<g class="s-{k}"><polyline points="{pts}"/>{dots}</g>')
    svg = f'<svg class="fg-curve" viewBox="0 0 360 160" aria-hidden="true"><line x1="0" x2="360" y1="156" y2="156"/>{"".join(out)}</svg>'
    head = "".join(f'<th scope="col"><i class="k-{k}"></i>{E(name)}</th>' for name, _, k in f["lines"])
    body = "".join(f'<tr><th scope="row">{E(x)}</th>' + "".join(f"<td>{vs[i]:.1f}{f.get('suf', '')}</td>" for _, vs, _ in f["lines"]) + "</tr>" for i, x in enumerate(f["xs"]))
    ax = f'<p class="fg-ax" aria-hidden="true"><span>{E(f["xs"][0])}</span><span>{E(f["xs"][-1])}</span></p>'
    return f'{svg}{ax}<table class="fg-tab"><thead><tr><th scope="col">Length</th>{head}</tr></thead><tbody>{body}</tbody></table>'


TYPES = dict(bars=bars, bridge=bridge, split=split, flow=flow, two=two, range=rng, curve=curve)


def render(f):
    note = f'<p class="fg-n">{E(f["note"])}</p>' if f.get("note") else ""
    return f'<figure class="fg fg--{f["type"]}"><figcaption>{E(f["title"])}</figcaption>{TYPES[f["type"]](f)}{note}</figure>'
