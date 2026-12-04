"""
Filmed beats for YouTube #21 (4 Dec 2026), what if: you invested $10 a day for 30 years. Shots for build/cine.py, used
by build/youtube_ep021.py as kind="cine" beats. Sets come from earlier films (street_today, kitchen_2021,
bank_office_today, boardroom_2001); new here: a day counter billboard, three growth paths on one true axis, a
stacked bar that splits the pot into money put in and growth, the real 1996 to 2025 path (Damodaran's S&P 500 returns
with dividends) against the money put in, and a start-late / fee screen.

Shots (fn(w, h, dur, ctx) -> dict(shots, foley, amb)):
  hook_10   frame 0: a night street's billboard: $10 A DAY, DAY 0 counting to DAY 10,950 by 1.4 s; PUT IN: $109,500
            lands on 'hundred and nine'; a ? lands on 'become' and the camera pulls back to the street
  savings   a kitchen by day: the laptop types $3,650 A YEAR, then the FDIC national savings rate (0.39%, Nov 2026)
            and what 30 years of it comes to (about $115,924)
  grow      a boardroom by day: three paths on one axis (years 0 to 30, $0 to $600K, today's money, our assumption):
            4% to about $205K, 7% to about $345K, 10% to about $600K, each on its words
  split     an office by day: the wall screen stacks the $345K: $109,500 PUT IN and $235K GROWTH (68%)
  history   an office at dusk: the real path of $3,650 put in at the start of each year 1996 to 2025 (S&P 500 with
            dividends, Damodaran), against the money put in; 2002 and 2008 under it are flagged; END 2025: ~$731K
  late      a kitchen at night: the laptop compares START NOW ($10 a day, 30 years: ~$345K), START 10 YEARS LATER ($20
            a day, 20 years: ~$299K, $146,000 put in), and a 1% fee (~$289K)
Every figure: build/plans/ep021_checks.py. Nobody speaks; nobody is a likeness.
"""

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
Y = 3650

# S&P 500 including dividends, a year (Damodaran, NYU Stern, histretSP.html, updated 5 Jan 2026)
SP = {1996: 22.68, 1997: 33.10, 1998: 28.34, 1999: 20.89, 2000: -9.03, 2001: -11.85, 2002: -21.97, 2003: 28.36, 2004: 10.74,
      2005: 4.83, 2006: 15.61, 2007: 5.48, 2008: -36.55, 2009: 25.94, 2010: 14.82, 2011: 2.10, 2012: 15.89, 2013: 32.15,
      2014: 13.52, 2015: 1.38, 2016: 11.77, 2017: 21.61, 2018: -4.23, 2019: 31.21, 2020: 18.02, 2021: 28.47, 2022: -18.04,
      2023: 26.06, 2024: 24.88, 2025: 17.78}


def fv_path(r, n=30, pmt=Y):
    """Year-end balances, deposits at each year end, growth r a year (our assumption, after inflation)."""
    b, pts = 0.0, [(0, 0.0)]
    for k in range(1, n + 1):
        b = b * (1 + r) + pmt
        pts.append((k, b))
    return pts


def real_path():
    """(year, end-of-year value, put in so far): $3,650 at the start of each year 1996 to 2025, nominal."""
    b, out = 0.0, []
    for k, y in enumerate(range(1996, 2026)):
        b = (b + Y) * (1 + SP[y] / 100)
        out.append((y, b, Y * (k + 1)))
    return out


def shot_hook_10(w, h, dur, ctx):
    """The hook. Frame 0: a night street's billboard fills the frame: $10 A DAY, DAY 0 counts to DAY 10,950 (30 x 365)
    by 1.4 s; FOR 30 YEARS lands on 'thirty years'; PUT IN: $109,500 on 'hundred and nine'; a ? on 'become', and the
    camera pulls back to the street while people walking look up."""
    t_30 = max(1.6, find_t(ctx, "thirty years") - .2)
    t_in = max(t_30 + .9, find_t(ctx, "hundred and nine") - .2)
    t_q = max(t_in + 1.0, find_t(ctx, "become") - .3)
    bb = (_t(450, 120, "$10 A DAY", 96, fill=MUSTARD, family="Serif", weight=700)
          + _count(450, 196, [[0, 0], [.05, 0], [1.4, 10950, "out"]], 50, LIGHT, pre="DAY ", anchor="middle")
          + _ktf(_t(450, 252, "FOR 30 YEARS", 30, fill="#C9D4D6", family="Sans", weight=700, extra=LS), t_30, .3)
          + _ktf(_r(250, 272, 400, 72, RED, rx=36, sw=0) + _t(450, 320, "PUT IN: $109,500", 36, fill=LIGHT, family="Sans", weight=700, extra=LS), t_in, .35)
          + _ktf(_t(820, 330, "?", 120, fill=MUSTARD, family="Serif", weight=700), t_q, .3)
          + _t(450, 368, "WHAT IF · OUR ILLUSTRATION", 16, fill=DIM, family="Sans", weight=600, extra=LS))
    layers_, anc = street_today(night=True, seed=47, billboard=bb)
    _, cr = L.crowd(8, (-600, 2600), anc["feet"], .95, z_seed=23, looks=STREET_LOOKS, speed=(55, 95), dur=dur + 1, talkers=0, prefix="hk")
    ppl = _readers(cr, STREET_LOOKS, every=3)
    layers = [lay(z, s, noblur=(k in ("light", "sky"))) for k, (z, s) in layers_.items()]
    layers.insert(len(layers) - 1, lay(.62, traffic(dur, y=1085, n=3, color="#3E4F66", seed=4, lit=True, speed=420)))
    layers.insert(len(layers) - 1, lay(.76, "".join(a["svg"] for a in ppl)))
    bx, by = anc["billboard"]
    zx = lambda x, z=.5: 960 + (x - 960) / z
    zy = lambda y, z=.5: 540 + (y - 540) / z
    cam = [[0, zx(bx), zy(by + 10), 1.9], [1.4, zx(bx), zy(by + 14), 1.93, "sine"], [t_in + .6, zx(bx), zy(by + 20), 1.98, "sine"],
           [t_q + 1.6, 960, 560, .92, "inout"], [dur, 960, 570, .9, "sine"]]
    over = [badge("Our illustration · what if", w, h)]
    shot = dict(dur=dur, layers=layers, actors=ppl, cam=cam, focus=[[0, .5], [t_q + .4, .5], [t_q + 1.6, .76]], dof=4, shake=.3, over=over,
                grade="cool", vig=1.1)
    import sfx
    foley = [("tick", .1, .3, 0), ("hit", 1.45, .35, 0, dict(pitch=150)), ("tick", t_30 + .1, .3, .1), ("hit", t_in + .2, .3, 0, dict(pitch=170)),
             ("tick", t_q + .1, .3, 0)]
    foley += [("step", t, .05, -.2) for a in ppl[:3] for t in C.footsteps(a, dur) if t > t_q][:12]
    amb = sfx.city_ambience(dur + .5, seed=471, night=True, traffic=.6) * .6
    return dict(shots=[shot], foley=foley, amb=amb)


def shot_savings(w, h, dur, ctx):
    """A kitchen by day. The laptop types $3,650 A YEAR (365 x $10), the FDIC national savings rate (0.39%, November
    2026, FRED SNDR) and what 30 years of $3,650 at that rate comes to: $115,924 (ep021_checks.py)."""
    t_y = max(.9, find_t(ctx, "three thousand") - .2)
    t_r = max(t_y + 1.2, find_t(ctx, "zero point") - .2)
    t_v = max(t_r + 1.2, find_t(ctx, "sixteen thousand") - .9)
    scr = (_t(24, 44, "$10 A DAY, IN A SAVINGS ACCOUNT", 20, fill=LIGHT, anchor="start", family="Sans", weight=700, extra=LS)
           + _t(24, 70, "FDIC NATIONAL RATE, NOVEMBER 2026 · OUR ARITHMETIC", 13, fill=DIM, anchor="start", family="Sans", weight=600, extra=LS)
           + rows_screen([("A YEAR", None, "#C9D4D6", t_y - .2, [[0, 0], [t_y, 0], [t_y + .8, 3650, "out"]], (0, "$", "")),
                          ("SAVINGS RATE", None, "#C9D4D6", t_r - .2, [[0, 0], [t_r, 0], [t_r + .8, .39, "out"]], (2, "", "%")),
                          ("AFTER 30 YEARS", None, MUSTARD, t_v - .2, [[0, 0], [t_v, 0], [t_v + 1.2, 115924, "out"]], (0, "$", ""))],
                         x0=24, y0=150, step=78, wid=570, size=26)
           + _ktf(_t(24, 352, "YOU PUT IN $109,500", 18, fill=DIM, anchor="start", family="Sans", weight=700, extra=LS), t_v + 1.0, .3))
    layers_, anc = kitchen_2021(night=False, seed=53, screen=scr)
    sx, sy = anc["seat"]
    viewer = C.actor("sv_v", "office_2023c", pos=[[0, sx, sy]], scale=1.0, seed=411, dir=-1, walk=False,
                     pose_keys=_alive([[0, C.pose("seated", head=10, eyeY=1)], [t_y - .3, C.pose("seated", head=12, lean=10, eyeY=1)],
                                       [t_v + .8, C.pose("seated", head=-6, lean=-6, brow=1, mouth=2)], [dur, C.pose("seated", shF=30, elF=110, head=4, brow=.5)]],
                                      dur, t0=.8))
    layers = [lay(z, s, noblur=(k in ("glow",))) for k, (z, s) in layers_.items() if k != "table"]
    layers.append(lay(.82, viewer["svg"]))
    layers.append(lay(.85, layers_["table"][1]))
    zx = lambda x, z=.85: 960 + (x - 960) / z
    zy = lambda y, z=.85: 540 + (y - 540) / z
    lx, ly = anc["laptop"]
    # 4 Dec: the camera moves from the first frame (the first cut eased in from a standstill: 0:14 was a static second)
    # and keeps travelling across the screen while the rows type (the hold after the push was the quiet second)
    cam = [[0, zx(1060), zy(600), 1.08], [t_y - .4, zx(lx - 70), zy(ly - 230), 1.46, "lin"], [t_r + .4, zx(lx + 40), zy(ly - 250), 1.56, "sine"],
           [t_v + 1.0, zx(lx - 30), zy(ly - 240), 1.66, "sine"], [dur, zx(920), zy(620), 1.12, "inout"]]
    over = [badge("Our illustration · FDIC rate · our arithmetic", w, h)]
    shot = dict(dur=dur, layers=layers, actors=[viewer], cam=cam, focus=[[0, .85]], dof=4, shake=.25, over=over, grade="warm", vig=1.1, tin=("dissolve", .35))
    import sfx
    foley = [("tick", t_y + .1, .3, 0), ("tick", t_r + .1, .3, 0), ("hit", t_v + 1.25, .3, 0, dict(pitch=160))]
    amb = sfx.room_tone(dur + .5, seed=531, clock=True, street=.25) * .8
    return dict(shots=[shot], foley=foley, amb=amb)


def _axes(X0, Y0, WX, HY, px, py, ymax, ticks, xt=(0, 10, 20, 30), xlab="YEARS"):
    return (f'<path d="M{X0},{Y0 - HY - 10} L{X0},{Y0} L{X0 + WX + 10},{Y0}" fill="none" stroke="#5E7378" stroke-width="3"/>'
            + "".join(_t(px(y), Y0 + 30, str(y), 18, fill=DIM, family="Sans", weight=700) for y in xt)
            + "".join(_t(X0 - 12, py(v) + 6, f"${v / 1e3:.0f}K", 18, fill=DIM, anchor="end", family="Sans", weight=700) for v in ticks)
            + _t(X0 + WX / 2, Y0 + 58, xlab, 16, fill=DIM, family="Sans", weight=700, extra=LS))


def shot_grow(w, h, dur, ctx):
    """A boardroom by day. The display draws three paths of $3,650 a year on one true axis (years 0 to 30, $0 to
    $600K, today's money): 7% a year after inflation to about $345K on 'three hundred and forty five', 4% to about $205K
    on 'At four', 10% to about $600K on 'At ten'. Our assumption, not a forecast (ep021_checks.py)."""
    t7 = max(.5, find_t(ctx, "three hundred and forty") - .4)
    t4 = max(t7 + 1.4, find_t(ctx, "At four") - .2)
    t10 = max(t4 + 1.2, find_t(ctx, "At ten") - .2)
    X0, Y0, WX, HY = 120, 440, 760, 300
    px = lambda yr: X0 + WX * yr / 30.0
    py = lambda v: Y0 - HY * v / 600e3
    path = lambda pts: "M" + " L".join(f"{px(a):.1f},{py(b):.1f}" for a, b in pts)
    put = [(k, Y * k) for k in range(31)]
    scr = (_head(50, 50, "$10 A DAY FOR 30 YEARS, GROWING AT...", "TODAY'S MONEY · OUR ASSUMPTION, AFTER INFLATION, NOT A FORECAST")
           + _axes(X0, Y0, WX, HY, px, py, 600e3, (0, 300e3, 600e3))
           + f'<path d="{path(put)}" fill="none" stroke="#C9D4D6" stroke-width="4" stroke-dasharray="10 9" {C.kv(dash=[[0, 0], [.2, 0], [1.2, 1, "inout"]])}/>'
           + _ktf(_t(px(30) + 6, py(109500) + 6, "PUT IN", 16, fill="#C9D4D6", anchor="start", family="Sans", weight=700), 1.0, .3)
           + f'<path d="{path(fv_path(.07))}" fill="none" stroke="{MUSTARD}" stroke-width="7" {C.kv(dash=[[0, 0], [t7 - .4, 0], [t7 + .8, 1, "inout"]])}/>'
           + _ktf(_r(X0 + 24, py(560e3) + 52, 230, 44, MUSTARD, rx=22, sw=0)
                  + _t(X0 + 139, py(560e3) + 82, "7%: ~$345K", 22, fill=INK, family="Sans", weight=700), t7 + .7, .3)
           + f'<path d="{path(fv_path(.04))}" fill="none" stroke="{TEAL}" stroke-width="6" {C.kv(dash=[[0, 0], [t4, 0], [t4 + .8, 1, "inout"]])}/>'
           + _ktf(_t(X0 + 40, py(560e3) + 134, "4%: ~$205K", 22, fill=TEAL, anchor="start", family="Sans", weight=700), t4 + .7, .3)
           + f'<path d="{path(fv_path(.10))}" fill="none" stroke="{RED}" stroke-width="6" {C.kv(dash=[[0, 0], [t10, 0], [t10 + .8, 1, "inout"]])}/>'
           + _ktf(_t(X0 + 40, py(560e3) + 30, "10%: ~$600K", 22, fill=RED, anchor="start", family="Sans", weight=700), t10 + .7, .3)
           + _t(50, 528, "OUR ARITHMETIC (ep021_checks) · BEFORE TAXES AND FEES", 14, fill="#5E7378", anchor="start", family="Sans", weight=600, extra=LS))
    layers_, anc = boardroom_2001(screen=scr, seed=79, dusk=False)
    ppl = directors(anc, dur, react_at=t7 + .8, mood="neutral")
    layers = _room_layers(layers_, ppl)
    sx, sy = anc["screen"]
    cam = [[0, _zx(sx), _zy(sy), .98], [t7 + .6, _zx(sx + 6), _zy(sy), 1.03, "sine"], [t10 + .9, _zx(sx), _zy(sy + 10), 1.05, "sine"],
           [dur, 900, 560, .88, "inout"]]
    over = [title("The growth we assume", "Three rates", w, h, d=min(2.2, t7)), badge("Our illustration · our assumption and arithmetic", w, h)]
    shot = dict(dur=dur, layers=layers, actors=ppl, cam=cam, focus=[[0, .4], [t10 + .6, .4], [dur, .7]], dof=5, shake=.3, over=over,
                grade="warm", vig=1.05, tin=("dissolve", .35))
    import sfx
    foley = [("flap", 1.0, .3, 0), ("hit", t7 + .75, .3, 0, dict(pitch=150)), ("tick", t4 + .7, .3, 0), ("tick", t10 + .7, .3, 0),
             ("paper", t7 + 1.2, .2, -.2)]
    amb = sfx.room_tone(dur + .5, seed=791, clock=False, street=.1) * .8
    return dict(shots=[shot], foley=foley, amb=amb)


def shot_split(w, h, dur, ctx):
    """An office by day. The wall screen stacks the $344,782 (7%, our assumption) on one scale: the $109,500 PUT IN
    grows first on 'hundred and nine', then $235,282 of GROWTH on top on 'two hundred and thirty five'; 68% lands on
    'two thirds' (ep021_checks.py)."""
    t_in = max(.6, find_t(ctx, "hundred and nine") - .2)
    t_g = max(t_in + 1.2, find_t(ctx, "two hundred and thirty") - .2)
    t_23 = max(t_g + 1.0, find_t(ctx, "two thirds") - .2)
    sc = 860 / 345e3
    xin = 60 + 109500 * sc
    scr = (_head(50, 56, "$10 A DAY, 30 YEARS, AT 7%: ~$345K", "TODAY'S MONEY · OUR ASSUMPTION AND ARITHMETIC")
           + f'<rect x="60" y="180" width="{109500 * sc:.0f}" height="110" fill="#5E7378" {C.kv(width=[[0, 0], [t_in, 0], [t_in + .7, round(109500 * sc), "out"]])}/>'
           + _ktf(_t(72, 330, "PUT IN: $109,500", 24, fill="#C9D4D6", anchor="start", family="Sans", weight=700, extra=LS), t_in + .5, .3)
           + f'<rect x="{xin:.0f}" y="180" width="{235282 * sc:.0f}" height="110" fill="{MUSTARD}" {C.kv(width=[[0, 0], [t_g, 0], [t_g + .9, round(235282 * sc), "out"]])}/>'
           + _ktf(_t(xin + 16, 250, "GROWTH: ~$235K", 34, fill=INK, anchor="start", family="Sans", weight=700), t_g + .7, .3)
           + _ktf(_r(xin + 140, 350, 380, 74, RED, rx=37, sw=0) + _t(xin + 330, 400, "68% OF IT", 36, fill=LIGHT, family="Sans", weight=700, extra=LS), t_23, .35)
           + _t(50, 470, "7% A YEAR AFTER INFLATION IS OUR ASSUMPTION · BEFORE TAXES AND FEES", 14, fill="#5E7378", anchor="start", family="Sans", weight=600, extra=LS))
    layers_, anc = bank_office_today(screen=scr, seed=101, front_monitor=False, dusk=False)
    feet = anc["feet"]
    walker = C.actor("sp_w", "office_2023", pos=[[0, 2500, feet], [.3, 2500, feet], [t_g, 1500, feet], [dur + 1, 1400, feet, "lin"]], scale=.95, seed=441, dir=-1, amp=20)
    sit = C.actor("sp_s", "office_2023b", pos=[[0, 1420, 1000]], scale=.92, seed=442, dir=-1, walk=False,
                  pose_keys=_alive([[0, C.pose("seated", head=10, eyeY=1)], [t_g, C.pose("seated", head=10, eyeY=1)],
                                    [t_g + .4, C.pose("seated", head=-14, lean=-4, brow=.8)], [dur, C.pose("seated", head=-10)]], dur, t0=.6))
    layers = [lay(z, s) for k, (z, s) in layers_.items() if k not in ("back", "front")]
    layers.append(lay(.62, layers_["back"][1]))
    layers.append(lay(.7, walker["svg"] + sit["svg"]))
    layers.append(lay(.86, layers_["front"][1]))
    cam = [[0, 880, 600, .95], [.9, 960, 480, 1.16, "inout"], [t_g, 1010, 470, 1.22, "sine"], [dur, 990, 520, 1.08, "inout"]]
    over = [badge("Our illustration · our assumption and arithmetic", w, h)]
    shot = dict(dur=dur, layers=layers, actors=[walker, sit], cam=cam, focus=[[0, .55]], dof=3, shake=.2, over=over, grade="warm", vig=1.05,
                tin=("dissolve", .35))
    import sfx
    foley = [("flap", t_in + .7, .3, 0), ("flap", t_g + .9, .3, 0), ("hit", t_23 + .1, .3, .1, dict(pitch=170))]
    foley += [("step", t, .05, -.2) for t in C.footsteps(walker, dur)][:12]
    amb = sfx.room_tone(dur + .5, seed=1011, clock=False, street=.15) * .8
    return dict(shots=[shot], foley=foley, amb=amb)


def shot_history(w, h, dur, ctx):
    """An office at dusk. The wall screen draws the real value, year by year, of $3,650 put into the S&P 500 (with
    dividends; Damodaran's annual returns) at the start of each year 1996 to 2025, in dollars of each year, no fees or
    taxes, against a dashed line of the money put in. On 'two thousand and two' the end-2002 point is ringed (below
    the line: $24,449 against $25,550); on 'two thousand and eight' the end-2008 point ($46,220 against $47,450); END
    2025: ~$731K lands on 'seven hundred and thirty one' (ep021_checks.py)."""
    t_02 = max(.8, find_t(ctx, "two thousand and two") - .2)
    t_08 = max(t_02 + 1.2, find_t(ctx, "two thousand and eight") - .2)
    t_end = max(t_08 + 1.2, find_t(ctx, "seven hundred and thirty") - .2)
    pts = real_path()
    X0, Y0, WX, HY = 120, 440, 760, 300
    px = lambda yr: X0 + WX * (yr - 1995) / 30.0
    py = lambda v: Y0 - HY * v / 800e3
    path = lambda p: f"M{px(1995):.1f},{py(0):.1f} L" + " L".join(f"{px(a):.1f},{py(b):.1f}" for a, b in p)
    val = [(y, b) for y, b, _ in pts]
    put = [(y, c) for y, _, c in pts]
    upto = lambda t1, t2: [[0, 0], [t1, 0], [t2, 1, "inout"]]
    # the line draws in three stretches: to 2002, to 2008, to 2025, each as its year is said
    l1 = [v for v in val if v[0] <= 2002]
    l2 = [v for v in val if 2002 <= v[0] <= 2008]
    l3 = [v for v in val if v[0] >= 2008]
    seg = lambda p: "M" + " L".join(f"{px(a):.1f},{py(b):.1f}" for a, b in p)
    ring = lambda y, b, t: _ktf(f'<circle cx="{px(y):.1f}" cy="{py(b):.1f}" r="16" fill="none" stroke="{RED}" stroke-width="5"/>'
                                + _r(px(y) - 70, py(b) - 92, 140, 40, RED, rx=20, sw=0)
                                + _t(px(y), py(b) - 64, f"END {y}", 18, fill=LIGHT, family="Sans", weight=700), t, .3)
    scr = (_head(50, 50, "$10 A DAY IN THE S&P 500, 1996 TO 2025", "WITH DIVIDENDS · DOLLARS OF EACH YEAR · NO FEES OR TAXES")
           + _axes(X0, Y0, WX, HY, px, py, 800e3, (0, 400e3, 800e3), xt=(1995, 2005, 2015, 2025), xlab="")
           + f'<path d="{path(put)}" fill="none" stroke="#C9D4D6" stroke-width="4" stroke-dasharray="10 9" {C.kv(dash=upto(.2, 1.2))}/>'
           + _ktf(_t(px(2025) - 4, py(109500) + 28, "PUT IN: $109,500", 16, fill="#C9D4D6", anchor="end", family="Sans", weight=700), 1.0, .3)
           + f'<path d="M{px(1995):.1f},{py(0):.1f} L{seg(l1)[1:]}" fill="none" stroke="{MUSTARD}" stroke-width="6" {C.kv(dash=upto(.4, t_02 + .2))}/>'
           + f'<path d="{seg(l2)}" fill="none" stroke="{MUSTARD}" stroke-width="6" {C.kv(dash=upto(t_02 + .3, t_08 + .2))}/>'
           + f'<path d="{seg(l3)}" fill="none" stroke="{MUSTARD}" stroke-width="6" {C.kv(dash=upto(t_08 + .3, t_end + .2))}/>'
           + ring(2002, dict(val)[2002], t_02 + .2) + ring(2008, dict(val)[2008], t_08 + .2)
           + _ktf(_r(px(2025) - 250, py(730833) - 8, 240, 44, MUSTARD, rx=22, sw=0)
                  + _t(px(2025) - 130, py(730833) + 22, "END 2025: ~$731K", 20, fill=INK, family="Sans", weight=700), t_end + .3, .35)
           + _t(50, 528, "S&P 500 RETURNS: DAMODARAN, NYU STERN · OUR ARITHMETIC (ep021_checks) · HISTORY, NOT A PROMISE", 13, fill="#5E7378",
                anchor="start", family="Sans", weight=600, extra=LS))
    layers_, anc = bank_office_today(screen=scr, seed=103, front_monitor=False, dusk=True)
    feet = anc["feet"]
    looks = ["office_2023", "staff_2001", "office_2023c"]
    ppl = []
    for i in range(3):
        t0 = .4 + i * dur / 3.6
        x0, v = (-700, 140) if i % 2 == 0 else (2600, -130)
        pos = [[0, x0, feet + i * 12], [t0, x0, feet + i * 12], [dur + 1, x0 + v * (dur + 1 - t0), feet + i * 12, "lin"]]
        ppl.append(C.actor(f"hs{i}", looks[i], pos=pos, scale=.86, seed=460 + i, dir=1 if v > 0 else -1, amp=20))
    layers = [lay(z, s_) for k, (z, s_) in layers_.items() if k not in ("back", "front")]
    layers.append(lay(.62, layers_["back"][1]))
    layers.append(lay(.7, "".join(a["svg"] for a in ppl)))
    layers.append(lay(.86, layers_["front"][1]))
    cam = [[0, 900, 560, 1.0], [t_02 - .3, 1000, 470, 1.18, "inout"], [t_08, 1020, 480, 1.24, "sine"], [t_end + .8, 1040, 490, 1.27, "sine"],
           [dur, 990, 530, 1.08, "inout"]]
    over = [title("What really happened", "1996 to 2025", w, h, d=min(2.2, t_02 + .3)), badge("Our illustration · Damodaran data · our arithmetic", w, h)]
    shot = dict(dur=dur, layers=layers, actors=ppl, cam=cam, focus=[[0, .5]], dof=3, shake=.2, over=over, grade="dusk", vig=1.08, tin=("dissolve", .35))
    import sfx
    foley = [("hit", t_02 + .25, .3, 0, dict(pitch=120)), ("hit", t_08 + .25, .3, 0, dict(pitch=110)), ("hit", t_end + .35, .3, .1, dict(pitch=180)),
             ("tick", .5, .3, 0)]
    foley += [("step", t, .05, -.2) for a in ppl[:2] for t in C.footsteps(a, dur)][:10]
    amb = sfx.room_tone(dur + .5, seed=1031, clock=False, street=.2) * .8
    return dict(shots=[shot], foley=foley, amb=amb)


def shot_late(w, h, dur, ctx):
    """A kitchen at night. The laptop compares, at our assumed 7% after inflation: START NOW, $10 a day for 30 years:
    ~$345K ($109,500 in); START 10 YEARS LATER, $20 a day for 20 years: $146,000 in on 'hundred and forty six', ~$299K
    on 'two hundred and ninety nine'; LESS lands last (ep021_checks.py)."""
    t_in = max(.9, find_t(ctx, "hundred and forty six") - .2)
    t_v = max(t_in + 1.2, find_t(ctx, "two hundred and ninety") - .2)
    t_l = max(t_v + 1.0, find_t(ctx, "Less") - .2)
    scr = (_t(24, 44, "WHO ENDS WITH MORE? AT 7% A YEAR", 20, fill=LIGHT, anchor="start", family="Sans", weight=700, extra=LS)
           + _t(24, 70, "TODAY'S MONEY · OUR ASSUMPTION, NOT A PROMISE", 13, fill=MUSTARD, anchor="start", family="Sans", weight=700, extra=LS)
           + _t(24, 120, "$10 A DAY, 30 YEARS", 22, fill="#C9D4D6", anchor="start", family="Sans", weight=700)
           + _t(594, 120, "~$345K", 34, fill=MUSTARD, anchor="end", family="Sans", weight=700)
           + _t(24, 150, "PUT IN $109,500", 15, fill=DIM, anchor="start", family="Sans", weight=600, extra=LS)
           + _ktf(_t(24, 210, "$20 A DAY, 20 YEARS", 22, fill="#C9D4D6", anchor="start", family="Sans", weight=700), .6, .3)
           + rows_screen([("PUT IN", None, "#C9D4D6", t_in - .2, [[0, 0], [t_in, 0], [t_in + .8, 146000, "out"]], (0, "$", "")),
                          ("ENDS AT", None, LIGHT, t_v - .2, [[0, 0], [t_v, 0], [t_v + 1.0, 299267, "out"]], (0, "$", ""))],
                         x0=24, y0=260, step=60, wid=570, size=22)
           + _ktf(_r(24, 340, 572, 44, RED, rx=22, sw=0) + _t(310, 370, "STARTED LATER: LESS", 20, fill=LIGHT, family="Sans", weight=700, extra=LS), t_l, .3))
    layers_, anc = kitchen_2021(night=True, seed=59, screen=scr)
    sx, sy = anc["seat"]
    viewer = C.actor("lt_v", "office_2023b", pos=[[0, sx, sy]], scale=1.0, seed=471, dir=-1, walk=False,
                     pose_keys=_alive([[0, C.pose("seated", head=10, eyeY=1)], [t_in - .3, C.pose("seated", head=12, lean=10, eyeY=1)],
                                       [t_v + 1.2, C.pose("seated", head=-4, lean=-4, brow=1, mouth=2)], [t_l + .4, C.pose("seated", shF=30, elF=110, head=6, brow=-.5)],
                                       [dur, C.pose("seated", shF=30, elF=110, head=4)]], dur, t0=.8))
    layers = [lay(z, s, noblur=(k in ("glow",))) for k, (z, s) in layers_.items() if k != "table"]
    layers.append(lay(.82, viewer["svg"]))
    layers.append(lay(.85, layers_["table"][1]))
    zx = lambda x, z=.85: 960 + (x - 960) / z
    zy = lambda y, z=.85: 540 + (y - 540) / z
    lx, ly = anc["laptop"]
    cam = [[0, zx(900), zy(640), .98], [min(t_in - .4, 1.2), zx(lx), zy(ly - 240), 1.5, "inout"], [t_v + 1.0, zx(lx + 20), zy(ly - 240), 1.6, "sine"],
           [dur, zx(900), zy(620), 1.15, "inout"]]
    over = [title("The cost of waiting", "Start later, put in more", w, h, d=min(2.2, t_in)), badge("Our illustration · our assumption and arithmetic", w, h)]
    shot = dict(dur=dur, layers=layers, actors=[viewer], cam=cam, focus=[[0, .85]], dof=4, shake=.25, over=over, grade="warm", vig=1.15, tin=("dissolve", .35))
    import sfx
    foley = [("tick", .7, .3, 0), ("tick", t_in + .1, .3, 0), ("tick", t_v + .1, .3, 0), ("hit", t_l + .2, .3, 0, dict(pitch=140))]
    amb = sfx.room_tone(dur + .5, seed=591, clock=True, street=.2) * .8
    return dict(shots=[shot], foley=foley, amb=amb)


SHOTS = dict(hook_10=shot_hook_10, savings=shot_savings, grow=shot_grow, split=shot_split, history=shot_history, late=shot_late)

if __name__ == "__main__":
    for y, b, c in real_path():
        print(y, round(b), c)
