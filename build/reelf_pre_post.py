"""
Reel, 7 Dec 2026, slot A (12:30 ET), Superday in 40s #7: an investor puts in $20 million for 20% of a startup. Is the
company worth $100 million or $80 million? The answer most people give ($100 million, before the deal) is struck out:
$20M / 20% = $100M is the value AFTER the money arrives (post-money), and it includes the investor's own $20M, now cash
in the company's bank. Take it out and the company was worth $80M before the deal (pre-money). A classic question in
growth equity, venture and tech banking interviews ("what is the difference between pre-money and post-money?").

Set: the deal room (reel_film.deal_room) with its ambient motion. Today's VISUAL improvement (the 5 and 6 Dec quality
log's open item): in every board shot the banker stands IN FRONT of the table beside the screen as a full-figure
presenter (reel_film.presenter, 1.5x scale on its own layer, about 500 px tall on screen against about 150 px of head
and shoulders above the table before), framed by reel_film.board_presenter_cam. The board draws the value as a stacked
column: founders' 80 (teal) under the investor's 20 (mustard), POST-MONEY $100M; the 20 lifts off into the table's cash
stack and leaves PRE-MONEY $80M.

Narrator: voice_clone.reel_voice("2026-12-07", "A") = HEART (the EMMA vs HEART test). No subtitles. The follow ask said
in the last line and shown. The startup and every amount are invented (an example, not advice).

Every number worked (checked in _check()):
    Post-money   $20M / 20%                     = $100M
    Pre-money    $100M - $20M                   = $80M
    Check        investor's share 20 / 100     = 20%; founders 80 / 100 = 80%
    Per share    8M founder shares, $80M / 8M   = $10; the investor's 2M new shares x $10 = $20M; 2M / 10M = 20%
Close (asked, not answered): $30M for 25%: post 30 / .25 = $120M, pre $90M.
Comment bonus: a $25M raise at $100M pre-money: post $125M, the investor owns 25 / 125 = 20%.

Hook candidates (7 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "Twenty million buys twenty percent. Worth a hundred million, or eighty?"   clash 4, number 5, you 2, length 5, send 4 = 20
    2. "$20M for 20%. What's the company worth?"                                clash 2, number 5, you 2, length 5, send 3 = 17
    3. "Your interviewer: pre-money or post-money?"                               clash 3, number 0, you 4, length 5, send 3 = 15
Chosen: 1 (performance.md 7 Dec: the best average watch of all, 18.4 s, is the perpetuity's two-amount choice "$2.5M
today, or $100K a year forever?"; today's hooks are both two-option choices with both amounts on screen from frame 0,
11 spoken words).

    python3 build/reelf_pre_post.py            stills (fast look)
    python3 build/reelf_pre_post.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, deal_room,
                       marker_text, film, full_frame_check, sound, follow_ask, presenter, board_presenter_cam,
                       INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w7-pre-post"
SERIES = "#7"
VOICE = reel_voice("2026-12-07", "A")
LINES = [
    "Twenty million buys twenty percent. Is it worth a hundred million, or eighty?",
    "Most people say a hundred million, before the deal. That's wrong.",
    "Twenty, divided by twenty percent, is a hundred million. But that's after the money arrives.",
    "Those hundred million include the investor's own twenty, now sitting in the bank.",
    "Take that cash out, and before the deal the company was worth eighty million.",
    "Eighty is the pre-money value. A hundred is the post-money. Same company, two moments.",
    "Your turn: thirty million for twenty five percent. What's the pre-money? Comment below, and follow for a new "
    "interview question every day.",
]
HOLDS = {4: .3}

LOOK = "modern_navy"
HX = 1000
SET, ANC = deal_room(hero_x=HX)
MX, MY, MW, MH = ANC["screen"]
PX_ = HX - 330                    # where he stands behind the table (hook and close-ups)
PRX = 620                         # where he stands as the presenter, in front of the table (board shots)
PXM = 2.4                         # board px per $1M: $100M = 240
BASE = MY + 420
POSTX, PREX, CW = MX + 440, MX + 150, 180


def _check():
    raise_, stake = 20, .20
    post = raise_ / stake
    assert abs(post - 100) < 1e-9
    pre = post - raise_
    assert pre == 80
    assert abs(raise_ / post - .20) < 1e-9 and abs(pre / post - .80) < 1e-9
    founder_sh, price = 8, pre / 8
    assert price == 10 and 2 * price == raise_ and abs(2 / (founder_sh + 2) - .20) < 1e-9
    assert abs(30 / .25 - 120) < 1e-9 and 30 / .25 - 30 == 90          # the close
    assert 100 + 25 == 125 and abs(25 / 125 - .20) < 1e-9              # the bonus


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


_N = [0]


def st(name, **o):
    return C.pose(name, **{**C.POSES.get(name, {}), **o})


def man(pose=None):
    _N[0] += 1
    p = pose or [[0, st("relaxed", head=-2)]]
    return C.actor(f"nb{_N[0]}", LOOK, pos=[[0, PX_, 1060]], pose_keys=p, dir=1, walk=False, seed=8, scale=1.0)


def pres(pose):
    _N[0] += 1
    return presenter(f"np{_N[0]}", LOOK, PRX, pose, seed=8)


def set_layers(board, man_, thought="", table_extra=""):
    z = {k: v[0] for k, v in SET.items()}
    return [lay(z["wall"], SET["wall"][1]), lay(z["board"], SET["board"][1] + board), lay(z["chairs"], SET["chairs"][1]),
            lay(z["floor"], SET["floor"][1]), lay(.8, man_["svg"]), lay(.82, thought), lay(z["table"], SET["table"][1] + table_extra)]


def pres_layers(board, pres_layer, table_extra=""):
    z = {k: v[0] for k, v in SET.items()}
    return [lay(z["wall"], SET["wall"][1]), lay(z["board"], SET["board"][1] + board), lay(z["chairs"], SET["chairs"][1]),
            lay(z["floor"], SET["floor"][1]), lay(z["table"], SET["table"][1] + TABLE_LIGHT + table_extra), pres_layer]


# 7 Dec: presenter framing shows the table front big; a warm light on it keeps it from reading as a dark band
# (full_frame_check failed the your-turn shot at side_dark .54)
TABLE_LIGHT = f'<rect x="{HX - 880}" y="939" width="1860" height="420" fill="#8A6A50" opacity=".38"/>'


def pcam(zoom=.45, dx=0, dy=0):
    zoom = round(zoom + .1, 3)          # 7 Dec stills: .45 left the presenter at about 360 px; +.1 gives about 550
    dx = max(-60, min(0, dx))          # 7 Dec stills: a wider pan took the presenter or the board's header out of the frame
    return board_presenter_cam(ANC["screen"], zoom, dx, dy)


def seg(x, lo, hi, col, label, t, lab_col="#fff", size=40):
    y, h = BASE - hi * PXM, (hi - lo) * PXM
    grow = C.kv(clip=[[0, 100, 0, 0, 0], [t, 100, 0, 0, 0], [t + .45, 0, 0, 0, 0, "out"]])
    return (f'<g {grow}>' + _r(x, y, CW, h, col, rx=3, sw=3)
            + T(x + CW / 2, y + h / 2 + size * .36, label, size, lab_col, anchor="middle", family="Serif") + '</g>')


def lift(inner, t):
    """The investor's block lifts off the column and leaves (to the table's cash)."""
    return f'<g {C.kv(translate=[[0, 0, 0], [t, 0, 0], [t + .7, 120, 260, "inout"]], opacity=[[0, 1], [t + .45, 1], [t + .75, 0]])}>{inner}</g>'


def column(x, label, t_base, founders=None, inv=None, inv_away=None, total=None, total_text="", total_col=INK):
    out = T(x + CW / 2, BASE + 40, label, 28, INK, anchor="middle", extra=f'letter-spacing="2" {fade(t_base)}')
    if founders is not None:
        out += seg(x, 0, 80, TEAL, "founders 80", founders, size=30)
    if inv is not None:
        blk = seg(x, 80, 100, MUSTARD, "investor 20", inv, lab_col=INK, size=28)
        out += lift(blk, inv_away) if inv_away is not None else blk
    if total is not None:
        top = 100 if inv is not None and inv_away is None else 80
        out += write(f"tot{x}", x + CW / 2, BASE - top * PXM - 18, total_text, 50, total_col, total, total + .5, anchor="middle")
    return out


def axis(t):
    return f'<path d="M{MX + 50},{BASE} L{MX + 640},{BASE}" stroke="{INK}" stroke-width="4" {fade(t)}/>'


def cash(n, t=None, label="INVESTOR'S $20M"):
    x = HX + 180
    s = "".join(_r(x, 905 - 26 * (k + 1), 170, 24, "#7DBF8A", rx=3, sw=2.6)
                + f'<rect x="{x + 70}" y="{905 - 26 * (k + 1)}" width="30" height="24" fill="#F2E6C8" stroke="{INK}" stroke-width="2"/>' for k in range(n))
    s += T(x + 85, 960, label, 26, "#F2E6C8", anchor="middle", extra='letter-spacing="1"')   # on the table front (behind the stack it hid under the screen)
    return s if t is None else f'<g {fade(t)}>{s}</g>'


def stamp_over(text, t, d, top, color=RED, size=150, rot=-8):
    from motion import A
    return A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:{size}px;color:{color};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">{text}</div>',
               "stamp", t, .35, rot=rot), "life", 0, d, style=f"position:absolute;left:0;right:150px;top:{top}px;text-align:center", fi=.01, fo=.2)


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_20 = at_word(b, 0, "twenty", 0)
    t_pct = at_word(b, 0, "percent.", 0)
    t_eighty = at_word(b, 0, "eighty?", 0)
    mn = man([[0, st("relaxed", head=-2)], [t_20, st("point", head=-6, brow=.5)], [t_pct, st("hold_up", head=-4, brow=.9)],
              [t_eighty, st("shrug", head=6, brow=1, mouth=1)], [d, st("shrug", head=8, brow=.9)]])
    hook_end = max(2.8, t_eighty + .45)
    sc = head("THE ROUND")
    sc += T(MX + 60, MY + 150, "INVESTOR PUTS IN", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h0", MX + 60, MY + 250, "$20M", 96, GREEN, hook_end, hook_end + .4)
    sc += T(MX + 420, MY + 150, "AND GETS", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h1", MX + 420, MY + 250, "20%", 96, TEAL, hook_end + .2, hook_end + .6)
    sc += write("h2", MX + 60, MY + 390, "Worth = ?", 80, RED, hook_end + .5, hook_end + 1.1)
    sc += f'<g {gone(hook_end - .1, .4)}><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#33406A"/></g>'
    layers = set_layers(sc, mn)
    cam = [[0, cam_x(PX_ + 150, .8), cam_y(800, .8), 1.12], [hook_end - .3, cam_x(PX_ + 120, .8), cam_y(760, .8), 1.34, "inout"],
           [hook_end + .5, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 50, .5), .35, "inout"],
           [d, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 30, .5), .40, "sine"]]
    over = [hook([[("$20M", True), (" buys ", False), ("20%.", True)], [("Worth ", False), ("$100M", True)], [("or ", False), ("$80M?", True)]],
                 at=0, d=hook_end, top=300, size=96, kicker=SERIES)]
    fx = [("clink", .15, .45, 0, dict(glass=True)), ("hit", t_20, .3, 0, dict(pitch=196)), ("hit", t_pct, .3, 0, dict(pitch=262)),
          ("hit", t_eighty, .35, 0, dict(pitch=330)), ("marker", hook_end + .1, .45, 0, dict(sec=.8))]
    return shot(d, layers, [mn], cam, over), fx


def s1(b, d):
    t_100 = at_word(b, 1, "hundred", 1)
    t_before = at_word(b, 1, "before", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    mn = man([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_100, st("shrug", head=-4, brow=.9)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PX_ + 40, 520
    thought = (f'<g {C.kv(opacity=[[0, 0], [t_100 - .4, 0], [t_100 - .1, 1]], translate=[[0, tx, ty + 20, 0, .42], [t_100 - .4, tx, ty + 20, 0, .42], [t_100, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-250" y="-100" width="500" height="210" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -18, "Worth $100M", 56, TEAL, anchor="middle", family="Serif")
               + T(0, 70, "before the deal", 46, INK, anchor="middle", family="Serif", extra=fade(t_before - .2, .2))
               + f'<path d="M-200,44 L200,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = set_layers("", mn, thought)
    cam = [[0, cam_x(PX_ + 40, .8), cam_y(660, .8), 1.5], [d, cam_x(PX_ + 44, .8), cam_y(652, .8), 1.6, "sine"]]
    fx = [("paper", t_100, .25, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [mn], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    t_div = at_word(b, 2, "divided", 2)
    t_100 = at_word(b, 2, "hundred", 2)
    t_after = at_word(b, 2, "after", 2)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_div, st("point", head=-8, brow=.5)], [t_100, st("hold_up", head=-6, brow=.7)],
                  [t_after, st("point", head=-10, brow=.9)], [d, st("point", head=-10, brow=.7)]])
    sc = head("WHAT THE DEAL SAYS")
    sc += write("d0", MX + 60, MY + 160, "$20M ÷ 20%", 54, INK, t_div - .2, t_div + .6)
    sc += write("d1", MX + 60, MY + 240, "= $100M", 54, GREEN, t_100 - .1, t_100 + .4)
    sc += axis(t_100) + column(POSTX, "AFTER", t_100, founders=t_100, inv=t_100 + .2)
    sc += write("d2", POSTX + CW / 2, BASE - 100 * PXM - 66, "POST-MONEY", 30, RED, t_after, t_after + .5, anchor="middle", family="Sans")
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.38, -50, 60)], [t_after, *pcam(.46, -20, 30), "inout"], [d, *pcam(.52, 0, 10), "lin"]]   # 7 Dec yt_preview: second 12 read static
    fx = [("marker", t_div - .2, .5, 0, dict(sec=.7)), ("hit", t_100, .4, 0, dict(pitch=196)), ("marker", t_after, .4, 0, dict(sec=.5))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s3(b, d):
    t_own = at_word(b, 3, "own", 3)
    t_bank = at_word(b, 3, "bank.", 3)
    a, pl = pres([[0, st("relaxed", head=-6)], [t_own, st("point", head=-8, brow=.6)], [t_bank, st("reach", head=4, brow=.5)], [d, st("reach", head=6)]])
    sc = head("POST-MONEY: $100M")
    sc += axis(-5) + column(POSTX, "AFTER", -5, founders=-5, inv=-5)
    # the investor's block ringed as it is named
    y20 = BASE - 100 * PXM
    sc += (f'<rect x="{POSTX - 12}" y="{y20 - 12}" width="{CW + 24}" height="{20 * PXM + 24}" rx="10" fill="none" stroke="{RED}" stroke-width="6" '
           f'{fade(t_own, .3)}/>')
    sc += f'<g {fade(t_own + .3)}>' + T(POSTX - 24, y20 + 20 * PXM / 2 + 12, "their cash", 34, RED, anchor="end", family="Serif") + '</g>'
    layers = pres_layers(sc, pl, table_extra=cash(4, t_bank - .2))
    cam = [[0, *pcam(.42, -40, 40)], [t_bank, *pcam(.50, -20, 120), "inout"], [d, *pcam(.54, 0, 130), "lin"]]
    fx = [("marker", t_own, .4, 0, dict(sec=.5)), ("clink", t_bank - .2, .45, 0, dict(glass=False)), ("tap", t_bank + .3, .3, 0, dict())]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s4(b, d):
    t_out = at_word(b, 4, "out,", 4)
    t_80 = at_word(b, 4, "eighty", 4)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_out - .2, st("reach", head=-4, brow=.6)], [t_80, st("hold_up", head=-8, brow=.9, mouth=1)],
                  [d, st("hold_up", head=-8, brow=.7)]])
    sc = head("TAKE THE CASH OUT")
    sc += axis(-5) + column(POSTX, "AFTER", -5, founders=-5, inv=-5, inv_away=t_out - .1)
    sc += column(PREX, "BEFORE", t_80 - .6, founders=t_80 - .5)
    sc += write("p80", PREX + CW / 2, BASE - 80 * PXM - 18, "$80M", 50, GREEN, t_80, t_80 + .5, anchor="middle")
    layers = pres_layers(sc, pl, table_extra=cash(4))
    cam = [[0, *pcam(.40, 0, 40)], [t_80, *pcam(.48, -30, 10), "inout"], [d, *pcam(.53, -50, 0), "lin"]]
    fx = [("paper", t_out - .1, .5, 0, dict(sec=.6, crisp=.6)), ("clink", t_out + .5, .4, 0, dict(glass=False)), ("hit", t_80, .45, 0, dict(pitch=196))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff: both columns named, then a push in on his face under them."""
    t_pre = at_word(b, 5, "pre-money", 5)
    t_post = at_word(b, 5, "post-money.", 5)
    t_same = at_word(b, 5, "same", 5)
    a, pl = pres([[0, st("relaxed", head=-6, brow=.4)], [t_pre - .3, st("point", head=-8, brow=.6)], [t_post, st("hold_up", head=-6, brow=1, mouth=1)],
                  [t_same, st("cheer", head=-4, brow=.8, mouth=1)], [d, st("cheer", head=-2, brow=.7, mouth=1)]])
    sc = head("SAME COMPANY, TWO MOMENTS")
    sc += axis(-5) + column(PREX, "BEFORE", -5, founders=-5) + column(POSTX, "AFTER", -5, founders=-5, inv=-5)
    sc += write("p80", PREX + CW / 2, BASE - 80 * PXM - 18, "$80M", 50, GREEN, -1, -.5, anchor="middle")
    sc += write("q0", PREX + CW / 2, BASE - 80 * PXM - 66, "PRE-MONEY", 30, RED, t_pre - .1, t_pre + .4, anchor="middle", family="Sans")
    sc += write("q1", POSTX + CW / 2, BASE - 100 * PXM - 66, "POST-MONEY", 30, RED, t_post - .2, t_post + .3, anchor="middle", family="Sans")
    sc += write("q2", POSTX + CW / 2, BASE - 100 * PXM - 18, "$100M", 50, INK, t_post, t_post + .4, anchor="middle")
    layers = pres_layers(sc, pl, table_extra=cash(4))
    cam = [[0, *pcam(.38, 0, -20)], [t_post + .2, *pcam(.48, -20, 30), "lin"],   # 7 Dec yt_preview: 32 to 33 static
           [d, *board_presenter_cam(ANC["screen"], .72, -200, 60), "inout"]]
    fx = [("marker", t_pre - .1, .4, 0, dict(sec=.5)), ("marker", t_post - .2, .4, 0, dict(sec=.5)), ("hit", t_same, .55, 0, dict(pitch=196)),
          ("stamp", t_same + .5, .35, 0)]
    return shot(d, layers, [a], cam, []), fx


def s6(b, d):
    t_30 = at_word(b, 6, "thirty", 6)
    t_pre = at_word(b, 6, "pre-money?", 6)
    a, pl = pres([[0, st("relaxed", head=0)], [.4, st("point", head=-8, brow=.6)], [t_pre, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("y0", MX + 60, MY + 180, "$30M buys 25%", 70, INK, t_30 - .2, t_30 + .8)
    sc += write("y1", MX + 60, MY + 320, "Pre-money = ?", 80, RED, t_pre - .3, t_pre + .4)
    layers = pres_layers(sc, pl, table_extra=cash(4))
    cam = [[0, *pcam(.34, -50, 90)], [d, *pcam(.50, 0, 20), "lin"]]   # 7 Dec yt_preview: 37 to 39 static
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_30 - .2, .6, 0, dict(sec=.9)), ("marker", t_pre - .3, .5, 0, dict(sec=.7)), ("tap", t_fol + .9, .45, .2, dict())]
    return shot(d, layers, [a], cam, [follow_ask(t_fol, d)]), fx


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
    mids = [round(s + d * k, 2) for s, d in zip(b["shot_starts"], b["durs"]) for k in (.15, .5, .8)]
    if "render" not in sys.argv:
        for p in work.glob("still-*.png"):
            p.unlink()
        pngs = C.stills(html, [0.0] + mids, work, "still", W, H)
        print(json.dumps([x for x in full_frame_check(pngs) if not x["ok"]], indent=0))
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
