"""Break fee (20 Dec 2026): Adobe paid Figma $1B for a deal that never happened (a reverse termination fee).

No real images (Pietro, 20 Dec): every frame is our 3D table (bar.html), our paper card or our type.
Concept, five angles (the creative-distance test now covers story and moral, not only the look):
  1 "paid $1B for a company it never bought" -> what a reverse termination fee is and why the seller asks for it (CHOSEN)
  2 the fee in the accounts: an operating expense, not tax-deductible (Adobe 10-Q) -> kept for the caption question
  3 half cash, half stock: what changes for the seller
  4 who carries regulatory risk in a deal
  5 the fee as a share of the price (1 of 20 blocks)
Share motivation: a viewer sends it to a friend with an M&A superday because it answers "what's a reverse break fee and
why would a buyer agree to it?" with one real number.
Visual world: a high-key negotiation table (warm taupe felt) split by a brass line, buyer near, seller far; the deal is
20 blocks of $1B to scale (10 ivory cash, 10 slate stock). Signature moment: 19 blocks sink into the table and the one
cash block slides over the brass line. Differs from the last register rows: no dark world, no glass, no phone, no
chart, no stock footage; the opening is a moving object under a question, not a red number top-left.
Subject recognition test: with words removed, a deal of 20 units collapsing while one unit still crosses to the other
side reads as "a deal that failed but still cost the buyer"; the $1B faces and buyer/seller markings anchor it.

    python3 build/studio/breakfee.py breakfee [--to s] [--stills '{"n": t}'] [--tag x]
"""
import argparse, json, re, subprocess, sys, time

import cv2

import cut as C
from cut import text, fit, ease_out, ease_io, prog, W, H, FPS, INK

F = C.F
BRASS, BRASS_INK, SLATE, MUTED = (196, 148, 62), (138, 98, 30), (44, 56, 80), (92, 86, 78)
LIGHT = "light"


def w(tl, key, word, n=0, end=False):
    return C.w(tl, key, word, n, end)


def has(tl, key, word):
    return any(x["n"] == word for x in tl["words"][key])


def edl(tl, short):
    L, total = tl["lines"], tl["total"]
    s = []
    s.append(dict(kind="hook", t0=0, t1=L["L2"]["a"] - .05))
    s.append(dict(kind="deal", t0=L["L2"]["a"] - .05, t1=L["L3"]["a"] - .05))
    s.append(dict(kind="clause", t0=L["L3"]["a"] - .05, t1=L["L4"]["a"] - .05))
    dl = w(tl, "L4", "deal")
    if dl - .2 - L["L4"]["a"] > 1.0:
        s.append(dict(kind="wait", t0=L["L4"]["a"] - .05, t1=dl - .2))
    else:
        s[-1]["t1"] = dl - .2
    paid = w(tl, "L4", "paid")
    b1 = max(L["L5"]["a"] + .2, paid + 1.9)
    s.append(dict(kind="break", t0=dl - .2, t1=b1, fee=paid - .25 - (dl - .2), sink=.15))
    s.append(dict(kind="payoff", t0=b1, t1=total))
    return s


def render(key, t_to=None, stills=None, tag=""):
    film = F.FILMS[key]
    short = key.endswith("short")
    work = C.BUILD / "out" / film["slug"]
    work.mkdir(parents=True, exist_ok=True)
    voice, starts, tl = F.timeline(film, work)
    json.dump(tl, open(work / "timeline.json", "w"), indent=1)
    shots = edl(tl, short)
    page = F.Page(film, tl)
    p3 = C.Page3D(page)
    L = tl["lines"]
    events = [(.2, "slide", .7)]
    for sh in shots:
        if sh["kind"] == "deal":
            events += [(sh["t0"] + .35, "settle", .6)]
        if sh["kind"] == "clause":
            events += [(sh["t0"] + .1, "type", .5)]
        if sh["kind"] == "break":
            events += [(sh["t0"] + .1, "dissolve", .6), (sh["t0"] + sh["fee"], "slide", .9), (sh["t0"] + sh["fee"] + 1.3, "clink", .6)]
        if sh["kind"] == "payoff":
            events += [(sh["t0"] + .1, "light", .4)]

    def labels(f, a=1.0):
        x0, y0, x1, y1 = page.p.evaluate("window.LINE")
        yat = lambda x: y0 + (y1 - y0) * (x - x0) / (x1 - x0)
        y = yat(250)
        if 200 < y < 1560:
            text(f, "SELLER \u00b7 FIGMA", "headline", 34, MUTED, 92, y - 60, a, tracking=6, shadow=LIGHT)
            text(f, "BUYER \u00b7 ADOBE", "headline", 34, MUTED, 92, y + 22, a, tracking=6, shadow=LIGHT)

    def caption(f, t):
        for c in tl["captions"]:
            if c["a"] - .04 <= t <= c["b"] + .12:
                a = ease_out(prog(t, c["a"] - .04, .12)) * (1 - prog(t, c["b"], .12))
                lines, cur = [], ""
                for word in c["text"].split():
                    tt = (cur + " " + word).strip()
                    if len(tt) > 30 and cur:
                        lines.append(cur); cur = word
                    else:
                        cur = tt
                lines.append(cur)
                y0 = 1700 - (len(lines) - 1) * 58
                wmax = max(C.E.font("headline", 46).getlength(l) for l in lines)
                x0_, x1_ = int(540 - wmax / 2 - 28), int(540 + wmax / 2 + 28)
                y0_, y1_ = int(y0 - 14), int(y0 + 58 * len(lines) + 8)
                roi = f[y0_:y1_, x0_:x1_]
                plate = roi.copy(); plate[:] = (226, 234, 240)
                cv2.addWeighted(plate, .82 * a, roi, 1 - .82 * a, 0, roi)
                for i, l in enumerate(lines):
                    text(f, l, "headline", 46, INK, 540, y0 + i * 58, a, anchor="c")

    def head(f, s, size, color, y, a, role="display", x=88):
        size = fit(s, role, size, 900)
        text(f, s, role, size, color, x, y + 18 * (1 - a), a, shadow=LIGHT)

    def xf(t, a, b, d=.22):                      # visible from a to b, with short fades
        return ease_out(prog(t, a - .05, d)) * (1 - prog(t, b - .05, d))

    def frame_at(t):
        sh = next((x for x in shots if x["t0"] <= t < x["t1"]), shots[-1])
        tl_, k, d = t - sh["t0"], sh["kind"], sh["t1"] - sh["t0"]
        if k == "hook":
            f = p3.frame(tl_, "hook", dur=d); labels(f, ease_out(prog(tl_, 1.6, .4)))
            text(f, "Adobe paid $1 billion", "display", fit("Adobe paid $1 billion", "display", 112, 900), INK, 88, 230, 1, shadow=LIGHT)
            text(f, "for a company it never bought.", "emphasis", 66, INK, 92, 372, 1, shadow=LIGHT)
            a = ease_out(prog(t, w(tl, "L1", "why") - .05, .25))
            text(f, "Why?", "display", 170, BRASS_INK, 84, 480 + 20 * (1 - a), a, shadow=LIGHT)
        elif k == "deal":
            f = p3.frame(tl_, "deal", dur=d); labels(f)
            text(f, "15 SEP 2022" if not short else "THE DEAL", "headline", 36, MUTED, 92, 228, 1, tracking=8)
            head(f, "Adobe agrees to buy Figma", 76, INK, 276, ease_out(prog(tl_, .05, .3)))
            tw = w(tl, "L2", "about") + .2
            a = ease_out(prog(t, tw - .05, .3))
            text(f, "about", "headline", 40, MUTED, 92, 388, a)
            text(f, "$20 billion", "display", 150, INK, 84, 426 + 20 * (1 - a), a, shadow=LIGHT)
            a = ease_out(prog(t, tw + .7, .3))
            if a > 0:
                y = 640
                cv2.rectangle(f, (92, y + 10), (136, y + 54), (218, 232, 239), -1); cv2.rectangle(f, (92, y + 10), (136, y + 54), (60, 70, 80), 2)
                text(f, "cash", "headline", 50, INK, 150, y, a)
                cv2.rectangle(f, (300, y + 10), (344, y + 54), (80, 56, 44), -1)
                text(f, "stock", "headline", 50, INK, 358, y, a)
                text(f, "each block: $1 billion", "headline", 44, INK, 92, y + 80, a, shadow=LIGHT)
        elif k == "clause":
            one = w(tl, "L3", "one") if has(tl, "L3", "one") else L["L3"]["b"] - 1.2
            iff = w(tl, "L3", "if") if has(tl, "L3", "if") else L["L3"]["a"]
            f = p3.frame(tl_, "clause", dur=d, lift=one - sh["t0"]); labels(f)
            text(f, "THE MERGER AGREEMENT, SEP 2022", "headline", 34, MUTED, 92, 226, 1, tracking=6)
            a = xf(t, sh["t0"], iff) if not short else 0                # beat 1: the term
            head(f, "A reverse termination fee", 84, INK, 280, a)
            text(f, "reverse = the BUYER pays", "emphasis", 64, BRASS_INK, 92, 400, a, shadow=LIGHT)
            a = xf(t, iff if not short else sh["t0"], one)              # beat 2: the condition
            text(f, "If antitrust approvals fail,", "emphasis", 72, INK, 92, 290, a, shadow=LIGHT)
            text(f, "the buyer pays the seller.", "emphasis", 72, INK, 92, 388, a, shadow=LIGHT)
            a = ease_out(prog(t, one - .05, .3))                         # beat 3: the clause, exact words
            sw = ease_out(prog(t, one + .1, .5))
            if sw > 0:
                roi = f[366:470, 84:int(84 + 900 * sw)]
                hl = roi.copy(); hl[:] = (120, 214, 240); cv2.addWeighted(hl, .85 * a, roi, 1 - .85 * a, 0, roi)
            text(f, "\u201ca reverse termination fee", "display", 72, INK, 92, 284, a, shadow=LIGHT)
            text(f, "of $1 billion in cash\u201d", "display", 88, INK, 92, 368, a)
            text(f, "Adobe, Form 8-K, 15 Sep 2022", "headline", 36, INK, 92, 490, a, shadow=LIGHT)
        elif k == "wait":
            f = p3.frame(tl_, "wait", dur=d); labels(f)
            m0, m1 = 2022 * 12 + 8, 2023 * 12 + 11                             # Sep 2022 .. Dec 2023
            mm = int(round(m0 + (m1 - m0) * ease_io(prog(tl_, .3, max(.5, d - .6)))))
            mon = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"][mm % 12]
            head(f, "Europe and the UK push back", 72, (150, 40, 20), 230, ease_out(prog(tl_, .05, .3)))
            text(f, f"{mon} {mm // 12}", "display", 150, INK, 84, 330, 1, shadow=LIGHT)
            n = mm - m0
            text(f, f"{n} month" + ("s" if n != 1 else "") + " waiting", "emphasis", 60, SLATE, 92, 508, 1 if n else 0, shadow=LIGHT)
            a = ease_out(prog(tl_, .5, .3))
            text(f, "\u201cno clear path\u201d to approval (18 Dec 2023)", "headline", 40, INK, 92, 598, a, shadow=LIGHT)
        elif k == "break":
            f = p3.frame(tl_, "break", dur=d, fee=sh["fee"], sink=sh["sink"]); labels(f)
            a1 = xf(tl_, .1, sh["fee"] + .2)
            head(f, "The deal dies.", 120, INK, 270, a1)
            a2 = ease_out(prog(tl_, sh["fee"] + .7, .3))
            text(f, "$1 billion", "display", 190, BRASS_INK, 84, 250 + 20 * (1 - a2), a2, shadow=LIGHT)
            text(f, "paid to Figma, in cash", "emphasis", 64, INK, 92, 460, a2, shadow=LIGHT)
            text(f, "\u201cwe paid Figma a termination fee of $1 billion\u201d", "regular", 34, INK, 92, 560, a2, shadow=LIGHT)
            text(f, "Adobe, Form 10-Q, quarter to 31 May 2024", "regular", 34, INK, 92, 606, a2, shadow=LIGHT)
        else:
            f = p3.frame(tl_, "payoff", dur=max(2.0, d)); labels(f)
            ins = w(tl, "L5", "buyer") if has(tl, "L5", "buyer") else L["L5"]["a"] + 1
            e1, e2 = ease_out(prog(t, L["L5"]["a"] - .1, .3)), ease_out(prog(t, ins - .1, .3))
            text(f, "Reverse break fee:", "headline", 56, MUTED, 92, 240, e1, shadow=LIGHT)
            for i, (ln, col) in enumerate((("the buyer insures", BRASS_INK), ("the seller against", INK), ("regulators.", INK))):
                text(f, ln, "display", fit("the seller against", "display", 104, 880), col, 84, 316 + i * 116, e2, shadow=LIGHT)
            ha = ease_out(prog(t, L["L6"]["a"], .3))
            text(f, "@investmentbankinginterviews", "headline", 36, INK, 92, 690, ha, tracking=2, shadow=LIGHT)
        caption(f, t)
        return f

    try:
        if stills:
            for name, t in stills.items():
                cv2.imwrite(str(work / f"cut_{name}.jpg"), frame_at(t), [cv2.IMWRITE_JPEG_QUALITY, 92])
            return dict(total=tl["total"], shots=[(s["kind"], round(s["t0"], 2), round(s["t1"], 2)) for s in shots])
        t1 = min(t_to or tl["total"], tl["total"])
        vid = work / f"video{tag}.mp4"
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                                "-i", "-", "-c:v", "libx264", "-preset", "medium", "-b:v", "12M", "-maxrate", "14M", "-bufsize", "24M",
                                "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", str(vid)],
                               stdin=subprocess.PIPE)
        clock = time.time()
        n = int(round(t1 * FPS))
        for i in range(n):
            enc.stdin.write(frame_at(i / FPS).tobytes())
            if i % 150 == 0:
                print(f"frame {i}/{n} {time.time() - clock:.0f}s", flush=True)
        enc.stdin.close(); enc.wait()
    finally:
        page.close()
    if t_to:
        return dict(video=str(vid))
    music = dict(film["music"])
    libj = json.load(open(C.BUILD / "music_library" / "library.json"))
    tr = next(x for x in libj["tracks"] if x["id"] == music["id"])
    music["file"] = str(C.BUILD / "music_library" / "audio" / tr["file"])
    six = L["L5"]["a"]
    audio = F.mix(work, voice, starts, events, tl["total"], music, (six - .45, six - .05))
    final = work / f"{film['slug']}{tag}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid), "-i", str(audio), "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-shortest", str(final)], check=True)
    res = F.check(final, work, film, tl)
    credit = re.search(r'"(Music: [^"]+)"', tr.get("note", ""))
    res["music"] = dict(ok=True, detail=credit.group(1) if credit else tr["title"])
    json.dump(res, open(work / f"checks{tag}.json", "w"), indent=1)
    return dict(final=str(final), total=tl["total"], checks={k: (v["ok"], v["detail"][:160]) for k, v in res.items()})


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("film")
    ap.add_argument("--to", type=float)
    ap.add_argument("--stills")
    ap.add_argument("--tag", default="")
    a = ap.parse_args()
    print(json.dumps(render(a.film, a.to, json.loads(a.stills) if a.stills else None, a.tag), indent=1, default=str))
