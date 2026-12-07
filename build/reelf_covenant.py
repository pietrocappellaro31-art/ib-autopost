"""
Reel, 7 Dec 2026, slot B (18:00 ET), Superday in 40s #8: EBITDA drops 20% and the debt stays the same. Why is the bank
calling? The answer most people give (leverage goes from 5 times to 6, still inside a 6x limit) is struck out: leverage
is debt divided by EBITDA, so a smaller number underneath pushes the ratio up by more than 20%: 500 / 80 = 6.25x, over
the loan's 6x limit. The covenant is broken. A leveraged finance and restructuring classic ("walk me through a leverage
covenant"; "what happens to leverage if EBITDA falls?").

Set: the factory (reel_film.factory), whose belt and robot arm keep working through the story. Today's VISUAL
improvement: the woman presents every board shot as a full figure in front of the bench (reel_film.presenter, about 500
px tall on screen against about 150 px of head and shoulders over the table before), and a NEW drawn diagram: a
leverage GAUGE (a dial from 0x to 8x with a red zone past the 6x limit) whose needle swings as the ratio is said, the
ratio counting up from 5.00x to 6.25x on the dial.

Narrator: voice_clone.reel_voice("2026-12-07", "B") = EMMA (the EMMA vs HEART test). No subtitles. The follow ask said in
the last line and shown. The company, the loan and every amount are invented (an example, not advice); the 6x limit is
this example loan's rule (said in the Reel), not a market figure.

Every number worked (checked in _check()):
    Today        debt $500M / EBITDA $100M        = 5.00x  (limit 6x: inside)
    EBITDA -20%  $100M x 0.8                       = $80M
    After        $500M / $80M                     = 6.25x  (wrong answer: 5 x 1.2 = 6x; the ratio rises 25%, not 20%)
Close (asked, not answered): back to 6x needs debt of 6 x 80 = $480M: repay $20M.
Comment bonus: at what EBITDA does $500M of debt hit exactly 6x? 500 / 6 = $83.3M (a 16.7% fall).

Hook candidates (7 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "EBITDA drops twenty percent, debt stays put. Why is the bank calling?"   clash 4, number 5, you 2, length 5, send 4 = 20
    2. "Leverage 5x, limit 6x. EBITDA falls 20%. Safe?"                          clash 3, number 5, you 2, length 4, send 3 = 17
    3. "Your interviewer: what happens to leverage when EBITDA falls?"           clash 2, number 0, you 4, length 5, send 3 = 14
Chosen: 1 (12 spoken words; dollar or percent amount and a question in the first line, as every breakout since 23 Nov).

    python3 build/reelf_covenant.py            stills (fast look)
    python3 build/reelf_covenant.py render     the Reel, its clean master and checks
"""

import json
import math
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, factory,
                       marker_text, film, full_frame_check, sound, follow_ask, presenter, board_presenter_cam,
                       INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "w7-covenant"
SERIES = "#8"
VOICE = reel_voice("2026-12-07", "B")
LINES = [
    "EBITDA drops twenty percent, debt stays put. Why is the bank calling?",
    "Most people say leverage goes from five times to six. Still fine. That's wrong.",
    "The loan has a rule: debt can't be more than six times EBITDA. Five hundred million of debt, over a hundred of "
    "EBITDA: five times.",
    "Now EBITDA drops twenty percent, to eighty million.",
    "But that is the bottom of the fraction, and a smaller bottom pushes the ratio up faster.",
    "Five hundred over eighty: six and a quarter times. Over the limit. The covenant is broken.",
    "Your turn: how much debt must it repay to get back to six times? Comment below, and follow for a new interview "
    "question every day.",
]
HOLDS = {5: .4}

LOOK = "modern_suit_f"
HX = 1000
SET, ANC = factory(hero_x=HX)
MX, MY, MW, MH = ANC["screen"]
PX_ = HX - 330
PRX = 620
GX, GY, GR = MX + 455, MY + 405, 150          # the gauge: centre and radius (board units)
GMAX = 8.0


def _check():
    debt, e0, limit = 500, 100, 6
    assert debt / e0 == 5.0 and debt / e0 <= limit
    e1 = e0 * .8
    assert e1 == 80
    lev1 = debt / e1
    assert lev1 == 6.25 and lev1 > limit
    assert 5 * 1.2 == 6.0                                   # the wrong answer
    assert abs(lev1 / 5.0 - 1.25) < 1e-9                    # the ratio rises 25%
    assert limit * e1 == 480 and debt - limit * e1 == 20    # the close
    assert abs(debt / limit - 83.333) < .001 and abs(1 - (debt / limit) / e0 - .16667) < .0001   # the bonus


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


def woman(pose=None):
    _N[0] += 1
    p = pose or [[0, st("relaxed", head=-2)]]
    return C.actor(f"cw{_N[0]}", LOOK, pos=[[0, PX_, 1060]], pose_keys=p, dir=1, walk=False, seed=7, scale=1.0)


def pres(pose):
    _N[0] += 1
    return presenter(f"cp{_N[0]}", LOOK, PRX, pose, seed=7)


def set_layers(board, wm, thought=""):
    z = {k: v[0] for k, v in SET.items()}
    return [lay(z["wall"], SET["wall"][1]), lay(z["board"], SET["board"][1] + board), lay(z["floor"], SET["floor"][1]),
            lay(z["line"], SET["line"][1]), lay(.8, wm["svg"]), lay(.82, thought), lay(z["bench"], SET["bench"][1])]


def pres_layers(board, pres_layer):
    z = {k: v[0] for k, v in SET.items()}
    return [lay(z["wall"], SET["wall"][1]), lay(z["board"], SET["board"][1] + board), lay(z["floor"], SET["floor"][1]),
            lay(z["line"], SET["line"][1]), lay(z["bench"], SET["bench"][1]), pres_layer]


def pcam(zoom=.45, dx=0, dy=0):
    zoom = round(zoom + .1, 3)          # 7 Dec stills: .45 left the presenter at about 360 px; +.1 gives about 550
    dx = max(-60, min(0, dx))          # 7 Dec stills: a wider pan took the presenter or the board's header out of the frame
    return board_presenter_cam(ANC["screen"], zoom, dx, dy)


def ang(x):
    """Gauge angle in degrees for a ratio x (0x points left, GMAX right, up through the top)."""
    return -180 + min(x, GMAX) / GMAX * 180


def arc(x0, x1, r, col, w):
    a0, a1 = math.radians(ang(x0)), math.radians(ang(x1))
    p0 = (GX + r * math.cos(a0), GY + r * math.sin(a0))
    p1 = (GX + r * math.cos(a1), GY + r * math.sin(a1))
    return f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{r},{r} 0 0 1 {p1[0]:.1f},{p1[1]:.1f}" fill="none" stroke="{col}" stroke-width="{w}"/>'


def gauge(t_show, needle):
    """The leverage gauge: a dial 0x to 8x, the red zone past the 6x limit, ticks, and a needle keyed by `needle`
    ([[t, ratio], ...]) with the ratio counting on the dial's face."""
    out = arc(0, 6, GR, "#D9D4C8", 26) + arc(6, 8, GR, RED, 26)
    for k in range(0, 9, 2):
        a = math.radians(ang(k))
        x0, y0 = GX + (GR - 34) * math.cos(a), GY + (GR - 34) * math.sin(a)
        x1, y1 = GX + (GR + 16) * math.cos(a), GY + (GR + 16) * math.sin(a)
        out += f'<path d="M{x0:.1f},{y0:.1f} L{x1:.1f},{y1:.1f}" stroke="{INK}" stroke-width="4"/>'
        out += T(GX + (GR - 56) * math.cos(a), GY + (GR - 56) * math.sin(a) + 10, f"{k}x", 26, INK, anchor="middle")
    a6 = math.radians(ang(6))      # 7 Dec render: "LIMIT 6x" over the red arc; now "LIMIT" just outside the 6x tick
    out += T(GX + (GR + 30) * math.cos(a6) + 4, GY + (GR + 30) * math.sin(a6) - 4, "LIMIT", 24, RED, extra='letter-spacing="1"')
    keys = [[k[0], GX, GY, ang(k[1])] + list(k[2:]) for k in needle]
    out += (f'<g {C.kv(translate=keys)}><path d="M-14,0 L{GR - 30},0" stroke="{INK}" stroke-width="10" stroke-linecap="round"/></g>'
            f'<circle cx="{GX}" cy="{GY}" r="18" fill="{INK}"/>')
    cnt = [[k[0], k[1]] + list(k[2:]) for k in needle]
    out += (f'<text x="{GX}" y="{GY - GR - 34}" font-family="\'Serif\',serif" font-weight="700" font-size="54" text-anchor="middle" '
            f'fill="{INK}" data-dec="2" data-suf="x" {C.kv(count=cnt)}>5.00x</text>')
    return f'<g {fade(t_show, .3)}>{out}</g>'


def fraction(t, e_top=None, e_new=None, t_strike=None):
    """DEBT 500 over EBITDA 100 on the board's left; e_new writes 80 beside a struck 100."""
    x = MX + 60
    out = f'<g {fade(t, .3)}>' + T(x, MY + 140, "DEBT", 28, INK, extra='letter-spacing="2" opacity=".7"')
    out += T(x, MY + 200, "$500M", 60, RED, family="Serif")
    out += f'<path d="M{x},{MY + 226} L{x + 220},{MY + 226}" stroke="{INK}" stroke-width="5"/>'
    out += T(x, MY + 290, "$100M", 60, TEAL, family="Serif")
    out += T(x, MY + 330, "EBITDA", 28, INK, extra='letter-spacing="2" opacity=".7"') + '</g>'
    if t_strike is not None:
        out += f'<path d="M{x - 6},{MY + 270} L{x + 200},{MY + 252}" stroke="{RED}" stroke-width="9" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_strike, 0], [t_strike + .3, 1]])}/>'
    if e_new is not None:
        out += write("e80", x + 40, MY + 400, "$80M", 64, TEAL, e_new, e_new + .45)
    return out


def stamp_over(text, t, d, top, color=RED, size=150, rot=-8):
    from motion import A
    return A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:{size}px;color:{color};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">{text}</div>',
               "stamp", t, .35, rot=rot), "life", 0, d, style=f"position:absolute;left:0;right:150px;top:{top}px;text-align:center", fi=.01, fo=.2)


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    t_drops = at_word(b, 0, "drops", 0)
    t_put = at_word(b, 0, "put.", 0)
    t_call = at_word(b, 0, "calling?", 0)
    wm = woman([[0, st("relaxed", head=-2)], [t_drops, st("point", head=-6, brow=.5)], [t_put, st("hold_up", head=-4, brow=.9)],
                [t_call, st("shrug", head=6, brow=1, mouth=1)], [d, st("shrug", head=8, brow=.9)]])
    hook_end = max(2.8, t_call + .45)
    sc = head("THE LOAN")
    sc += T(MX + 60, MY + 150, "EBITDA", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h0", MX + 60, MY + 250, "-20%", 96, RED, hook_end, hook_end + .4)
    sc += T(MX + 400, MY + 150, "DEBT", 34, INK, extra='letter-spacing="3" opacity=".7"')
    sc += write("h1", MX + 400, MY + 250, "same", 96, TEAL, hook_end + .2, hook_end + .6)
    sc += write("h2", MX + 60, MY + 390, "Bank calls?", 80, RED, hook_end + .5, hook_end + 1.1)
    sc += f'<g {gone(hook_end - .1, .4)}><rect x="{MX}" y="{MY}" width="{MW}" height="{MH}" fill="#33406A"/></g>'
    layers = set_layers(sc, wm)
    cam = [[0, cam_x(PX_ + 150, .8), cam_y(800, .8), 1.12], [hook_end - .3, cam_x(PX_ + 120, .8), cam_y(760, .8), 1.34, "inout"],
           [hook_end + .5, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 50, .5), .35, "inout"],
           [d, cam_x(MX + MW / 2 + 40, .5), cam_y(MY + MH / 2 + 30, .5), .40, "sine"]]
    over = [hook([[("EBITDA ", False), ("-20%.", True)], [("Debt ", False), ("the same.", True)], [("Why is the bank", False)], [("calling?", True)]],
                 at=0, d=hook_end, top=300, size=92, kicker=SERIES)]
    fx = [("clink", .15, .45, 0, dict(glass=False)), ("hit", t_drops, .3, 0, dict(pitch=196)), ("hit", t_put, .3, 0, dict(pitch=262)),
          ("hit", t_call, .35, 0, dict(pitch=330)), ("marker", hook_end + .1, .45, 0, dict(sec=.8))]
    return shot(d, layers, [wm], cam, over), fx


def s1(b, d):
    t_five = at_word(b, 1, "five", 1)
    t_fine = at_word(b, 1, "fine.", 1)
    t_wrong = at_word(b, 1, "wrong.", 1)
    wm = woman([[0, st("relaxed", head=0, mouth=1, brow=.6)], [t_five, st("shrug", head=-4, brow=.9)], [t_wrong, st("concern")], [d, st("concern", head=8)]])
    tx, ty = PX_ + 40, 520
    thought = (f'<g {C.kv(opacity=[[0, 0], [t_five - .4, 0], [t_five - .1, 1]], translate=[[0, tx, ty + 20, 0, .42], [t_five - .4, tx, ty + 20, 0, .42], [t_five, tx, ty, 0, .6, "out"]])}>'
               f'<circle cx="-40" cy="200" r="12" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="-20" cy="160" r="20" fill="#fff" stroke="{INK}" stroke-width="4"/>'
               f'<rect x="-250" y="-100" width="500" height="210" rx="90" fill="#fff" stroke="{INK}" stroke-width="5"/>'
               + T(0, -18, "5x → 6x", 60, TEAL, anchor="middle", family="Serif")
               + T(0, 70, "still fine", 50, INK, anchor="middle", family="Serif", extra=fade(t_fine - .3, .2))
               + f'<path d="M-200,44 L200,0" stroke="{RED}" stroke-width="16" stroke-linecap="round" {C.kv(dash=[[0, 0], [t_wrong, 0], [t_wrong + .3, 1]])}/></g>')
    layers = set_layers("", wm, thought)
    cam = [[0, cam_x(PX_ + 40, .8), cam_y(660, .8), 1.5], [d, cam_x(PX_ + 44, .8), cam_y(652, .8), 1.6, "sine"]]
    fx = [("paper", t_five, .25, 0, dict(sec=.3, crisp=.6)), ("stamp", t_wrong, .55, 0), ("quill", t_wrong, .3, 0, dict(sec=.3, rate=4))]
    return shot(d, layers, [wm], cam, [stamp_over("WRONG", t_wrong, d, 1060)]), fx


def s2(b, d):
    t_rule = at_word(b, 2, "rule:", 2)
    t_six = at_word(b, 2, "six", 2)
    t_500 = at_word(b, 2, "five", 2)
    t_x5 = at_word(b, 2, "five", 2, nth=2)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_rule, st("point", head=-8, brow=.5)], [t_500, st("hold_up", head=-6, brow=.6)],
                  [t_x5, st("point", head=-10, brow=.7)], [d, st("point", head=-10, brow=.6)]])
    sc = head("THE LOAN'S RULE")
    sc += fraction(t_500 - .2)
    sc += gauge(t_x5 - .35, [[0, 0], [t_x5 - .3, 0], [t_x5 + .5, 5.0, "out"], [d, 5.0]])   # 7 Dec stills: no 0.00x held on screen
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.42, -20, 40)], [t_500, *pcam(.45, 0, 20), "inout"], [d, *pcam(.47, 20, 10), "sine"]]
    fx = [("marker", t_rule, .5, 0, dict(sec=.7)), ("tap", t_six, .3, 0, dict()), ("tap", t_x5 - .35, .25, 0, dict()), ("hit", t_500, .4, 0, dict(pitch=131)),
          ("tick", t_x5, .35, 0, dict()), ("hit", t_x5 + .4, .4, 0, dict(pitch=196))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s3(b, d):
    t_drops = at_word(b, 3, "drops", 3)
    t_80 = at_word(b, 3, "eighty", 3)
    a, pl = pres([[0, st("relaxed", head=-6)], [t_drops, st("concern", head=-6)], [t_80, st("point", head=-8, brow=.8)], [d, st("point", head=-8, brow=.6)]])
    sc = head("EBITDA FALLS")
    sc += fraction(-5, t_strike=t_drops + .2, e_new=t_80 - .1)
    sc += gauge(-5, [[0, 5.0]])
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.46, -60, 30)], [t_80, *pcam(.50, -100, 40), "inout"], [d, *pcam(.52, -110, 40), "lin"]]
    fx = [("paper", t_drops + .2, .4, 0, dict(sec=.4, crisp=.6)), ("marker", t_80 - .1, .45, 0, dict(sec=.5))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s4(b, d):
    t_bottom = at_word(b, 4, "bottom", 4)
    t_up = at_word(b, 4, "up", 4)
    t_fast = at_word(b, 4, "faster.", 4)
    a, pl = pres([[0, st("relaxed", head=-4)], [t_bottom, st("point", head=-6, brow=.6)], [t_up, st("hold_up", head=-8, brow=.9)], [d, st("hold_up", head=-8, brow=.7)]])
    sc = head("SMALLER BOTTOM, BIGGER RATIO")
    sc += fraction(-5, t_strike=-5, e_new=-5)
    x = MX + 60
    sc += (f'<rect x="{x - 14}" y="{MY + 340}" width="230" height="80" rx="12" fill="none" stroke="{RED}" stroke-width="6" {fade(t_bottom, .3)}/>')
    sc += gauge(-5, [[0, 5.0]])     # 7 Dec stills: no in-between reading held on screen (5.7x is no number of the story)
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.44, -40, 30)], [t_up, *pcam(.47, 40, 20), "inout"], [d, *pcam(.49, 60, 10), "lin"]]
    fx = [("marker", t_bottom, .4, 0, dict(sec=.5)), ("clank", t_up, .3, 0, dict(pitch=220))]
    return shot(d, layers, [a], cam, [], shake=.15), fx


def s5(b, d):
    """The payoff: the needle swings into the red, then a push in on her face."""
    t_over = at_word(b, 5, "over", 5)
    t_q = at_word(b, 5, "quarter", 5)
    t_lim = at_word(b, 5, "limit.", 5)
    t_brk = at_word(b, 5, "broken.", 5)
    a, pl = pres([[0, st("relaxed", head=-6, brow=.4)], [t_over, st("point", head=-8, brow=.6)], [t_q, st("hold_up", head=-6, brow=1, mouth=1)],
                  [t_brk, st("concern", head=-2, brow=1, mouth=1)], [d, st("concern", head=0, brow=.9)]])
    sc = head("500 / 80")
    sc += fraction(-5, t_strike=-5, e_new=-5)
    sc += gauge(-5, [[0, 5.0], [t_over, 5.0], [t_q + .2, 6.25, "out"], [d, 6.25]])
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.45, 20, 10)], [t_lim, *pcam(.48, 40, 20), "lin"], [d, *board_presenter_cam(ANC["screen"], .72, -200, 60), "inout"]]
    fx = [("marker", t_over, .4, 0, dict(sec=.4)), ("tick", t_q - .2, .32, 0, dict()), ("tick", t_q, .36, 0, dict()), ("clank", t_lim - .1, .35, 0, dict()), ("hit", t_lim, .5, 0, dict(pitch=147)),
          ("stamp", t_brk, .4, 0)]
    return shot(d, layers, [a], cam, [stamp_over("BREACH", t_brk, d, 240, size=130)]), fx


def s6(b, d):
    t_repay = at_word(b, 6, "repay", 6)
    t_six = at_word(b, 6, "six", 6)
    a, pl = pres([[0, st("relaxed", head=0)], [.4, st("point", head=-8, brow=.6)], [t_six, st("shrug", head=-2, brow=.8)], [d, st("shrug", head=-4, brow=.6)]])
    sc = head("YOUR TURN")
    sc += write("y0", MX + 60, MY + 180, "Back to 6x:", 70, INK, t_repay - .6, t_repay + .2)
    sc += write("y1", MX + 60, MY + 320, "Repay = ?", 84, RED, t_six - .2, t_six + .5)
    layers = pres_layers(sc, pl)
    cam = [[0, *pcam(.40, 0, 60)], [d, *pcam(.46, 20, 40), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("marker", t_repay - .6, .6, 0, dict(sec=.9)), ("marker", t_six - .2, .5, 0, dict(sec=.7)), ("tap", t_fol + .9, .45, .2, dict())]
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
