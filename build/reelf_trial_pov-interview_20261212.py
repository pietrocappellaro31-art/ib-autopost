"""
FORMAT TRIAL, slot D (15:30 ET), 12 Dec 2026: format 1 of 30, "POV: the interview room" (build/trial_formats.py, key
pov-interview), trial day 2 of 3. Brief: first-person view across the desk: the interviewer asks one question, a beat
of silence, then the answer that wins, as a 3-step drawn diagram. Tests: does a first-person scene hold viewers better
than a narrated explainer?

The question: "Sales: three hundred sixty five million. Customers now pay in sixty days, not thirty. What happens to
cash?" The answer most candidates give (nothing: the sales are the same) is struck out. The answer that wins, in three
steps on YOUR notepad:
  1. sales per day: $365M / 365 days = $1M a day;
  2. thirty more days unpaid: 30 x $1M = $30M more owed to you (receivables);
  3. that is $30M of cash you don't have: profit is the same, cash is down $30M (once, while the new terms last).
Then why: cash comes when customers pay, not when you sell.

Day 2 changes against day 1 (11 Dec quality log, open item 2): the silence after the question 0.8 s (was 1.1 s); a
shorter Reel (target about 36 s; day 1 43.3 s); and the closing shot MOVES: she slides a sheet across the desk to you
and leans in (day 1's lowest 6 s motion, 0.77, was the closing shot where she only talked).

Narrator: voice_clone.reel_voice("2026-12-12", "A") = EMMA. The interviewer says the first and the last line (her mouth
moves); the middle lines are the voice-over coach. No subtitles. The follow ask said in the last line and shown. The
company and every amount are invented (an example, not advice).

Every number worked (checked in _check()):
    Sales per day      $365M / 365                 = $1M
    Extra days         60 - 30                     = 30
    Extra owed         30 x $1M                    = $30M (cash down $30M; profit unchanged)
Close (asked, not answered): 45 days instead of 30: 15 x $1M = $15M.
Comment bonus: 90 days instead of 30: 60 x $1M = $60M.

Hook candidates (12 Dec, scored 1 to 5 on clash, number early, second person, length, send-to-a-friend):
    1. "Sales: three hundred sixty five million. Customers now pay in sixty days, not thirty. What happens to cash?"  clash 4, number 5, you 4 (asked to you), length 4, send 4 = 21
    2. "Can a company lose thirty million of cash without losing a sale?"                                          clash 5, number 4, you 2, length 4, send 4 = 19
Chosen: 1 (asked by the interviewer straight to the camera, the format's point; 18 spoken words).

    python3 build/reelf_trial_pov-interview_20261212.py            stills
    python3 build/reelf_trial_pov-interview_20261212.py render     the Reel, its clean master and checks
"""

import json
import sys

import cine as C
from reel_film import (W, H, lay, cam_x, cam_y, shot, hook, narration, beats, at_word, captions, interview_room,
                       marker_text, film, full_frame_check, sound, follow_ask, INK, RED, TEAL, MUSTARD, GREEN, _r)
from voice_clone import reel_voice

SLUG = "trial-pov-cash-days"
FORMAT = "pov-interview"
VOICE = reel_voice("2026-12-12", "A")
LINES = [
    "Sales: three hundred sixty five million. Customers now pay in sixty days, not thirty. What happens to cash?",
    "Most candidates say nothing: the sales are the same. Here's the answer that wins.",
    "Step one: sales per day. Three hundred sixty five million, over three hundred sixty five days. One million a day.",
    "Step two: thirty more days unpaid. That's thirty million more owed to you.",
    "Step three: thirty million of cash you don't have. Profit is the same. Cash is down thirty million.",
    "Then say why: cash comes when customers pay, not when you sell.",
    "Your turn: forty five days instead of thirty. How much cash? Comment below, and follow for a new interview question every day.",
]
HOLDS = {0: .8, 4: .3}              # 12 Dec (day 2): 0.8 s of silence after the question (day 1: 1.1 s)

SKIN, HAIR, SUIT, BLOUSE = "#B97A56", "#1E1712", "#2E4A5A", "#F2E6D8"
HX, HY = 960, 700                   # her head centre (layer .8)
PAD = (600, 120, 720, 880)          # the notepad in the close shots (layer .8): x, y, w, h


def _check():
    per_day = 365 / 365
    assert per_day == 1 and (60 - 30) * per_day == 30
    assert (45 - 30) * per_day == 15                 # the close
    assert (90 - 30) * per_day == 60                 # the bonus
    assert len(LINES[0].split()) <= 18


_check()


def T(x, y, text, size, fill=INK, anchor="start", weight=700, family="Sans", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="\'{family}\',sans-serif" font-weight="{weight}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" {extra}>{text}</text>')


def fade(t, d=.25):
    return C.kv(opacity=[[0, 0], [t, 0], [t + d, 1]])


def stamp_over(text, t, d, top, color=RED, size=150, rot=-8):
    from motion import A
    return A(A(f'<div style="font-family:Serif,serif;font-weight:700;font-size:{size}px;color:{color};text-shadow:0 0 4px #000,0 6px 24px rgba(0,0,0,.7)">{text}</div>',
               "stamp", t, .35, rot=rot), "life", 0, d, style=f"position:absolute;left:0;right:150px;top:{top}px;text-align:center", fi=.01, fo=.2)


# ------------------------------------------------------------------------------------------- the interviewer

def mouth_keys(words, t_off, d):
    """Mouth opening (ellipse ry) for each spoken word: open fast, hold, close; closed (2) between words."""
    keys = [[0, 2]]
    for i, (_, a, z) in enumerate(words):
        a, z = a - t_off, z - t_off
        if z < 0 or a > d:
            continue
        o = 11 if i % 3 else 14
        keys += [[round(a, 3), 2], [round(a + .07, 3), o], [round(max(a + .08, z - .07), 3), o * .7], [round(z, 3), 2]]
    keys.sort(key=lambda k: k[0])
    clean = []
    for k in keys:
        if clean and k[0] <= clean[-1][0]:
            k = [round(clean[-1][0] + .01, 3), k[1]]
        clean.append(k)
    return clean


def bust(uid, d, talk=(), head_keys=None, brow_keys=None, smile_at=None, blinks=(0.9, 3.6, 6.4, 9.1, 11.8)):
    """A frontal interviewer (11 Dec visual improvement): shoulders and suit, neck, and a head group that tilts and
    nods (head_keys: [[t, dx, dy, rot], ...]), eyes on the viewer that blink, brows that lift (brow_keys: [[t, dy]]),
    a mouth whose opening follows the words she says (talk: word list (w, a, z) in shot seconds), and an optional smile
    from smile_at. All in world units on layer .8, head centre at (HX, HY)."""
    hk = head_keys or [[0, 0, 0, 0]]
    hk = [[k[0], HX + k[1], HY + 70 + k[2], k[3]] + list(k[4:]) for k in hk]
    bk = brow_keys or [[0, 0]]
    body = (f'<path d="M{HX - 250},{HY + 420} C{HX - 240},{HY + 230} {HX - 190},{HY + 170} {HX - 70},{HY + 150} '
            f'L{HX + 70},{HY + 150} C{HX + 190},{HY + 170} {HX + 240},{HY + 230} {HX + 250},{HY + 420} Z" fill="{SUIT}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M{HX - 70},{HY + 150} L{HX},{HY + 270} L{HX + 70},{HY + 150} Z" fill="{BLOUSE}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M{HX - 70},{HY + 150} L{HX - 20},{HY + 330} M{HX + 70},{HY + 150} L{HX + 20},{HY + 330}" stroke="#223845" stroke-width="6"/>'
            f'<rect x="{HX - 26}" y="{HY + 70}" width="52" height="95" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>'
            # hair falling behind the shoulders (a bob)
            f'<path d="M{HX - 98},{HY - 20} C{HX - 110},{HY + 80} {HX - 104},{HY + 130} {HX - 70},{HY + 150} L{HX + 70},{HY + 150} '
            f'C{HX + 104},{HY + 130} {HX + 110},{HY + 80} {HX + 98},{HY - 20} Z" fill="{HAIR}"/>')
    # the head, drawn around the neck pivot (0, 0) = (HX, HY + 70)
    hy = -70
    lids = "".join(f'<rect x="{sx - 17}" y="{hy - 20}" width="34" height="22" fill="{SKIN}" '
                   f'{C.kv(opacity=[[0, 0]] + [k for t in blinks if t < d for k in ([t, 0], [t + .02, 1], [t + .13, 1], [t + .15, 0])])}/>'
                   for sx in (-30, 30))
    eyes = "".join(f'<ellipse cx="{sx}" cy="{hy - 6}" rx="15" ry="10" fill="#fff" stroke="{INK}" stroke-width="3"/>'
                   f'<circle cx="{sx}" cy="{hy - 5}" r="6.5" fill="{INK}"/><circle cx="{sx + 2}" cy="{hy - 7}" r="2" fill="#fff"/>' for sx in (-30, 30))
    brows = (f'<g {C.kv(translate=[[k[0], 0, k[1]] + list(k[2:]) for k in bk])}>'
             f'<path d="M-48,{hy - 30} Q-30,{hy - 40} -14,{hy - 31}" fill="none" stroke="{HAIR}" stroke-width="7" stroke-linecap="round"/>'
             f'<path d="M14,{hy - 31} Q30,{hy - 40} 48,{hy - 30}" fill="none" stroke="{HAIR}" stroke-width="7" stroke-linecap="round"/></g>')
    mouth = f'<ellipse cx="0" cy="{hy + 46}" rx="20" fill="#6B2A2A" stroke="{INK}" stroke-width="3" {C.kv(ry=mouth_keys(talk, 0, d))}/>'
    smile = ""
    if smile_at is not None:       # the open mouth is covered by skin and a curved smile is drawn
        smile = (f'<ellipse cx="0" cy="{hy + 46}" rx="24" ry="16" fill="{SKIN}" {fade(smile_at, .15)}/>'
                 f'<path d="M-26,{hy + 40} Q0,{hy + 64} 26,{hy + 40}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" {fade(smile_at, .15)}/>')
    head = (f'<g {C.kv(translate=hk)}>'
            f'<ellipse cx="-74" cy="{hy + 4}" rx="12" ry="20" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="74" cy="{hy + 4}" rx="12" ry="20" fill="{SKIN}" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="0" cy="{hy}" rx="74" ry="92" fill="{SKIN}" stroke="{INK}" stroke-width="5"/>'
            f'<path d="M-80,{hy - 10} C-86,{hy - 110} 86,{hy - 112} 80,{hy - 10} C60,{hy - 60} 10,{hy - 80} -20,{hy - 62} C-40,{hy - 52} -64,{hy - 40} -80,{hy - 10} Z" fill="{HAIR}"/>'
            + eyes + lids + brows
            + f'<path d="M0,{hy + 2} L-8,{hy + 24} L6,{hy + 26}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>'
            + f'<ellipse cx="-44" cy="{hy + 24}" rx="12" ry="7" fill="#C9665A" opacity=".35"/><ellipse cx="44" cy="{hy + 24}" rx="12" ry="7" fill="#C9665A" opacity=".35"/>'
            + mouth + smile + '</g>')
    return f'<g id="{uid}">' + body + head + '</g>'


def desk_front(extra=""):
    """The desk between you and her (layer .9): a wide top across the frame at y 1000, her folded hands on it, her
    folder and a glass of water."""
    top = (f'<rect x="-2600" y="1000" width="7200" height="2600" fill="#6E4C35"/>'
           f'<rect x="-2600" y="990" width="7200" height="26" fill="#8A6446" stroke="{INK}" stroke-width="4"/>'
           + "".join(f'<path d="M-2600,{1040 + k * 40} C-800,{1030 + k * 40} 1200,{1052 + k * 40} 4600,{1040 + k * 40}" fill="none" stroke="#5E3F2B" stroke-width="2" opacity=".7"/>' for k in range(30)))
    hands = (f'<path d="M{HX - 200},{HY + 330} C{HX - 190},{HY + 300} {HX - 120},{HY + 290} {HX - 60},{HY + 300} L{HX - 50},{HY + 330} Z" fill="{SUIT}" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M{HX + 200},{HY + 330} C{HX + 190},{HY + 300} {HX + 120},{HY + 290} {HX + 60},{HY + 300} L{HX + 50},{HY + 330} Z" fill="{SUIT}" stroke="{INK}" stroke-width="4"/>'
             f'<ellipse cx="{HX - 30}" cy="{HY + 300}" rx="44" ry="28" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>'
             f'<ellipse cx="{HX + 30}" cy="{HY + 298}" rx="44" ry="28" fill="{SKIN}" stroke="{INK}" stroke-width="4"/>')
    folder = (f'<g transform="translate({HX + 260},{HY + 290}) rotate(-6)">' + _r(-90, -20, 180, 34, TEAL, rx=4, sw=3)
              + _r(-80, -30, 160, 12, "#F7F5F2", rx=2, sw=2) + '</g>')
    glass = (f'<g transform="translate({HX - 300},{HY + 230})"><path d="M-24,-70 L24,-70 L18,60 L-18,60 Z" fill="#CFE6EE" fill-opacity=".6" stroke="{INK}" stroke-width="4"/>'
             f'<path d="M-21,-30 L21,-30" stroke="#8DBCCB" stroke-width="3"/></g>')
    return top + glass + folder + hands + extra


def notepad_near(lines_svg="", pen_svg=""):
    """Your own notepad at the bottom of the frame (layer 1.05), in front of the desk: a yellow legal pad seen from your
    chair, and your pen hand resting on it."""
    x, y, w, h = 700, 1060, 560, 300           # 11 Dec stills: at x 560 its left third was off the frame
    pad = (f'<g transform="rotate(-4 {x + w / 2} {y + h / 2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#F6E58D" stroke="{INK}" stroke-width="4"/>'
           f'<rect x="{x}" y="{y}" width="{w}" height="30" fill="#C9A14A" stroke="{INK}" stroke-width="4"/>'
           + "".join(f'<path d="M{x + 10},{y + 60 + k * 36} L{x + w - 10},{y + 60 + k * 36}" stroke="#9FB9D8" stroke-width="2"/>' for k in range(7))
           + f'<path d="M{x + 60},{y + 30} L{x + 60},{y + h}" stroke="#E08A8A" stroke-width="2"/>' + lines_svg + '</g>')
    return pad + pen_svg


def pen(keys, scale=1.0):
    """Your pen hand (11 Dec): a cuff, a hand and a pen whose tip is the group origin. keys = [[t, x, y, rot], ...] moves
    the tip (it follows the writing in the close shots)."""
    g = (f'<g transform="scale({scale})">'
         f'<path d="M30,40 L210,250 L330,170 L150,-30 Z" fill="{SUIT}" stroke="{INK}" stroke-width="5"/>'
         f'<rect x="10" y="-8" width="170" height="16" rx="6" fill="{INK}" transform="rotate(38)"/>'
         f'<path d="M0,0 L14,-4 L14,4 Z" fill="#C9C2B0" stroke="{INK}" stroke-width="2" transform="rotate(38)"/>'
         f'<ellipse cx="96" cy="66" rx="58" ry="42" fill="#D9A77F" stroke="{INK}" stroke-width="5" transform="rotate(38 96 66)"/>'
         f'<path d="M70,40 C84,30 104,34 112,48" fill="none" stroke="{INK}" stroke-width="4"/></g>')
    return f'<g {C.kv(translate=keys)}>{g}</g>'


def room(her, near_extra="", pen_svg=""):
    lay_, anc = interview_room()
    return [lay(.35, lay_["wall"][1]), lay(.8, her), lay(.9, desk_front()), lay(1.05, notepad_near(near_extra, pen_svg))]


def her_cam(zoom=1.0, dy=0):
    return cam_x(HX, .8), cam_y(HY + 220 + dy, .8), zoom


# ------------------------------------------------------------------------------------------- the notepad close shots

def pad_world(body):
    x, y, w, h = PAD
    wood = ('<rect x="-2600" y="-1600" width="7200" height="4200" fill="#6E4C35"/>'
            + "".join(f'<path d="M-2600,{-1600 + k * 46} C-800,{-1580 + k * 46} 1200,{-1630 + k * 46} 4600,{-1600 + k * 46}" fill="none" '
                      f'stroke="#5E3F2B" stroke-width="{2 + (k % 3)}" opacity=".7"/>' for k in range(90)))
    pad = (f'<rect x="{x + 14}" y="{y + 16}" width="{w}" height="{h}" fill="#000" opacity=".25"/>'
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#F6E58D" stroke="{INK}" stroke-width="4"/>'
           f'<rect x="{x}" y="{y}" width="{w}" height="56" fill="#C9A14A" stroke="{INK}" stroke-width="4"/>'
           + "".join(f'<path d="M{x + 10},{y + 120 + k * 64} L{x + w - 10},{y + 120 + k * 64}" stroke="#9FB9D8" stroke-width="3"/>' for k in range(12))
           + f'<path d="M{x + 80},{y + 56} L{x + 80},{y + h}" stroke="#E08A8A" stroke-width="3"/>')
    return [lay(.5, wood), lay(.8, pad + body)]


def pad_cam(cy=560, zoom=1.0):
    return cam_x(PAD[0] + PAD[2] / 2 - 40, .8), cam_y(cy, .8), zoom          # 11 Dec stills: +20 cut the left margin


def written(tid, x, y, text, size, color, t0, t1, family="Serif", anchor="start"):
    return marker_text(tid, x, y, text, size, color, t0, t1, anchor=anchor, family=family)


def pen_track(spans, rest, d):
    """Pen tip keys: rest point, then for each written span (x0, x1, y, t0, t1) a sweep left to right with a small
    up and down, then back to rest."""
    keys = [[0, *rest, 0]]
    for x0, x1, y, t0, t1 in spans:
        keys.append([round(max(t0 - .2, keys[-1][0] + .01), 3), x0, y, 0, 1, "inout"])
        n = max(2, int((t1 - t0) / .12))
        for k in range(1, n + 1):
            keys.append([round(t0 + (t1 - t0) * k / n, 3), x0 + (x1 - x0) * k / n, y + (-6 if k % 2 else 4), 0, 1, "lin"])
        keys.append([round(t1 + .35, 3), x1 + 40, y + 60, 0, 1, "out"])
    keys.append([round(min(d, keys[-1][0] + 1.0), 3), *rest, 0, 1, "inout"])
    return keys


STEPS_Y = [PAD[1] + 200, PAD[1] + 456, PAD[1] + 712]
LX = PAD[0] + 100


def steps_board(upto, tt):
    """The three steps on your pad. tt = {key: (t0, t1)} write times; earlier steps already written (-5)."""
    out = ""
    x = LX
    y1, y2, y3 = STEPS_Y
    g = lambda k: tt.get(k, (-5, -4.9))
    if upto >= 1:
        out += written("s1a", x, y1, "1. Sales a day", 58, INK, *g("1a"))
        out += written("s1b", x, y1 + 76, "$365M / 365 = $1M", 50, TEAL, *g("1b"), family="Sans")
    if upto >= 2:
        out += written("s2a", x, y2, "2. 30 more days", 58, INK, *g("2a"))
        out += written("s2b", x, y2 + 76, "30 x $1M = $30M", 50, TEAL, *g("2b"), family="Sans")
    if upto >= 3:
        out += written("s3a", x, y3, "3. Profit: same", 58, INK, *g("3a"))
        out += written("s3b", x, y3 + 92, "Cash -$30M", 74, RED, *g("3b"))
        t_c = g("3c")[0]
        out += (f'<ellipse cx="{x + 190}" cy="{y3 + 66}" rx="240" ry="62" fill="none" stroke="{GREEN}" stroke-width="8" '
                f'transform="rotate(-3 {x + 190} {y3 + 66})" {C.kv(dash=[[0, 0], [t_c, 0], [t_c + .5, 1]])}/>')
    return out


# ----------------------------------------------------------------------------------------------- the shots

def s0(b, d):
    """She asks, straight to you; then 0.8 s of silence (the clock ticks, the camera creeps in, her brows lift)."""
    words = b["words"][0]
    t_q = at_word(b, 0, "cash?", 0, end=True)
    her = bust("hr0", d, talk=words, head_keys=[[0, 0, 0, 0], [t_q - .4, 0, 0, -3, "sine"], [t_q + .4, 6, -4, 4, "sine"], [d, 6, -4, 5, "sine"]],
               brow_keys=[[0, 0], [t_q - .3, 0], [t_q, -10, "out"], [d, -12]])
    layers = room(her, pen_svg=pen([[0, 1130, 1230, 0]], .9))
    cam = [[0, *her_cam(.92, -170)], [t_q, *her_cam(1.0, -170), "lin"], [d, *her_cam(1.18, -160), "inout"]]   # 11 Dec stills: her face sat under the hook words
    over = [hook([[("Sales ", False), ("$365M", True), (".", False)], [("Paid in ", False), ("60 days", True), (",", False)], [("not 30. ", False), ("Cash?", True)]],
                 at=0, d=d - .1, top=260, size=100)]
    fx = [("clink", .1, .35, 0, dict(glass=True))] + [("tick", t_q + .2 + k * .35, .4, 0, dict(tock=bool(k % 2))) for k in range(3)]
    return shot(d, layers, [], cam, over, shake=.1), fx


def s1(b, d):
    """Your pad: what most candidates write, 'Cash: no change?', struck."""
    t_noth = at_word(b, 1, "nothing:", 1)
    t_wins = at_word(b, 1, "wins.", 1)
    x, y = LX, STEPS_Y[0]
    body = written("w0", x, y, "No change?", 70, INK, t_noth - .4, t_noth + .3)
    body += (f'<path d="M{x - 10},{y - 20} L{x + 380},{y - 30}" stroke="{RED}" stroke-width="12" stroke-linecap="round" '
             f'{C.kv(dash=[[0, 0], [t_wins - .6, 0], [t_wins - .3, 1]])}/>')
    body += pen(pen_track([(x, x + 340, y, t_noth - .4, t_noth + .3)], (x + 520, y + 300), d))
    layers = pad_world(body)
    cam = [[0, *pad_cam(500, 1.0)], [d, *pad_cam(470, 1.08), "lin"]]
    fx = [("quill", t_noth - .4, .4, 0, dict(sec=.7, rate=6)), ("quill", t_wins - .6, .35, 0, dict(sec=.3, rate=4)), ("stamp", t_wins - .3, .5, 0)]
    return shot(d, layers, [], cam, [stamp_over("WRONG", t_wins - .3, d, 1080)]), fx


def s2(b, d):
    t_one = at_word(b, 2, "one:", 2)
    t_over = at_word(b, 2, "over", 2)
    t_day = at_word(b, 2, "day.", 2, nth=2)
    tt = {"1a": (t_one - .2, t_one + .6), "1b": (t_over - .6, t_day + .2)}
    body = steps_board(1, tt)
    y = STEPS_Y[0]
    body += pen(pen_track([(LX, LX + 380, y, *tt["1a"]), (LX, LX + 470, y + 76, *tt["1b"])], (LX + 560, y + 300), d))
    layers = pad_world(body)
    cam = [[0, *pad_cam(470, 1.05)], [d, *pad_cam(450, 1.12), "lin"]]
    fx = [("quill", t_one - .2, .4, 0, dict(sec=.8, rate=6)), ("quill", t_over - .6, .4, 0, dict(sec=1.4, rate=6)), ("hit", t_day, .3, 0, dict(pitch=220))]
    return shot(d, layers, [], cam, []), fx


def s3(b, d):
    t_two = at_word(b, 3, "two:", 3)
    t_th = at_word(b, 3, "thirty", 3, nth=2)
    t_owed = at_word(b, 3, "owed", 3)
    tt = {"2a": (t_two - .2, t_two + .9), "2b": (t_th - .1, t_owed + .3)}
    body = steps_board(2, tt)
    y = STEPS_Y[1]
    body += pen(pen_track([(LX, LX + 460, y, *tt["2a"]), (LX, LX + 500, y + 76, *tt["2b"])], (LX + 560, y + 300), d))
    layers = pad_world(body)
    cam = [[0, *pad_cam(560, 1.05)], [d, *pad_cam(620, 1.1), "lin"]]
    fx = [("quill", t_two - .2, .4, 0, dict(sec=1.0, rate=6)), ("quill", t_th - .1, .4, 0, dict(sec=1.2, rate=6))]
    return shot(d, layers, [], cam, []), fx


def s4(b, d):
    t_three = at_word(b, 4, "three:", 4)
    t_prof = at_word(b, 4, "Profit", 4)
    t_cash = at_word(b, 4, "Cash", 4)
    t_down = at_word(b, 4, "down", 4)
    tt = {"3a": (t_prof - .1, t_prof + .7), "3b": (t_cash - .1, t_down + .5), "3c": (t_down + .4, 0)}
    body = steps_board(3, tt)
    y = STEPS_Y[2]
    body += pen(pen_track([(LX, LX + 380, y, *tt["3a"]), (LX, LX + 380, y + 92, *tt["3b"])], (LX + 560, y + 120), d))
    layers = pad_world(body)
    cam = [[0, *pad_cam(700, 1.05)], [t_cash, *pad_cam(740, 1.12), "lin"], [d, *pad_cam(560, .98), "inout"]]
    fx = [("quill", t_prof - .1, .4, 0, dict(sec=.8, rate=6)), ("hit", t_cash - .1, .45, 0, dict(pitch=147)), ("quill", t_cash - .1, .4, 0, dict(sec=1.0, rate=6)),
          ("marker", t_down + .4, .35, 0, dict(sec=.5))]
    return shot(d, layers, [], cam, []), fx


def s5(b, d):
    """Back across the desk: she nods, then smiles (the answer that wins); your pad in front shows the three steps."""
    t_why = at_word(b, 5, "why:", 5)
    t_growth = at_word(b, 5, "pay,", 5)
    her = bust("hr5", d, head_keys=[[0, 6, -4, 4], [t_why, 0, 0, 0, 1, "inout"], [t_why + .3, 0, 10, 0, 1, "sine"], [t_why + .6, 0, 0, 0, 1, "sine"],
                                     [t_growth, 0, 10, 0, 1, "sine"], [t_growth + .3, 0, 0, 2, 1, "sine"], [d, 0, 0, 3, 1, "sine"]],
               brow_keys=[[0, -8], [t_why, 0, "out"]], smile_at=t_growth)
    near = (T(780, 1140, "1. $1M a day", 32, INK, family="Serif") + T(780, 1180, "2. +30 days: $30M", 32, INK, family="Serif")
            + T(780, 1222, "3. Cash -$30M", 34, RED, family="Serif"))
    layers = room(her, near, pen([[0, 1130, 1230, 0]], .9))
    cam = [[0, *her_cam(1.25, -40)], [d, *her_cam(1.12, 0), "lin"]]
    fx = [("paper", .2, .3, 0, dict(sec=.3, crisp=.5)), ("tick", t_growth, .3, 0, dict())]
    return shot(d, layers, [], cam, [], shake=.1), fx


def sheet(t0, t1):
    """12 Dec (day 2): the sheet she slides across the desk to you, '45 days?', growing as it comes nearer."""
    g = (_r(-150, -95, 300, 190, "#FBF6E8", rx=4, sw=4) + T(0, -40, "NEXT ONE", 26, INK, anchor="middle", extra='letter-spacing="3" opacity=".7"')
         + T(0, 30, "45 days?", 64, RED, anchor="middle", family="Serif") + T(0, 72, "not 30", 30, INK, anchor="middle", family="Serif"))
    # 12 Dec stills: on the desk layer the near notepad hid it; it now slides OVER your notepad (layer 1.06)
    return (f'<g {C.kv(translate=[[0, HX + 40, 1010, -8, .55], [t0, HX + 40, 1010, -8, .55], [t1, HX - 60, 1160, -4, 1.1, "inout"]], opacity=[[0, 0], [t0 - .2, 0], [t0, 1]])}>'
            + g + '</g>')


def s6(b, d):
    """She asks you the next one, leans in and slides a sheet across the desk; the follow ask."""
    words = b["words"][6]
    t_off = b["shot_starts"][6]
    talk = [(w, a - t_off, z - t_off) for w, a, z in words]
    t_45 = at_word(b, 6, "forty", 6)
    t_cash = at_word(b, 6, "cash?", 6)
    her = bust("hr6", d, talk=talk, head_keys=[[0, 0, 0, 2], [t_45, 0, 8, -2, 1, "sine"], [t_cash, 4, 4, -5, 1, "sine"], [d, 2, 10, 0, 1, "sine"]],
               brow_keys=[[0, 0], [t_cash - .2, -10, "out"], [t_cash + 1, 0, "inout"]])
    # she leans in: the whole bust scales 1.0 to 1.07 about her hands on the desk over the line
    px, py = HX, HY + 300
    lean = lambda k: [round((1 - k) * px, 1), round((1 - k) * py, 1)]
    her = (f'<g {C.kv(translate=[[0, *lean(1.0), 0, 1.0], [t_45 - .2, *lean(1.0), 0, 1.0], [t_cash + .6, *lean(1.07), 0, 1.07, "inout"], [d, *lean(1.08), 0, 1.08, "lin"]])}>'
           + her + '</g>')
    near = ""
    desk = sheet(t_45 - .1, t_cash + .4)
    layers = room(her, near, pen([[0, 1130, 1240, 0], [t_cash + .5, 1160, 1250, 0, 1, "inout"], [t_cash + .8, 1100, 1200, 0, 1, "out"], [t_cash + 1.1, 1170, 1250, 0, 1, "inout"]], .9))
    layers.append(lay(1.06, desk))
    cam = [[0, *her_cam(1.1, 140)], [t_cash, *her_cam(1.16, 130), "lin"], [d, *her_cam(1.24, 120), "lin"]]
    t_fol = at_word(b, 6, "follow", 6)
    fx = [("paper", t_45 - .1, .45, 0, dict(sec=.9, crisp=.5)), ("tap", t_cash + .8, .35, .2, dict()), ("tap", t_fol + .9, .45, .2, dict())]
    return shot(d, layers, [], cam, [follow_ask(t_fol, d)]), fx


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
    build.b = b
    return html, total, work, voice, b, events


if __name__ == "__main__":
    html, total, work, voice, b, events = build()
    print(f"voice {VOICE}; total {total:.1f} s; words {sum(len(l.split()) for l in LINES)}; lines wer: {[round(m['wer'], 3) for m in voice]}")
    for m in voice:
        if m["wer"]:
            print("  heard:", m["heard"])
    mids = [round(s + d * k, 2) for s, d in zip(b["shot_starts"], b["durs"]) for k in (.15, .5, .8)]
    if "hook" in sys.argv:
        pngs = C.stills(html, [0.0, 1.5, 3.0, 5.0, 6.5], work, "hk", W, H)
    elif "render" not in sys.argv:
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
