"""
Reel, 1 Dec 2026 (slot A, 12:30 ET): a merger question. A deal creates $20 million of value, and the buyer's shares
still fall. Why? The answer most people give (if the deal makes money, the buyer's stock goes up) is struck out: the
target is worth $100 million on the market; to win it the buyer pays $130 million; the $30 million premium goes to the
target's shareholders; the buyer gets the $20 million of value (synergies) but paid $30 million for it, so its own
shareholders are down $10 million. Value to the buyer = synergies - premium. On the trading floor set
(reel_film.trading_floor, 28 Nov), the buyer's stock on her monitor; a cut to her face at the payoff (the 30 Nov next
improvement (2): the person stays in the story).

Narrator: voice_clone.narrator(), EMMA (Kokoro bf_emma, 0.97) from 27 Nov to 4 Dec (Pietro, 27 Nov). No subtitles.
The follow ask said in the last line and shown. Voice and effects in the clean master; the Instagram file is the
library-music mix (build/yt_short_from_reel.py, Pietro 28 Nov). Both companies, the banker and every amount are
invented (an example, not advice, no real deal); fees and taxes are left out and the market is assumed to price the
deal exactly as described (said in the caption).

Every number worked (checked in _check()):
    Target's market value before the bid:   $100,000,000
    Price paid:                             $130,000,000
    Premium:                                130 - 100 = $30,000,000 (30% over the market value), to the target's owners
    Value the deal creates (synergies):     $20,000,000
    Buyer's shareholders:                   +20 - 30 = -$10,000,000
    Target's shareholders:                  +$30,000,000; together +30 - 10 = +$20,000,000 = the value created
Close (asked, not answered): value created $45m: 45 - 30 = +$15m for the buyer.
Comment bonus: the most the buyer can pay without losing: 100 + 20 = $120m (premium = synergies).

Hook candidates (1 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "Deal creates $20M. Buyer's shares fall. Why?"                  clash 5, number 5, you 2, length 5, send 4 = 21
    2. "They paid $130M for a $100M company. Good deal?"               clash 3, number 5, you 2, length 4, send 3 = 17
    3. "The deal made money. The buyer lost $10M."                     gives the answer in 2 s (the standard forbids)
    4. "Merger question: why do buyers' shares drop?"                   clash 3, number 1, you 2, length 5, send 3 = 14
    5. "Your company buys a rival. The deal works. Your stock falls."   clash 4, number 1, you 5, length 3, send 3 = 16
Chosen: 1. The 30 Nov reading: the deal-world IPO question (16.2 s average watch, 5 shares) beat the shopping puzzle
(stalled at 120); a dollar amount in the first spoken words.

    python3 build/reelf_deal_premium.py            stills (fast look)
    python3 build/reelf_deal_premium.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, trading_floor,
                       marker_text, film, full_frame_check, sound, follow_ask, INK, RED, TEAL, MUSTARD, GREEN, _r)

SLUG = "w3-deal-premium"
LINES = [
    "A deal creates twenty million dollars of value, and the buyer's shares still fall. Why?",
    "Most people say that can't happen. If the deal makes money, the buyer's stock goes up. That's wrong.",
    "The target is worth a hundred million dollars on the market. To win it, the buyer pays a hundred and thirty million.",
    "The extra thirty million is the premium, and it goes straight to the target's shareholders.",
    "The buyer gets the twenty million of value, but it paid thirty million to get it.",
    "So the buyer's shareholders are down ten million dollars. The deal made money, just not for them.",
    "Your turn: if the deal created forty five million, what would the buyer make? Tell me in the comments, "
    "and follow for a new interview question every day.",
]
HOLDS = {5: .4}

LOOK = "modern_suit_f"
HX = 800


def _check():
    mkt, price, syn = 100, 130, 20
    prem = price - mkt
    assert prem == 30 and prem / mkt == .3
    assert syn - prem == -10 and prem + (syn - prem) == syn
    assert 45 - prem == 15 and mkt + syn == 120


_check()
FLOOR, ANC = trading_floor(hero_x=HX)
SX, SY, SW, SH = ANC["screen"]
PX = 2.3                          # screen px per $1M: $130M = 299 px
BX0 = SX + 30


def floor_layers(screen_svg, banker, thought="", extra=""):
    z = {k: v[0] for k, v in FLOOR.items()}
    layers = [lay(z["wall"], FLOOR["wall"][1]), lay(z["row"], FLOOR["row"][1]), lay(z["floor"], FLOOR["floor"][1]),
              lay(z["chair"], FLOOR["chair"][1]), lay(.8, banker["svg"]), lay(.82, thought),
              lay(z["desk"], FLOOR["desk"][1] + screen_svg)]
    if extra:
        layers.append(lay(1.2, extra))
    return layers


_N = [0]


def seat(name, **o):
    return C.pose("seated", **{**C.POSES.get(name, {}), **o})


def banker(pose=None):
    """A new id per shot (the runtime animates the first element with an id)."""
    _N[0] += 1
    p = pose or [[0, seat("relaxed", head=-4)]]
    return C.actor(f"mb{_N[0]}", LOOK, pos=[[0, HX, 1060]], pose_keys=p, dir=1, walk=False, seed=5, scale=1.0)


def T(x, y, text, size, fill=INK, anchor="start", weight=700, family="Sans", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="\'{family}\',sans-serif" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" {extra}>{text}</text>')


def fade(t, d=.25):
    return C.kv(opacity=[[0, 0], [t, 0], [t + d, 1]])


def gone(t, d=.25):
    return C.kv(opacity=[[0, 1], [t, 1], [t + d, 0]])


def header(text):
    return T(SX + 22, SY + 40, text, 24, INK, weight=700, extra='letter-spacing="3"') + \
        f'<path d="M{SX + 22},{SY + 56} L{SX + SW - 22},{SY + 56}" stroke="{INK}" stroke-width="2.4"/>'


def hbar(v0, v1, y, fill, h=54, extra=""):
    """A horizontal bar on the monitor from $v0M to $v1M."""
    return _r(BX0 + v0 * PX, y, (v1 - v0) * PX, h, fill, rx=4, sw=3, extra=extra)


def grow(t, inner, d=.5):
    return f'<g {C.kv(clip=[[0, 0, 100, 0, 0], [t, 0, 100, 0, 0], [t + d, 0, 0, 0, 0, "out"]])}>{inner}</g>'


def stock_chart(t_fall, t_q=None):
    """The buyer's share price: flat through the morning, then down on the announcement; a ? at the end."""
    x0, x1, x2 = SX + 30, SX + 210, SX + SW - 40
    y0 = SY + 150
    s = header("BUYER  |  SHARES")
    s += f'<path d="M{x0},{SY + SH - 40} L{SX + SW - 26},{SY + SH - 40}" stroke="{INK}" stroke-width="3"/>'
    pts = [(x0, y0 + 6), (x0 + 50, y0 - 4), (x0 + 100, y0 + 8), (x0 + 150, y0), (x1, y0 + 4)]
    s += f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
    s += (f'<path d="M{x1},{y0 + 4} L{x1 + 40},{y0 + 60} L{x1 + 80},{y0 + 50} L{x2},{y0 + 140}" fill="none" stroke="{RED}" stroke-width="8" '
          f'stroke-linejoin="round" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_fall, 0], [t_fall + .7, 1, "inout"]])}/>')
    s += (f'<g {fade(t_fall - .3)}><path d="M{x1},{SY + 74} L{x1},{SY + SH - 40}" stroke="{MUSTARD}" stroke-width="3" stroke-dasharray="7 6"/>'
          + T(x1 - 8, SY + 96, "DEAL", 22, INK, anchor="end", extra='letter-spacing="2"') + '</g>')
    if t_q is not None:
        s += (f'<g {C.kv(opacity=[[0, 0], [t_q, 0], [t_q + .2, 1]], translate=[[0, 0, 12], [t_q, 0, 12], [t_q + .35, 0, 0, "out"]])}>'
              f'<circle cx="{x2}" cy="{y0 + 140}" r="30" fill="{MUSTARD}" stroke="{INK}" stroke-width="3"/>'
              + T(x2, y0 + 154, "?", 40, INK, anchor="middle", family="Serif") + '</g>')
    return s


def cam_screen(zoom, dx=0, dy=0):
    return cam_x(SX + SW / 2 + dx, .86), cam_y(SY + SH / 2 + dy, .86), zoom


def stamp(text, t, d, top, color=RED, size=150):
    from motion import A
    return A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:{size}px;color:{color};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">{text}</div>',
               "stamp", t, .35, rot=-8), "life", 0, d, style=f"position:absolute;left:0;right:150px;top:{top}px;text-align:center", fi=.01, fo=.2)


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_val = at_word(b, 0, "value,", 0)
    t_fall = at_word(b, 0, "fall.", 0)
    t_why = at_word(b, 0, "why?", 0)
    bk = banker([[0, seat("relaxed", head=-2)], [t_val, seat("relaxed", head=-6, brow=.6)], [t_fall, seat("concern", head=4, lean=10)],
                 [d, seat("concern", head=6, lean=10)]])
    layers = floor_layers(stock_chart(t_fall - .1, t_why), bk)
    cam = [[0, cam_x(HX + 225, .8), cam_y(690, .8), .9], [t_fall, *cam_screen(1.4, -60, 30), "inout"], [d, *cam_screen(1.5, -50, 20), "sine"]]
    over = [hook([[("Deal creates ", False), ("$20M.", True)], [("Buyer's shares ", False), ("fall.", True)], [("Why?", True)]],
                 at=0, d=max(2.8, t_fall + .3), top=230, size=84)]
    fx = [("tap", .15, .3, 0, dict()), ("clink", t_val - .2, .45, 0, dict(glass=False)), ("hit", t_fall + .2, .4, 0, dict(pitch=131)),
          ("hit", t_why, .3, 0, dict(pitch=330))]
    return shot(d, layers, [bk], cam, over), fx


def s1(b, d):
    t_cant = at_word(b, 1, "can't", 1)
    t_up = at_word(b, 1, "up.", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    bk = banker([[0, seat("relaxed", head=0, mouth=1, brow=.5)], [t_cant, seat("shrug", mouth=1, brow=.8)],
                 [t_wrong, seat("concern")], [d, seat("concern", head=8)]])
    tx, ty = HX - 60, 450
    thought = (f'<g {C.kv(opacity=[[0, 0], [t_cant - .1, 0], [t_cant + .2, 1]], translate=[[0, tx, ty + 20, 0, .42], [t_cant - .1, tx, ty + 20, 0, .42], [t_cant + .35, tx, ty, 0, .55, "out"]])}>'
               f'<circle cx="-40" cy="190" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="150" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-210" y="-100" width="420" height="220" rx="96" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -24, "deal makes money", 38, INK, anchor="middle", family="Serif")
               + T(0, 66, "= shares up", 60, GREEN, anchor="middle", family="Serif", extra=fade(t_up - .3, .2))
               + f'<path d="M-170,46 L170,4" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = floor_layers(stock_chart(-5), bk, thought)
    cam = [[0, cam_x(HX + 10, .8), cam_y(640, .8), 1.6], [d, cam_x(HX + 15, .8), cam_y(632, .8), 1.7, "sine"]]
    fx = [("paper", t_cant, .25, -.3, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [bk], cam, [stamp("WRONG", t_wrong, d, 1000)]), fx


def s2(b, d):
    t_target = at_word(b, 2, "target", 2)
    t_100 = at_word(b, 2, "hundred", 2)
    t_win = at_word(b, 2, "win", 2)
    t_130 = at_word(b, 2, "thirty", 2)
    bk = banker([[0, seat("relaxed", head=-6)], [t_130, seat("concern", head=-4, brow=.7)], [d, seat("concern", head=-6, brow=.7)]])
    s = header("THE TARGET")
    s += T(SX + 30, SY + 104, "market value", 26, INK, weight=600, extra=fade(t_target))
    s += grow(t_100 - .1, hbar(0, 100, SY + 120, TEAL) + T(BX0 + 50 * PX, SY + 158, "$100M", 32, "#fff", anchor="middle", family="Serif"))
    s += T(SX + 30, SY + 222, "the buyer pays", 26, INK, weight=600, extra=fade(t_win))
    s += grow(t_win + .1, hbar(0, 100, SY + 238, TEAL, extra='opacity=".55"'))
    s += grow(t_130 - .2, hbar(100, 130, SY + 238, RED))
    s += T(SX + SW - 26, SY + 332, "$130M", 38, RED,   # 1 Dec contact sheet: at 46 px it touched the bar
          anchor="end", family="Serif", extra=fade(t_130 + .1))
    layers = floor_layers(s, bk)
    cam = [[0, *cam_screen(1.6, 0, 10)], [d, *cam_screen(1.74, 0, 0), "lin"]]
    fx = [("paper", .05, .25, 0, dict(sec=.3, crisp=.6)), ("tap", t_100, .3, 0, dict()), ("hit", t_130, .45, 0, dict(pitch=196))]
    return shot(d, layers, [bk], cam, [], shake=.15, vig=.3), fx


def s3(b, d):
    t_extra = at_word(b, 3, "extra", 3)
    t_prem = at_word(b, 3, "premium,", 3)
    t_straight = at_word(b, 3, "straight", 3)
    bk = banker([[0, seat("relaxed", head=-4)], [t_straight, seat("point", lean=8, head=-4, brow=.6)], [d, seat("point", lean=8, head=-6, brow=.6)]])
    s = header("THE PREMIUM")
    s += hbar(0, 100, SY + 120, TEAL) + T(BX0 + 50 * PX, SY + 158, "$100M", 32, "#fff", anchor="middle", family="Serif")
    # the red $30M slice lifts off the bar and slides away to the target's owners (off the monitor's right edge)
    s += (f'<g {C.kv(translate=[[0, 0, 0], [t_straight, 0, 0], [t_straight + .8, 140, 150, 0, 1, "in"]], opacity=[[0, 1], [t_straight + .6, 1], [t_straight + .8, 0]])}>'
          + hbar(100, 130, SY + 120, RED) + T(BX0 + 115 * PX, SY + 158, "$30M", 22, "#fff", anchor="middle", family="Serif") + '</g>')
    s += f'<g {C.kv(opacity=[[0, 0], [t_extra, 0], [t_extra + .2, 1]])}>' + f'<path d="M{BX0 + 100 * PX},{SY + 196} L{BX0 + 130 * PX},{SY + 196}" stroke="{RED}" stroke-width="4"/></g>'
    s += marker_text("p0", SX + 30, SY + 250, "PREMIUM", 46, RED, t_prem - .1, t_prem + .5, family="Serif")
    s += marker_text("p1", SX + 30, SY + 300, "to THEIR owners", 32, INK, t_straight, t_straight + .7)
    layers = floor_layers(s, bk)
    cam = [[0, *cam_screen(1.74, 0, 0)], [d, *cam_screen(1.6, 10, 10), "lin"]]
    fx = [("marker", t_prem - .1, .4, 0, dict(sec=.5)), ("paper", t_straight, .35, 0, dict(sec=.8, crisp=.5)), ("marker", t_straight, .4, .1, dict(sec=.6))]
    return shot(d, layers, [bk], cam, [], shake=.15, vig=.3), fx


def s4(b, d):
    t_gets = at_word(b, 4, "gets", 4)
    t_20 = at_word(b, 4, "twenty", 4)
    t_paid = at_word(b, 4, "paid", 4)
    t_30 = at_word(b, 4, "thirty", 4)
    bk = banker([[0, seat("relaxed", head=-4)], [t_paid, seat("concern", head=-2, brow=.6)], [d, seat("concern", head=-4, brow=.7)]])
    s = header("THE BUYER")
    s += T(SX + 30, SY + 104, "gets the value", 26, INK, weight=600, extra=fade(t_gets))
    s += grow(t_20 - .1, hbar(0, 20, SY + 120, GREEN)) + T(BX0 + 20 * PX + 14, SY + 160, "+$20M", 40, GREEN, family="Serif", extra=fade(t_20 + .3))
    s += T(SX + 30, SY + 222, "paid the premium", 26, INK, weight=600, extra=fade(t_paid))
    s += grow(t_30 - .1, hbar(0, 30, SY + 238, RED)) + T(BX0 + 30 * PX + 14, SY + 278, "-$30M", 40, RED, family="Serif", extra=fade(t_30 + .3))
    layers = floor_layers(s, bk)
    cam = [[0, *cam_screen(1.6, 0, 10)], [d, *cam_screen(1.76, -10, 0), "lin"]]
    fx = [("clink", t_20, .45, 0, dict(glass=False)), ("hit", t_30, .4, 0, dict(pitch=131))]
    return shot(d, layers, [bk], cam, [], shake=.15, vig=.3), fx


def s5(b, d):
    """The payoff on her face (the 30 Nov next improvement (2)): the monitor counts to -$10M beside her, the camera
    holds on her reaction, then pulls back as the line lands."""
    t_down = at_word(b, 5, "down", 5)
    t_ten = at_word(b, 5, "ten", 5)
    t_made = at_word(b, 5, "made", 5)
    t_not = at_word(b, 5, "not", 5)
    bk = banker([[0, seat("relaxed", head=-6, brow=.4)], [t_down, seat("concern", head=2, brow=.9)], [t_ten + .3, seat("concern", head=8, brow=1, lean=12)],
                 [t_not, seat("shrug", head=-6, brow=.8, mouth=1)], [d, seat("shrug", head=-8, brow=.8, mouth=1)]])
    s = header("BUYER'S OWNERS")
    s += hbar(0, 20, SY + 120, GREEN, h=40) + hbar(0, 30, SY + 176, RED, h=40)
    s += (f'<text x="{SX + 30}" y="{SY + 310}" font-family="\'Serif\',serif" font-weight="700" font-size="76" text-anchor="start" '
          f'fill="{RED}" data-pre="-$" data-suf="M" data-dec="0" {C.kv(count=[[0, 0], [t_down, 0], [t_ten + .2, 10]], opacity=[[0, 0], [t_down - .1, 0], [t_down + .1, 1]])}>-$0M</text>')
    layers = floor_layers(s, bk)
    cam = [[0, cam_x(HX + 190, .8), cam_y(700, .8), 1.22], [t_ten + .3, cam_x(HX + 170, .8), cam_y(690, .8), 1.34, "inout"],
           [d, cam_x(HX + 200, .8), cam_y(690, .8), 1.26, "sine"]]
    fx = [("tap", t_down, .3, 0, dict()), ("hit", t_ten + .2, .55, 0, dict(pitch=110)), ("paper", t_made, .3, 0, dict(sec=.3, crisp=.4))]
    return shot(d, layers, [bk], cam, []), fx


def s6(b, d):
    t_45 = at_word(b, 6, "forty", 6)
    t_make = at_word(b, 6, "make?", 6)
    bk = banker([[0, seat("relaxed", head=-4)], [t_make, seat("relaxed", head=-10, brow=.7, mouth=1)], [d, seat("relaxed", head=-12, brow=.7, mouth=1)]])
    s = header("YOUR TURN")
    s += marker_text("q0", SX + 30, SY + 120, "Value +$45M", 40, GREEN, t_45 - .3, t_45 + .5, family="Serif")
    s += marker_text("q1", SX + 30, SY + 185, "Premium -$30M", 40, RED, t_45 + .6, t_45 + 1.3, family="Serif")
    s += marker_text("q2", SX + 30, SY + 260, "Buyer: $?", 60, TEAL, t_make - .2, t_make + .4, family="Serif")
    layers = floor_layers(s, bk)
    cam = [[0, cam_x(HX + 250, .84), cam_y(780, .84), 1.0], [d, cam_x(HX + 255, .84), cam_y(770, .84), 1.08, "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_45 - .3, .45, .1, dict(sec=.7)), ("marker", t_45 + .6, .45, .1, dict(sec=.6)), ("marker", t_make - .2, .45, .1, dict(sec=.6)),
          ("tap", t_fol + .9, .45, .2, dict())]
    return shot(d, layers, [bk], cam, [follow_ask(t_fol, d)]), fx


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
