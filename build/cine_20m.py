"""
Filmed beats for YouTube #19 (2 Dec 2026), what if: you inherited $20 million tomorrow. Shots for build/cine.py, used
by build/youtube_ep019.py as kind="cine" beats. Sets come from earlier films (street_today, kitchen_2021,
bank_office_today, boardroom_2001); new here: an estate-tax screen that splits $20M at the $15M line, a runway chart
(three spending rates on one true axis of years and dollars), and a family tree that splits the money three times.

Shots (fn(w, h, dur, ctx) -> dict(shots, foley, amb)):
  hook_20m    frame 0: a night street's billboard counts $0 to $20,000,000 by 1.4 s; LEFT TO YOU lands on
              'leaves it', TOMORROW on 'tomorrow'; on 'one number' a ? lands and the camera pulls back to the street
  income      a kitchen by day: the laptop types the 2025 median household income ($87,460, Census) and counts the
              years $20M is at that pay (almost 229)
  estate      an office by day: the wall screen draws the $20M estate on one scale, the $15M IRS line, the $5M above
              it, x 40% = $2M of tax, and YOU RECEIVE ABOUT $18M
  earns       a kitchen at night: the laptop lists our assumption (2%, 4%, 6% a year after inflation) and counts what
              $18M pays a year; the 4% row is lit; BEFORE INCOME TAX lands last
  runway      a boardroom by day: the display draws three balance paths on one axis (years 0 to 40, $0 to $20M, real
              terms, our assumption 4%): spend $720K (flat, FOREVER), $1M (to zero at about 32 years), $2M (about 11)
  tree        an office at dusk: the wall screen splits $18M into 2 x $9M, 4 x $4.5M, 8 x $2.25M; ABOUT $90K A YEAR
              EACH lands beside the median household's $87,460
Facts on screen come only from the sources in youtube_ep019.py's docstring; the rate is our assumption, badged.
Nobody speaks; nobody is a likeness.
"""

import math
import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).parent))

import cine as C            # noqa: E402
import cine_lib as L        # noqa: E402
from cine_1907 import lay, badge                                    # noqa: E402
from cine_1920 import title                                         # noqa: E402
from cine_2021 import street_today, kitchen_2021, _ktf, STREET_LOOKS   # noqa: E402
from cine_2023 import bank_office_today, rows_screen, find_t, _alive, _readers   # noqa: E402
from cine_2001 import boardroom_2001, directors, _room_layers, _zx, _zy             # noqa: E402
from cine_billion import traffic, _count, _head                    # noqa: E402

INK, RED, TEAL, MUSTARD = C.INK, C.RED, C.TEAL, C.MUSTARD
_r, _t = L._r, L._t
LIGHT, DIM = "#F4F1EA", "#8FA3A8"
LS = 'letter-spacing="2"'
NET, RATE = 18_000_000, .04


def shot_hook_20m(w, h, dur, ctx):
    """The hook. Frame 0: a night street's billboard fills the frame; $0 counts to $20,000,000 by 1.4 s. LEFT TO YOU
    lands on 'leaves it', TOMORROW on 'tomorrow'; on 'one number' a red ? lands and the camera pulls back to the
    street while people walking look up."""
    t_l = max(1.7, find_t(ctx, "leaves it") - .2)
    t_tm = max(t_l + .9, find_t(ctx, "tomorrow") - .2)
    t_q = max(t_tm + 1.0, find_t(ctx, "one number") - .2)
    bb = (_t(450, 54, "TWENTY MILLION DOLLARS", 30, fill=LIGHT, family="Sans", weight=700, extra='letter-spacing="4"')
          + _count(450, 170, [[0, 0], [.05, 0], [1.4, 2e7, "out"]], 112, MUSTARD, pre="$", anchor="middle")
          + _ktf(_t(450, 238, "LEFT TO YOU", 32, fill="#C9D4D6", family="Sans", weight=700, extra=LS), t_l, .3)
          + _ktf(_r(290, 262, 320, 76, RED, rx=38, sw=0) + _t(450, 314, "TOMORROW", 40, fill=LIGHT, family="Sans", weight=700, extra=LS), t_tm, .35)
          + _ktf(_t(820, 330, "?", 120, fill=MUSTARD, family="Serif", weight=700), t_q, .3)
          + _t(450, 366, "WHAT IF · OUR ILLUSTRATION", 16, fill=DIM, family="Sans", weight=600, extra=LS))
    layers_, anc = street_today(night=True, seed=43, billboard=bb)
    _, cr = L.crowd(8, (-600, 2600), anc["feet"], .95, z_seed=21, looks=STREET_LOOKS, speed=(55, 95), dur=dur + 1, talkers=0, prefix="hk")
    ppl = _readers(cr, STREET_LOOKS, every=3)
    layers = [lay(z, s, noblur=(k in ("light", "sky"))) for k, (z, s) in layers_.items()]
    layers.insert(len(layers) - 1, lay(.62, traffic(dur, y=1085, n=3, color="#3E4F66", seed=3, lit=True, speed=420)))
    layers.insert(len(layers) - 1, lay(.76, "".join(a["svg"] for a in ppl)))
    bx, by = anc["billboard"]
    zx = lambda x, z=.5: 960 + (x - 960) / z
    zy = lambda y, z=.5: 540 + (y - 540) / z
    cam = [[0, zx(bx), zy(by + 10), 1.9], [1.4, zx(bx), zy(by + 14), 1.93, "sine"], [t_tm + .6, zx(bx), zy(by + 20), 1.98, "sine"],
           [t_q + 1.6, 960, 560, .92, "inout"], [dur, 960, 570, .9, "sine"]]
    over = [badge("Our illustration · what if", w, h)]
    shot = dict(dur=dur, layers=layers, actors=ppl, cam=cam, focus=[[0, .5], [t_q + .4, .5], [t_q + 1.6, .76]], dof=4, shake=.3, over=over,
                grade="cool", vig=1.1)
    import sfx
    foley = [("tick", .1, .3, 0), ("hit", 1.45, .35, 0, dict(pitch=150)), ("tick", t_l + .1, .3, .1), ("hit", t_tm + .2, .3, 0, dict(pitch=170)),
             ("tick", t_q + .1, .3, 0)]
    foley += [("step", t, .05, -.2) for a in ppl[:3] for t in C.footsteps(a, dur) if t > t_q][:12]
    amb = sfx.city_ambience(dur + .5, seed=431, night=True, traffic=.6) * .6
    return dict(shots=[shot], foley=foley, amb=amb)


def shot_income(w, h, dur, ctx):
    """A kitchen by day (our illustration). The laptop types the 2025 median household income (Census: $87,460) and
    counts how many years of that pay $20M is: 228.7, said 'almost two hundred and thirty' (ep019_checks.py)."""
    t_inc = max(1.0, find_t(ctx, "eighty seven") - .2)
    t_yrs = max(t_inc + 1.4, find_t(ctx, "two hundred and thirty") - .2)
    scr = (_t(24, 44, "MEDIAN US HOUSEHOLD INCOME, 2025", 20, fill=LIGHT, anchor="start", family="Sans", weight=700, extra=LS)
           + _t(24, 70, "US CENSUS BUREAU, SEPTEMBER 2026 · OUR ARITHMETIC", 13, fill=DIM, anchor="start", family="Sans", weight=600, extra=LS)
           + rows_screen([("A YEAR", None, "#C9D4D6", t_inc - .2, [[0, 0], [t_inc, 0], [t_inc + .8, 87460, "out"]], (0, "$", "")),
                          ("$20 MILLION IS", None, MUSTARD, t_yrs - .2, [[0, 0], [t_yrs, 0], [t_yrs + 1.2, 228.7, "out"]], (1, "", " YEARS"))],
                         x0=24, y0=160, step=110, wid=570, size=26)
           + _ktf(_t(24, 330, "OF THAT PAY", 18, fill=DIM, anchor="start", family="Sans", weight=700, extra=LS), t_yrs + 1.0, .3))
    layers_, anc = kitchen_2021(night=False, seed=39, screen=scr)
    sx, sy = anc["seat"]
    viewer = C.actor("in_v", "office_2023c", pos=[[0, sx, sy]], scale=1.0, seed=331, dir=-1, walk=False,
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
    amb = sfx.room_tone(dur + .5, seed=391, clock=True, street=.25) * .8
    return dict(shots=[shot], foley=foley, amb=amb)


def shot_estate(w, h, dur, ctx):
    """An office by day. The wall screen draws the $20M estate on one scale (900 px = $20M), the $15M line (IRS: the
    basic exclusion amount for 2026), the $5M above it in red, x 40% (26 USC 2001(c), the top rate) = $2M of tax, and
    YOU RECEIVE ABOUT $18M (our example: the whole estate, one heir, no spouse or deductions, no state tax)."""
    t_5 = max(.9, find_t(ctx, "five million") - .2)
    t_40 = max(t_5 + 1.0, find_t(ctx, "forty percent") - .2)
    t_2 = max(t_40 + 1.0, find_t(ctx, "two million") - .2)
    t_18 = max(t_2 + 1.0, find_t(ctx, "eighteen") - .2)
    sc = 900 / 20.0
    x15 = 50 + 15 * sc
    scr = (_head(50, 56, "AN ESTATE OF $20M · US FEDERAL ESTATE TAX, 2026", "OUR EXAMPLE: ONE HEIR, NO SPOUSE, NO DEDUCTIONS, NO STATE TAX")
           + f'<rect x="50" y="170" width="{15 * sc:.0f}" height="90" fill="#5E7378" {C.kv(width=[[0, 0], [.1, 0], [1.0, round(15 * sc), "out"]])}/>'
           + _ktf(_t(62, 300, "EXCLUDED: FIRST $15M (IRS)", 22, fill="#C9D4D6", anchor="start", family="Sans", weight=700, extra=LS), .8, .3)
           + f'<rect x="{x15:.0f}" y="170" width="{5 * sc:.0f}" height="90" fill="{RED}" {C.kv(width=[[0, 0], [t_5, 0], [t_5 + .7, round(5 * sc), "out"]])}/>'
           + _ktf(_t(x15 + 12, 228, "$5M", 34, fill=LIGHT, anchor="start", family="Sans", weight=700), t_5 + .5, .3)
           + f'<path d="M{x15:.0f},150 L{x15:.0f},280" stroke="{MUSTARD}" stroke-width="5" stroke-dasharray="10 8"/>'
           + _ktf(_t(x15 + 112, 300, "x 40%", 30, fill=MUSTARD, anchor="start", family="Sans", weight=700), t_40, .3)
           + _ktf(_r(50, 340, 420, 70, RED, rx=35, sw=0) + _t(260, 388, "TAX: $2,000,000", 32, fill=LIGHT, family="Sans", weight=700, extra=LS), t_2, .35)
           + _ktf(_r(500, 340, 450, 70, TEAL, rx=35, sw=0) + _t(725, 388, "YOU RECEIVE ~$18M", 32, fill=LIGHT, family="Sans", weight=700, extra=LS), t_18, .35)
           + _t(50, 470, "IRS: BASIC EXCLUSION $15,000,000 (2026) · 26 USC 2001(c): 40% TOP RATE · OUR ARITHMETIC", 14, fill="#5E7378", anchor="start", family="Sans", weight=600, extra=LS))
    layers_, anc = bank_office_today(screen=scr, seed=97, front_monitor=False, dusk=False)
    feet = anc["feet"]
    walker = C.actor("es_w", "office_2023", pos=[[0, -500, feet], [.3, -500, feet], [t_40, 400, feet], [dur + 1, 420, feet, "lin"]], scale=.95, seed=341, dir=1, amp=20)
    sit = C.actor("es_s", "office_2023b", pos=[[0, 1420, 1000]], scale=.92, seed=342, dir=-1, walk=False,
                  pose_keys=_alive([[0, C.pose("seated", head=10, eyeY=1)], [t_2, C.pose("seated", head=10, eyeY=1)],
                                    [t_2 + .4, C.pose("seated", head=-14, lean=-4, brow=.8)], [dur, C.pose("seated", head=-10)]], dur, t0=.6))
    layers = [lay(z, s) for k, (z, s) in layers_.items() if k not in ("back", "front")]
    layers.append(lay(.62, layers_["back"][1]))
    layers.append(lay(.7, walker["svg"] + sit["svg"]))
    layers.append(lay(.86, layers_["front"][1]))
    cam = [[0, 880, 600, .95], [.9, 960, 480, 1.16, "inout"], [t_2, 1010, 470, 1.22, "sine"], [dur, 990, 520, 1.08, "inout"]]
    over = [title("Is it all yours?", "The estate tax, 2026", w, h, d=min(2.4, t_5 + .6)), badge("Our illustration · IRS figures · our arithmetic", w, h)]
    shot = dict(dur=dur, layers=layers, actors=[walker, sit], cam=cam, focus=[[0, .55]], dof=3, shake=.2, over=over, grade="warm", vig=1.05,
                tin=("dissolve", .35))
    import sfx
    foley = [("flap", 1.0, .3, 0), ("flap", t_5 + .7, .3, 0), ("tick", t_40 + .1, .3, 0), ("hit", t_2 + .1, .3, .1, dict(pitch=150)),
             ("hit", t_18 + .1, .3, 0, dict(pitch=180))]
    foley += [("step", t, .05, -.2) for t in C.footsteps(walker, dur)][:12]
    amb = sfx.room_tone(dur + .5, seed=971, clock=False, street=.15) * .8
    return dict(shots=[shot], foley=foley, amb=amb)


def shot_earns(w, h, dur, ctx):
    """A kitchen at night. The laptop shows OUR ASSUMPTION and counts what $18M pays a year at 4%, 2% and 6% after
    inflation ($720,000, $360,000, $1,080,000: ep019_checks.py); BEFORE INCOME TAX lands last. Not a promise."""
    t4 = max(.9, find_t(ctx, "seven hundred") - .2)
    t2 = max(t4 + 1.2, find_t(ctx, "two percent") - .2)
    t6 = max(t2 + 1.2, find_t(ctx, "At six") - .2)
    t_tax = max(t6 + 1.0, find_t(ctx, "income tax") - .2)
    scr = (_t(24, 44, "$18 MILLION EARNING... A YEAR", 20, fill=LIGHT, anchor="start", family="Sans", weight=700, extra=LS)
           + _t(24, 70, "AFTER INFLATION · OUR ASSUMPTION, NOT A PROMISE", 13, fill=MUSTARD, anchor="start", family="Sans", weight=700, extra=LS)
           + rows_screen([("AT 4% A YEAR", None, MUSTARD, t4 - .2, [[0, 0], [t4, 0], [t4 + 1.0, 720000, "out"]], (0, "$", "")),
                          ("AT 2% A YEAR", None, "#C9D4D6", t2 - .2, [[0, 0], [t2, 0], [t2 + .8, 360000, "out"]], (0, "$", "")),
                          ("AT 6% A YEAR", None, "#C9D4D6", t6 - .2, [[0, 0], [t6, 0], [t6 + .8, 1080000, "out"]], (0, "$", ""))],
                         x0=24, y0=150, step=78, wid=570, size=26)
           + _ktf(_r(24, 318, 572, 44, RED, rx=22, sw=0) + _t(310, 348, "BEFORE INCOME TAX", 20, fill=LIGHT, family="Sans", weight=700, extra=LS), t_tax, .3))
    layers_, anc = kitchen_2021(night=True, seed=41, screen=scr)
    sx, sy = anc["seat"]
    viewer = C.actor("er_v", "office_2023b", pos=[[0, sx, sy]], scale=1.0, seed=351, dir=-1, walk=False,
                     pose_keys=_alive([[0, C.pose("seated", head=10, eyeY=1)], [t4 - .3, C.pose("seated", head=12, lean=10, eyeY=1)],
                                       [t4 + 1.2, C.pose("seated", head=-4, lean=-4, brow=1, mouth=2)], [t_tax + .4, C.pose("seated", shF=30, elF=110, head=6, brow=-.5)],
                                       [dur, C.pose("seated", shF=30, elF=110, head=4)]], dur, t0=.8))
    layers = [lay(z, s, noblur=(k in ("glow",))) for k, (z, s) in layers_.items() if k != "table"]
    layers.append(lay(.82, viewer["svg"]))
    layers.append(lay(.85, layers_["table"][1]))
    zx = lambda x, z=.85: 960 + (x - 960) / z
    zy = lambda y, z=.85: 540 + (y - 540) / z
    lx, ly = anc["laptop"]
    cam = [[0, zx(900), zy(640), .98], [t4 - .4, zx(lx), zy(ly - 240), 1.5, "inout"], [t6 + 1.0, zx(lx + 20), zy(ly - 240), 1.6, "sine"],
           [dur, zx(900), zy(620), 1.15, "inout"]]
    over = [badge("Our illustration · the rate is our assumption", w, h)]
    shot = dict(dur=dur, layers=layers, actors=[viewer], cam=cam, focus=[[0, .85]], dof=4, shake=.25, over=over, grade="warm", vig=1.15, tin=("dissolve", .35))
    import sfx
    foley = [("tick", t + .1, .3, 0) for t in (t4, t2, t6)] + [("hit", t_tax + .2, .3, 0, dict(pitch=160))]
    amb = sfx.room_tone(dur + .5, seed=411, clock=True, street=.2) * .8
    return dict(shots=[shot], foley=foley, amb=amb)


def balance(spend, years=40, P=NET, r=RATE):
    """Year-end balances in today's dollars at r a year after inflation, spending at each year end; stops at zero
    (the last point is where the line crosses zero, interpolated)."""
    pts, b = [(0, P)], P
    for n in range(1, years + 1):
        nb = b * (1 + r) - spend
        if nb <= 0:
            pts.append((n - 1 + b / (b - nb) if b != nb else n, 0))
            break
        b = nb
        pts.append((n, b))
    return pts


def shot_runway(w, h, dur, ctx):
    """A boardroom by day (our illustration). The display draws the balance of $18M over 40 years on one true axis
    (years 0 to 40, $0 to $20M, today's dollars at our assumed 4% after inflation): spending $720K a year stays flat
    (FOREVER), $1M reaches zero at about 32 years, $2M at about 11 (ep019_checks.py: 32.5 and 11.4). Each line draws
    on its words; the people at the table look up on 'eleven'."""
    t_1 = max(.4, find_t(ctx, "About thirty two") - .3)
    t_2 = max(t_1 + 1.4, find_t(ctx, "two million") - .2)
    t_9 = max(t_2 + 1.2, find_t(ctx, "nine") - .2)
    X0, Y0, WX, HY = 110, 440, 780, 300          # plot origin (bottom left) and size
    px = lambda yr: X0 + WX * yr / 40.0
    py = lambda v: Y0 - HY * v / 20e6
    path = lambda pts: "M" + " L".join(f"{px(a):.1f},{py(b):.1f}" for a, b in pts)
    axes = (f'<path d="M{X0},{Y0 - HY - 10} L{X0},{Y0} L{X0 + WX + 10},{Y0}" fill="none" stroke="#5E7378" stroke-width="3"/>'
            + "".join(_t(px(y), Y0 + 30, str(y), 18, fill=DIM, family="Sans", weight=700) for y in (0, 10, 20, 30, 40))
            + "".join(_t(X0 - 12, py(v) + 6, f"${v / 1e6:.0f}M", 18, fill=DIM, anchor="end", family="Sans", weight=700) for v in (0, 10e6, 20e6))
            + _t(X0 + WX / 2, Y0 + 58, "YEARS", 16, fill=DIM, family="Sans", weight=700, extra=LS))
    flat = balance(720_000)
    one = balance(1_000_000)
    two = balance(2_000_000)
    scr = (_head(50, 50, "$18M, SPENT A YEAR AT...", "TODAY'S DOLLARS · OUR ASSUMPTION: 4% A YEAR AFTER INFLATION")
           + axes
           + f'<path d="{path(flat)}" fill="none" stroke="{TEAL}" stroke-width="7" {C.kv(dash=[[0, 0], [.2, 0], [1.4, 1, "inout"]])}/>'
           + _ktf(_t(px(40) - 4, py(18e6) - 16, "$720K: FOREVER", 22, fill=TEAL, anchor="end", family="Sans", weight=700, extra=LS), 1.2, .3)
           + f'<path d="{path(one)}" fill="none" stroke="{MUSTARD}" stroke-width="7" {C.kv(dash=[[0, 0], [t_1 - .6, 0], [t_1 + .6, 1, "inout"]])}/>'
           + _ktf(_r(px(32.5) - 120, py(0) - 64, 240, 44, MUSTARD, rx=22, sw=0)
                  + _t(px(32.5), py(0) - 34, "$1M: ~32 YEARS", 20, fill=INK, family="Sans", weight=700), t_1 + .5, .3)
           + f'<path d="{path(two)}" fill="none" stroke="{RED}" stroke-width="7" {C.kv(dash=[[0, 0], [t_2, 0], [t_2 + .9, 1, "inout"]])}/>'
           + _ktf(_r(px(11.4) - 10, py(0) - 120, 250, 44, RED, rx=22, sw=0)
                  + _t(px(11.4) + 115, py(0) - 90, "$2M: ~11 YEARS", 20, fill=LIGHT, family="Sans", weight=700), t_2 + .8, .3)
           + f'<path d="M{px(0)},{py(18e6)} L{px(9)},{py(0)}" fill="none" stroke="#C9D4D6" stroke-width="4" stroke-dasharray="10 9" '
             f'{C.kv(dash=[[0, 0], [t_9, 0], [t_9 + .7, 1, "inout"]])}/>'
           + _ktf(_t(px(9) + 8, py(4e6), "NO GROWTH: 9", 18, fill="#C9D4D6", anchor="start", family="Sans", weight=700), t_9 + .6, .3)
           + _t(50, 528, "OUR ARITHMETIC (ep019_checks) · AN ASSUMPTION, NOT A FORECAST", 14, fill="#5E7378", anchor="start", family="Sans", weight=600, extra=LS))
    layers_, anc = boardroom_2001(screen=scr, seed=77, dusk=False)
    ppl = directors(anc, dur, react_at=t_2 + .9, mood="neutral")
    layers = _room_layers(layers_, ppl)
    sx, sy = anc["screen"]
    cam = [[0, _zx(sx), _zy(sy), .98], [t_1 + .6, _zx(sx + 6), _zy(sy), 1.03, "sine"], [t_2 + .9, _zx(sx), _zy(sy + 10), 1.05, "sine"],
           [t_9 + 1.6, 900, 560, .86, "inout"], [dur, 920, 560, .82, "sine"]]
    over = [title("How long it lasts", "Three spending rates", w, h, d=min(2.2, t_1 + .2)), badge("Our illustration · our assumption and arithmetic", w, h)]
    shot = dict(dur=dur, layers=layers, actors=ppl, cam=cam, focus=[[0, .4], [t_9 + .6, .4], [t_9 + 1.6, .8]], dof=5, shake=.3, over=over,
                grade="warm", vig=1.05, tin=("dissolve", .35))
    import sfx
    foley = [("flap", 1.3, .3, 0), ("tick", t_1 + .55, .3, 0), ("hit", t_2 + .85, .3, 0, dict(pitch=150)), ("tick", t_9 + .6, .3, 0),
             ("paper", t_2 + 1.2, .2, -.2)]
    amb = sfx.room_tone(dur + .5, seed=771, clock=False, street=.1) * .8
    return dict(shots=[shot], foley=foley, amb=amb)


def shot_tree(w, h, dur, ctx):
    """An office at dusk. The wall screen splits $18M down three generations, two children each time (our example):
    2 x $9M on 'nine million', 4 x $4.5M on 'four and a half', 8 x $2.25M on 'two and a quarter'; ABOUT $90K A YEAR
    EACH (4% of $2.25M, our assumption) lands beside the median household's $87,460 (Census, 2025)."""
    t_9 = max(.6, find_t(ctx, "nine million") - .2)
    t_45 = max(t_9 + 1.0, find_t(ctx, "four and a half") - .2)
    t_225 = max(t_45 + 1.0, find_t(ctx, "two and a quarter") - .2)
    t_90 = max(t_225 + 1.0, find_t(ctx, "ninety thousand") - .2)
    t_med = max(t_90 + 1.0, find_t(ctx, "median") - .2)
    W_ = 700.0
    rows = [(1, "$18M", 0.0, "YOU"), (2, "$9M", t_9, "CHILDREN"), (4, "$4.5M", t_45, "GRANDCHILDREN"), (8, "$2.25M", t_225, "GREAT GRANDCHILDREN")]
    s = _head(50, 50, "ONE INHERITANCE, SPLIT IN TWO EACH GENERATION", "OUR EXAMPLE · REAL VALUE KEPT AT 4% AFTER INFLATION")
    prev = []
    for k, (n, val, t, lab) in enumerate(rows):
        y = 130 + k * 76
        xs = [50 + W_ * (i + .5) / n for i in range(n)]
        bw = min(170, W_ / n - 14)
        for i, x in enumerate(xs):
            if prev:
                px_ = prev[i // 2]
                s += (f'<path d="M{px_:.0f},{y - 40} L{x:.0f},{y - 6}" stroke="#5E7378" stroke-width="3" '
                      f'{C.kv(dash=[[0, 0], [t, 0], [t + .4, 1]])}/>')
            col = TEAL if k < 3 else MUSTARD
            s += _ktf(_r(x - bw / 2, y - 4, bw, 40, col, rx=10, sw=0) + _t(x, y + 25, val, 18 if n == 8 else 24, fill=INK if col == MUSTARD else LIGHT,
                                                                           family="Sans", weight=700), t + .25, .3)
        s += _ktf(_t(975, y + 24, lab, 13, fill=DIM, anchor="end", family="Sans", weight=700, extra=LS), t + .3, .3)
        prev = xs
    s += (_ktf(_r(50, 428, 430, 50, RED, rx=25, sw=0) + _t(265, 462, "EACH: ABOUT $90K A YEAR", 22, fill=LIGHT, family="Sans", weight=700, extra=LS), t_90, .35)
          + _ktf(_r(500, 428, 450, 50, "#2A3138", rx=25, sw=0) + _t(725, 462, "MEDIAN HOUSEHOLD: $87,460", 22, fill="#C9D4D6", family="Sans", weight=700, extra=LS), t_med, .35))
    layers_, anc = bank_office_today(screen=s, seed=99, front_monitor=False, dusk=True)
    feet = anc["feet"]
    looks = ["office_2023", "staff_2001", "office_2023c"]
    ppl = []
    for i in range(3):
        t0 = .4 + i * dur / 3.6
        x0, v = (-700, 140) if i % 2 == 0 else (2600, -130)
        pos = [[0, x0, feet + i * 12], [t0, x0, feet + i * 12], [dur + 1, x0 + v * (dur + 1 - t0), feet + i * 12, "lin"]]
        ppl.append(C.actor(f"tr{i}", looks[i], pos=pos, scale=.86, seed=360 + i, dir=1 if v > 0 else -1, amp=20))
    layers = [lay(z, s_) for k, (z, s_) in layers_.items() if k not in ("back", "front")]
    layers.append(lay(.62, layers_["back"][1]))
    layers.append(lay(.7, "".join(a["svg"] for a in ppl)))
    layers.append(lay(.86, layers_["front"][1]))
    cam = [[0, 900, 560, 1.0], [t_9 - .3, 1000, 470, 1.18, "inout"], [t_225, 1020, 480, 1.24, "sine"], [t_med + .8, 1040, 490, 1.27, "sine"],
           [dur, 990, 530, 1.08, "inout"]]
    over = [title("Three generations", "Split, and split again", w, h, d=min(2.2, t_9 + .3)), badge("Our illustration · our example and arithmetic", w, h)]
    shot = dict(dur=dur, layers=layers, actors=ppl, cam=cam, focus=[[0, .5]], dof=3, shake=.2, over=over, grade="dusk", vig=1.08, tin=("dissolve", .35))
    import sfx
    foley = [("flap", t + .3, .3, 0) for t in (t_9, t_45, t_225)] + [("hit", t_90 + .1, .3, .1, dict(pitch=150)), ("tick", t_med + .1, .3, 0)]
    foley += [("step", t, .05, -.2) for a in ppl[:2] for t in C.footsteps(a, dur)][:10]
    amb = sfx.room_tone(dur + .5, seed=991, clock=False, street=.2) * .8
    return dict(shots=[shot], foley=foley, amb=amb)


SHOTS = dict(hook_20m=shot_hook_20m, income=shot_income, estate=shot_estate, earns=shot_earns, runway=shot_runway, tree=shot_tree)

if __name__ == "__main__":
    for s in (720_000, 1_000_000, 2_000_000):
        print(s, balance(s)[-1])
