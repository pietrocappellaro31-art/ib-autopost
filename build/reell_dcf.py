"""
Reel, 3 Dec 2026: DCF in thirty seconds (launch-film standard, footage cut).

Pietro, 2 Dec 13:25, on the 2 Dec Reel: "make sure that tomorrow video is higher quality - today one is very bad and
skip rate is 85% higher than our usual videos - also use the third last voice we used" (HEART, confirmed).

What changes against the 2 Dec Reel, aimed at the skip rate (the first 1 to 2 seconds):
  * Frame 0 is already moving footage at full brightness with the challenge on screen (no fade, no dark plate, no
    stacked text); the voice starts at 0.05 s.
  * The hook is a challenge with a clock: "You have thirty seconds to value a company. Go." The track's drop lands on
    "Go." and a 0:30 timer starts ticking at the top until the method is said (an open loop that holds the viewer).
  * Faster cutting (a new shot about every 1.3 s), lighter grade, words that slam on the spoken word, a drawn graphic
    for the idea itself (five years of cash shrinking back to today, then stacking into one value), shorter (about 32 s).
  * Voice HEART (Kokoro af_heart, 0.9). Music: "Motivation" by Paul Yudin (Pixabay), its drop (19.93 s into the
    track) on "Go.".

Facts: a DCF values a company as the sum of its forecast cash flows, each discounted to today; a dollar tomorrow is
worth less than a dollar today. Nothing else is claimed.

    python3 build/reell_dcf.py            stills
    python3 build/reell_dcf.py render     the Reel, its clean master and the music mix
"""

import json
import pathlib
import sys

import numpy as np

import cine as C
import cinefx as F
from motion import A
from reel_film import W, H, lay, narration, follow_ask
from reell_money_forms import YELLOW

SLUG = "w5-dcf-30s"
LIB = pathlib.Path("/home/claude/piclib/clips/2026-12-02")
TRACK = "music_library/audio/paulyudin-motivation-motivation-music-573993.mp3"
DROP = 19.93
VOICE = "HEART"
CLIP = {k: LIB / f"{v}.mp4" for k, v in dict(
    robot="factory_robot_arms", conveyor="factory_conveyor", line="factory_line_parts",
    cal1="calendar_flip_pink", cal2="calendar_flip_35332817", river="river_rapids_aerial",
    hourglass="hourglass_vertical", cash="cash_hands", stamp="seals_with_wooden_handles_7345049",
    coin="spinning_gold_coin_7082895", stacks="gold_coin_stacks_5849643", skyline="nyc_skyline_twilight_32458596",
    typing="typing_laptop_close_10374892", hglass2="hourglass_close", calc="person_using_a_calculator_7688135",
    city="city_aerial_day_29941192", taxi="taxi_night_12194619").items()}

LINES = ["You have thirty seconds to value a company. Go.",
         "A company is a machine that makes cash.",
         "This year. Next year. Every year it runs.",
         "But a dollar tomorrow is worth less than a dollar today.",
         "So you shrink each year's cash back to today.",
         "That's discounting.",
         "Add it all up, and that's what the company is worth.",
         "That's a DCF. A discounted cash flow.",
         "Forecast the cash. Discount it. Add it up.",
         "Follow for one interview idea a day."]
GAP = {0: .25, 1: .12, 2: .12, 3: .15, 4: .1, 5: .2, 6: .15, 7: .2, 8: .45}


def place(voice):
    starts, t = [], .05
    for i, m in enumerate(voice):
        starts.append(t)
        t += m["dur"] + GAP.get(i, .2)
    words = []
    for m, s in zip(voice, starts):
        ws, hw = m["text"].split(), m["words"]
        if hw and len(hw) == len(ws):
            words.append([(w, s + a, s + b) for w, (_, a, b) in zip(ws, hw)])
        else:
            a0, a1 = (hw[0][1], hw[-1][2]) if hw else (.05, m["dur"] - .05)
            L = np.cumsum([0] + [len(w) + 1 for w in ws])
            words.append([(w, s + a0 + (a1 - a0) * L[i] / L[-1], s + a0 + (a1 - a0) * L[i + 1] / L[-1]) for i, w in enumerate(ws)])
    return starts, words, round(t + .6, 3)


def at(words, line, token, nth=1):
    k = 0
    for w, a, _ in words[line]:
        if w.strip(".,?!'").lower() == token.strip(".,?!'").lower():
            k += 1
            if k == nth:
                return a
    raise KeyError((line, token))


def build():
    work = C.OUT / SLUG
    work.mkdir(parents=True, exist_ok=True)
    voice = narration(LINES, work, voice_name=VOICE)
    S, Wd, total = place(voice)
    over, fx = [], []

    def foot(key, t0, t1, start=0.0, speed=1.0, xfrac=.5, dim=0.12, tag=""):
        rel = f"seq/{key}{tag}"
        n = F.prep_clip(CLIP[key], work / rel, start, (t1 - t0) + .8, speed, xfrac)
        return F.video_html(rel, t0, n, dim=dim, filt="contrast(1.12) saturate(1.12) brightness(1.04)")

    def shot(key, t0, t1, tin=None, tout=None, start=0.0, speed=1.0, xfrac=.5, dim=.12, push=(1.14, 1.05, 1), drift=(0, -20)):
        over.append(F.clip(foot(key, t0, t1, start, speed, xfrac, dim), t0, t1, tin, tout, push=push, drift=drift))

    end = lambda i: S[i + 1] - .04 if i + 1 < len(S) else total + .2

    # --- 0 the challenge: robot arms already moving in frame 0, the question on screen, the drop and the clock on "Go."
    t_go = at(Wd, 0, "Go")
    shot("robot", -.05, t_go - .02, None, "zoom", start=1.0, speed=1.0, dim=.1, push=(1.06, 1.03, 1))
    over.append(F.slam("30 SECONDS", 0.0, t_go - .02, 560, 150, color=YELLOW, from_scale=1.0))
    over.append(F.slam("VALUE A COMPANY", at(Wd, 0, "value"), t_go - .02, 760, 88, spacing="0"))
    over.append(F.slam("GO.", t_go, end(0), 760, 260, color=YELLOW))
    shot("conveyor", t_go - .02, end(0), "zoom", None, start=2.0, speed=1.2, dim=.25)
    over.append(F.flash(t_go, peak=.9))
    fx += [("thud", at(Wd, 0, "value"), .35, dict(f=100.0)), ("boom", t_go, .9), ("shimmer", t_go + .05, .5)]

    # the clock: 0:30 from "Go." down, one second at a time, at the top; it stops when the method has been said
    t_stop = at(Wd, 8, "up.") + .3
    clock_css = ("position:absolute;left:0;right:0;top:250px;text-align:center;font-family:'Sans',sans-serif;font-weight:700;"
                 "font-size:84px;letter-spacing:.02em;color:#fff;text-shadow:0 4px 24px rgba(0,0,0,.7);z-index:8")
    k = 0
    while True:
        a = t_go + k
        if a >= t_stop:
            break
        b = min(t_go + k + 1, t_stop)
        sec = 30 - k
        col = "#FF5A4F" if sec <= 10 else "#fff"
        over.append(A(f'<span style="color:{col}">0:{sec:02d}</span>', "life", round(a, 3), round(b - a, 3), fi=.001, fo=.001, style=clock_css))
        if k:
            fx.append(("tick", a, .12))
        k += 1
    left = 30 - k + 1
    over.append(A(f'<span style="color:{YELLOW}">0:{left:02d} &#10003;</span>', "life", round(t_stop, 3), round(total - t_stop + .3, 3),
                  fi=.05, fo=.01, style=clock_css))

    # --- 1 a machine that makes cash
    t_cash = at(Wd, 1, "cash.")
    shot("line", S[1] - .04, end(1), "whipL", "whipL", start=1.0, dim=.15)
    over.append(F.streaks(S[1] - .04, 1))
    over.append(F.slam("A CASH MACHINE", t_cash, end(1), 1060, 118, spacing=".01em"))
    fx += [("air", S[1] - .04, .5), ("counter", t_cash, .6)]

    # --- 2 this year, next year, every year
    t_n, t_e = at(Wd, 2, "Next") - .04, at(Wd, 2, "Every") - .04
    shot("cal1", S[2] - .04, t_n, "whipL", None, start=.5, speed=1.4, dim=.1)
    shot("cal2", t_n, t_e, "flash", None, start=.5, speed=1.4, dim=.1)
    shot("river", t_e, end(2), "zoom", "black", start=1.0, dim=.15, push=(1.25, 1.1, 1))
    over.append(F.slam("YEAR 1", S[2] + .05, t_n, 820, 190))
    over.append(F.slam("YEAR 2", t_n + .04, t_e, 820, 190))
    over.append(F.slam("YEAR 3, 4, 5 …", t_e + .04, end(2), 820, 140, color=YELLOW))
    over.append(F.flash(t_n, peak=.6))
    fx += [("thud", S[2] + .05, .4, dict(f=110.0)), ("thud", t_n + .04, .4, dict(f=131.0)), ("swell", t_e, .35, dict(d=.6)), ("thud", t_e + .04, .45, dict(f=147.0))]

    # --- 3 a dollar tomorrow < a dollar today
    e3 = end(3)
    shot("hourglass", S[3] - .04, e3, "black", None, start=8.0, speed=.8, dim=.35, push=(1.08, 1.12, 1), drift=(0, 0))
    over.append(F.slam("$1 TOMORROW", at(Wd, 3, "tomorrow"), e3, 560, 140))
    over.append(F.slam("&lt;", at(Wd, 3, "less"), e3, 760, 150, color=YELLOW))
    over.append(F.slam("$1 TODAY", at(Wd, 3, "today."), e3, 930, 140))
    fx += [("glass", S[3] + .05, .45), ("thud", at(Wd, 3, "less"), .35, dict(f=90.0))]

    # --- 4 shrink each year's cash back to today: five equal bars, the later ones shrink more
    a4, e4 = S[4] - .04, end(6)
    shot("cash", a4, end(5) - .04, "flash", None, start=2.0, dim=.6)
    over.append(F.flash(a4, peak=.5))
    bars = []
    t_sh = at(Wd, 4, "shrink")
    t_add = at(Wd, 6, "Add")
    t_worth = at(Wd, 6, "worth.")
    for i in range(5):
        x = 150 + i * 165
        f = 1 / (1.1 ** (i + 1))                  # an illustrative 10% rate, not stated as a figure
        h0 = 420
        lab = (f'<div style="position:absolute;left:0;right:0;top:{h0 + 14}px;text-align:center;font-family:Sans,sans-serif;'
               f'font-size:34px;font-weight:600;color:#fff">Y{i + 1}</div>')
        bar = (f'<div style="position:absolute;left:0;top:0;width:120px;height:{h0}px;border-radius:10px;'
               f'background:linear-gradient(180deg,{YELLOW},#E0A800)"></div>')
        # grow in, shrink to f, then fly into the stack on "Add"
        tx = 450 - x
        keys = [[a4 + .1 + i * .07, 0, 60, .0001, 0], [a4 + .3 + i * .07, 0, 0, 1, 1], [t_sh + i * .12, 0, 0, 1, 1],
                [t_sh + .5 + i * .12, 0, h0 * (1 - f) / 2, f, 1], [t_add, 0, h0 * (1 - f) / 2, f, 1],
                [t_add + .45, tx, h0 * (1 - f) / 2 - 160, f * .9, 0]]
        bars.append(A(A(bar, "kf", 0, 99, kf=F.kf_attr(keys), style=f"position:absolute;left:0;top:0;width:120px;height:{h0}px;transform-origin:50% 100%")
                      + A(lab, "life", round(a4, 3), round(t_add - a4, 3), fi=.2, fo=.2),
                      "life", round(a4, 3), round(t_add + .6 - a4, 3), fi=.01, fo=.01,
                      style=f"position:absolute;left:{x}px;top:780px;width:120px;height:{h0 + 60}px;z-index:7"))
        fx.append(("thud", t_sh + .5 + i * .12, .22, dict(f=180.0 - i * 15)))
    over += bars
    over.append(F.slam('<span style="font-size:.6em;font-weight:600">back to</span> TODAY', t_sh + .2, end(4), 520, 120))

    # --- 5 that's discounting (a stamp)
    t_disc = at(Wd, 5, "discounting.")
    shot("stamp", S[5] - .04, end(5), "zoom", "flash", start=1.5, dim=.25)
    over.append(F.slam("DISCOUNTING", t_disc, end(5), 1250, 120, color=YELLOW, spacing=".04em"))
    fx += [("air", S[5] - .04, .4), ("stamp", t_disc, .75, dict(f=100.0))]

    # --- 6 add it all up: the bars fly into one stack, the value
    shot("coin", S[6] - .04, end(6), "flash", "zoom", start=.5, dim=.45)
    over.append(F.flash(S[6] - .04, peak=.6))
    stack = (f'<div style="position:absolute;left:390px;top:620px;width:300px;height:640px;border-radius:14px;'
             f'background:linear-gradient(180deg,{YELLOW},#E0A800);box-shadow:0 0 80px rgba(255,212,0,.45)"></div>')
    kf = F.kf_attr([[t_add + .2, 0, 320, .0001, 0], [t_add + .6, 0, 0, 1, 1], [end(6), 0, 0, 1.03, 1]])
    over.append(A(A(stack, "kf", 0, 99, kf=kf, style="position:absolute;inset:0;transform-origin:50% 100%"), "life", round(t_add + .2, 3),
                  round(end(6) - t_add - .2, 3), fi=.01, fo=.1, style="position:absolute;inset:0;z-index:7"))
    over.append(F.slam("= VALUE", t_worth, end(6), 420, 150, color="#fff"))
    fx += [("riffle", t_add + .3, .6), ("ding", t_worth, .5)]

    # --- 7 that's a DCF
    t_dcf = at(Wd, 7, "DCF.")
    shot("skyline", S[7] - .04, end(7), "zoom", "whipL", start=1.0, dim=.3, push=(1.2, 1.08, 1))
    over.append(F.slam("DCF", t_dcf, end(7), 700, 300, color=YELLOW, spacing=".04em"))
    over.append(F.slam("discounted cash flow", at(Wd, 7, "discounted"), end(7), 1010, 70, weight=500, from_scale=1.2))
    fx += [("boom", t_dcf, .6), ("shimmer", t_dcf + .05, .4)]

    # --- 8 the method in three cuts
    t_d, t_a = at(Wd, 8, "Discount") - .04, at(Wd, 8, "Add") - .04
    shot("typing", S[8] - .04, t_d, "whipL", None, start=1.0, dim=.25)
    over.append(F.streaks(S[8] - .04, 1))
    shot("hglass2", t_d, t_a, "flash", None, start=2.0, dim=.3)
    shot("calc", t_a, end(8), "flash", "zoom", start=1.0, dim=.3)
    steps = [("1 FORECAST", S[8] + .02), ("2 DISCOUNT", t_d + .04), ("3 ADD IT UP", t_a + .04)]
    for k2, (lab, t) in enumerate(steps):
        over.append(F.slam(lab, t, end(8), 600 + 170 * k2, 110, color=YELLOW if k2 == 2 else "#fff", spacing=".02em", from_scale=1.3))
        fx.append(("stamp", t, .5, dict(f=(150.0, 130.0, 110.0)[k2])))
    fx += [("air", S[8] - .04, .4), ("ding", t_stop, .5, dict(f=2637.0))]

    # --- 9 follow
    shot("city", S[9] - .04, total + .2, "zoom", None, start=1.0, dim=.25, push=(1.12, 1.04, 1))
    over.append(A(follow_ask(at(Wd, 9, "Follow"), total + .2, top=1255), "life", round(S[9] - .1, 3), 99, fi=.15, fo=.01,
                  style="position:absolute;inset:0;z-index:8"))
    fx += [("air", S[9] - .04, .4)]
    over.append(F.grain_and_vignette())

    css = (f"<style>.cap span.line{{background:none!important;font-family:'Sans',sans-serif;font-weight:600;color:#fff;"
           f"font-size:44px!important;text-shadow:0 0 4px #000,0 2px 12px rgba(0,0,0,.95)}}.cap .w{{opacity:1!important}}</style>")
    shot_ = dict(dur=total, layers=[lay(1.0, '<rect x="-3000" y="-2000" width="9000" height="6000" fill="#000"/>')], actors=[], cam=None,
                 over=[css] + over, dof=0, focus=None, grade="none", tin=("cut", 0), shake=0, vig=0)
    lines = [(" ".join(w for w, _, _ in wd), wd[0][1], wd[-1][2] + .12, wd) for wd in Wd]
    caps = C.captions(lines, W, H, size=44, bottom=400, maxw=920)
    html, _ = C.film_html([shot_], W, H, caps=caps, mark=True)
    html = html.replace("</body>", F.SEQ_JS + "</body>") if "</body>" in html else html + F.SEQ_JS
    json.dump(dict(starts=S, total=total, go=t_go, music_start=DROP - t_go, fx=fx,
                   voice=[dict(text=m["text"], heard=m["heard"], wer=m["wer"], dur=m["dur"]) for m in voice]),
              open(work / "cues.json", "w"), indent=1)
    return html, total, work, voice, S, fx, t_go


def sound(work, voice, S, fx, total):
    from master import Stems, dual
    from voice import MASTER
    st = Stems(total)
    for m, s in zip(voice, S):
        st.voice_at(m["wav"], s)
    st.add("foley", F.fx_track2(fx, total)[: st.n], gain=.8)
    return dual(st, work / f"{SLUG}-silent.mp4", work, SLUG, lufs=-16.0, tp=-1.5, script=" ".join(m["text"] for m in voice),
                chain=MASTER, scored=False, foley_level_db=-16.0)


def mix_music(work, t_go):
    import master
    start = DROP - t_go
    rep = master.library_alternative(work / f"{SLUG}.mp4", TRACK, start_s=start, out=work / f"{SLUG}-youtube.mp4", lufs=-14.0,
                                     music_under_db=0.5, duck_db=6.0, credit="Music: Motivation by Paul Yudin (Pixabay)")
    rep["music_start_s"] = round(start, 3)
    json.dump(rep, open(work / f"{SLUG}-youtube.json", "w"), indent=1)
    return rep


if __name__ == "__main__":
    html, total, work, voice, S, fx, t_go = build()
    print(f"total {total:.1f} s; Go at {t_go:.2f}; wer {[round(m['wer'], 2) for m in voice]}")
    if "render" not in sys.argv:
        ts = [0.0, .5, 1.2, t_go + .1, t_go + .6] + [s + .4 for s in S[1:]] + [S[4] + 1.6, S[6] + 1.5, S[8] + 1.8, total - .5]
        print(C.stills(html, sorted(round(t, 2) for t in ts), work, "still", W, H)[:1])
    else:
        C.render(html, total, work, SLUG, W, H, fps=30, workers=4)
        rep = sound(work, voice, S, fx, total)
        import shutil
        shutil.copy(work / f"{SLUG}-clean.mp4", work / f"{SLUG}.mp4")
        m = rep["masters"]["clean"]
        print({k: m.get(k) for k in ("lufs", "true_peak", "clipped_samples", "wer_of_master")})
        r = mix_music(work, t_go)
        print({k: r.get(k) for k in ("voice_over_music_db", "wer_music_vs_clean", "lufs", "true_peak")})
