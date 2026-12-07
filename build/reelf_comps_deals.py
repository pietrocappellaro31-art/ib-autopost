"""
Reel, 6 Dec 2026 (posted overnight into 7 Dec, Pietro live 6 Dec 23:17 ET: "We are late. Post one today and two tonight"),
Superday in 40s #5: trading comps value a company at $500 million, past takeovers of similar companies at $650 million.
Same company: why $150 million more? The answer most people give (the buyers just overpaid) misses it: a share on the
stock market is a small slice with no say over the company, so trading multiples price a minority stake; a buyer of the
whole company gets control (sets the plan, cuts costs, takes the cash), and pays for it. The gap is the control
premium. Why precedent transactions usually come out above trading comps in a valuation "football field", a classic
banking interview question.

Set: the deal room (reel_film.deal_room), with today's visual improvement: a market ticker scrolling under the wall
screen, a plane crossing the night sky and dust in the table light (ambient motion through the hook). Drawn on the
screen: two bars (COMPS 10x, DEALS 13x) with the gap bracketed; a pie of the company with one thin slice (a share) and
then the whole pie (control) with three ticks as the narrator lists what control buys.

Narrator: voice_clone.reel_voice("2026-12-06", "A") = EMMA (the EMMA vs HEART test; 6 Dec's slot A Reel, posted late).
No subtitles. The follow ask said in the last line and shown. The company, its peers, the deals and every amount and
multiple are invented (an example, not advice, not a claim about real premiums; said in the caption).

Every number worked (checked in _check()):
    EBITDA                         $50M
    Comps: peers trade at 10x      50 x 10 = $500M
    Deals: past takeovers at 13x   50 x 13 = $650M
    Gap                            650 - 500 = $150M, the control premium: 150 / 500 = 30%
Close (asked, not answered): deals at 12x: 50 x 12 = $600M, 600 - 500 = $100M, 100 / 500 = 20%.
Comment bonus: a 40% premium over $500M of comps: 500 x 1.4 = $700M = 14x EBITDA.

Hook candidates (6 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "The market says $500M. Deals say $650M. Why?"                          clash 5, number 5, you 2, length 5, send 4 = 21
    2. "Why do precedents beat comps in every football field?"            clash 3, number 0, you 2, length 4, send 4 = 13
    3. "Your interviewer: same company, two values. Explain."             clash 4, number 0, you 4, length 4, send 3 = 15
Chosen: 1, said as "The market says" because the recogniser heard "comps" as "camps" twice in this voice (dollar amounts and a question, 12 spoken words: today's other improvement keeps hooks at 12 words or fewer).

    python3 build/reelf_comps_deals.py            stills (fast look)
    python3 build/reelf_comps_deals.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, deal_room,
                       marker_text, film, full_frame_check, sound, follow_ask, INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w6-comps-deals"
SERIES = "#5"
VOICE = reel_voice("2026-12-06", "A")
LINES = [
    "The market says five hundred million. Past deals say six hundred and fifty. Why?",
    "Most people say the buyer just overpaid. That misses it.",
    "Say EBITDA is fifty million. Listed peers trade at ten times: five hundred million.",
    "But one share on the stock market is a small slice, with no say in how the company is run.",
    "Buy the whole company and you get control: you set the plan, cut costs, and take the cash.",
    "So past deals paid thirteen times: six hundred and fifty. The extra hundred and fifty is the control premium. "
    "Thirty percent.",
    "Your turn: if deals paid twelve times, what's the premium? Comment below, and follow for a new interview question "
    "every day.",
]
HOLDS = {5: .4}

LOOK = "modern_navy"
HX = 1000
SET, ANC = deal_room(hero_x=HX)
MX, MY, MW, MH = ANC["screen"]
PX_ = HX - 330                    # where he stands
PXM = .44                         # screen units per $1M: $650M = 286
BASE = MY + 410
CX, DX, BW = MX + 110, MX + 500, 180      # the COMPS and DEALS bars


def _check():
    e = 50
    comps, deals = e * 10, e * 13
    assert (comps, deals) == (500, 650)
    gap = deals - comps
    assert gap == 150 and gap / comps == .30
    assert e * 12 == 600 and (600 - 500) / 500 == .20
    assert round(500 * 1.4) == 700 and 700 / e == 14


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


def set_layers(board, man, thought="", table_extra=""):
    z = {k: v[0] for k, v in SET.items()}
    return [lay(z["wall"], SET["wall"][1]), lay(z["board"], SET["board"][1] + board), lay(z["chairs"], SET["chairs"][1]),
            lay(z["floor"], SET["floor"][1]), lay(.8, man["svg"]), lay(.82, thought), lay(z["table"], SET["table"][1] + table_extra)]


_N = [0]


def st(name, **o):
    return C.pose(name, **{**C.POSES.get(name, {}), **o})


def man(pose=None):
    _N[0] += 1
    p = pose or [[0, st("relaxed", head=-2)]]
    return C.actor(f"nb{_N[0]}", LOOK, pos=[[0, PX_, 1060]], pose_keys=p, dir=1, walk=False, seed=8, scale=1.0)


def board_cam(zoom, dx=0, dy=0):
    return cam_x(MX + MW / 2 + dx + 40, .5), cam_y(MY + MH / 2 + dy, .5), round(zoom * .38, 3)


def two_shot(zoom, dx=0, dy=0):
    """The 1 Dec next improvement (3): the default board framing is a closer two-shot, the board's chart and his head
    and shoulders together, instead of a small figure in the lower third over an empty table front."""
    return cam_x(MX + MW / 2 + dx, .5), cam_y(MY + MH / 2 + 170 + dy, .5), round(zoom * .52, 3)


def stamp_over(text, t, d, top, color=RED, size=150, rot=-8):
    from motion import A
    return A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:{size}px;color:{color};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">{text}</div>',
               "stamp", t, .35, rot=rot), "life", 0, d, style=f"position:absolute;left:0;right:150px;top:{top}px;text-align:center", fi=.01, fo=.2)


def bar(x, hi, col, t, top_label, mult, name, lab_col=INK):
    """One value bar on the screen rising from the base at shot second t (negative: already there)."""
    y, h = BASE - hi * PXM, hi * PXM
    grow = C.kv(clip=[[0, 100, 0, 0, 0], [t, 100, 0, 0, 0], [t + .5, 0, 0, 0, 0, "out"]])
    return (f'<g {grow}>' + _r(x, y, BW, h, col, rx=3, sw=3)
            + T(x + BW / 2, y + h - 24, mult, 44, lab_col, anchor="middle", family="Serif") + '</g>'
            + f'<g {fade(t + .3)}>' + T(x + BW / 2, y - 16, top_label, 44, INK, anchor="middle", family="Serif") + '</g>'
            + T(x + BW / 2, BASE + 38, name, 28, INK, anchor="middle", extra=f'letter-spacing="3" {fade(t)}'))


def bars(t_axes, t_comps=None, t_deals=None, t_gap=None, t_pct=None):
    out = f'<path d="M{MX + 60},{BASE} L{MX + MW - 60},{BASE}" stroke="{INK}" stroke-width="4" {fade(t_axes)}/>'
    if t_comps is not None:
        out += bar(CX, 500, TEAL, t_comps, "$500M", "10x", "COMPS", lab_col="#fff")
    if t_deals is not None:
        out += bar(DX, 650, MUSTARD, t_deals, "$650M", "13x", "DEALS")
        out += (f'<path d="M{CX + BW},{BASE - 500 * PXM} L{DX + BW + 20},{BASE - 500 * PXM}" stroke="{INK}" stroke-width="3" '
                f'stroke-dasharray="10 8" {fade(t_deals + .4)}/>')
    if t_gap is not None:
        # 6 Dec stills: on the right the bracket and its label ran off the screen; now left of the DEALS bar
        y0, y1, bx = BASE - 650 * PXM, BASE - 500 * PXM, DX - 20
        out += (f'<g {fade(t_gap, .3)}><path d="M{bx},{y0} L{bx - 18},{y0} L{bx - 18},{y1} L{bx},{y1}" fill="none" stroke="{RED}" stroke-width="6"/>'
                + T(bx - 30, (y0 + y1) / 2 + 14, "+150", 42, RED, anchor="end", family="Serif") + '</g>')
    if t_pct is not None:
        out += write("pct", DX - 48, BASE - 650 * PXM - 30, "30%", 56, RED, t_pct, t_pct + .4, anchor="end")
    return out


def pie(t_slice=None, t_say=None, t_whole=None, ticks=()):
    """The company as a pie on the screen: one thin slice (a share, no say), then the whole pie (control) and the
    list of what control buys, ticked as it is said."""
    import math
    cx, cy, r = MX + 210, MY + 270, 150
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#DCE9E6" stroke="{INK}" stroke-width="5"/>'
    a0, a1 = -math.pi / 2, -math.pi / 2 + math.radians(14)
    sl = (f'M{cx},{cy} L{cx + r * math.cos(a0):.1f},{cy + r * math.sin(a0):.1f} '
          f'A{r},{r} 0 0 1 {cx + r * math.cos(a1):.1f},{cy + r * math.sin(a1):.1f} Z')
    if t_slice is not None:
        out += (f'<g {C.kv(opacity=[[0, 0], [t_slice, 0], [t_slice + .2, 1]], translate=[[0, 0, 0], [t_slice, 0, 0], [t_slice + .4, 26, -30, "out"]])}>'
                f'<path d="{sl}" fill="{RED}" stroke="{INK}" stroke-width="4"/></g>')
        out += f'<g {fade(t_slice + .3)}>' + T(cx + 190, cy - 110, "1 share", 48, RED, family="Serif") + '</g>'
    if t_say is not None:
        out += f'<g {fade(t_say)}>' + T(cx + 190, cy - 40, "no say", 48, INK, family="Serif") + '</g>'
    if t_whole is not None:
        grow = C.kv(opacity=[[0, 0], [t_whole, 0], [t_whole + .3, 1]])
        out += (f'<g {grow}><rect x="{MX + 20}" y="{MY + 90}" width="{MW - 40}" height="{MH - 110}" fill="#F4EFE6"/>'
                f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{MUSTARD}" stroke="{INK}" stroke-width="5"/>'
                + T(cx, cy + 14, "100%", 54, INK, anchor="middle", family="Serif")
                + T(cx + 190, cy - 110, "CONTROL", 46, INK, extra='letter-spacing="2"') + '</g>')
    for k, (label, t) in enumerate(ticks):
        y = cy - 30 + k * 64
        out += (f'<g {fade(t, .2)}><path d="M{cx + 190},{y - 14} L{cx + 204},{y} L{cx + 230},{y - 30}" fill="none" stroke="{GREEN}" stroke-width="7" '
                f'stroke-linecap="round"/>' + T(cx + 246, y, label, 44, INK, family="Serif") + '</g>')
    return out


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_500 = at_word(b, 0, "five", 0)
    t_650 = at_word(b, 0, "six", 0)
    t_why = at_word(b, 0, "why?", 0)
    mn = man([[0, st("relaxed", head=-2)], [t_500, st("point", head=-6, brow=.5)], [t_650, st("hold_up", head=-4, brow=.8)],
              [t_why, st("shrug", head=6, brow=1, mouth=1)], [d, st("shrug", head=8, brow=.9)]])
    hook_end = max(2.8, t_why + .45)
    sc = head("SAME COMPANY, TWO VALUES")
    sc += T(MX + 60, MY + 150, "TRADING COMPS", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h0", MX + 60, MY + 250, "$500M", 96, TEAL, max(t_500, hook_end), max(t_500, hook_end) + .5)
    sc += T(MX + 440, MY + 150, "PAST DEALS", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h1", MX + 440, MY + 250, "$650M", 96, RED, max(t_650, hook_end + .2), max(t_650, hook_end + .2) + .5)
    sc += T(MX + MW / 2, MY + 400, "Why?", 80, INK, anchor="middle", family="Serif", extra=fade(hook_end + .5))
    sc += f'<g {gone(hook_end - .1, .4)}><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#33406A"/></g>'
    layers = set_layers(sc, mn)
    cam = [[0, cam_x(PX_ + 150, .8), cam_y(800, .8), 1.12], [hook_end - .3, cam_x(PX_ + 120, .8), cam_y(760, .8), 1.32, "inout"],
           [hook_end + .5, *board_cam(.92, 0, 50), "inout"], [d, *board_cam(1.04, 0, 40), "sine"]]
    over = [hook([[("Market: ", False), ("$500M.", True)], [("Deals: ", False), ("$650M.", True)], [("Same company. Why?", True)]],
                 at=0, d=hook_end, top=300, size=96, kicker=SERIES)]
    fx = [("clink", .15, .45, 0, dict(glass=True)), ("hit", t_500, .3, 0, dict(pitch=196)), ("hit", t_650, .3, 0, dict(pitch=262)),
          ("hit", t_why, .35, 0, dict(pitch=330)), ("marker", hook_end + .1, .45, 0, dict(sec=.8))]
    return shot(d, layers, [mn], cam, over), fx


def s1(b, d):
    t_over = at_word(b, 1, "overpaid.", 1)
    t_miss = at_word(b, 1, "misses", 1)
    mn = man([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_over - .3, st("shrug", head=-4, brow=.9)], [t_miss, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PX_ + 40, 520
    thought = (f'<g {C.kv(opacity=[[0, 0], [t_over - .6, 0], [t_over - .3, 1]], translate=[[0, tx, ty + 20, 0, .42], [t_over - .6, tx, ty + 20, 0, .42], [t_over - .2, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-250" y="-100" width="500" height="210" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -18, "The buyer", 56, TEAL, anchor="middle", family="Serif")
               + T(0, 70, "overpaid!", 60, INK, anchor="middle", family="Serif", extra=fade(t_over - .2, .2))
               + f'<path d="M-200,44 L200,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_miss, 0], [t_miss + .3, 1]])}/></g>')
    layers = set_layers("", mn, thought)
    cam = [[0, cam_x(PX_ + 40, .8), cam_y(660, .8), 1.5], [d, cam_x(PX_ + 44, .8), cam_y(652, .8), 1.6, "sine"]]
    fx = [("paper", t_over - .3, .25, 0, dict(sec=.3, crisp=.6)), ("stamp", t_miss, .55, 0), ("quill", t_miss, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [mn], cam, [stamp_over("NOT QUITE", t_miss, d, 1270, size=130)]), fx


def s2(b, d):
    t_fifty = at_word(b, 2, "fifty", 2)
    t_ten = at_word(b, 2, "ten", 2)
    t_500 = at_word(b, 2, "five", 2)
    mn = man([[0, st("relaxed", head=-6)], [t_fifty, st("point", head=-6, brow=.5)], [t_500, st("hold_up", head=-6, brow=.6)], [d, st("hold_up", head=-8, brow=.5)]])
    sc = head("COMPS: WHAT ONE SHARE TRADES AT")
    sc += write("eb", MX + MW - 60, MY + 140, "EBITDA $50M", 44, INK, t_fifty - .1, t_fifty + .5, anchor="end")
    sc += bars(.05, t_comps=t_ten)
    layers = set_layers(sc, mn)
    cam = [[0, *two_shot(.95, 40, 20)], [t_ten, *board_cam(1.0, -40, 40), "inout"], [d, *board_cam(1.06, -20, 30), "sine"]]
    fx = [("marker", t_fifty - .1, .4, 0, dict(sec=.6)), ("hit", t_ten + .1, .4, 0, dict(pitch=196)), ("tap", t_500, .3, 0, dict())]
    return shot(d, layers, [mn], cam, [], shake=.15), fx


def s3(b, d):
    t_share = at_word(b, 3, "share", 3)
    t_slice = at_word(b, 3, "slice,", 3)
    t_say = at_word(b, 3, "say", 3)
    mn = man([[0, st("relaxed", head=-4)], [t_share, st("point", head=-6, brow=.5)], [t_say, st("shrug", head=4, brow=.9)], [d, st("shrug", head=6, brow=.8)]])
    sc = head("ONE SHARE") + pie(t_slice=t_slice - .3, t_say=t_say)
    layers = set_layers(sc, mn)
    cam = [[0, *two_shot(.95, 0, 30)], [t_slice, *board_cam(1.0, -30, 30), "inout"], [d, *board_cam(1.08, -40, 20), "lin"]]
    fx = [("paper", t_slice - .3, .4, 0, dict(sec=.4, crisp=.6)), ("tap", t_say, .3, 0, dict())]
    return shot(d, layers, [mn], cam, [], shake=.15), fx


def s4(b, d):
    t_whole = at_word(b, 4, "whole", 4)
    t_ctrl = at_word(b, 4, "control:", 4)
    t_plan = at_word(b, 4, "plan,", 4)
    t_costs = at_word(b, 4, "costs,", 4)
    t_cash = at_word(b, 4, "cash.", 4)
    mn = man([[0, st("relaxed", head=-4)], [t_whole, st("reach", head=2)], [t_ctrl, st("hold_up", head=-6, brow=.8)], [t_cash, st("point", head=-6, brow=.6)],
              [d, st("point", head=-8, brow=.6)]])
    sc = head("THE WHOLE COMPANY") + pie(t_slice=-5, t_say=-5, t_whole=t_whole,
                                        ticks=(("set the plan", t_plan - .2), ("cut costs", t_costs - .2), ("take the cash", t_cash - .3)))
    layers = set_layers(sc, mn)
    cam = [[0, *board_cam(1.0, -30, 30)], [d, *board_cam(1.1, 0, 20), "lin"]]
    fx = [("clink", t_whole, .4, 0, dict(glass=True)), ("hit", t_ctrl, .4, 0, dict(pitch=196)), ("tick", t_plan - .2, .4, 0, dict()),
          ("tick", t_costs - .2, .4, 0, dict()), ("ring", t_cash - .2, .3, 0, dict())]
    return shot(d, layers, [mn], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff on his face under the screen: the DEALS bar towers over COMPS and the gap is named."""
    t_13 = at_word(b, 5, "thirteen", 5)
    t_extra = at_word(b, 5, "extra", 5)
    t_prem = at_word(b, 5, "premium.", 5)
    t_30 = at_word(b, 5, "thirty", 5)
    mn = man([[0, st("relaxed", head=-6, brow=.4)], [t_13, st("point", head=-6, brow=.6)], [t_extra, st("hold_up", head=-6, brow=1, mouth=1)],
              [d, st("cheer", head=-4, brow=.8, mouth=1)]])
    sc = head("THE CONTROL PREMIUM") + bars(-5, t_comps=-5, t_deals=t_13, t_gap=t_extra, t_pct=t_30 - .1)
    layers = set_layers(sc, mn)
    # 6 Dec (yt_preview --clip, first render): second 29 read static; the camera now travels all through the payoff
    cam = [[0, *two_shot(.92, -20, -40)], [t_prem, *two_shot(1.08, 10, -10), "lin"],
           [d, cam_x(PX_ + 255, .8), cam_y(645, .8), .9, "inout"]]
    fx = [("hit", t_13 + .1, .45, 0, dict(pitch=196)), ("marker", t_extra, .4, 0, dict(sec=.5)), ("hit", t_30, .55, 0, dict(pitch=262)),
          ("stamp", t_30 + .5, .35, 0)]
    return shot(d, layers, [mn], cam, []), fx


def s6(b, d):
    t_12 = at_word(b, 6, "twelve", 6)
    t_prem = at_word(b, 6, "premium?", 6)
    mn = man([[0, st("relaxed", head=0)], [.4, st("point", head=-6, brow=.6)], [t_prem, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("q0", MX + 60, MY + 190, "Deals at 12x", 72, INK, t_12 - .3, t_12 + .5)
    sc += write("q1", MX + 60, MY + 300, "comps still $500M", 56, TEAL, t_12 + .6, t_12 + 1.2)
    sc += write("q2", MX + 60, MY + 410, "Premium = ?", 76, RED, t_prem - .3, t_prem + .4)
    layers = set_layers(sc, mn)
    cam = [[0, *board_cam(.8, -20, 130)], [d, *board_cam(1.0, 20, 100), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_12 - .3, .5, 0, dict(sec=.8)), ("marker", t_prem - .3, .5, 0, dict(sec=.7)), ("tap", t_fol + .9, .45, .2, dict())]
    return shot(d, layers, [mn], cam, [follow_ask(t_fol, d)]), fx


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
