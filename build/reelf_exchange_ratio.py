"""
Reel, 4 Dec 2026 (slot A, 12:30 ET), Superday in 40s #1: a recruiting-news hook, then a deal question to practise.
News (Goldman Sachs' own page, opened in this run, 4 Dec 2026):
https://www.goldmansachs.com/careers/students/programs-and-internships/americas/2027-summer-analyst-program
    "Our Summer Analyst Program is an nine to ten week summer internship for undergraduate students."
    "Date: Summer 2027"   "Applications for select businesses are now open."
    The page gives no deadline and says nothing about interviews, so the Reel claims neither; the question is "a deal
    question to practise", not "a question Goldman asks".
The question: a stock-for-stock deal at a fixed exchange ratio. The buyer offers half of one of its shares for every
target share; at $40 a buyer share that is $20. Is the $20 locked in? The answer most people give (yes, the price is
agreed) is struck out: a fixed exchange ratio fixes the number of shares, not the dollars, so when the buyer's stock
falls to $36 before closing, the target's owners get 0.5 x 36 = $18 a share, and nobody changed the deal.

Narrator: voice_clone.reel_voice("2026-12-04", "A") = EMMA (the EMMA vs HEART test, 4 Dec to 3 Jan). No subtitles.
The follow ask said in the last line and shown. Voice and effects in the clean master; the Instagram file is the
library-music mix (build/yt_short_from_reel.py). The buyer, the target, the trader and every amount are invented (an
example, not advice; no real deal). No Goldman logo or design anywhere: the firm is named in plain type as the news.

Every number worked (checked in _check()):
    Exchange ratio 0.5 buyer shares per target share; buyer at $40: 0.5 x 40 = $20 a target share
    Buyer falls to $36 before closing (down (40 - 36) / 40 = 10%): 0.5 x 36 = $18, also down 10%
    The ratio never changed: 0.5 before and after
Close (asked, not answered): buyer rises to $50: 0.5 x 50 = $25.
Comment bonus: what ratio would keep the target at $20 with the buyer at $36? 20 / 36 = 0.5556 (about 0.556).

Hook candidates (4 Dec; Pietro's 3 Dec example: "JPMorgan just opened their summer program - here is how to prepare";
the firm's page does not show when applications opened, so never "just opened"):
    1. "Goldman Sachs 2027 Summer Analyst: applications open (select businesses)"   news 5, number 4, exact to the page
    2. "Goldman's summer analyst applications just opened"                          not on the page: cut
    3. "Applying to Goldman's 2027 summer program? Practise this."                  news 4, number 4, you 5, 15 words said
Chosen: 1 on screen, said as the page words it, then "Here's a deal question to practise."

    python3 build/reelf_exchange_ratio.py            stills (fast look)
    python3 build/reelf_exchange_ratio.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, trading_floor,
                       marker_text, film, full_frame_check, sound, follow_ask, INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w5-exchange-ratio"
SERIES = "#1"
VOICE = reel_voice("2026-12-04", "A")
LINES = [
    "Goldman Sachs: twenty twenty seven summer analyst applications are open, for select businesses. "
    "Practice this deal question.",
    "A buyer offers half a share of its stock for every target share. At forty dollars, that's twenty. "
    "Is the twenty locked in?",
    "Most people say yes. The price is agreed. That's wrong.",
    "The deal fixes the number of shares, not the dollars. Zero point five is the exchange ratio.",
    "Before the deal closes, the buyer's stock falls to thirty six dollars.",
    "Half of thirty six is eighteen. The target's owners now get eighteen dollars a share, and nobody changed the deal.",
    "Your turn: if the buyer's stock rose to fifty, what would they get? Tell me in the comments, "
    "and follow for a new interview question every day.",
]
HOLDS = {5: .4}

LOOK = "modern_suit_f"
HX = 800


def _check():
    r = .5
    assert r * 40 == 20 and r * 36 == 18 and (40 - 36) / 40 == .1 and (20 - 18) / 20 == .1
    assert r * 50 == 25
    assert round(20 / 36, 4) == .5556


_check()
FLOOR, ANC = trading_floor(hero_x=HX)
SX, SY, SW, SH = ANC["screen"]


def floor_layers(screen_svg, trader, thought="", extra=""):
    z = {k: v[0] for k, v in FLOOR.items()}
    layers = [lay(z["wall"], FLOOR["wall"][1]), lay(z["row"], FLOOR["row"][1]), lay(z["floor"], FLOOR["floor"][1]),
              lay(z["chair"], FLOOR["chair"][1]), lay(.8, trader["svg"]), lay(.82, thought),
              lay(z["desk"], FLOOR["desk"][1] + screen_svg)]
    if extra:
        layers.append(lay(1.2, extra))
    return layers


_N = [0]


def seat(name, **o):
    return C.pose("seated", **{**C.POSES.get(name, {}), **o})


def trader(pose=None):
    _N[0] += 1
    p = pose or [[0, seat("relaxed", head=-4)]]
    return C.actor(f"xr{_N[0]}", LOOK, pos=[[0, HX, 1060]], pose_keys=p, dir=1, walk=False, seed=5, scale=1.0)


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


def share(cx, cy, colour, label, half=False, t=None):
    """A share certificate drawn as a token (new prop, 4 Dec): a round seal with the company letter; half=True cuts it
    down the middle, the right half dimmed."""
    s = (f'<circle cx="{cx}" cy="{cy}" r="44" fill="{colour}" stroke="{INK}" stroke-width="3.4"/>'
         f'<circle cx="{cx}" cy="{cy}" r="32" fill="none" stroke="#fff" stroke-width="2.4" stroke-dasharray="5 4"/>'
         + T(cx, cy + 14, label, 38, "#fff", anchor="middle", family="Serif"))
    if half:
        s = (f'<g><clipPath id="hc{cx}{cy}"><rect x="{cx - 50}" y="{cy - 50}" width="50" height="100"/></clipPath>'
             f'<g clip-path="url(#hc{cx}{cy})">{s}</g>'
             f'<g opacity=".18">{s}</g><path d="M{cx},{cy - 52} L{cx},{cy + 52}" stroke="{INK}" stroke-width="3" stroke-dasharray="6 5"/></g>')
    return s if t is None else f'<g {C.kv(opacity=[[0, 0], [t, 0], [t + .2, 1]], scale=[[0, .6], [t, .6], [t + .35, 1, "out"]])}>{s}</g>'


def price_chart(t_fall=None, done=False):
    """The buyer's share price on her monitor: flat at $40, then down to $36 (drawn as it is said)."""
    x0, x1, x2 = SX + 30, SX + 200, SX + SW - 50
    y40, y36 = SY + 130, SY + 250
    s = header("BUYER  |  SHARE PRICE")
    s += f'<path d="M{x0},{SY + SH - 30} L{SX + SW - 26},{SY + SH - 30}" stroke="{INK}" stroke-width="3"/>'
    s += f'<polyline points="{x0},{y40 + 6} {x0 + 50},{y40 - 4} {x0 + 100},{y40 + 6} {x0 + 150},{y40} {x1},{y40}" fill="none" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
    s += T(x0, y40 - 22, "$40", 34, INK, family="Serif")
    dash = [[0, 1]] if done else [[0, 0], [t_fall, 0], [t_fall + .8, 1, "inout"]]
    s += (f'<path d="M{x1},{y40} L{x1 + 50},{y40 + 50} L{x1 + 90},{y40 + 36} L{x2},{y36}" fill="none" stroke="{RED}" stroke-width="8" '
          f'stroke-linejoin="round" stroke-linecap="round" {C.kv(dash=dash)}/>')
    s += T(x2 + 6, y36 + 46, "$36", 40, RED, anchor="end", family="Serif", extra="" if done else fade(t_fall + .7))
    return s


def cam_screen(zoom, dx=0, dy=0):
    return cam_x(SX + SW / 2 + dx, .86), cam_y(SY + SH / 2 + dy, .86), zoom


def stamp(text, t, d, top, color=RED, size=150):
    from motion import A
    return A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:{size}px;color:{color};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">{text}</div>',
               "stamp", t, .35, rot=-8), "life", 0, d, style=f"position:absolute;left:0;right:150px;top:{top}px;text-align:center", fi=.01, fo=.2)


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_open = at_word(b, 0, "open", 0)
    t_2027 = at_word(b, 0, "twenty", 0)
    t_here = at_word(b, 0, "practice", 0)
    t_deal = at_word(b, 0, "deal", 0)
    tr = trader([[0, seat("relaxed", head=-6, brow=.4)], [t_open, seat("point", lean=8, head=-6, brow=.7)], [t_here, seat("cheer", head=-8, mouth=1)],
                 [d, seat("relaxed", head=-10, brow=.6, mouth=1)]])
    # her monitor: an application page (plain, no firm design), the APPLY button pressed as "open" is said
    s = header("2027 SUMMER ANALYST")
    s += T(SX + 30, SY + 110, "Summer 2027", 30, INK, weight=600)
    s += T(SX + 30, SY + 156, "9 to 10 weeks", 30, INK, weight=600)
    s += (_r(SX + 30, SY + 196, 220, 70, GREEN, rx=12, sw=3) + T(SX + 140, SY + 243, "APPLY", 36, "#fff", anchor="middle")
          + f'<circle cx="{SX + 200}" cy="{SY + 240}" r="10" fill="none" stroke="{INK}" stroke-width="4" '
            f'{C.kv(opacity=[[0, 0], [t_open, 0], [t_open + .05, 1], [t_open + .6, 0]], scale=[[0, .5], [t_open, .5], [t_open + .6, 3.4, "out"]])}/>')
    s += f'<g {fade(t_deal - .1)}>' + T(SX + 30, SY + 316, "+ practice: deals", 26, TEAL) + '</g>'
    layers = floor_layers(s, tr)
    hook_end = max(3.2, t_here)
    cam = [[0, cam_x(HX + 225, .8), cam_y(620, .8), .92], [hook_end, cam_x(HX + 230, .8), cam_y(630, .8), 1.0, "sine"],
           [d, *cam_screen(1.45, -40, 30), "inout"]]
    over = [hook([[("Goldman Sachs", False)], [("2027", True), (" Summer Analyst:", False)], [("applications ", False), ("open", True)]],
                 at=0, d=hook_end, top=322, size=78, kicker=SERIES)]
    # 4 Dec master check: the tap on "open" made the recogniser hear "April"; it lands after the word now
    t_open_end = at_word(b, 0, "open,", 0, end=True)
    fx = [("clink", .1, .4, 0, dict(glass=False)), ("tap", t_open_end + .08, .35, 0, dict()), ("hit", t_2027, .3, 0, dict(pitch=262)),
          ("paper", t_deal - .1, .3, 0, dict(sec=.3, crisp=.6))]
    return shot(d, layers, [tr], cam, over), fx


def s1(b, d):
    t_half = at_word(b, 1, "half", 1)
    t_target = at_word(b, 1, "target", 1)
    t_40 = at_word(b, 1, "forty", 1)
    t_20 = at_word(b, 1, "twenty.", 1)
    t_lock = at_word(b, 1, "locked", 1)
    tr = trader([[0, seat("relaxed", head=-6)], [t_half, seat("point", lean=8, head=-4, brow=.5)], [t_lock, seat("shrug", head=2, brow=.9, mouth=1)],
                 [d, seat("shrug", head=4, brow=.8)]])
    s = header("THE OFFER")
    s += share(SX + 90, SY + 130, TEAL, "T", t=t_target - .2) + T(SX + 90, SY + 200, "target", 22, INK, anchor="middle", extra=fade(t_target))
    s += f'<path d="M{SX + 150},{SY + 130} L{SX + 220},{SY + 130}" stroke="{INK}" stroke-width="5" marker-end="url(#ar)" {fade(t_target + .2)}/>'
    s += f'<g {fade(t_target + .2)}><path d="M{SX + 210},{SY + 118} L{SX + 232},{SY + 130} L{SX + 210},{SY + 142} Z" fill="{INK}"/></g>'
    s += share(SX + 290, SY + 130, MUSTARD, "B", half=True, t=t_half) + T(SX + 290, SY + 200, "½ buyer share", 22, INK, anchor="middle", extra=fade(t_half + .3))
    s += marker_text("o0", SX + 30, SY + 270, "0.5 × $40", 44, INK, t_40 - .2, t_40 + .4, family="Serif")
    s += marker_text("o1", SX + 240, SY + 270, "= $20", 44, GREEN, t_20 - .1, t_20 + .3, family="Serif")
    s += (f'<g {C.kv(opacity=[[0, 0], [t_lock, 0], [t_lock + .2, 1]], translate=[[0, 0, 10], [t_lock, 0, 10], [t_lock + .3, 0, 0, "out"]])}>'
          # 4 Dec contact sheet: the lock covered "= $20"; now smaller and under it
          f'<rect x="{SX + 280}" y="{SY + 300}" width="52" height="30" rx="5" fill="{MUSTARD}" stroke="{INK}" stroke-width="3"/>'
          f'<path d="M{SX + 292},{SY + 300} L{SX + 292},{SY + 292} A14,14 0 0 1 {SX + 320},{SY + 292} L{SX + 320},{SY + 300}" fill="none" stroke="{INK}" stroke-width="4"/>'
          + T(SX + 342, SY + 328, "?", 36, RED, family="Serif") + '</g>')
    layers = floor_layers(s, tr)
    cam = [[0, *cam_screen(1.5, 10, 20)], [d, *cam_screen(1.62, 10, 10), "lin"]]
    fx = [("paper", t_target - .2, .3, 0, dict(sec=.3, crisp=.6)), ("clink", t_half + .1, .45, 0, dict(glass=False)),
          ("marker", t_40 - .2, .45, 0, dict(sec=.6)), ("hit", t_20, .35, 0, dict(pitch=262)), ("tap", t_lock + .1, .35, 0, dict())]
    return shot(d, layers, [tr], cam, [], shake=.15, vig=.3), fx


def s2(b, d):
    t_yes = at_word(b, 2, "yes.", 2)
    t_agreed = at_word(b, 2, "agreed.", 2)
    t_wrong = at_word(b, 2, "wrong.", 2)
    tr = trader([[0, seat("relaxed", head=0, mouth=1, brow=.5)], [t_yes, seat("cheer", mouth=1)], [t_wrong, seat("concern")], [d, seat("concern", head=8)]])
    tx, ty = HX - 60, 450
    thought = (f'<g {C.kv(opacity=[[0, 0], [t_yes - .2, 0], [t_yes + .1, 1]], translate=[[0, tx, ty + 20, 0, .42], [t_yes - .2, tx, ty + 20, 0, .42], [t_yes + .25, tx, ty, 0, .55, "out"]])}>'
               f'<circle cx="-40" cy="190" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="150" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-230" y="-100" width="460" height="220" rx="96" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -14, "$20", 76, GREEN, anchor="middle", family="Serif")
               + T(0, 70, "locked in", 52, INK, anchor="middle", family="Serif", extra=fade(t_agreed - .3, .2))
               + f'<path d="M-180,46 L180,4" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    mon = header("THE OFFER") + T(SX + 30, SY + 270, "0.5 × $40 = $20", 44, INK, family="Serif")
    layers = floor_layers(mon, tr, thought)
    cam = [[0, cam_x(HX + 10, .8), cam_y(640, .8), 1.6], [d, cam_x(HX + 15, .8), cam_y(632, .8), 1.7, "sine"]]
    fx = [("paper", t_yes, .25, -.3, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [tr], cam, [stamp("WRONG", t_wrong, d, 1000)]), fx


def s3(b, d):
    t_shares = at_word(b, 3, "shares,", 3)
    t_dollars = at_word(b, 3, "dollars.", 3)
    t_zero = at_word(b, 3, "zero", 3)
    t_ratio = at_word(b, 3, "ratio.", 3)
    tr = trader([[0, seat("relaxed", head=-4)], [t_shares, seat("point", lean=8, head=-4, brow=.6)], [t_ratio, seat("hold_up", head=-6, brow=.6)],
                 [d, seat("hold_up", head=-8, brow=.6)]])
    s = header("WHAT IS FIXED")
    s += T(SX + 30, SY + 110, "shares", 40, GREEN, family="Serif", extra=fade(t_shares - .2)) + T(SX + 210, SY + 110, "✓", 40, GREEN, extra=fade(t_shares))
    s += T(SX + 30, SY + 170, "dollars", 40, INK, family="Serif", extra=fade(t_dollars - .2))
    s += f'<path d="M{SX + 24},{SY + 158} L{SX + 180},{SY + 152}" stroke="{RED}" stroke-width="7" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_dollars, 0], [t_dollars + .3, 1]])}/>'
    s += marker_text("x0", SX + SW / 2, SY + 290, "0.5", 120, TEAL, t_zero - .1, t_zero + .5, anchor="middle", family="Serif")
    s += T(SX + SW / 2, SY + 326, "EXCHANGE RATIO", 24, INK, anchor="middle", extra=f'letter-spacing="3" {fade(t_ratio - .2)}')
    layers = floor_layers(s, tr)
    cam = [[0, *cam_screen(1.62, -10, 0)], [d, *cam_screen(1.74, 0, 10), "lin"]]
    fx = [("tap", t_shares, .3, 0, dict()), ("quill", t_dollars, .3, 0, dict(sec=.3, rate=4)), ("marker", t_zero - .1, .45, 0, dict(sec=.6)),
          ("hit", t_ratio, .35, 0, dict(pitch=196))]
    return shot(d, layers, [tr], cam, [], shake=.15, vig=.3), fx


def s4(b, d):
    t_closes = at_word(b, 4, "closes,", 4)
    t_falls = at_word(b, 4, "falls", 4)
    t_36 = at_word(b, 4, "thirty", 4)
    tr = trader([[0, seat("relaxed", head=-6)], [t_falls, seat("concern", head=-2, brow=.8, lean=10)], [d, seat("concern", head=-4, brow=.9, lean=12)]])
    layers = floor_layers(price_chart(t_falls - .1), tr)
    # a two-shot (the 1 Dec next improvement (3)): her face and the monitor together, pushing in as the price drops
    cam = [[0, cam_x(HX + 200, .8), cam_y(690, .8), 1.15], [t_36 + .3, cam_x(HX + 210, .8), cam_y(680, .8), 1.3, "inout"],
           [d, cam_x(HX + 215, .8), cam_y(676, .8), 1.34, "sine"]]
    fx = [("paper", t_closes, .25, 0, dict(sec=.3, crisp=.5)), ("hit", t_falls + .3, .45, 0, dict(pitch=131)), ("tap", t_36 + .4, .3, 0, dict())]
    return shot(d, layers, [tr], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff on her face: the offer counts down from $20 to $18 beside her as it is said."""
    t_half = at_word(b, 5, "half", 5)
    t_18 = at_word(b, 5, "eighteen.", 5)
    t_owners = at_word(b, 5, "owners", 5)
    t_nobody = at_word(b, 5, "nobody", 5)
    tr = trader([[0, seat("relaxed", head=-6, brow=.4)], [t_half, seat("point", lean=8, head=-6, brow=.6)], [t_owners, seat("concern", head=6, brow=1)],
                 [t_nobody, seat("shrug", head=-6, brow=.9, mouth=1)], [d, seat("shrug", head=-8, brow=.8, mouth=1)]])
    s = header("THE OFFER NOW")
    s += marker_text("p0", SX + 30, SY + 120, "0.5 × $36", 50, INK, t_half - .1, t_half + .6, family="Serif")
    s += (f'<text x="{SX + 30}" y="{SY + 270}" font-family="\'Serif\',serif" font-weight="700" font-size="130" fill="{RED}" '
          f'data-pre="$" data-suf="" data-dec="0" {C.kv(count=[[0, 20], [t_18 - .4, 20], [t_18 + .2, 18]], opacity=[[0, 0], [t_half + .4, 0], [t_half + .6, 1]])}>$20</text>')
    s += T(SX + 30, SY + 320, "was $20, ratio still 0.5", 26, INK, extra=fade(t_nobody))
    layers = floor_layers(s, tr)
    cam = [[0, cam_x(HX + 190, .8), cam_y(700, .8), 1.22], [t_18 + .3, cam_x(HX + 170, .8), cam_y(690, .8), 1.34, "inout"],
           [d, cam_x(HX + 200, .8), cam_y(690, .8), 1.26, "sine"]]
    fx = [("marker", t_half - .1, .45, 0, dict(sec=.7)), ("hit", t_18 + .2, .55, 0, dict(pitch=110)), ("paper", t_nobody, .3, 0, dict(sec=.3, crisp=.4))]
    return shot(d, layers, [tr], cam, []), fx


def s6(b, d):
    t_50 = at_word(b, 6, "fifty,", 6)
    t_get = at_word(b, 6, "get?", 6)
    tr = trader([[0, seat("relaxed", head=-4)], [t_get, seat("relaxed", head=-10, brow=.7, mouth=1)], [d, seat("relaxed", head=-12, brow=.7, mouth=1)]])
    s = header("YOUR TURN")
    s += marker_text("q0", SX + 30, SY + 120, "Buyer at $50", 44, GREEN, t_50 - .4, t_50 + .4, family="Serif")
    s += marker_text("q1", SX + 30, SY + 185, "Ratio 0.5", 44, TEAL, t_50 + .5, t_50 + 1.1, family="Serif")
    s += marker_text("q2", SX + 30, SY + 275, "Target gets $?", 46, RED, t_get - .3, t_get + .4, family="Serif")
    layers = floor_layers(s, tr)
    cam = [[0, cam_x(HX + 250, .84), cam_y(780, .84), 1.0], [d, cam_x(HX + 255, .84), cam_y(770, .84), 1.08, "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_50 - .4, .45, .1, dict(sec=.7)), ("marker", t_50 + .5, .45, .1, dict(sec=.6)), ("marker", t_get - .3, .45, .1, dict(sec=.6)),
          ("tap", t_fol + .9, .45, .2, dict())]
    return shot(d, layers, [tr], cam, [follow_ask(t_fol, d)]), fx


SHOTS = (s0, s1, s2, s3, s4, s5, s6)


def build():
    work = C.OUT / SLUG
    work.mkdir(parents=True, exist_ok=True)
    voice = narration(LINES, work, voice_name=VOICE)
    b = beats(voice, HOLDS)
    shots, events = [], []
    for i, fn in enumerate(SHOTS):
        s, fx = fn(b, b["durs"][i])
        shots.append(s)
        events += [(e[0], round(e[1] + b["shot_starts"][i], 3), *e[2:]) for e in fx]
    html, total = film(shots, captions(voice, b))
    json.dump(dict(beats=b, voice=[dict(text=m["text"], heard=m["heard"], wer=m["wer"], dur=m["dur"]) for m in voice]),
              open(work / "cues.json", "w"), indent=1)
    build.shots = shots
    return html, total, work, voice, b, events


if __name__ == "__main__":
    html, total, work, voice, b, events = build()
    print(f"voice {VOICE}; total {total:.1f} s; lines wer: {[round(m['wer'], 3) for m in voice]}")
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
