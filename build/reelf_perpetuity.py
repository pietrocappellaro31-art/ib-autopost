"""
Reel, 1 Dec 2026 (slot B, 18:00 ET): a superday question. $2.5 million today, or $100,000 a year forever: which do
you take? The answer most people give (forever, because it never stops paying, so it must be worth more) is struck
out: if money earns 5% a year, $2.5 million invested pays $125,000 a year forever and is never touched, which is
forever too and $25,000 a year more; $100,000 a year forever is worth $100,000 / 5% = $2 million (the perpetuity
formula, cash flow / rate, the base of a terminal value). The first Reel on the new vault set (reel_film.vault,
1 Dec), and the payoff lands on her face (the 30 Nov next improvement (2)).

Narrator: voice_clone.narrator(), EMMA (Kokoro bf_emma, 0.97) from 27 Nov to 4 Dec (Pietro, 27 Nov). No subtitles.
The follow ask said in the last line and shown. Voice and effects in the clean master; the Instagram file is the
library-music mix (build/yt_short_from_reel.py, Pietro 28 Nov). Our example: a safe 5% a year for ever, the payments
at the end of each year, no tax, no inflation, not advice (said in the caption). The woman and the vault are invented.

Every number worked (checked in _check()):
    Lump sum $2,500,000 at 5%:       2,500,000 x 0.05 = $125,000 a year, the $2.5m untouched, for ever
    Against the payment:             125,000 - 100,000 = $25,000 a year more
    $100,000 a year for ever at 5%:  100,000 / 0.05 = $2,000,000 (present value of a level perpetuity, first payment
                                     in a year); the lump sum is worth $500,000 more
Close (asked, not answered): at 3%: forever is worth 100,000 / 0.03 = $3,333,333; the lump pays only 2,500,000 x 0.03 =
    $75,000 a year, so forever wins. (At 4% they tie: 100,000 / 0.04 = $2,500,000.)
Comment bonus: the tie rate, 100,000 / 2,500,000 = 4%.

Hook candidates (1 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "$2.5M today, or $100K a year forever?"                          clash 5, number 5, you 4, length 5, send 5 = 24
    2. "Forever is worth exactly $2 million."                            gives the answer in 2 s (the standard forbids)
    3. "Superday question: what is forever worth?"                       clash 4, number 1, you 2, length 5, send 4 = 16
    4. "Would you trade $100K a year for life for one cheque?"           'for life' is a different, finite question: cut
    5. "Infinity dollars or $2.5 million?"                               a false premise (forever is not infinite value)
Chosen: 1, said after "Superday question" (30 Nov's superday IPO question: 16.2 s average watch, 5 shares).

    python3 build/reelf_perpetuity.py            stills (fast look)
    python3 build/reelf_perpetuity.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, vault,
                       marker_text, film, full_frame_check, sound, follow_ask, INK, RED, TEAL, MUSTARD, GREEN, _r)

SLUG = "w3-perpetuity"
LINES = [
    "Superday question. Two point five million dollars today, or a hundred thousand dollars a year, forever. "
    "Which do you take?",
    "Most people take forever. It never stops paying, so it has to be worth more. That's wrong.",
    "Say your money earns five percent a year. Invest the two point five million at five percent.",
    "It pays you a hundred and twenty five thousand dollars every year, and the two point five million is never touched.",
    "That's forever too, and twenty five thousand dollars more, every year.",
    "So a hundred thousand a year forever is worth a hundred thousand divided by five percent. Just two million dollars.",
    "Your turn: at three percent, which one wins? Tell me in the comments, and follow for a new interview question every day.",
]
HOLDS = {5: .4}

LOOK = "modern_suit_f2"
HX = 1000
SET, ANC = vault(hero_x=HX)
MX, MY, MW, MH = ANC["screen"]
PX_ = HX - 330                    # where she stands


def _check():
    lump, pay, r = 2_500_000, 100_000, .05
    assert round(lump * r) == 125_000 and round(lump * r) - pay == 25_000
    assert round(pay / r) == 2_000_000 and lump - round(pay / r) == 500_000
    assert round(pay / .03) == 3_333_333 and round(lump * .03) == 75_000
    assert round(pay / .04) == lump and pay / lump == .04


_check()


def T(x, y, text, size, fill=INK, anchor="start", weight=700, family="Sans", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="\'{family}\',sans-serif" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" {extra}>{text}</text>')


def fade(t, d=.25):
    return C.kv(opacity=[[0, 0], [t, 0], [t + d, 1]])


def gone(t, d=.25):
    return C.kv(opacity=[[0, 1], [t, 1], [t + d, 0]])


def write(tid, x, y, text, size, color, t0, t1, anchor="start", family="Serif"):
    return marker_text(tid, x, y, text, size, color, t0, t1, anchor=anchor, family=family)


def head(text):
    return (T(MX + 34, MY + 54, text, 32, INK, extra='letter-spacing="4"')
            + f'<path d="M{MX + 34},{MY + 74} L{MX + MW - 34},{MY + 74}" stroke="{INK}" stroke-width="3"/>')


def set_layers(board, woman, thought="", table_extra=""):
    z = {k: v[0] for k, v in SET.items()}
    return [lay(z["wall"], SET["wall"][1]), lay(z["board"], SET["board"][1] + board), lay(z["floor"], SET["floor"][1]),
            lay(.8, woman["svg"]), lay(.82, thought), lay(z["table"], SET["table"][1] + table_extra)]


_N = [0]


def st(name, **o):
    return C.pose(name, **{**C.POSES.get(name, {}), **o})


def woman(pose=None):
    _N[0] += 1
    p = pose or [[0, st("relaxed", head=-2)]]
    return C.actor(f"vw{_N[0]}", LOOK, pos=[[0, PX_, 1060]], pose_keys=p, dir=1, walk=False, seed=6, scale=1.0)


def board_cam(zoom, dx=0, dy=0):
    """As deal_room's screen camera (30 Nov stills): .40 x zoom fills about 840 screen px, 40 px left of centre."""
    return cam_x(MX + MW / 2 + dx + 40, .5), cam_y(MY + MH / 2 + dy, .5), round(zoom * .40, 3)


def stack(x, n, t=None, label=None, col="#7DBF8A"):
    """A stack of n cash bundles on the table top (z .86), bottom at the table; optional label on the front."""
    s = "".join(_r(x, 905 - 26 * (k + 1), 170, 24, col, rx=3, sw=2.6) + f'<rect x="{x + 70}" y="{905 - 26 * (k + 1)}" width="30" height="24" fill="#F2E6C8" stroke="{INK}" stroke-width="2"/>'
                for k in range(n))
    if label:
        s += T(x + 85, 905 - 26 * n - 16, label, 34, INK, anchor="middle", family="Serif")
    return s if t is None else f'<g {fade(t)}>{s}</g>'


def payout(x0, t, k):
    """One $125K bundle lifted off the top of the stack and slid to her side of the table at shot second t."""
    return (f'<g {C.kv(opacity=[[0, 0], [t - .05, 0], [t, 1]], translate=[[0, 0, 0], [t, 0, 0], [t + .25, 0, -40, "out"], [t + .75, -330 + k * 16, 8 - k * 26, "inout"]])}>'
            + _r(x0, 905 - 26 * 9, 170, 24, MUSTARD, rx=3, sw=2.6) + '</g>')


def stamp_over(text, t, d, top, color=RED, size=150, rot=-8):
    from motion import A
    return A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:{size}px;color:{color};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">{text}</div>',
               "stamp", t, .35, rot=rot), "life", 0, d, style=f"position:absolute;left:0;right:150px;top:{top}px;text-align:center", fi=.01, fo=.2)


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_two = at_word(b, 0, "two", 0)
    t_today = at_word(b, 0, "today,", 0)
    t_hundred = at_word(b, 0, "hundred", 0)
    t_forever = at_word(b, 0, "forever.", 0)
    t_take = at_word(b, 0, "take?", 0)
    wm = woman([[0, st("relaxed", head=-2)], [t_today, st("point", head=-6, brow=.5)], [t_forever, st("shrug", head=4, brow=.8)],
                [t_take, st("concern", head=6)], [d, st("concern", head=8)]])
    hook_end = max(2.8, t_hundred + .4)
    sc = head("TWO OFFERS")
    sc += T(MX + 60, MY + 150, "TODAY", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h0", MX + 60, MY + 250, "$2.5M", 96, GREEN, max(t_two, hook_end), max(t_two, hook_end) + .6)
    sc += T(MX + 440, MY + 150, "EVERY YEAR", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h1", MX + 440, MY + 250, "$100K", 96, TEAL, max(t_hundred, hook_end + .2), max(t_hundred, hook_end + .2) + .6)
    sc += write("h2", MX + 440, MY + 340, "forever", 60, TEAL, max(t_forever, hook_end + .5), max(t_forever, hook_end + .5) + .6)
    sc += f'<path d="M{MX + MW / 2 - 20},{MY + 110} L{MX + MW / 2 - 20},{MY + MH - 40}" stroke="{INK}" stroke-width="3" opacity=".4"/>'
    sc += T(MX + MW / 2 - 20, MY + 410, "or", 40, INK, anchor="middle", family="Serif", extra=fade(hook_end))
    # 1 Dec stills: the white hook over the cream board did not read; the board is dark (standby) under the hook
    sc += (f'<g {gone(hook_end - .1, .4)}><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#33406A"/>' + '</g>')
    table = stack(HX - 200, 8, label="$2.5M")
    layers = set_layers(sc, wm, table_extra=table)
    cam = [[0, cam_x(PX_ + 150, .8), cam_y(800, .8), 1.15], [hook_end - .3, cam_x(PX_ + 160, .8), cam_y(790, .8), 1.1, "sine"],
           [hook_end + .5, *board_cam(.92, 0, 50), "inout"], [d, *board_cam(1.0, 0, 40), "sine"]]
    over = [hook([[("$2.5M", True), (" today,", False)], [("or ", False), ("$100K", True), (" a year,", False)], [("forever?", True)]],
                 at=0, d=hook_end, top=230, size=100)]
    fx = [("clink", .2, .45, 0, dict(glass=False)), ("hit", t_two, .3, 0, dict(pitch=196)), ("hit", t_hundred, .3, 0, dict(pitch=262)),
          ("marker", hook_end + .2, .45, 0, dict(sec=1.0)), ("hit", t_take, .35, 0, dict(pitch=330))]
    return shot(d, layers, [wm], cam, over), fx


def s1(b, d):
    t_forever = at_word(b, 1, "forever.", 1)
    t_more = at_word(b, 1, "more.", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    wm = woman([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_forever, st("cheer", head=-4)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PX_ + 40, 520
    thought = (f'<g {C.kv(opacity=[[0, 0], [t_forever - .2, 0], [t_forever + .1, 1]], translate=[[0, tx, ty + 20, 0, .42], [t_forever - .2, tx, ty + 20, 0, .42], [t_forever + .25, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-250" y="-100" width="500" height="210" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -18, "never stops", 54, TEAL, anchor="middle", family="Serif")
               + T(0, 70, "= worth more", 54, INK, anchor="middle", family="Serif", extra=fade(t_more - .3, .2))
               + f'<path d="M-200,44 L200,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    sc = ""                      # 1 Dec stills: the board's big numbers fought the bubble at this zoom
    layers = set_layers(sc, wm, thought, table_extra=stack(HX - 200, 8, label="$2.5M"))
    cam = [[0, cam_x(PX_ + 40, .8), cam_y(660, .8), 1.5], [d, cam_x(PX_ + 44, .8), cam_y(652, .8), 1.6, "sine"]]
    fx = [("paper", t_forever, .25, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [wm], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    t_five = at_word(b, 2, "five", 2)
    t_invest = at_word(b, 2, "invest", 2)
    t_five2 = at_word(b, 2, "five", 2, nth=2)
    wm = woman([[0, st("relaxed", head=-6)], [t_invest, st("reach", head=2)], [d, st("reach", head=4)]])
    sc = head("SAY MONEY EARNS")
    sc += write("a0", MX + 60, MY + 200, "5% a year", 90, INK, t_five, t_five + .7)
    sc += write("a1", MX + 60, MY + 340, "$2.5M  ×  5%", 80, GREEN, t_invest + .2, t_five2 + .5)
    # the stack is pushed toward the vault door, then pulled back: invested, still hers
    table = f'<g {C.kv(translate=[[0, 0, 0], [t_invest, 0, 0], [t_invest + .6, -80, 0, "inout"]])}>' + stack(HX - 200, 8, label="$2.5M") + '</g>'
    layers = set_layers(sc, wm, table_extra=table)
    cam = [[0, *board_cam(.9, 0, 50)], [d, *board_cam(1.1, 0, 20), "lin"]]
    fx = [("marker", t_five, .45, 0, dict(sec=.7)), ("paper", t_invest, .35, 0, dict(sec=.6, crisp=.5)), ("marker", t_invest + .2, .45, 0, dict(sec=1.0))]
    return shot(d, layers, [wm], cam, [], shake=.15), fx


def s3(b, d):
    t_pays = at_word(b, 3, "pays", 3)
    t_125 = at_word(b, 3, "twenty", 3)
    t_every = at_word(b, 3, "every", 3)
    t_never = at_word(b, 3, "never", 3)
    wm = woman([[0, st("relaxed", head=-4)], [t_every, st("hold_up", head=-6, brow=.6)], [d, st("hold_up", head=-8, brow=.6)]])
    sc = head("EVERY YEAR")
    years = [t_125, t_every + .2, t_every + .9, t_never - .2]
    for k, ty in enumerate(years[:3]):
        sc += T(MX + 60, MY + 160 + k * 80, f"Year {k + 1}", 48, INK, family="Serif", extra=fade(ty))
        sc += T(MX + 330, MY + 160 + k * 80, "+$125K", 56, GREEN, family="Serif", extra=fade(ty + .15))
    sc += T(MX + 60, MY + 400, "...", 56, INK, family="Serif", extra=fade(years[3]))
    sc += (f'<g {fade(t_never)}><rect x="{MX + 520}" y="{MY + 110}" width="240" height="300" rx="10" fill="none" stroke="{GREEN}" stroke-width="5" stroke-dasharray="12 8"/>'
           + T(MX + 640, MY + 250, "$2.5M", 64, GREEN, anchor="middle", family="Serif") + T(MX + 640, MY + 310, "untouched", 34, INK, anchor="middle") + '</g>')
    table = stack(HX - 280, 8, label="$2.5M") + "".join(payout(HX - 280, ty, k) for k, ty in enumerate(years))
    layers = set_layers(sc, wm, table_extra=table)
    cam = [[0, *board_cam(.86, 0, 120)], [d, *board_cam(1.02, 10, 70), "lin"]]
    fx = [("clink", ty + .1, .45, 0, dict(glass=False)) for ty in years] + [("marker", t_never, .4, 0, dict(sec=.6))]
    return shot(d, layers, [wm], cam, [], shake=.15), fx


def s4(b, d):
    t_forever = at_word(b, 4, "forever", 4)
    t_25 = at_word(b, 4, "twenty", 4)
    t_every = at_word(b, 4, "every", 4)
    wm = woman([[0, st("relaxed", head=-4)], [t_25, st("cheer", head=-4)], [d, st("cheer", head=-6)]])
    sc = head("SIDE BY SIDE")
    sc += T(MX + 60, MY + 170, "the $2.5M pays", 40, INK, family="Serif") + T(MX + MW - 60, MY + 170, "$125K", 64, GREEN, anchor="end", family="Serif")
    sc += T(MX + 60, MY + 260, "the offer pays", 40, INK, family="Serif") + T(MX + MW - 60, MY + 260, "$100K", 64, TEAL, anchor="end", family="Serif")
    sc += f'<path d="M{MX + 60},{MY + 290} L{MX + MW - 60},{MY + 290}" stroke="{INK}" stroke-width="3" {fade(t_forever)}/>'
    sc += write("c0", MX + MW - 60, MY + 390, "+$25K a year", 76, GREEN, t_25 - .1, t_25 + .8, anchor="end")
    sc += T(MX + 60, MY + 390, "∞", 80, TEAL, family="Serif", extra=fade(t_forever))
    layers = set_layers(sc, wm, table_extra=stack(HX - 200, 8, label="$2.5M"))
    cam = [[0, *board_cam(1.06, 0, 40)], [d, *board_cam(.9, 0, 60), "lin"]]
    fx = [("tap", t_forever, .3, 0, dict()), ("marker", t_25 - .1, .45, 0, dict(sec=.9)), ("clink", t_every + .3, .45, 0, dict(glass=False))]
    return shot(d, layers, [wm], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff on her face (the 30 Nov next improvement (2)): the camera pulls in on her as the board counts to $2M."""
    t_div = at_word(b, 5, "divided", 5)
    t_two = at_word(b, 5, "two", 5)
    t_just = at_word(b, 5, "just", 5)
    wm = woman([[0, st("relaxed", head=-6, brow=.4)], [t_div, st("point", head=-6, brow=.6)], [t_just, st("concern", head=6, brow=1)],
                [d, st("shrug", head=4, brow=.8, mouth=1)]])
    sc = head("WHAT FOREVER IS WORTH")
    sc += write("d0", MX + 150, MY + 190, "$100K ÷ 5%", 76, TEAL, t_div - .4, t_div + .6)
    sc += (f'<text x="{MX + 150}" y="{MY + 350}" font-family="\'Serif\',serif" font-weight="700" font-size="130" fill="{RED}" '
           f'data-pre="= $" data-suf="M" data-dec="0" {C.kv(count=[[0, 0], [t_two - .5, 0], [t_two + .2, 2]], opacity=[[0, 0], [t_two - .6, 0], [t_two - .4, 1]])}>= $0M</text>')
    layers = set_layers(sc, wm, table_extra=stack(HX - 200, 8, label="$2.5M"))
    # board and her face in one frame: the board's left half above her, pushing in as the number lands
    cam = [[0, cam_x(PX_ + 260, .8), cam_y(700, .8), .98], [t_two, cam_x(PX_ + 230, .8), cam_y(700, .8), 1.08, "inout"],
           [t_just + .3, cam_x(PX_ + 215, .8), cam_y(650, .8), 1.18, "inout"], [d, cam_x(PX_ + 210, .8), cam_y(646, .8), 1.24, "sine"]]
    fx = [("marker", t_div - .4, .45, 0, dict(sec=.9)), ("hit", t_two + .2, .55, 0, dict(pitch=196)), ("stamp", t_just, .35, 0)]
    return shot(d, layers, [wm], cam, []), fx


def s6(b, d):
    t_three = at_word(b, 6, "three", 6)
    t_wins = at_word(b, 6, "wins?", 6)
    wm = woman([[0, st("relaxed", head=0)], [.5, st("point", head=-6, brow=.6)], [t_wins, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("q0", MX + 60, MY + 200, "At 3% a year:", 76, INK, t_three - .3, t_three + .6)
    sc += write("q1", MX + 60, MY + 310, "$2.5M today", 64, GREEN, t_three + .5, t_three + 1.1)
    sc += write("q2", MX + 60, MY + 400, "or $100K forever?", 64, TEAL, t_wins - .4, t_wins + .4)
    layers = set_layers(sc, wm, table_extra=stack(HX - 200, 8, label="$2.5M"))
    cam = [[0, *board_cam(.8, -20, 130)], [d, *board_cam(1.0, 20, 100), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_three - .3, .5, 0, dict(sec=.9)), ("marker", t_wins - .4, .5, 0, dict(sec=.8)), ("tap", t_fol + .9, .45, .2, dict())]
    return shot(d, layers, [wm], cam, [follow_ask(t_fol, d)]), fx


def build():
    work = C.OUT / SLUG
    work.mkdir(parents=True, exist_ok=True)
    voice = narration(LINES, work)
    b = beats(voice, HOLDS)
    shots, events = [], []
    for i, fn in enumerate((s0, s1, s2, s3, s4, s5, s6)):
        s, fx = fn(b, b["durs"][i])
        shots.append(s)
        events += [(e[0], round(e[1] + b["shot_starts"][i], 3), *e[2:]) for e in fx]
    html, total = film(shots, captions(voice, b))
    json.dump(dict(beats=b, voice=[dict(text=m["text"], heard=m["heard"], wer=m["wer"], dur=m["dur"]) for m in voice]),
              open(work / "cues.json", "w"), indent=1)
    return html, total, work, voice, b, events


if __name__ == "__main__":
    html, total, work, voice, b, events = build()
    print(f"total {total:.1f} s; lines wer: {[round(m['wer'], 3) for m in voice]}")
    for m in voice:
        if m["wer"]:
            print("  heard:", m["heard"])
    mids = [round(s + d * k, 2) for s, d in zip(b["shot_starts"], b["durs"]) for k in (.15, .8)]
    if "render" not in sys.argv:
        for p in work.glob("still-*.png"):
            p.unlink()
        pngs = C.stills(html, mids, work, "still", W, H)
        print(json.dumps(full_frame_check(pngs), indent=0))
    else:
        mp4, secs = C.render(html, total, work, SLUG, W, H, fps=30, workers=4)
        rep = sound(work, SLUG, voice, b, events)
        pngs = C.stills(html, mids, work, "still", W, H)
        rep["full_frame"] = full_frame_check(pngs)
        rep["render_seconds"] = round(secs, 1)
        json.dump(rep, open(work / "report.json", "w"), indent=1, default=str)
        m = rep["masters"]["clean"]
        print({k: m.get(k) for k in ("file", "lufs", "true_peak", "clipped_samples", "dnsmos", "wer_of_master")})
        print("full frame:", all(x["ok"] for x in rep["full_frame"]))
