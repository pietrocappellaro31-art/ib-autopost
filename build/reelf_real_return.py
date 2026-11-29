"""
Reel, 29 Nov 2026 (slot A, 12:30 ET): your savings earn 4%, inflation is 3%, tax is 25%: how much richer are you?
The answer most people give (1%, four minus three) is struck out; the real answer is zero, because the tax is charged
on all of the 4%, including the part inflation takes. Back in the interview room (last used 27 Nov, the Reel that
broke out), with the candidate now in a trouser suit (cine.LOOKS modern_suit_f, the 28 Nov next improvement).

Narrator: voice_clone.narrator(), EMMA (Kokoro bf_emma, 0.97) from 27 Nov to 4 Dec (Pietro, 27 Nov). No subtitles.
The follow ask said in the last line and shown. Voice and effects in the clean master; the Instagram file is the
library-music mix (build/yt_short_from_reel.py, Pietro 28 Nov). Characters, room and amounts are invented; the
rates are an example (said as such in the caption), not a forecast or advice.

Every number worked (one year, interest paid once and taxed as income in the same year; checked in _check()):
    Savings $10,000 at 4%: interest 10,000 x 0.04 = $400
    Tax at 25% on the interest: 400 x 0.25 = $100; kept 400 - 100 = $300 (after-tax rate 3%)
    Balance after a year: 10,000 + 300 = $10,300
    Prices up 3%: what cost $10,000 now costs 10,000 x 1.03 = $10,300
    Richer by: 10,300 - 10,300 = $0 (real after-tax return 10,300 / 10,300 - 1 = 0%)
    Wrong answer: 4% - 3% = 1% (the rough real return BEFORE tax: 10,400 / 10,300 - 1 = 0.97%)
Close (asked, not answered): inflation 4% instead: prices 10,000 x 1.04 = $10,400 against $10,300 kept: poorer, by
    $100 of buying power at the new prices (10,300 / 10,400 - 1 = -0.96%).
Comment bonus: same 4% and 3% in a tax-free account: 10,400 against 10,300, richer by $100 (about 1%).

Hook candidates (scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "Earn 4%. How much richer?"                                     clash 4, number 5, you 4, length 5, send 4 = 22
    2. "4% interest, 3% inflation. You made 1%? No."                   clash 5, number 5, you 3, length 3, send 4 = 20
    3. "Your savings earn 4%. You're richer by $0."                    gives the answer in 2 s (the standard forbids)
    4. "Superday: interest, inflation and tax in one question"         clash 2, number 1, you 2, length 3, send 3 = 11
Chosen: 1 on screen, the full question said in the first line.

Performance reading behind it (docs/daily/performance.json, 29 Nov 13:05 UTC): the home-desk rule-of-72 Reel (a
person's own money, a plain dollar amount first) reached 1,083 in 11 h with 14.0 s average watch; the trading-floor
down 50 / up 50 Reel stalled at 119 (8.6 s). The breakouts open on a concrete money question about YOUR money, so the
hook is in the second person and the story is about savings, not a company's statements.

    python3 build/reelf_real_return.py            stills (fast look)
    python3 build/reelf_real_return.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions,
                       interview_room, marker_text, film, full_frame_check, sound, follow_ask, INK, RED, TEAL, MUSTARD, GREEN, _r)

SLUG = "w3-real-return"
LINES = [
    "Superday. The interviewer asks: your savings earn four percent. Inflation is three percent, and tax is "
    "twenty-five percent. How much richer are you?",
    "Most candidates take the four, subtract the three, and say one percent. That's wrong.",
    "Take ten thousand dollars. Four percent is four hundred. Tax takes a quarter of that, so you keep three hundred.",
    "But prices rose three percent. What cost ten thousand dollars now costs ten thousand three hundred.",
    "You have ten thousand three hundred. You're richer by exactly zero.",
    "The tax was charged on all four percent, even the part inflation took.",
    "Your turn: inflation is four percent instead. Richer or poorer? Tell me in the comments, "
    "and follow for a new interview question every day.",
]
HOLDS = {4: .5}                    # a beat of air after the payoff

CAND, INTV = "modern_suit_f", "modern_navy"
BX, BY, BW, BH = 760, 220, 400, 480        # the whiteboard (layer z .55), above the two heads
BOARD = [("INTEREST", "4%", GREEN), ("INFLATION", "3%", RED), ("TAX", "25%", TEAL)]


def _check():
    interest = 10000 * .04
    tax = interest * .25
    kept = 10000 + interest - tax
    prices = 10000 * 1.03
    assert round(interest, 2) == 400 and round(tax, 2) == 100 and round(kept, 2) == 10300 and round(prices, 2) == 10300
    assert round(kept - prices, 6) == 0
    assert round(10400 / 10300 - 1, 4) == .0097                  # the wrong answer is the pre-tax rough real return
    assert round(10000 * 1.04, 2) == 10400 and round(10300 / 10400 - 1, 4) == -.0096   # the close
    assert 4 - 3 == 1


_check()


def room_layers(board_svg, cand, intv, thought="", extra_near=""):
    lay_, anc = interview_room()
    z = {k: v[0] for k, v in lay_.items()}
    layers = [lay(z["wall"], lay_["wall"][1]),
              lay(.55, _board_frame() + board_svg),
              lay(z["floor"], lay_["floor"][1]), lay(z["chairs"], lay_["chairs"][1]),
              lay(.8, cand["svg"] + intv["svg"]),
              lay(.82, thought),
              lay(z["table"], lay_["table"][1] + f'<g transform="translate(900,925)">{_folder()}</g>')]
    if extra_near:
        layers.append(lay(1.2, extra_near))
    return layers, anc


def _board_frame():
    return (_r(BX, BY, BW, BH, "#FBFAF7", rx=10, sw=5)
            + f'<rect x="{BX}" y="{BY + BH - 8}" width="{BW}" height="18" rx="4" fill="#9AA0A8" stroke="{INK}" stroke-width="3"/>'
            + _r(BX + BW - 120, BY + BH - 24, 64, 14, RED, rx=4, sw=2) + _r(BX + BW - 200, BY + BH - 24, 64, 14, TEAL, rx=4, sw=2))


def _folder():
    return (f'<g transform="skewX(-30)">{_r(-60, -10, 140, 10, "#2E4A5A", rx=2, sw=2.4)}</g>'
            + f'<g transform="translate(30,-10) skewX(-30)">{_r(-40, -6, 100, 6, "#F7F5F2", rx=1, sw=1.6)}</g>')


def board_svg(times, circle_at=None):
    """The three facts of the question; times[i] = (t0, t1) shot seconds when line i is inked, 'done' = already."""
    out = ""
    for i, ((lab, val, col), tt) in enumerate(zip(BOARD, times)):
        if tt is None:
            continue
        t0, t1 = (0, 0) if tt == "done" else tt
        y = BY + 92 + i * 140
        out += marker_text(f"bl{i}", BX + 26, y, lab, 34, INK, t0, t0 + (t1 - t0) * .55, weight=700)
        out += marker_text(f"bv{i}", BX + BW - 26, y + 20, val, 76, col, t0 + (t1 - t0) * .5, t1, anchor="end", family="Serif")
        if i < 2:
            out += f'<path d="M{BX + 26},{y + 62} L{BX + BW - 26},{y + 62}" stroke="#D9D3C7" stroke-width="3"/>'
    if circle_at is not None:
        y = BY + 92 + 2 * 140 - 6
        out += (f'<ellipse cx="{BX + BW / 2}" cy="{y}" rx="190" ry="60" fill="none" stroke="{RED}" stroke-width="7" '
                f'transform="rotate(-3 {BX + BW / 2} {y})" {C.kv(dash=[[0, 0], [circle_at, 0], [circle_at + .6, 1]])}/>')
    return out


_N = [0]


def seat(name, **o):
    return C.pose("seated", **{**C.POSES.get(name, {}), **o})


def people(t_talk=(), cand_pose=None, intv_pose=None, cand_seed=2, intv_seed=5):
    """Every shot gives its figures their own ids (the runtime animates the first element with an id)."""
    _N[0] += 1
    n = _N[0]
    ip = intv_pose or [[0, seat("talk_b", lean=10, head=4)]]
    for a, b in t_talk:                      # mouth and hands while he asks
        k = a
        while k < b:
            ip.append([round(k, 3), seat("talk_a", lean=12)])
            ip.append([round(k + .22, 3), seat("talk_b", lean=12)])
            k += .44
    ip.sort(key=lambda x: x[0])
    cp = cand_pose or [[0, seat("relaxed", head=2)]]
    cand = C.actor(f"cand{n}", CAND, pos=[[0, 760, 1060]], pose_keys=cp, dir=1, walk=False, seed=cand_seed, scale=1.0)
    intv = C.actor(f"intv{n}", INTV, pos=[[0, 1160, 1060]], pose_keys=ip, dir=-1, walk=False, seed=intv_seed, scale=1.0)
    return cand, intv


def T(x, y, text, size, fill=INK, anchor="start", weight=700, family="Sans", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="\'{family}\',sans-serif" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" {extra}>{text}</text>')


def fade(t, d=.25):
    return C.kv(opacity=[[0, 0], [t, 0], [t + d, 1]])


def count(c0, c1, ta, x, y, size, color, d=.9, anchor="end", pre="$"):
    return (f'<text x="{x}" y="{y}" font-family="\'Serif\',serif" font-weight="700" font-size="{size}" text-anchor="{anchor}" '
            f'fill="{color}" data-pre="{pre}" data-dec="0" {C.kv(count=[[0, c0], [ta, c0], [ta + d, c1, "lin"]])}>{pre}{c0:,}</text>')


# ----------------------------------------------------------------------------------------------- the desk insert

SX, SY = 640, 40                   # the savings statement on the table (layer z .8)
TX, TY = 1020, 780                 # the price tag (layer z .9), below the statement


def desk_world(rows, tag=None, verdict_at=None, kept_count=None):
    """A close shot on the table: her savings statement (rows inked as said) and a price tag for the same basket.
    rows: list of (t0, t1) or 'done' or None for the four statement rows. tag: (shown_at, count_at) or None."""
    wood = ('<rect x="-2600" y="-1600" width="7200" height="4200" fill="#8A6446"/>'
            + "".join(f'<path d="M-2600,{-1600 + k * 46} C-800,{-1580 + k * 46} 1200,{-1630 + k * 46} 4600,{-1600 + k * 46}" fill="none" '
                      f'stroke="#7A5639" stroke-width="{2 + (k % 3)}" opacity=".7"/>' for k in range(90)))
    sh_w, sh_h = 600, 470
    sheet = (f'<g transform="rotate(-2 {SX + sh_w / 2} {SY + sh_h / 2})">'
             + f'<rect x="{SX + 10}" y="{SY + 12}" width="{sh_w}" height="{sh_h}" fill="#000" opacity=".25"/>'
             + _r(SX, SY, sh_w, sh_h, "#FBFAF7", rx=4, sw=3)
             + T(SX + 34, SY + 66, "SAVINGS, ONE YEAR", 34, INK, extra='letter-spacing="3"')
             + f'<path d="M{SX + 34},{SY + 92} L{SX + sh_w - 34},{SY + 92}" stroke="{INK}" stroke-width="3"/>')
    data = [("Balance", "$10,000", INK), ("Interest (4%)", "+$400", GREEN), ("Tax (25%)", "-$100", RED), ("You have", "$10,300", TEAL)]
    for i, ((lab, val, col), tt) in enumerate(zip(data, rows)):
        if tt is None:
            continue
        t0, t1 = (-2, -2) if tt == "done" else tt
        y = SY + 170 + i * 88 + (14 if i == 3 else 0)
        sheet += marker_text(f"sr{i}", SX + 34, y, lab, 38, INK, t0, t0 + .45, family="Sans", weight=600 if i < 3 else 700)
        sheet += marker_text(f"sv{i}", SX + sh_w - 34, y, val, 50, col, t0 + .25, t1, anchor="end", family="Serif")
        if i == 2:
            sheet += f'<path d="M{SX + 34},{y + 30} L{SX + sh_w - 34},{y + 30}" stroke="{INK}" stroke-width="3" {C.kv(opacity=[[0, 0], [t1, 0], [t1 + .2, 1]])}/>'
    if kept_count is not None:     # the kept $300 ticking into the balance as it is said
        sheet += ""
    sheet += "</g>"
    near = ""
    if tag is not None:
        shown, c_at = tag
        tg = (f'<g transform="rotate(4)">'
              f'<path d="M-40,-150 L300,-150 L300,150 L-40,150 L-150,0 Z" fill="#F2E6D0" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
              f'<circle cx="-90" cy="0" r="16" fill="#8A6446" stroke="{INK}" stroke-width="4"/>'
              + T(-60, -78, "WHAT $10,000", 32, INK, extra='letter-spacing="2"') + T(-60, -38, "BOUGHT", 32, INK, extra='letter-spacing="2"')
              + T(-60, 6, "LAST YEAR", 26, INK, weight=600, extra=f'letter-spacing="2" {C.kv(opacity=[[0, .7], [c_at, .7], [c_at + .15, 0]])}')
              + T(-60, 6, "NOW", 30, RED, weight=700, extra=f'letter-spacing="2" {fade(c_at, .15)}')
              + f'<g {fade(c_at + .1, .2)}>' + T(130, -176, "+3%", 64, "#FFB4A6", anchor="middle", family="Serif", extra=f'stroke="{INK}" stroke-width="3" paint-order="stroke"') + '</g>'
              + count(10000, 10300, c_at, 284, 104, 84, RED, d=1.0)
              + "</g>")
        # 29 Nov (yt_preview: static seconds once the camera settled): the tag swings gently on its string after landing
        sway = [[round(shown + .5 + k * .7, 3), TX, TY, (1.6 if k % 2 else -1.6) * (.6 if k else 0), 1, "sine"] for k in range(16)]
        near += (f'<g {C.kv(translate=[[0, TX, TY + 700, -8, 1], [shown, TX, TY + 700, -8, 1], [shown + .5, TX, TY, 0, 1, "out"]] + sway[1:])}>{tg}</g>')
    if verdict_at is not None:
        t = verdict_at
        near += (f'<g {C.kv(opacity=[[0, 0], [t, 0], [t + .15, 1]], translate=[[0, 760, 840, 0, .6], [t, 760, 840, 0, .6], [t + .35, 760, 840, 0, 1.2, "out"]])}>'
                 + T(0, -70, "RICHER BY", 40, "#F7F5F2", anchor="middle", extra=f'letter-spacing="4" stroke="{INK}" stroke-width="3" paint-order="stroke"')
                 + T(0, 60, "$0", 150, MUSTARD, anchor="middle", family="Serif", extra=f'stroke="{INK}" stroke-width="5" paint-order="stroke"')
                 + "</g>")
    return [lay(.5, wood), lay(.8, sheet), lay(.9, near)]


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t4 = at_word(b, 0, "four", 0)
    t3 = at_word(b, 0, "three", 0)
    t25 = at_word(b, 0, "twenty-five", 0)
    t_rich = at_word(b, 0, "richer", 0)
    cand, intv = people(t_talk=[(at_word(b, 0, "asks:", 0), t_rich + .4)],
                        cand_pose=[[0, seat("relaxed", head=2)], [t_rich, seat("concern", head=6, lean=6)], [d, seat("concern", head=8, lean=6)]])
    layers, anc = room_layers(board_svg([(t4 - .1, t4 + .7), (t3 - .1, t3 + .7), (t25 - .1, t25 + .8)]), cand, intv)
    cam = [[0, cam_x(1130, .8), cam_y(760, .8), 1.75], [max(1.4, t4 - .9), cam_x(1110, .8), cam_y(740, .8), 1.6, "sine"],
           [t4 + .1, cam_x(960, .8), cam_y(730, .8), 1.02, "inout"], [d, cam_x(960, .8), cam_y(720, .8), 1.08, "sine"]]
    over = [hook([[("Earn ", False), ("4%.", True)], [("How much", False)], [("richer?", True)]], at=0, d=max(2.6, t4 - .9), top=230, size=120)]
    fx = [("marker", t4 - .1, .45, .2, dict(sec=.7)), ("marker", t3 - .1, .45, .2, dict(sec=.7)), ("marker", t25 - .1, .45, .2, dict(sec=.8)),
          ("hit", t_rich, .3, 0, dict(pitch=262))]
    return shot(d, layers, [cand, intv], cam, over, tin=("cut", 0)), fx


def s1(b, d):
    t_one = at_word(b, 1, "one", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    cp = [[0, seat("relaxed", head=0, mouth=1, brow=.6)], [t_one, seat("shrug", mouth=1, brow=.8)],
          [t_wrong, seat("concern")], [d, seat("concern", head=8)]]
    cand, intv = people(cand_pose=cp)
    tx, ty = 800, 590
    thought = (f'<g {C.kv(opacity=[[0, 0], [t_one - .1, 0], [t_one + .2, 1]], translate=[[0, tx, ty + 20, 0, .42], [t_one - .1, tx, ty + 20, 0, .42], [t_one + .35, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="40" cy="190" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="20" cy="150" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-210" y="-90" width="420" height="200" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -14, "4% - 3%", 46, INK, anchor="middle", family="Serif")
               + T(0, 78, "= 1%", 92, INK, anchor="middle", family="Serif")
               + f'<path d="M-170,40 L170,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers, anc = room_layers(board_svg(["done"] * 3), cand, intv, thought)
    cam = [[0, cam_x(780, .8), cam_y(720, .8), 2.0], [d, cam_x(785, .8), cam_y(715, .8), 2.12, "sine"]]
    from motion import A
    over = [A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:150px;color:{RED};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">WRONG</div>',
                "stamp", t_wrong, .35, rot=-8), "life", 0, d, style="position:absolute;left:0;right:150px;top:760px;text-align:center", fi=.01, fo=.2)]
    fx = [("paper", t_one, .25, -.3, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [cand, intv], cam, over, tin=("cut", 0)), fx


def s2(b, d):
    t_ten = at_word(b, 2, "ten", 2)
    t_400 = at_word(b, 2, "hundred.", 2)
    t_tax = at_word(b, 2, "tax", 2)
    t_keep = at_word(b, 2, "keep", 2)
    rows = [(t_ten, t_ten + .8), (t_400 - .5, t_400 + .3), (t_tax, t_tax + .9), (t_keep, t_keep + 1.0)]
    layers = desk_world(rows)
    cam = [[0, cam_x(940, .8), cam_y(290, .8), 1.0], [d, cam_x(945, .8), cam_y(300, .8), 1.08, "sine"]]
    fx = [("paper", .05, .3, 0, dict(sec=.5, crisp=.8))] + [("marker", r[0], .5, -.1, dict(sec=.8)) for r in rows]
    return shot(d, layers, [], cam, [], tin=("cut", 0), shake=.15, vig=.3), fx


def s3(b, d):
    t_prices = at_word(b, 3, "prices", 3)
    t_costs = at_word(b, 3, "costs", 3)
    layers = desk_world(["done"] * 4, tag=(t_prices - .3, t_costs + .2))
    cam = [[0, cam_x(945, .8), cam_y(300, .8), 1.08], [t_prices + .2, cam_x(1040, .85), cam_y(610, .85), .64, "inout"],
           [d, cam_x(1020, .85), cam_y(612, .85), .69, "sine"]]
    fx = [("paper", t_prices - .2, .35, .2, dict(sec=.4, crisp=.7)), ("tick", t_costs + .2, .4, .2, dict())]
    return shot(d, layers, [], cam, [], tin=("cut", 0), shake=.15, vig=.3), fx


def s4(b, d):
    t_have = at_word(b, 4, "have", 4)
    t_zero = at_word(b, 4, "zero.", 4)
    layers = desk_world(["done"] * 4, tag=(-2, -1), verdict_at=t_zero)
    # an equals sign between the two $10,300s, drawn as she says "you have"
    cam = [[0, cam_x(1020, .85), cam_y(612, .85), .69], [t_zero, cam_x(1035, .85), cam_y(618, .85), .66, "inout"], [d, cam_x(1030, .85), cam_y(620, .85), .7, "sine"]]
    fx = [("tap", t_have, .35, 0, dict()), ("hit", t_zero, .55, 0, dict(pitch=196))]
    return shot(d, layers, [], cam, [], tin=("cut", 0), shake=.15, vig=.3), fx


def s5(b, d):
    t_tax = at_word(b, 5, "tax", 5)
    cp = [[0, seat("relaxed", mouth=1, brow=.5, head=-2)], [d, seat("relaxed", mouth=1, brow=.6, head=-4)]]
    ip = [[0, seat("relaxed", head=4)], [t_tax, seat("relaxed", head=12, mouth=1)], [t_tax + .35, seat("relaxed", head=0, mouth=1)],
          [t_tax + .7, seat("relaxed", head=12, mouth=1)], [d, seat("relaxed", head=2, mouth=1)]]
    cand, intv = people(cand_pose=cp, intv_pose=ip)
    layers, anc = room_layers(board_svg(["done"] * 3, circle_at=t_tax + .1), cand, intv)
    cam = [[0, cam_x(960, .8), cam_y(750, .8), 1.0], [d, cam_x(960, .8), cam_y(735, .8), 1.1, "sine"]]
    fx = [("marker", t_tax + .1, .45, .2, dict(sec=.6))]
    return shot(d, layers, [cand, intv], cam, [], tin=("cut", 0)), fx


def s6(b, d):
    t_inf = at_word(b, 6, "inflation", 6)
    t_q = at_word(b, 6, "richer", 6)
    ip = [[0, seat("relaxed", head=0)], [t_inf - .2, seat("point", lean=8, head=-4, brow=.6)], [d, seat("point", lean=8, head=-6, brow=.6)]]
    cand, intv = people(intv_pose=ip)
    wipe = (f'<rect x="{BX + 6}" y="{BY + 6}" width="{BW - 12}" height="{BH - 30}" fill="#FBFAF7" '
            f'{C.kv(clip=[[0, 0, 100, 0, 0], [.1, 0, 100, 0, 0], [.7, 0, 0, 0, 0, "inout"]])}/>')
    nxt = (marker_text("ni0", BX + 26, BY + 110, "INFLATION", 44, INK, t_inf, t_inf + .5, weight=700)
           + marker_text("ni1", BX + BW - 26, BY + 200, "4%", 84, RED, t_inf + .4, t_inf + .9, anchor="end", family="Serif")
           + marker_text("ni2", BX + 26, BY + 330, "RICHER?", 66, TEAL, t_q, t_q + .6, family="Serif"))
    layers, anc = room_layers(board_svg(["done"] * 3) + wipe + nxt, cand, intv)
    cam = [[0, cam_x(1030, .8), cam_y(700, .8), 1.15], [d, cam_x(1040, .8), cam_y(690, .8), 1.28, "sine"]]
    t_fol = at_word(b, 6, "follow", 6)
    over = [follow_ask(t_fol, d)]
    fx = [("paper", .1, .3, .1, dict(sec=.6, crisp=.4)), ("marker", t_inf, .5, .1, dict(sec=.9)), ("marker", t_q, .5, .1, dict(sec=.6)),
          ("tap", t_fol + .9, .45, .2, dict())]
    return shot(d, layers, [cand, intv], cam, over, tin=("cut", 0)), fx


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
