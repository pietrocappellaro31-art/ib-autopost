"""
Reel, the time value of money, CUT 3: CUT 2 with Pietro's filmed clips (1 Dec 23:22, Pexels) in every beat.

CUT 2 (2 Dec 2026). Pietro on cut 1 (1 Dec 23:12): "This is shit! Make it much more
cinematic and much better transitions. Also the voice of the guy should be a little bit louder. Also, the transitions
must align with the sounds effect! ... Build an improved amazing one with an amazing hook."

What changed against cut 1 (build/reell_money_forms.py):
  * Hook: the interview question itself in the first second, slammed on screen over a fast push into the money
    ("$100 TODAY / $105 NEXT YEAR?"), with impacts; the answer comes back at the end of the explanation (equal at 5%).
  * One continuous timeline (build/cinefx.py): pictures overlap through choreographed transitions (zoom-through, whip
    pans with streaks, light flashes, light sweeps, a dip through black), speed-ramped push-ins, grain and vignette.
  * Sound on the picture: every cut has a whoosh whose peak is on the cut frame, every big word an impact on its first
    frame, a riser into the turn, a shimmer and a hit on the reveal.
  * Music on the picture: "Chain Reaction" (Whvle) runs at 128 BPM (phrases every 15.00 s; measured onsets 30.02,
    45.02, 90.02, 105.02 s). The six montage words are said one per two beats on that grid, so cut, word, impact and beat
    land together, and the track starts so its drop (105.02 s) lands on the reveal.
  * Voice louder against the music (Pietro): the music sits lower under speech than in cut 1.

Numbers: $100 at 5% for a year: 100 x 1.05 = 105; so at 5%, $105 next year is worth 105 / 1.05 = $100 today: the two
offers are equal. Nothing else is claimed as a figure. Voice ONYX (am_onyx, 0.92). Pictures: Pietro's 1 Dec batch.

    python3 build/reell_money_forms_v2.py           stills
    python3 build/reell_money_forms_v2.py render    the Reel, its clean master and the music mix
"""

import base64
import json
import pathlib
import sys

import numpy as np

import cine as C
import cinefx as F

UP = pathlib.Path("/mnt/user-data/uploads")
# Pietro's Pexels clips (1 Dec 23:22): file, what it shows
CLIPS = {
    "cash_count": "f0d914a3-14717147_2160_3840_25fps.mp4",      # hands counting dollar bills
    "nyc_timelapse": "884e1f8f-12867976_1080_1920_30fps.mp4",   # Empire State, day into night
    "portrait": "7955144-uhd_4096_2160_25fps.mp4",              # a young woman, serious, to camera
    "bill_counter": "a2543e40-6266434-uhd_2160_3840_25fps.mp4", # a note counter riffling stacks
    "cash_hands": "05571101-14825523_1080_1920_25fps.mp4",      # counting notes on a table
    "phone_tap": "0df6d864-5794444-uhd_2160_3840_25fps.mp4",    # paying by phone at a terminal
    "hourglass_v": "0f0596af-13293234_1080_1920_30fps.mp4",     # hourglass, sand falling
    "nyc_night": "15118494_2160_3840_30fps.mp4",                # Midtown at night
    "hourglass_plant": "4e056cbf-7944930-uhd_4096_2160_25fps.mp4",  # hourglass beside a growing plant
    "ticker": "b4987e56-16320068_2160_3840_30fps.mp4",          # market numbers scrolling
    "nyc_aerial": "200ad2c6-7068565-uhd_2160_3840_24fps.mp4",   # aerial, city at night
    "hourglass_h": "2a0f44ca-14469231_3840_2160_25fps.mp4",     # hourglass neck, close
}
from motion import A
from reel_film import W, H, lay, narration, follow_ask
from reell_money_forms import museum, YELLOW

SLUG = "w4-money-forms-v3"
PIC = pathlib.Path(__file__).parent / "pictures" / "2026-12-02"
NAVY = "#0B1B2E"
BEAT = 60 / 128
DROP = 105.02                     # the track's drop, seconds into the file
TRACK = "music_library/audio/whvle-chain-reaction-cinematic-amp-inspiring-205.mp3"
MONTAGE = [("Shells", "shells", "flash"), ("Gold", "gold_hoard", "whipR"), ("Paper", "bills", "zoom"),
           ("Cheques", "cheque", "whipL"), ("Plastic", "card_green", "flash"), ("Phones", "phone_pay", "zoom")]
LINES = (["A hundred dollars today, or a hundred and five next year?",
          "Every finance interview hides this question.",
          "Money keeps changing shape."]
         + [("Checks" if w == "Cheques" else w) + "." for w, _, _ in MONTAGE]   # spoken "checks" (same sound); "Cheques" on screen
         + ["But one rule never moved.",
            "A dollar today is worth more than a dollar tomorrow.",
            "Invest a hundred at five percent, and next year you hold a hundred and five.",
            "So at five percent, the two offers are worth exactly the same. That's discounting.",
            "It's the engine inside every DCF, every bond, every valuation you'll be asked to build.",
            "Money will keep changing shape. This rule never will.",
            "Follow for one interview idea a day."])
M0 = 3                                    # first montage line
TURN, REV = M0 + len(MONTAGE), M0 + len(MONTAGE) + 1


def img(name):
    return "data:image/jpeg;base64," + base64.b64encode((PIC / f"{name}.jpg").read_bytes()).decode()


def place(voice):
    """Line start times: the hook and intro in sequence, the montage words on the beat grid (one every two beats), the
    turn after them, and the reveal on the next grid beat (the drop lands there)."""
    starts = [0.0] * len(voice)
    t = .25
    for i in range(M0):
        starts[i] = t
        t += voice[i]["dur"] + .22
    m0 = t + .1
    for k in range(len(MONTAGE)):
        starts[M0 + k] = m0 + 2 * k * BEAT
    t = starts[M0 + len(MONTAGE) - 1] + voice[M0 + len(MONTAGE) - 1]["dur"] + .45
    starts[TURN] = t
    t += voice[TURN]["dur"] + .45
    n = int(np.ceil((t - m0) / BEAT))
    starts[REV] = m0 + n * BEAT
    t = starts[REV] + voice[REV]["dur"] + .35
    for i in range(REV + 1, len(voice)):
        starts[i] = t
        t += voice[i]["dur"] + (.45 if i in (REV + 2, REV + 3) else .3)
    total = t + .5
    words = []
    for m, s in zip(voice, starts):
        ws = m["text"].split()
        hw = m["words"]
        if hw and len(hw) == len(ws):
            words.append([(w, s + a, s + b) for w, (_, a, b) in zip(ws, hw)])
        else:
            a0, a1 = (hw[0][1], hw[-1][2]) if hw else (.05, m["dur"] - .05)
            L = np.cumsum([0] + [len(w) + 1 for w in ws])
            words.append([(w, s + a0 + (a1 - a0) * L[i] / L[-1], s + a0 + (a1 - a0) * L[i + 1] / L[-1]) for i, w in enumerate(ws)])
    return starts, words, round(total, 3), m0


def at(words, line, token, nth=1):
    k = 0
    for w, a, _ in words[line]:
        if w.strip(".,?!'").lower() == token.strip(".,?!'").lower():
            k += 1
            if k == nth:
                return a
    raise KeyError((line, token))


# 2 Dec (Pietro): no repeated whoosh; each montage object makes its own sound, on the word
OBJECT_SOUND = {"Shells": lambda t: ("clack", t, .7), "Gold": lambda t: ("coin", t, .6), "Paper": lambda t: ("riffle", t, .7),
                "Cheques": lambda t: ("scratch", t, .7), "Plastic": lambda t: ("swipe", t + .03, .6), "Phones": lambda t: ("beep", t + .05, .5)}


def build():
    work = C.OUT / SLUG
    work.mkdir(parents=True, exist_ok=True)
    voice = narration(LINES, work, voice_name="ONYX")
    S, Wd, total, m0 = place(voice)
    R = S[REV]
    over, fx = [], []

    def footage(key, t0, t1, start, speed=1.0, xfrac=.5, dim=0.0, tag=""):
        rel = f"seq/{key}{tag}"
        n = F.prep_clip(UP / CLIPS[key], work / rel, start, (t1 - t0) + .8, speed, xfrac)
        return F.video_html(rel, t0, n, dim=dim)

    # --- 0 the hook: $100 TODAY over cash being counted, then a cut on "or" to the city going from day to night
    t_or = at(Wd, 0, "or") - .04
    c1 = S[1] - .05
    over.append(F.clip(footage("cash_count", 0, t_or, 1.0, .85, dim=.35), 0, t_or, None, "whipL", push=(1.3, 1.1, 1)))
    over.append(F.clip(footage("nyc_timelapse", t_or, c1, 1.0, 6.0, dim=.3, tag="-6x"), t_or, c1, "whipL", "zoom", push=(1.15, 1.05, 1), drift=(0, 0)))
    over.append(F.streaks(t_or, 1))
    over.append(F.slam("$100", at(Wd, 0, "hundred") - .02, c1, 430, 240))
    over.append(F.slam("TODAY", at(Wd, 0, "today"), c1, 690, 110, spacing=".08em"))
    over.append(F.slam("or", at(Wd, 0, "or"), c1, 860, 70, weight=500, from_scale=1.2))
    over.append(F.slam("$105", at(Wd, 0, "hundred", 2) - .02, c1, 980, 240, color=YELLOW))
    over.append(F.slam("NEXT YEAR?", at(Wd, 0, "year"), c1, 1240, 110, color=YELLOW, spacing=".06em"))
    fx += [("riffle", at(Wd, 0, "hundred") - .02, .8), ("thud", at(Wd, 0, "today"), .45, dict(f=98.0)), ("swell", t_or, .6),
           ("ding", at(Wd, 0, "hundred", 2) - .02, .55), ("boom", at(Wd, 0, "hundred", 2) - .02, .45)]

    # --- 1 every finance interview: Wall Street in steam, then the candidate on "interview"
    t_int = at(Wd, 1, "interview") - .04
    c2 = S[2] - .05
    over.append(F.clip(F.photo_html(img("wallst_steam"), dim=.3), c1, t_int, "zoom", None, push=(1.12, 1.05, 1), drift=(-20, -10)))
    over.append(F.flash(c1))
    over.append(F.clip(footage("portrait", t_int, c2, 6.0, .9, xfrac=.5, dim=.2), t_int, c2, "flash", "whipL", push=(1.08, 1.02, 1), drift=(0, -10)))
    over.append(F.flash(t_int + .02, peak=.8))
    over.append(F.slam("EVERY", at(Wd, 1, "every"), c2, 1080, 150, spacing=".06em"))
    over.append(F.slam("INTERVIEW", t_int + .04, c2, 1250, 150, spacing=".04em", color=YELLOW))
    fx += [("air", c1, .7), ("stamp", t_int + .04, .6, dict(f=120.0))]

    # --- 2 money keeps changing shape: a note counter riffling the stacks
    cut0 = S[M0] - .04
    over.append(F.clip(footage("bill_counter", c2, cut0, 2.0, .8, dim=.2), c2, cut0, "whipL", None, push=(1.2, 1.06, 1)))
    over.append(F.streaks(c2, 1))
    over.append(F.slam("CHANGING SHAPE", at(Wd, 2, "shape."), cut0, 880, 96, spacing=".06em"))
    fx += [("counter", c2 + .02, .55)]

    # --- montage: one picture or clip per word, the word on the beat, cut and impact on the same frame
    shots = {"Paper": ("cash_hands", 4.0, 1.0), "Phones": ("phone_tap", 2.5, .9)}
    for k, (word, pic, tin) in enumerate(MONTAGE):
        a = S[M0 + k] - .04
        z = (S[M0 + k + 1] - .04) if k + 1 < len(MONTAGE) else S[TURN] - .3
        nxt = MONTAGE[k + 1][2] if k + 1 < len(MONTAGE) else "black"
        tout = {"zoom": "zoom", "whipL": "whipL", "whipR": "whipR", "flash": None, "black": "black"}[nxt]
        ph = footage(shots[word][0], a, z, shots[word][1], shots[word][2]) if word in shots else F.photo_html(img(pic))
        over.append(F.clip(ph, a, z, tin, tout, push=(1.22, 1.08, 1), drift=((-1) ** k * 20, -24)))
        if tin == "flash":
            over.append(F.flash(a + .02))
        if tin in ("whipL", "whipR"):
            over.append(F.streaks(a, 1 if tin == "whipL" else -1))
        over.append(F.slam(word, S[M0 + k] + .02, z, 830, 220))
        fx += [OBJECT_SOUND[word](S[M0 + k] - .06)]

    # --- the turn: the sand keeps falling, through black, a riser into the reveal
    tb = S[TURN] - .3
    over.append(F.clip(footage("hourglass_v", tb, R, 10.0, .7, dim=.45), tb, R - .02, "black", "zoom", push=(1.06, 1.12, 1), drift=(0, 0)))
    over.append(A(A("But one rule", "rise", S[TURN] - tb, .5, style="display:block")
                  + A("never moved.", "rise", S[TURN] - tb + .75, .5, style="display:block"), "life", round(tb, 3), round(R - tb, 3),
                  fi=.25, fo=.05, style="position:absolute;left:60px;right:60px;top:760px;text-align:center;font-family:Sans,sans-serif;"
                                       "font-weight:600;font-size:96px;line-height:1.1;color:#fff;text-shadow:0 4px 30px rgba(0,0,0,.8);z-index:8"))
    fx += [("riser", R, .6)]

    # --- the reveal on the drop: the city at night, a flash of light, the rule
    navy = f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 42%,rgba(47,95,151,.25) 0%,rgba(11,27,46,.55) 60%,rgba(4,10,18,.85) 100%)"></div>'
    e5 = S[REV + 1] - .05
    over.append(F.clip(footage("nyc_night", R, e5, 1.0, .8, dim=.2) + navy, R - .02, e5, "black", None, push=(1.25, 1.08, 1), drift=(0, -20)))
    over.append(F.flash(R + .01, color="255,255,255", peak=.95, d=.5))
    over.append(F.slam("$1 TODAY", R + .02, e5, 560, 150))
    over.append(F.slam("&gt;", at(Wd, REV, "more"), e5, 780, 150, color=YELLOW))
    over.append(F.slam("$1 TOMORROW", at(Wd, REV, "tomorrow."), e5, 980, 130))
    fx += [("boom", R + .02, .9), ("shimmer", R + .05, .7), ("thud", at(Wd, REV, "tomorrow."), .3, dict(f=82.0))]

    # --- $100 x 1.05 = $105: time beside something growing (a light sweep on the cut)
    a6, e6 = S[REV + 1] - .05, S[REV + 2] - .05
    over.append(F.clip(footage("hourglass_plant", a6, e6, 1.0, 1.0, xfrac=.16, dim=.4, tag="-l"), a6, e6, None, "whipR", push=(1.15, 1.06, 1), drift=(10, -10)))
    over.append(F.sweep(a6))
    t_h, t_f, t_h2 = at(Wd, REV + 1, "hundred"), at(Wd, REV + 1, "five"), at(Wd, REV + 1, "hundred", 2)
    over.append(F.slam("$100", t_h, e6, 520, 230))
    over.append(F.slam("× 1.05", t_f, e6, 790, 140, color=YELLOW))
    over.append(F.slam("$105", t_h2, e6, 1000, 230))
    fx += [("glass", a6 + .02, .55), ("thud", t_h, .35, dict(f=104.0)), ("ding", t_h2, .55, dict(f=2349.0))]

    # --- equal at 5%: discounting (Wall Street in the snow)
    a7, e7 = S[REV + 2] - .05, S[REV + 3] - .05
    over.append(F.clip(F.photo_html(img("wallst_snow"), dim=.5), a7, e7, "whipR", None, push=(1.1, 1.04, 1), drift=(0, -30)))
    over.append(F.streaks(a7, -1))
    t_same, t_disc = at(Wd, REV + 2, "same."), at(Wd, REV + 2, "discounting.")
    over.append(F.slam('$100 <span style="font-weight:400;opacity:.8">today</span>', a7 + .15, e7, 480, 120))
    over.append(F.slam('$105 <span style="font-weight:400;opacity:.8">next year</span>', a7 + .45, e7, 640, 120))
    over.append(F.slam("SAME VALUE", t_same, e7, 830, 112, color=YELLOW, spacing=".02em", from_scale=1.3))
    over.append(F.slam("DISCOUNTING", t_disc, e7, 1060, 118, spacing=".08em"))
    fx += [("air", a7, .6, dict(d=.7)), ("thud", t_same, .4, dict(f=92.0)), ("stamp", t_disc, .75, dict(f=100.0)), ("boom", t_disc, .35)]

    # --- where it lives: a cut on every word (market numbers, the street sign, the city from above)
    a8, end_navy = S[REV + 3] - .05, S[REV + 4] - .05
    toks = (("DCF,", "DCF"), ("bond,", "BONDS"), ("valuation", "VALUATION"))
    ts = [at(Wd, REV + 3, tok) for tok, _ in toks]
    bounds = [a8, ts[1] - .04, ts[2] - .04, end_navy]
    plates = [footage("ticker", bounds[0], bounds[1], 3.0, 1.0, dim=.6),
              F.photo_html(img("wallst_sign"), dim=.45),
              footage("nyc_aerial", bounds[2], bounds[3], 2.0, 1.0, dim=.4)]
    ins = ["flash", "zoom", "whipL"]
    for k, ((_, lab), t) in enumerate(zip(toks, ts)):
        over.append(F.clip(plates[k], bounds[k], bounds[k + 1], ins[k], ["zoom", "whipL", "zoom"][k],
                           push=(1.2, 1.07, 1), drift=((-1) ** k * 16, -16)))
        over.append(F.slam(lab, t, end_navy, 560 + 240 * k, 150 if k < 2 else 130, color="#fff" if k != 1 else YELLOW, spacing=".04em"))
        fx += [("stamp", t, .6, dict(f=(150.0, 125.0, 105.0)[k]))]
    over.append(F.flash(a8, peak=.6))
    over.append(F.streaks(bounds[2], 1))

    # --- the museum close and the follow
    a9 = end_navy
    t_this = at(Wd, REV + 4, "This") - .04
    mus = museum(t_this - a9 + .6, follow_at=None, plaque="THE TIME VALUE OF MONEY")[0]
    over.append(F.clip(mus, a9, t_this, "zoom", "zoom", push=(1.05, 1.0, 1), drift=(0, -10)))
    over.append(F.flash(a9 + .02, peak=.7))
    # "This rule never will": the sand, close, and the rule written over it
    over.append(F.clip(footage("hourglass_h", t_this, total + .2, 1.0, .8, dim=.45), t_this, total + .2, "zoom", None,
                       push=(1.25, 1.1, 1), drift=(0, -20)))
    over.append(F.flash(t_this + .02, peak=.8))
    t_nev = at(Wd, REV + 4, "never")
    over.append(F.slam("PV = FV ÷ (1 + r)", t_nev, total + .2, 820, 92, weight=700, spacing="0",
                       extra="font-family:'Serif',serif"))
    fx += [("air", a9, .55, dict(d=.8)), ("swell", t_this, .45, dict(d=1.1)), ("boom", t_nev, .6), ("glass", t_nev + .03, .5, dict(f=2637.0))]
    over.append(A(follow_ask(at(Wd, REV + 5, "follow"), total + .2, top=1255), "life", round(S[REV + 5] - .1, 3), 99, fi=.15, fo=.01,
                  style="position:absolute;inset:0;z-index:8"))
    over.append(F.grain_and_vignette())

    css = (f"<style>.cap span.line{{background:none!important;font-family:'Sans',sans-serif;font-weight:500;color:{YELLOW};"
           f"font-size:40px!important;text-shadow:0 0 3px #000,0 2px 10px rgba(0,0,0,.9)}}.cap .w{{opacity:1!important}}</style>")
    shot = dict(dur=total, layers=[lay(1.0, '<rect x="-3000" y="-2000" width="9000" height="6000" fill="#000"/>')], actors=[], cam=None,
                over=[css] + over, dof=0, focus=None, grade="none", tin=("cut", 0), shake=0, vig=0)
    lines = []
    for i, wd in enumerate(Wd):
        if M0 <= i < M0 + len(MONTAGE):
            continue                                  # the montage words are on screen already, huge
        lines.append((" ".join(w for w, _, _ in wd), wd[0][1], wd[-1][2] + .15, wd))
    caps = C.captions(lines, W, H, size=40, bottom=400, maxw=900)
    html, _ = C.film_html([shot], W, H, caps=caps, mark=True)
    html = html.replace("</body>", F.SEQ_JS + "</body>") if "</body>" in html else html + F.SEQ_JS
    json.dump(dict(starts=S, total=total, m0=m0, reveal=R, music_start=DROP - R, fx=fx, clips=CLIPS,
                   voice=[dict(text=m["text"], heard=m["heard"], wer=m["wer"], dur=m["dur"]) for m in voice]),
              open(work / "cues.json", "w"), indent=1)
    return html, total, work, voice, S, fx, R


def sound(work, voice, S, fx, total):
    """Voice and the choreographed effects, one clean master at -16 LUFS (the music goes on in mix_music)."""
    from master import Stems, dual
    from voice import MASTER
    st = Stems(total)
    for i, (m, s) in enumerate(zip(voice, S)):
        # the montage words lead the beat by 80 ms, so the consonant comes before the track's kick and the stressed
        # vowel lands on the cut (a recogniser heard "Phones" as "bones" when the kick sat on the "ph")
        st.voice_at(m["wav"], s - (.08 if M0 <= i < M0 + len(MONTAGE) else 0))
    st.add("foley", F.fx_track2(fx, total)[: st.n], gain=.8)
    script = " ".join(m["text"] for m in voice)
    return dual(st, work / f"{SLUG}-silent.mp4", work, SLUG, lufs=-16.0, tp=-1.5, script=script, chain=MASTER,
                scored=False, foley_level_db=-16.0)


def mix_music(work, R):
    """The Reel's file: Chain Reaction from DROP - R so the drop lands on the reveal; the voice louder against the
    music than cut 1 (Pietro); same file for Instagram and the YouTube Short."""
    import master
    start = DROP - R
    rep = master.library_alternative(work / f"{SLUG}.mp4", TRACK, start_s=start, out=work / f"{SLUG}-youtube.mp4", lufs=-14.0,
                                     music_under_db=0.5, duck_db=6.0, credit="Music: Chain Reaction by Whvle (Pixabay)")
    rep["music_start_s"] = round(start, 3)
    json.dump(rep, open(work / f"{SLUG}-youtube.json", "w"), indent=1)
    return rep


if __name__ == "__main__":
    html, total, work, voice, S, fx, R = build()
    print(f"total {total:.1f} s; reveal at {R:.2f} s; music starts at {DROP - R:.2f} s; wer {[round(m['wer'], 2) for m in voice]}")
    if "render" not in sys.argv:
        ts = [.6, 1.6, 3.2, 4.6] + [S[M0 + k] + .25 for k in range(len(MONTAGE))] + [S[TURN] + .6, R + .4, S[REV + 1] + 2.5,
                                                                                    S[REV + 2] + 3.2, S[REV + 3] + 3, S[REV + 4] + 1.5, total - .6]
        ts += [S[M0 + 1] - .06, S[M0 + 2] - .04, S[1] - .03]     # mid-transition frames
        print(C.stills(html, sorted(round(t, 2) for t in ts), work, "still", W, H)[:1])
    else:
        mp4, secs = C.render(html, total, work, SLUG, W, H, fps=30, workers=4)
        rep = sound(work, voice, S, fx, total)
        import shutil
        shutil.copy(work / f"{SLUG}-clean.mp4", work / f"{SLUG}.mp4")
        m = rep["masters"]["clean"]
        print({k: m.get(k) for k in ("lufs", "true_peak", "clipped_samples", "dnsmos", "wer_of_master")})
        print(mix_music(work, R))
