"""
Reel, the time value of money, CUT 2 (2 Dec 2026). Pietro on cut 1 (1 Dec 23:12): "This is shit! Make it much more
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
from motion import A
from reel_film import W, H, lay, narration, follow_ask
from reell_money_forms import museum, YELLOW

SLUG = "w4-money-forms-v2"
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


def build():
    work = C.OUT / SLUG
    work.mkdir(parents=True, exist_ok=True)
    voice = narration(LINES, work, voice_name="ONYX")
    S, Wd, total, m0 = place(voice)
    R = S[REV]
    over, fx = [], []
    big = dict(size=210)

    # --- 0 the hook: the question, slammed over a fast push into the money
    t_today, t_year = at(Wd, 0, "today"), at(Wd, 0, "year?")
    c1 = S[1] - .05
    over.append(F.clip(F.photo_html(img("bills"), dim=.5), 0, c1, None, "zoom", push=(1.45, 1.12, 1)))
    over.append(F.slam("$100", at(Wd, 0, "hundred") - .02, c1, 430, 240))
    over.append(F.slam("TODAY", t_today, c1, 690, 110, spacing=".08em"))
    over.append(F.slam("or", at(Wd, 0, "or"), c1, 860, 70, weight=500, from_scale=1.2))
    over.append(F.slam("$105", at(Wd, 0, "hundred", 2) - .02, c1, 980, 240, color=YELLOW))
    over.append(F.slam("NEXT YEAR?", t_year, c1, 1240, 110, color=YELLOW, spacing=".06em"))
    fx += [("impact", at(Wd, 0, "hundred") - .02, .8), ("impact", t_today, .55), ("impact", at(Wd, 0, "hundred", 2) - .02, .8),
           ("impact", t_year, .6)]

    # --- 1 every interview (zoom-through into the gold)
    c2 = S[2] - .05
    over.append(F.clip(F.photo_html(img("gold_coin"), dim=.45), c1, c2, "zoom", "whipL"))
    over.append(F.flash(c1))
    t_int = at(Wd, 1, "interview")
    over.append(F.slam("EVERY", t_int - .25, c2, 640, 150, spacing=".06em"))
    over.append(F.slam("INTERVIEW", t_int, c2, 820, 150, spacing=".04em", color=YELLOW))
    fx += [("whoosh", c1, .9), ("impact", t_int, .7)]

    # --- 2 money keeps changing shape (whip into the gold coin)
    cut0 = S[M0] - .04
    over.append(F.clip(F.photo_html(img("card_yellow"), dim=.25), c2, cut0, "whipL", None, push=(1.2, 1.08, 1)))
    over.append(F.streaks(c2, 1))
    fx += [("whoosh", c2, .9)]

    # --- montage: one picture per word, the word on the beat, cut and impact on the same frame
    prev_out = None
    for k, (word, pic, tin) in enumerate(MONTAGE):
        a = S[M0 + k] - .04
        z = (S[M0 + k + 1] - .04) if k + 1 < len(MONTAGE) else S[TURN] - .3
        nxt = MONTAGE[k + 1][2] if k + 1 < len(MONTAGE) else "black"
        tout = {"zoom": "zoom", "whipL": "whipL", "whipR": "whipR", "flash": None, "black": "black"}[nxt]
        ph = F.photo_html(img(pic))
        if pic == "bills":                     # the hook used the bills wide: here a close, on the portrait side
            ph = f'<div style="position:absolute;inset:0;transform:scale(1.7);transform-origin:12% 78%">{ph}</div>'
        over.append(F.clip(ph, a, z, tin, tout, push=(1.22, 1.08, 1), drift=((-1) ** k * 20, -24)))
        if tin == "flash":
            over.append(F.flash(a + .02))
        if tin in ("whipL", "whipR"):
            over.append(F.streaks(a, 1 if tin == "whipL" else -1))
        over.append(F.slam(word, S[M0 + k] + .02, z, 830, 220))
        fx += [("whoosh", a, .8), ("impact", S[M0 + k] + .02, .75 if k < 5 else .95)]

    # --- the turn, through black, with a riser into the reveal
    tb = S[TURN] - .3
    over.append(A(A("But one rule", "rise", S[TURN] - tb, .5, style="display:block")
                  + A("never moved.", "rise", S[TURN] - tb + .75, .5, style="display:block"), "life", round(tb, 3), round(R - tb, 3),
                  fi=.25, fo=.05, style="position:absolute;left:60px;right:60px;top:760px;text-align:center;font-family:Sans,sans-serif;"
                                       "font-weight:600;font-size:96px;line-height:1.1;color:#fff;z-index:8"))
    fx += [("riser", R, .75)]

    # --- the reveal on the drop: navy glow, light, the rule
    end_navy = S[REV + 4] - .05
    glow = (f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse at 50% 42%,#2f5f97 0%,{NAVY} 55%,#040a12 100%)"></div>'
            '<div style="position:absolute;left:50%;top:-300px;width:1400px;height:1700px;margin-left:-700px;'
            'background:conic-gradient(from 160deg at 50% 0%,rgba(255,255,255,0) 0deg,rgba(190,220,255,.16) 10deg,rgba(255,255,255,0) 20deg,'
            'rgba(190,220,255,.12) 30deg,rgba(255,255,255,0) 40deg)"></div>')
    over.append(F.clip(glow, R - .02, end_navy, "black", "zoom", push=(1.12, 1.02, 1), drift=(0, 0)))
    over.append(F.flash(R + .01, color="255,255,255", peak=.95, d=.5))
    t_more, t_tom = at(Wd, REV, "more"), at(Wd, REV, "tomorrow.")
    e5 = S[REV + 1] - .05
    over.append(F.slam("$1 TODAY", R + .02, e5, 560, 150))
    over.append(F.slam("&gt;", t_more, e5, 780, 150, color=YELLOW))
    over.append(F.slam("$1 TOMORROW", t_tom, e5, 980, 130))
    fx += [("impact", R + .02, 1.0), ("shimmer", R + .05, .8), ("impact", t_more, .5), ("impact", t_tom, .6)]

    # --- $100 x 1.05 = $105 (a sweep of light clears the board)
    a6, e6 = S[REV + 1] - .05, S[REV + 2] - .05
    over.append(F.sweep(a6))
    t_h, t_f, t_h2 = at(Wd, REV + 1, "hundred"), at(Wd, REV + 1, "five"), at(Wd, REV + 1, "hundred", 2)
    over.append(F.slam("$100", t_h, e6, 520, 230))
    over.append(F.slam("× 1.05", t_f, e6, 790, 140, color=YELLOW))
    over.append(F.slam("$105", t_h2, e6, 1000, 230))
    fx += [("whoosh", a6, .6), ("impact", t_h, .6), ("tick", t_f, .8), ("impact", t_h2, .7)]

    # --- equal at 5%: discounting
    a7, e7 = S[REV + 2] - .05, S[REV + 3] - .05
    over.append(F.sweep(a7))
    t_same, t_disc = at(Wd, REV + 2, "same."), at(Wd, REV + 2, "discounting.")
    over.append(F.slam('$100 <span style="font-weight:400;opacity:.75">today</span>', a7 + .15, e7, 480, 120))
    over.append(F.slam('$105 <span style="font-weight:400;opacity:.75">next year</span>', a7 + .45, e7, 640, 120))
    over.append(F.slam("SAME VALUE", t_same, e7, 830, 112, color=YELLOW, spacing=".02em", from_scale=1.3))
    over.append(F.slam("DISCOUNTING", t_disc, e7, 1060, 118, spacing=".08em"))
    fx += [("whoosh", a7, .6), ("impact", t_same, .7), ("impact", t_disc, 1.0)]

    # --- where it lives: DCF, bonds, valuation (quick textures behind)
    a8, e8 = S[REV + 3] - .05, end_navy
    over.append(F.flash(a8, peak=.6))
    for k, (tok, lab) in enumerate((("DCF,", "DCF"), ("bond,", "BONDS"), ("valuation", "VALUATION"))):
        t = at(Wd, REV + 3, tok)
        over.append(F.slam(lab, t, e8, 560 + 240 * k, 150 if k < 2 else 130, color="#fff" if k != 1 else YELLOW, spacing=".04em"))
        fx += [("impact", t, .7)]

    # --- the museum close and the follow
    a9 = end_navy
    mus = museum(total - a9 + .3, follow_at=None, plaque="THE TIME VALUE OF MONEY")[0]
    over.append(F.clip(mus, a9, total + .2, "zoom", None, push=(1.05, 1.0, 1), drift=(0, -10)))
    over.append(F.flash(a9 + .02, peak=.7))
    fx += [("whoosh", a9, .8), ("shimmer", at(Wd, REV + 4, "never"), .5)]
    t_follow = at(Wd, REV + 5, "follow")
    over.append(A(follow_ask(t_follow - a9 + a9, total + .2, top=1255), "life", round(S[REV + 5] - .1, 3), 99, fi=.15, fo=.01,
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
    json.dump(dict(starts=S, total=total, m0=m0, reveal=R, music_start=DROP - R, fx=fx,
                   voice=[dict(text=m["text"], heard=m["heard"], wer=m["wer"], dur=m["dur"]) for m in voice]),
              open(work / "cues.json", "w"), indent=1)
    return html, total, work, voice, S, fx, R


def sound(work, voice, S, fx, total):
    """Voice and the choreographed effects, one clean master at -16 LUFS (the music goes on in mix_music)."""
    from master import Stems, dual
    from voice import MASTER
    st = Stems(total)
    for m, s in zip(voice, S):
        st.voice_at(m["wav"], s)
    st.add("foley", F.fx_track(fx, total)[: st.n], gain=.8)
    script = " ".join(m["text"] for m in voice)
    return dual(st, work / f"{SLUG}-silent.mp4", work, SLUG, lufs=-16.0, tp=-1.5, script=script, chain=MASTER,
                scored=False, foley_level_db=-14.0)


def mix_music(work, R):
    """The Reel's file: Chain Reaction from DROP - R so the drop lands on the reveal; the voice louder against the
    music than cut 1 (Pietro); same file for Instagram and the YouTube Short."""
    import master
    start = DROP - R
    rep = master.library_alternative(work / f"{SLUG}.mp4", TRACK, start_s=start, out=work / f"{SLUG}-youtube.mp4", lufs=-14.0,
                                     music_under_db=1.5, duck_db=7.0, credit="Music: Chain Reaction by Whvle (Pixabay)")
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
