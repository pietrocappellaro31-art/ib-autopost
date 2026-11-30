"""
Filmed beats for YouTube #17 (30 Nov 2026), the first "what if" film: What could you buy with $1 billion? Shots for
build/cine.py, used by build/youtube_ep017.py as kind="cine" beats. Sets come from earlier films (street_today,
bank_office_today, kitchen_2021, boardroom_2001); new here: a generic red coupe (our own drawing: no maker's shape,
badge or name) that drives along the street, and screens that put a billion beside the things it buys on one true
scale.

Shots (fn(w, h, dur, ctx) -> dict(shots, foley, amb)):
  hook_1bn    frame 0: a night street's billboard counts $0 to $1,000,000,000 by 1.4 s; AT $1 A SECOND lands on
              'every second', ALMOST 32 YEARS on 'thirty two'; on the question the camera pulls back to the street
  seconds     an office by day: the wall screen draws a million seconds (11.6 days) and a billion seconds (11,574
              days, almost 32 years) on ONE scale: the million is a sliver, labelled as drawn to scale
  income      a kitchen by day: the laptop types the 2025 median household income ($87,460, Census) and counts the
              years a billion takes at that pay (11,434)
  garage      a street by day: red coupes drive past; the billboard counts 4,043 CARS and draws Ferrari's 13,752
              shipments of 2024 with our 4,043 inside them (29%)
  team        a boardroom by day: the display draws $6.05BN (the Commanders' reported price) and YOUR $1BN on one
              scale; ABOUT 1/6 lands; the people at the table look up
  city        an office at dusk: Stockton's budget for the year from 1 July 2026 builds (police $202.2M, fire
              $101.6M, everything else), about $1.05BN; YOUR $1BN runs along the months and stops in mid June
  interest    a kitchen at night: the laptop lists our assumption, 3%, 4% and 5% a year, and counts what each pays a
              day before tax and inflation; the 4% row is lit
Facts on screen come only from the sources in youtube_ep017.py's docstring; the rates are our assumption, badged.
Nobody speaks; nobody is a likeness.
"""

import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))

import cine as C            # noqa: E402
import cine_lib as L        # noqa: E402
from cine_1907 import lay, badge                                    # noqa: E402
from cine_1920 import title                                         # noqa: E402
from cine_1971 import kt                                            # noqa: E402
from cine_2021 import street_today, kitchen_2021, _ktf, STREET_LOOKS, SCREEN   # noqa: E402
from cine_2023 import bank_office_today, wall_bars, rows_screen, find_t, _alive, _readers   # noqa: E402
from cine_2001 import boardroom_2001, directors, _room_layers, _zx, _zy             # noqa: E402

INK, RED, TEAL, MUSTARD = C.INK, C.RED, C.TEAL, C.MUSTARD
_r, _t = L._r, L._t
LIGHT, DIM = "#F4F1EA", "#8FA3A8"
LS = 'letter-spacing="2"'


def _count(x, y, keys, size, fill, pre="", suf="", dec=0, anchor="start", sep=False):
    sp = ' data-sep="1"' if sep else ""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="\'Serif\',serif" font-weight="700" font-size="{size}" fill="{fill}" '
            f'{C.kv(count=keys)} data-dec="{dec}" data-pre="{pre}" data-suf="{suf}"{sp}>{pre}{keys[0][1]:.{dec}f}{suf}</text>')


def _head(x, y, a, b, size=26):
    return (_t(x, y, a, size, fill="#C9D4D6", anchor="start", family="Sans", weight=700, extra=LS)
            + _t(x, y + 28, b, 16, fill=DIM, anchor="start", family="Sans", weight=600, extra=LS))


def coupe(color=RED, s=1.0, lit=False):
    """A generic low two-door car, our own drawing (no maker's shape, badge or name). Origin: the ground under the
    rear wheel's centre minus 70; about 420 wide."""
    body = (f'<path d="M0,-40 C0,-62 20,-70 60,-74 L120,-80 C150,-112 200,-122 250,-118 C290,-114 320,-100 350,-84 '
            f'L400,-76 C418,-72 424,-58 424,-44 L424,-30 L0,-30 Z" fill="{color}" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M140,-82 C165,-106 205,-112 245,-110 C275,-108 300,-98 322,-84 Z" fill="#2B3440" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M232,-110 L236,-84" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="398" y="-66" width="20" height="10" rx="4" fill="{"#FFF1C8" if lit else "#F4F1EA"}"/>'
            f'<rect x="4" y="-62" width="14" height="10" rx="3" fill="#B52A10"/>')
    wheels = "".join(f'<circle cx="{cx}" cy="-28" r="34" fill="#1E2228" stroke="{INK}" stroke-width="3"/>'
                     f'<circle cx="{cx}" cy="-28" r="16" fill="#9AA0A8"/>' for cx in (86, 336))
    return f'<g transform="scale({s})">{body}{wheels}</g>'


def traffic(dur, y=1150, n=4, color=RED, seed=5, lit=False, speed=520):
    """Cars driving left to right across the road (z .66), spaced out, each on a translate track."""
    out = ""
    span = 4600
    for k in range(n):
        x0 = 600 - k * 1150 + (seed * 37 % 200)                 # staggered: one arrives about every 2 s
        v = speed * (1 + .08 * ((k + seed) % 3))
        out += (f'<g {C.kv(translate=[[0, x0, y], [dur + 1, x0 + v * (dur + 1), y, "lin"]])}>'
                f'<g {C.kv(translate=[[0, 0, 0], [.2, 0, -1.5], [.4, 0, 0], [.6, 0, -1], [.8, 0, 0]])}>{coupe(color, .95, lit)}</g></g>')
    return out


# ------------------------------------------------------------------------------------------------ shots

def shot_hook_1bn(w, h, dur, ctx):
    """The hook. Frame 0: a night street's billboard fills the frame. ONE BILLION DOLLARS counts $0 to $1,000,000,000
    by 1.4 s (ours: the film's question). AT $1 A SECOND, DAY AND NIGHT lands on 'every second'; ALMOST 32 YEARS
    lands on 'thirty two' (31.7 years: ep017_checks.py). On the question the camera pulls back to the street and the
    people walking look up."""
    t_sec = max(1.8, find_t(ctx, "every second") - .2)
    t_32 = max(t_sec + 1.0, find_t(ctx, "thirty two") - .2)
    t_q = max(t_32 + 1.2, find_t(ctx, "So what") - .2)
    bb = (_t(450, 54, "ONE BILLION DOLLARS", 30, fill=LIGHT, family="Sans", weight=700, extra='letter-spacing="4"')
          + _count(450, 168, [[0, 0], [.05, 0], [1.4, 1e9, "out"]], 104, MUSTARD, pre="$", anchor="middle")
          + _ktf(_t(450, 236, "AT $1 A SECOND, DAY AND NIGHT", 30, fill="#C9D4D6", family="Sans", weight=700, extra=LS), t_sec, .3)
          + _ktf(_r(250, 262, 400, 76, RED, rx=38, sw=0) + _t(450, 314, "ALMOST 32 YEARS", 38, fill=LIGHT, family="Sans", weight=700, extra=LS), t_32, .35)
          + _t(450, 366, "OUR ARITHMETIC: 1,000,000,000 SECONDS = 31.7 YEARS", 16, fill=DIM, family="Sans", weight=600, extra=LS))
    layers_, anc = street_today(night=True, seed=41, billboard=bb)
    _, cr = L.crowd(8, (-600, 2600), anc["feet"], .95, z_seed=19, looks=STREET_LOOKS, speed=(55, 95), dur=dur + 1, talkers=0, prefix="hk")
    ppl = _readers(cr, STREET_LOOKS, every=3)
    layers = [lay(z, s, noblur=(k in ("light", "sky"))) for k, (z, s) in layers_.items()]
    layers.insert(len(layers) - 1, lay(.62, traffic(dur, y=1085, n=3, color="#3E4F66", seed=2, lit=True, speed=420)))
    layers.insert(len(layers) - 1, lay(.76, "".join(a["svg"] for a in ppl)))
    bx, by = anc["billboard"]
    zx = lambda x, z=.5: 960 + (x - 960) / z
    zy = lambda y, z=.5: 540 + (y - 540) / z
    cam = [[0, zx(bx), zy(by + 10), 1.9], [1.4, zx(bx), zy(by + 14), 1.93, "sine"], [t_32 + .6, zx(bx), zy(by + 20), 1.98, "sine"],
           [t_q + 1.6, 960, 560, .92, "inout"], [dur, 960, 570, .9, "sine"]]
    over = [badge("Our illustration · our arithmetic", w, h)]
    shot = dict(dur=dur, layers=layers, actors=ppl, cam=cam, focus=[[0, .5], [t_q + .4, .5], [t_q + 1.6, .76]], dof=4, shake=.3, over=over,
                grade="cool", vig=1.1)
    import sfx
    foley = [("tick", .1, .3, 0), ("hit", 1.45, .35, 0, dict(pitch=150)), ("tick", t_sec + .1, .3, .1), ("hit", t_32 + .2, .3, 0, dict(pitch=170))]
    foley += [("step", t, .05, -.2) for a in ppl[:3] for t in C.footsteps(a, dur) if t > t_q][:12]
    amb = sfx.city_ambience(dur + .5, seed=411, night=True, traffic=.6) * .6
    return dict(shots=[shot], foley=foley, amb=amb)


def shot_seconds(w, h, dur, ctx):
    """An office by day. The wall screen draws a million seconds and a billion seconds on ONE scale (days): 11.6 days
    against 11,574 days. At 900 px for the billion, the million is under one pixel: it is drawn 2 px wide and labelled
    as to scale. An analyst walks to the screen and stops; a seated woman turns."""
    t_m = max(.9, find_t(ctx, "million") - .2)
    t_b = max(t_m + 1.4, find_t(ctx, "billion seconds") - .2)
    t_gap = max(t_b + 1.2, find_t(ctx, "gap") - .2)
    sc = 860 / 11574.0
    scr = (_head(40, 56, "SECONDS, COUNTED IN DAYS", "ONE SCALE · OUR ARITHMETIC")
           + _ktf(_t(40, 170, "1 MILLION SECONDS", 24, fill=DIM, anchor="start", family="Sans", weight=700, extra=LS), t_m, .3)
           + _ktf(f'<rect x="40" y="186" width="2" height="70" fill="{MUSTARD}"/>'
                  + _t(64, 236, "11.6 DAYS (YES, THAT SLIVER: DRAWN TO SCALE)", 26, fill=MUSTARD, anchor="start", family="Sans", weight=700), t_m + .1, .4)
           + _ktf(_t(40, 330, "1 BILLION SECONDS", 24, fill=DIM, anchor="start", family="Sans", weight=700, extra=LS), t_b, .3)
           + f'<rect x="40" y="346" width="{860}" height="70" fill="{RED}" {C.kv(width=[[0, 0], [t_b, 0], [t_b + 1.2, 860, "out"]])}/>'
           + _ktf(_t(470, 396, "11,574 DAYS = ALMOST 32 YEARS", 30, fill=LIGHT, family="Sans", weight=700), t_b + 1.1, .3)
           + _ktf(_r(560, 440, 420, 46, TEAL, rx=23, sw=0) + _t(770, 472, "1,000 TIMES LONGER", 22, fill=LIGHT, family="Sans", weight=700, extra=LS), t_gap, .3))
    layers_, anc = bank_office_today(screen=scr, seed=93, front_monitor=False, dusk=False)
    feet = anc["feet"]
    walker = C.actor("sc_w", "office_2023", pos=[[0, -500, feet], [.3, -500, feet], [t_b, 420, feet], [dur + 1, 440, feet, "lin"]], scale=.95, seed=301, dir=1, amp=20)
    sit = C.actor("sc_s", "office_2023b", pos=[[0, 1420, 1000]], scale=.92, seed=302, dir=-1, walk=False,
                  pose_keys=_alive([[0, C.pose("seated", head=10, eyeY=1)], [t_b, C.pose("seated", head=10, eyeY=1)],
                                    [t_b + .4, C.pose("seated", head=-14, lean=-4, brow=.8)], [dur, C.pose("seated", head=-10)]], dur, t0=.6))
    layers = [lay(z, s) for k, (z, s) in layers_.items() if k not in ("back", "front")]
    layers.append(lay(.62, layers_["back"][1]))
    layers.append(lay(.7, walker["svg"] + sit["svg"]))
    layers.append(lay(.86, layers_["front"][1]))
    cam = [[0, 880, 600, .95], [t_m - .3, 940, 480, 1.18, "inout"], [t_b + 1.2, 1010, 470, 1.22, "sine"], [dur, 990, 520, 1.08, "inout"]]
    over = [title("A million and a billion", "Counted in seconds", w, h, d=min(2.6, t_m + 1.0)), badge("Our illustration · our arithmetic", w, h)]
    shot = dict(dur=dur, layers=layers, actors=[walker, sit], cam=cam, focus=[[0, .55]], dof=3, shake=.2, over=over, grade="warm", vig=1.05,
                tin=("dissolve", .35))
    import sfx
    foley = [("tick", t_m + .15, .3, 0), ("flap", t_b + 1.2, .3, 0), ("hit", t_gap + .1, .3, .1, dict(pitch=170))]
    foley += [("step", t, .05, -.2) for t in C.footsteps(walker, dur)][:12]
    amb = sfx.room_tone(dur + .5, seed=931, clock=False, street=.15) * .8
    return dict(shots=[shot], foley=foley, amb=amb)


def shot_income(w, h, dur, ctx):
    """A kitchen by day (our illustration). The laptop types the 2025 median household income (Census, P60-289:
    $87,460) and counts the years a billion takes at that pay: 11,434 (ep017_checks.py)."""
    t_inc = max(1.0, find_t(ctx, "eighty seven") - .2)
    t_yrs = max(t_inc + 1.4, find_t(ctx, "eleven thousand") - .2)
    scr = (_t(24, 44, "MEDIAN US HOUSEHOLD INCOME, 2025", 20, fill=LIGHT, anchor="start", family="Sans", weight=700, extra=LS)
           + _t(24, 70, "US CENSUS BUREAU, SEPTEMBER 2026 · OUR ARITHMETIC", 13, fill=DIM, anchor="start", family="Sans", weight=600, extra=LS)
           + rows_screen([("A YEAR", None, "#C9D4D6", t_inc - .2, [[0, 0], [t_inc, 0], [t_inc + .8, 87460, "out"]], (0, "$", "")),
                          ("TO EARN $1 BILLION", None, MUSTARD, t_yrs - .2, [[0, 0], [t_yrs, 0], [t_yrs + 1.2, 11434, "out"]], (0, "", " YEARS"))],
                         x0=24, y0=160, step=110, wid=570, size=26))
    layers_, anc = kitchen_2021(night=False, seed=35, screen=scr)
    sx, sy = anc["seat"]
    viewer = C.actor("in_v", "office_2023c", pos=[[0, sx, sy]], scale=1.0, seed=311, dir=-1, walk=False,
                     pose_keys=_alive([[0, C.pose("seated", head=10, eyeY=1)], [t_inc - .3, C.pose("seated", head=12, lean=10, eyeY=1)],
                                       [t_yrs + .6, C.pose("seated", head=-6, lean=-6, brow=1, mouth=2)], [dur, C.pose("seated", shF=30, elF=110, head=4, brow=.5)]],
                                      dur, t0=.8))
    layers = [lay(z, s, noblur=(k in ("glow",))) for k, (z, s) in layers_.items() if k != "table"]
    layers.append(lay(.82, viewer["svg"]))
    layers.append(lay(.85, layers_["table"][1]))
    zx = lambda x, z=.85: 960 + (x - 960) / z
    zy = lambda y, z=.85: 540 + (y - 540) / z
    lx, ly = anc["laptop"]
    cam = [[0, zx(980), zy(620), 1.0], [t_inc - .4, zx(lx), zy(ly - 240), 1.5, "inout"], [t_yrs + 1.0, zx(lx + 20), zy(ly - 240), 1.62, "sine"],
           [dur, zx(920), zy(620), 1.12, "inout"]]
    over = [badge("Our illustration · US Census Bureau figure", w, h)]
    shot = dict(dur=dur, layers=layers, actors=[viewer], cam=cam, focus=[[0, .85]], dof=4, shake=.25, over=over, grade="warm", vig=1.1, tin=("dissolve", .35))
    import sfx
    foley = [("tick", t_inc + .1, .3, 0), ("tick", t_yrs + .1, .3, 0), ("hit", t_yrs + 1.25, .3, 0, dict(pitch=160))]
    amb = sfx.room_tone(dur + .5, seed=351, clock=True, street=.25) * .8
    return dict(shots=[shot], foley=foley, amb=amb)


def shot_garage(w, h, dur, ctx):
    """A street by day: red coupes (our generic drawing) drive past. The billboard counts 4,043 CARS ($1bn / $247,308,
    Motor1's starting price for the Roma) and draws Ferrari's 13,752 shipments of 2024 (Ferrari, 4 Feb 2025) as a
    bar with our 4,043 inside it: ALMOST 3 IN 10 (29.4%)."""
    t_n = max(.9, find_t(ctx, "four thousand") - .2)
    t_s = max(t_n + 1.6, find_t(ctx, "thirteen thousand") - .2)
    t_3 = max(t_s + 1.6, find_t(ctx, "three in every") - .2)
    sc = 780 / 13752.0
    bb = (_t(60, 52, "$1 BILLION ÷ $247,308 A CAR", 28, fill=LIGHT, anchor="start", family="Sans", weight=700, extra=LS)
          + _count(60, 150, [[0, 0], [t_n, 0], [t_n + 1.0, 4043, "out"]], 88, MUSTARD, suf=" CARS", sep=True)
          + _ktf(_t(60, 214, "FERRARI'S SHIPMENTS IN 2024: 13,752", 24, fill="#C9D4D6", anchor="start", family="Sans", weight=700, extra=LS), t_s, .3)
          + f'<rect x="60" y="232" width="780" height="56" fill="#5E7378" {C.kv(width=[[0, 0], [t_s, 0], [t_s + 1.0, 780, "out"]])}/>'
          + f'<rect x="60" y="232" width="{4043 * sc:.0f}" height="56" fill="{RED}" {C.kv(width=[[0, 0], [t_3, 0], [t_3 + .8, round(4043 * sc), "out"]])}/>'
          + _ktf(_t(80 + 4043 * sc, 272, "YOURS: ALMOST 3 IN 10", 24, fill=LIGHT, anchor="start", family="Sans", weight=700), t_3 + .6, .3)
          + _t(60, 350, "PRICE: MOTOR1 (ROMA, 2024) · SHIPMENTS: FERRARI, FEB 2025", 16, fill=DIM, anchor="start", family="Sans", weight=600, extra=LS))
    layers_, anc = street_today(night=False, seed=29, billboard=bb)
    _, cr = L.crowd(7, (-600, 2600), anc["feet"], .95, z_seed=23, looks=STREET_LOOKS, speed=(60, 100), dur=dur + 1, talkers=0, prefix="gr")
    ppl = _readers(cr, STREET_LOOKS, every=4)
    layers = [lay(z, s, noblur=(k in ("light", "sky"))) for k, (z, s) in layers_.items()]
    layers.insert(len(layers) - 1, lay(.62, traffic(dur, y=1085, n=9, color=RED, seed=7, speed=520)))
    layers.insert(len(layers) - 1, lay(.76, "".join(a["svg"] for a in ppl)))
    cam = [[0, 960, 620, .88], [t_n - .3, 960, 560, .92, "inout"], [t_3 + 1.0, 970, 565, .94, "sine"], [dur, 980, 620, .88, "inout"]]
    over = [title("The garage", "Four thousand cars", w, h, d=min(2.4, t_n + .6)), badge("Our illustration · generic cars, not a real model", w, h)]
    shot = dict(dur=dur, layers=layers, actors=ppl, cam=cam, focus=[[0, .5], [t_3 + 1.2, .5], [dur, .66]], dof=4, shake=.3, over=over, grade="warm",
                vig=1.05, tin=("dissolve", .35))
    import sfx
    foley = [("tick", t_n + .1, .3, 0), ("flap", t_s + 1.0, .3, 0), ("hit", t_3 + .8, .3, .1, dict(pitch=170))]
    foley += [("step", t, .05, -.2) for a in ppl[:2] for t in C.footsteps(a, dur)][:10]
    amb = sfx.city_ambience(dur + .5, seed=291, night=False, traffic=1.0) * .65
    return dict(shots=[shot], foley=foley, amb=amb)


def shot_team(w, h, dur, ctx):
    """A boardroom by day (our illustration, nobody's real room). The display draws the Commanders' reported price
    ($6.05bn, an NFL record: CNBC, 20 July 2023, citing media reports) and YOUR $1BN on one scale; ABOUT 1/6 lands on
    'sixth'; the people at the table look up."""
    t_6 = max(.6, find_t(ctx, "billion") - .6)
    t_x = max(t_6 + 1.6, find_t(ctx, "sixth") - .2)
    sc = 140.0
    scr = (_head(40, 56, "A FOOTBALL TEAM · $ BILLION", "WASHINGTON COMMANDERS, SOLD 2023 · PRICE AS REPORTED")
           + _t(40, 170, "THE TEAM", 24, fill=DIM, anchor="start", family="Sans", weight=700, extra=LS)
           + f'<rect x="40" y="186" width="{6.05 * sc:.0f}" height="80" fill="#5E7378" {C.kv(width=[[0, 0], [.05, 0], [1.2, round(6.05 * sc), "out"]])}/>'
           + _ktf(_t(40 + 6.05 * sc - 20, 240, "$6.05BN", 40, fill=LIGHT, anchor="end", family="Sans", weight=700), 1.1, .3)
           + _t(40, 330, "YOUR BILLION", 24, fill=MUSTARD, anchor="start", family="Sans", weight=700, extra=LS)
           + f'<rect x="40" y="346" width="{1 * sc:.0f}" height="80" fill="{MUSTARD}" {C.kv(width=[[0, 0], [t_6, 0], [t_6 + .8, round(sc), "out"]])}/>'
           + _ktf(_t(40 + sc + 16, 400, "$1BN", 40, fill=MUSTARD, anchor="start", family="Sans", weight=700), t_6 + .7, .3)
           + _ktf(_r(560, 350, 300, 70, RED, rx=35, sw=0) + _t(710, 398, "ABOUT 1/6", 34, fill=LIGHT, family="Sans", weight=700, extra=LS), t_x, .35)
           + _t(40, 500, "CNBC, JULY 20, 2023 (NFL-RECORD PRICE, PER MEDIA REPORTS)", 16, fill="#5E7378", anchor="start", family="Sans", weight=600, extra=LS))
    layers_, anc = boardroom_2001(screen=scr, seed=73, dusk=False)
    ppl = directors(anc, dur, react_at=t_x + .2, mood="neutral")
    layers = _room_layers(layers_, ppl)
    sx, sy = anc["screen"]
    cam = [[0, _zx(sx), _zy(sy), .98], [t_6 + .8, _zx(sx + 6), _zy(sy), 1.03, "sine"], [t_x + .2, _zx(sx), _zy(sy + 10), 1.05, "sine"],
           [t_x + 1.8, 900, 560, .84, "inout"], [dur, 920, 560, .8, "sine"]]
    over = [title("A football team", "Priced in billions", w, h, d=min(2.4, t_6 + .4)), badge("Our illustration · price as reported by CNBC", w, h)]
    shot = dict(dur=dur, layers=layers, actors=ppl, cam=cam, focus=[[0, .4], [t_x + .6, .4], [t_x + 1.8, .8]], dof=5, shake=.3, over=over,
                grade="warm", vig=1.05, tin=("dissolve", .35))
    import sfx
    foley = [("flap", 1.2, .3, 0), ("flap", t_6 + .8, .3, 0), ("hit", t_x + .15, .3, 0, dict(pitch=150)), ("paper", t_x + .5, .2, -.2)]
    amb = sfx.room_tone(dur + .5, seed=731, clock=False, street=.1) * .8
    return dict(shots=[shot], foley=foley, amb=amb)


def shot_city(w, h, dur, ctx):
    """An office at dusk. Stockton's budget for 1 July 2026 to 30 June 2027 (Stocktonia, 9 June 2026: citywide
    expenditures about $1.05bn; police, all funds, about $202.2M; fire about $101.6M) builds as a stacked bar on the
    words; then YOUR $1BN runs along a July-to-June strip on the same length and stops in mid June (348 days)."""
    t_p = max(.8, find_t(ctx, "police") - .2)
    t_f = max(t_p + 1.0, find_t(ctx, "fire") - .2)
    t_e = max(t_f + 1.0, find_t(ctx, "everything") - .2)
    t_y = max(t_e + 1.4, find_t(ctx, "A billion pays") - .2)
    t_j = max(t_y + 1.6, find_t(ctx, "middle of June") - .2)
    L_ = 900.0
    sc = L_ / 1050.0
    pw, fw, ew = 202.2 * sc, 101.6 * sc, (1050 - 202.2 - 101.6) * sc
    def seg(x, wpx, col, t, lab, val, dx=0):
        x2 = x + dx
        return (f'<rect x="{x:.0f}" y="170" width="{wpx:.0f}" height="90" fill="{col}" {C.kv(width=[[0, 0], [t, 0], [t + .7, round(wpx), "out"]])}/>'
                + _ktf(_t(x2 + 12, 300, lab, 20, fill=col if col != "#5E7378" else "#C9D4D6", anchor="start", family="Sans", weight=700, extra=LS)
                       + _t(x2 + 12, 330, val, 26, fill=LIGHT, anchor="start", family="Sans", weight=700), t + .5, .3))
    months = "JASONDJFMAMJ"
    strip = "".join(_t(50 + (k + .5) * L_ / 12, 470, m, 20, fill=DIM, family="Sans", weight=700) for k, m in enumerate(months))
    scr = (_head(50, 56, "STOCKTON, CALIFORNIA · ONE YEAR'S BUDGET", "JULY 2026 TO JUNE 2027 · CITYWIDE SPENDING, ABOUT $1.05BN")
           + seg(50, pw, RED, t_p, "POLICE", "$202.2M") + seg(50 + pw, fw, MUSTARD, t_f, "FIRE", "$101.6M")
           + seg(50 + pw + fw, ew, "#5E7378", t_e, "EVERYTHING ELSE", "ABOUT $746M", dx=70)
           + strip + f'<rect x="50" y="384" width="{L_:.0f}" height="56" fill="#2A3138"/>'
           + f'<rect x="50" y="384" width="{1000 * sc:.0f}" height="56" fill="{TEAL}" {C.kv(width=[[0, 0], [t_y, 0], [t_j, round(1000 * sc), "lin"]])}/>'
           + _ktf(_t(60, 420, "YOUR $1BN", 24, fill=LIGHT, anchor="start", family="Sans", weight=700, extra=LS), t_y, .3)
           + _ktf(_r(50 + 1000 * sc - 230, 330, 260, 46, RED, rx=23, sw=0) + _t(50 + 1000 * sc - 100, 362, "GONE: MID JUNE", 22, fill=LIGHT, family="Sans", weight=700, extra=LS), t_j, .3)
           + _t(50, 506, "STOCKTONIA, JUNE 9, 2026 · OUR ARITHMETIC: 348 DAYS", 15, fill="#5E7378", anchor="start", family="Sans", weight=600, extra=LS))
    layers_, anc = bank_office_today(screen=scr, seed=95, front_monitor=False, dusk=True)
    feet = anc["feet"]
    looks = ["office_2023", "staff_2001", "office_2023c"]
    ppl = []
    for i in range(3):
        t0 = .4 + i * dur / 3.6
        x0, v = (-700, 140) if i % 2 == 0 else (2600, -130)
        pos = [[0, x0, feet + i * 12], [t0, x0, feet + i * 12], [dur + 1, x0 + v * (dur + 1 - t0), feet + i * 12, "lin"]]
        ppl.append(C.actor(f"ct{i}", looks[i], pos=pos, scale=.95, seed=330 + i, dir=1 if v > 0 else -1, amp=20))
    layers = [lay(z, s) for k, (z, s) in layers_.items() if k not in ("back", "front")]
    layers.append(lay(.62, layers_["back"][1]))
    layers.append(lay(.7, "".join(a["svg"] for a in ppl)))
    layers.append(lay(.86, layers_["front"][1]))
    cam = [[0, 900, 560, 1.0], [t_p - .3, 1000, 470, 1.18, "inout"], [t_y, 1020, 470, 1.24, "sine"], [t_j + .8, 1040, 480, 1.27, "sine"],
           [dur, 990, 530, 1.08, "inout"]]
    over = [title("A whole city", "Stockton, California", w, h, d=min(2.4, t_p + .4)), badge("Our illustration · figures reported by Stocktonia", w, h)]
    shot = dict(dur=dur, layers=layers, actors=ppl, cam=cam, focus=[[0, .5]], dof=3, shake=.2, over=over, grade="dusk", vig=1.08, tin=("dissolve", .35))
    import sfx
    foley = [("flap", t + .7, .3, 0) for t in (t_p, t_f, t_e)] + [("tick", t_y + .1, .3, 0), ("hit", t_j + .1, .3, .1, dict(pitch=150))]
    foley += [("step", t, .05, -.2) for a in ppl[:2] for t in C.footsteps(a, dur)][:10]
    amb = sfx.room_tone(dur + .5, seed=951, clock=False, street=.2) * .8
    return dict(shots=[shot], foley=foley, amb=amb)


def shot_interest(w, h, dur, ctx):
    """A kitchen at night. The laptop shows OUR ASSUMPTION and counts what $1bn pays a day at 3%, 4% and 5% a year
    ($82,192, $109,589, $136,986: ep017_checks.py) on the words; BEFORE TAX AND INFLATION lands last. Not a promise."""
    t4 = max(.9, find_t(ctx, "a day") - .6)
    t3 = max(t4 + 1.2, find_t(ctx, "three percent") - .2)
    t5 = max(t3 + 1.2, find_t(ctx, "At five") - .2)
    t_tax = max(t5 + 1.0, find_t(ctx, "before tax") - .2)
    scr = (_t(24, 44, "$1 BILLION EARNING... A DAY", 20, fill=LIGHT, anchor="start", family="Sans", weight=700, extra=LS)
           + _t(24, 70, "OUR ASSUMPTION, NOT A PROMISE · OUR ARITHMETIC", 13, fill=MUSTARD, anchor="start", family="Sans", weight=700, extra=LS)
           + rows_screen([("AT 4% A YEAR", None, MUSTARD, t4 - .2, [[0, 0], [t4, 0], [t4 + 1.0, 109589, "out"]], (0, "$", "")),
                          ("AT 3% A YEAR", None, "#C9D4D6", t3 - .2, [[0, 0], [t3, 0], [t3 + .8, 82192, "out"]], (0, "$", "")),
                          ("AT 5% A YEAR", None, "#C9D4D6", t5 - .2, [[0, 0], [t5, 0], [t5 + .8, 136986, "out"]], (0, "$", ""))],
                         x0=24, y0=150, step=78, wid=570, size=26)
           + _ktf(_r(24, 318, 572, 44, RED, rx=22, sw=0) + _t(310, 348, "BEFORE TAX AND INFLATION", 20, fill=LIGHT, family="Sans", weight=700, extra=LS), t_tax, .3))
    layers_, anc = kitchen_2021(night=True, seed=37, screen=scr)
    sx, sy = anc["seat"]
    viewer = C.actor("it_v", "office_2023b", pos=[[0, sx, sy]], scale=1.0, seed=321, dir=-1, walk=False,
                     pose_keys=_alive([[0, C.pose("seated", head=10, eyeY=1)], [t4 - .3, C.pose("seated", head=12, lean=10, eyeY=1)],
                                       [t4 + 1.2, C.pose("seated", head=-4, lean=-4, brow=1, mouth=2)], [t_tax + .4, C.pose("seated", shF=30, elF=110, head=6, brow=-.5)],
                                       [dur, C.pose("seated", shF=30, elF=110, head=4)]], dur, t0=.8))
    layers = [lay(z, s, noblur=(k in ("glow",))) for k, (z, s) in layers_.items() if k != "table"]
    layers.append(lay(.82, viewer["svg"]))
    layers.append(lay(.85, layers_["table"][1]))
    zx = lambda x, z=.85: 960 + (x - 960) / z
    zy = lambda y, z=.85: 540 + (y - 540) / z
    lx, ly = anc["laptop"]
    cam = [[0, zx(900), zy(640), .98], [t4 - .4, zx(lx), zy(ly - 240), 1.5, "inout"], [t5 + 1.0, zx(lx + 20), zy(ly - 240), 1.6, "sine"],
           [dur, zx(900), zy(620), 1.15, "inout"]]
    over = [badge("Our illustration · rates are our assumption", w, h)]
    shot = dict(dur=dur, layers=layers, actors=[viewer], cam=cam, focus=[[0, .85]], dof=4, shake=.25, over=over, grade="warm", vig=1.15, tin=("dissolve", .35))
    import sfx
    foley = [("tick", t + .1, .3, 0) for t in (t4, t3, t5)] + [("hit", t_tax + .2, .3, 0, dict(pitch=160))]
    amb = sfx.room_tone(dur + .5, seed=371, clock=True, street=.2) * .8
    return dict(shots=[shot], foley=foley, amb=amb)


SHOTS = dict(hook_1bn=shot_hook_1bn, seconds=shot_seconds, income=shot_income, garage=shot_garage, team=shot_team, city=shot_city,
             interest=shot_interest)
