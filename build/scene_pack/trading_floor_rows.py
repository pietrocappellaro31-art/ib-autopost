"""
Scene pack SP2 (13 Dec 2026): the trading floor in the morning, rows of screens with moving tickers, traders who
look up.

A wide open-plan floor at the market open, seen side on and slightly from above so three rows of desks stack up the
vertical frame like a stand: a back row (small, far), a middle row and a front row at the actor scale, each desk with
a bank of three monitors whose screens move (tickers that scroll, price lines that drift, bars that flicker, a quote
that blinks between green and red) and a dealer turret with lit keys. Over the floor hangs a big market wall: an index
line, a quote grid, a centre panel for a headline the episode flashes in, a scrolling ticker band, and four world
clocks whose hands are set from one New York time (worked with zoneinfo; the test checks them). Tall windows either
side show a daytime skyline, so this set reads as day where reel_film.trading_floor reads as night. Every ticker and
company is invented (reel_film.TICKERS); no real brand, no real figure.

Same drawing style as build/reel_film.py and build/cine.py: flat fills, ink outlines, depth layers that never blur,
the cine rig for people. Each row is three layers at nearly the same depth (chairs, people, desks), so a person sits
between their chair and their desk whatever the camera does.

Poses (cine pose fields, all seated, merged onto the SP1 SEATED legs):
    "type" (hands on the keys, eyes on the screens), "watch", "look_up" (head back, eyes up, mouth open),
    "point_up" (front arm up at the wall), "phone" (hand at the ear), "hands_head" (both hands on the head),
    "cheer" (both arms up), "lean_back" (relief)
type_keys(t0, t1) makes typing (the forearms tap in turn); look_keys(t_cue, react=...) a person who stops typing,
looks up at the wall, reacts and goes back; ripple(...) staggers the look up across the floor so the heads go up in
a wave from the first person who notices.

Use in a film shot (vertical Reel, build/reel_film.py):

    import sys; sys.path.insert(0, "build/scene_pack")
    import trading_floor_rows as TF
    from reel_film import shot

    layers, anc = TF.floor()                                     # {name: (z, svg)}, anchors
    cue = 1.2                                                     # the headline lands
    people = TF.crowd(cue, react={"F1": "point_up", "M2": "hands_head"})   # every seat filled, a wave of look-ups
    head = TF.flash("ALDR AGREES TO BUY BKRN", cue)               # the wall's centre panel (invented names)
    sh = shot(4.0, TF.stack(layers, people, extra=[head]), [a for a, _ in people], TF.cam("reveal", 4.0))

TF.stack() puts each person on their row's layer and returns the layer list in depth order. TF.cam(name, d) gives
camera keys: "floor" (the whole floor under the wall, slow push), "wall" (the market wall, a slow push to the
headline), "row" (the front row's faces, a slow truck), "reveal" (on the front row's faces looking up, then a tilt up
the floor to the wall: the camera follows their eyes), "trader" (one front-row face; pass x=). Sound to go with it:
sfx.office_ambience(busy=1, phones=2), "tap" on the typing, a "ding" or "hit" as the headline lands.

    python3 build/scene_pack/trading_floor_rows.py              writes previews/trading_floor_rows.png
"""

import datetime as dt
import math
import pathlib
import random
import sys
from zoneinfo import ZoneInfo

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

import cine as C                                    # noqa: E402
from reel_film import (lay, cam_x, cam_y, shot, _r, ticker_strip, TICKERS, INK, RED, MUSTARD, GREEN)   # noqa: E402
from interview_room_night import SEATED             # noqa: E402

FONT = "font-family=\"'Sans',sans-serif\" font-weight=\"700\""
UP, DOWN, AMBER, BLUE = "#8FE3A4", "#FF9A8A", "#F2C35B", "#8EC5F0"

# Rows (world px): z is the depth layer of the people, ground the floor line under their feet, scale the size of the
# person and of their desk, xs the seats. Back rows are drawn smaller and higher, so the floor rises up the frame.
# Worked for the floor shot (camera zoom .58, centre y FLOOR_CY; screen y = 960 + s_z (y - ly_z) with
# s_z = (1 + (zoom - 1) z) 1920 / 1080 and ly_z = 540 + (cy - 540) z, cine's layout()): heads land at screen y about
# 760 (back), 1000 (mid) and 1240 (front, above reel_film.ACTION_BOTTOM 1390 where the caption band starts), the wall
# from about 60 to 600; check_layout() recomputes it for the test. Seats are a desk depth (400 x scale) or more
# apart, so no desk's monitors cover the next person.
ROWS = {
    "back":  dict(z=.42, ground=546, scale=.5, xs=(520, 725, 930, 1135, 1340, 1545)),
    "mid":   dict(z=.6, ground=775, scale=.72, xs=(440, 740, 1040, 1340, 1640)),
    "front": dict(z=.8, ground=1060, scale=1.0, xs=(380, 800, 1220, 1640)),
}
FLOOR_ZOOM, FLOOR_CY = .58, 537.0
SEAT_IDS = {"back": "B", "mid": "M", "front": "F"}
WALL = (660, -10, 600, 250)          # the market wall's panels (x, y, w, h) on the wall layer (z .25); band under it
WALL_Z = .25
HEADLINE = (815, -10, 290, 250)      # its centre panel, where flash() writes

# Looks: three of cine's modern suits plus two trading-floor looks made here (shirt sleeves and tie; a quilted vest
# over a shirt), generic clothing, nobody's likeness.
_BASE_LOOK = dict(C.LOOKS["modern_grey"])
SHIRT = dict(_BASE_LOOK, coat="#BFD3E6", coat2="#A4BBD1", vest="#EEF3F8", legs="#2B2F3A", stock="#2B2F3A",
             skin="#E5B391", hair="#3A2A20", cuff="#EEF3F8", tie=RED)
VEST = dict(_BASE_LOOK, coat="#34405A", coat2="#28324A", vest="#DDE7F0", legs="#4A4D52", stock="#4A4D52",
            skin="#C98E68", hair="#14100D", cuff="#DDE7F0", tie="#8EC5F0")
LOOKS = ["modern_navy", SHIRT, "modern_suit_f2", VEST, "modern_grey", "modern_suit_f", SHIRT, "modern_navy"]

# ------------------------------------------------------------------------------------------------ poses

ARM_U, ARM_F = 66, 70                 # upper arm and forearm, rig units (cine RUNTIME: J(shF, 7, -134), J(elF, 0, 66))
SHOULDER_F, SHOULDER_B = (7, -134), (-5, -134)
EAR, HEAD_TOP = (-2, -186), (4, -222)  # torso units, from cine._head (head origin at (0, -158), hair top at -70)


def hand(sh, el, shoulder=SHOULDER_F):
    """Where an arm puts its hand, torso units (x forward, y down), from the rig's angles."""
    a, e = math.radians(sh), math.radians(sh + el)
    return shoulder[0] + ARM_U * math.sin(a) + ARM_F * math.sin(e), shoulder[1] + ARM_U * math.cos(a) + ARM_F * math.cos(e)


def reach(target, shoulder=SHOULDER_F):
    """The (shoulder, elbow) angles that put the hand on target (two-bone inverse kinematics, elbow bending forward
    and up as the rig bends it). Worked from the law of cosines; hand() checks it in the test."""
    dx, dy = target[0] - shoulder[0], target[1] - shoulder[1]
    d = min(max(math.hypot(dx, dy), abs(ARM_U - ARM_F) + 1e-3), ARM_U + ARM_F - 1e-3)
    theta = math.degrees(math.atan2(dx, dy))                                   # 0 = straight down, 90 = forward
    beta = math.degrees(math.acos((ARM_U ** 2 + d ** 2 - ARM_F ** 2) / (2 * ARM_U * d)))
    phi = math.degrees(math.acos((ARM_U ** 2 + ARM_F ** 2 - d ** 2) / (2 * ARM_U * ARM_F)))
    sh = (theta - beta + 90) % 360 - 90                                       # -90..270, so keys never spin the arm round
    return round(sh, 1), round(180 - phi, 1)


_ph_sh, _ph_el = reach(EAR)                       # phone at the ear
_hh_sh, _hh_el = reach(HEAD_TOP)                  # front hand on the head
_hb_sh, _hb_el = reach((HEAD_TOP[0] - 10, HEAD_TOP[1] + 4), SHOULDER_B)   # back hand on the head, just behind

TRADER_POSES = {
    "type":       dict(lean=12, shF=62, elF=40, shB=54, elB=46, head=8, eyeY=.8, brow=0, mouth=0),
    "watch":      dict(lean=6, shF=40, elF=60, shB=34, elB=64, head=0, eyeY=0, brow=0, mouth=0),
    "look_up":    dict(lean=-6, shF=34, elF=64, shB=28, elB=66, head=-22, eyeY=-1.6, brow=1, mouth=1),
    "point_up":   dict(lean=-4, shF=148, elF=6, shB=30, elB=66, head=-22, eyeY=-1.6, brow=.8, mouth=2),
    "phone":      dict(lean=4, shF=_ph_sh, elF=_ph_el, shB=40, elB=56, head=-4, eyeY=-.4, brow=.3, mouth=0),
    "hands_head": dict(lean=-8, shF=_hh_sh, elF=_hh_el, shB=_hb_sh, elB=_hb_el, head=-14, eyeY=-1.4, brow=-1, mouth=2),
    "cheer":      dict(lean=-6, shF=150, elF=20, shB=140, elB=24, head=-16, eyeY=-1.2, brow=.6, mouth=1),
    "lean_back":  dict(lean=-12, shF=20, elF=30, shB=16, elB=30, head=-10, eyeY=-.6, brow=.4, mouth=1),
}


def seated(name, **over):
    """A seated trader pose for cine pose keys: the SP1 SEATED legs plus the named upper body, plus overrides."""
    d = dict(SEATED)
    d.update(TRADER_POSES[name])
    d.update(over)
    return d


def type_keys(t0, t1, rate=.13, seed=0):
    """Typing from t0 to t1: the forearms tap in turn (elbow +-7 degrees every `rate` s, offset by seed so a row
    never types in step), the head bobs a touch toward the screens. Ends on "type"."""
    base, keys, t, k = seated("type"), [], t0, seed % 2
    while t < t1 - 1e-6:
        f = 1 if k % 2 == 0 else -1
        keys.append([round(t, 3), dict(base, elF=base["elF"] + 7 * f, elB=base["elB"] - 7 * f, head=base["head"] + (k % 3) * .8), "sine"])
        t += rate * (1 + .15 * ((k * 7 + seed) % 3 - 1))
        k += 1
    keys.append([round(t1, 3), base, "sine"])
    return keys


def look_keys(t_cue, react="look_up", base="type", hold=1.4, back=None, seed=0, lead=0.0):
    """A trader who notices the wall: types until t_cue + lead, looks up (.35 s), holds; if react is not "look_up"
    the reaction follows .3 s into the look; after `hold` s goes `back` (default: the base pose) unless back is
    False (stays). seed varies the typing."""
    t_up = t_cue + lead
    keys = type_keys(max(0.0, t_up - 1.2), t_up, seed=seed) if base == "type" else [[round(max(0.0, t_up - .3), 3), seated(base)]]
    if t_up - 1.2 > 0 and base == "type":
        keys = [[0, seated("type")]] + keys
    keys.append([round(t_up + .35, 3), seated("look_up"), "out"])
    if react != "look_up":
        keys.append([round(t_up + .65, 3), seated(react), "out"])
    end = t_up + .65 + hold
    if back is not False:
        keys.append([round(end, 3), seated(react), "sine"])
        keys.append([round(end + .5, 3), seated(back or base), "inout"])
    return keys


def ripple(xs_by_seat, t_cue, origin, speed=700.0, jitter=.12, seed=5):
    """Look-up delays (s) for a wave from the first person who notices (origin, a seat id): distance on the floor /
    speed, plus a small random lag so the heads do not go up in lockstep. The origin's delay is 0."""
    rng = random.Random(seed)
    ox, oy = xs_by_seat[origin]
    return {sid: (0.0 if sid == origin else round(math.hypot(x - ox, (y - oy) * 1.6) / speed + rng.uniform(0, jitter), 3))
            for sid, (x, y) in xs_by_seat.items()}


def seats():
    """Every seat: {seat id: (row, x, ground)}; ids are B1..B6 (back), M1..M5 (middle), F1..F4 (front)."""
    return {f"{SEAT_IDS[r]}{i + 1}": (r, x, R["ground"]) for r, R in ROWS.items() for i, x in enumerate(R["xs"])}


def trader(aid, seat, pose_keys, look=None, seed=None):
    """One trader in a seat ("F2", "M4"...), facing right toward their screens, at the row's scale. Returns
    (actor, row name); stack() puts the actor on the row's layer."""
    row, x, g = seats()[seat]
    n = int(seat[1:])
    look = look or LOOKS[(n * 3 + "BMF".index(seat[0])) % len(LOOKS)]
    a = C.actor(aid, look, pos=[[0, x, g]], pose_keys=pose_keys, dir=1, walk=False, seed=seed or (n * 5 + 2),
                scale=ROWS[row]["scale"])
    return a, row


def crowd(t_cue=None, react=None, origin="F2", empty=(), prefix="tf"):
    """Every seat filled. With t_cue: everyone types, then looks up in a ripple from `origin`; react maps seat ids to
    a reaction ("point_up", "hands_head", "cheer", "phone", "lean_back"), the rest just look up. Without t_cue:
    everyone types (two in "watch", one on the phone, for variety). Returns [(actor, row), ...]."""
    react = react or {}
    S = seats()
    pos = {sid: (x, g) for sid, (_, x, g) in S.items()}
    lag = ripple(pos, t_cue, origin) if t_cue is not None else {}
    out = []
    for k, sid in enumerate(S):
        if sid in empty:
            continue
        if t_cue is None:
            keys = ([[0, seated("phone")]] if sid == "M3" else [[0, seated("watch")]] if sid in ("B2", "F3")
                    else [[0, seated("type")]] + type_keys(.05, 30.0, seed=k))
        else:
            keys = look_keys(t_cue, react=react.get(sid, "look_up"), lead=lag[sid], seed=k, hold=30.0, back=False)
        out.append(trader(f"{prefix}{sid}", sid, keys, seed=k * 3 + 1))
    return out


# ------------------------------------------------------------------------------------------------ screens

def _pts(rng, n, w, h, x0, y0, loop=True):
    v, vs = rng.uniform(.4, .6), []
    for i in range(n):
        v = min(.88, max(.12, v + rng.uniform(-.16, .16)))
        vs.append(v)
    if loop:
        vs[-1] = vs[0]
    return [(x0 + i * w / (n - 1), y0 + (1 - v) * h) for i, v in enumerate(vs)]


def screen(x, y, w, h, kind, rng, uid, speed=1.0):
    """A monitor screen that moves (clipped to the glass): "tape" (three lines of invented tickers scrolling left at
    different speeds), "chart" (a price line drifting left, seamless), "bars" (volume bars that flicker), "quote" (a
    big invented quote blinking up and down), "grid" (rows of quotes flickering). Returns svg."""
    cid = f"tfc{uid}"
    out = (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath></defs>'
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{rng.choice(("#0E1A24", "#101722", "#141428"))}"/><g clip-path="url(#{cid})">')
    if kind == "tape":
        fs = h / 4.2
        for r in range(3):
            items = TICKERS[:]
            rng.shuffle(items)
            row, cx = "", 0
            for it in items:
                row += f'<text x="{cx:.0f}" y="{fs:.0f}" {FONT} font-size="{fs:.0f}" fill="{UP if "+" in it else DOWN}">{it}</text>'
                cx += len(it) * fs * .62 + fs
            span = cx
            vx = -speed * rng.uniform(24, 46) * (h / 80)
            out += (f'<g transform="translate({x},{y + 4 + r * h / 3:.0f})"><g data-drift="[{vx:.1f}, 0, {span:.0f}]">'
                    f'<g transform="translate({-span / 2:.0f},0)">{row}</g><g transform="translate({span / 2:.0f},0)">{row}</g></g></g>')
    elif kind == "chart":
        p = _pts(rng, 13, w, h * .7, 0, h * .15)
        d = " ".join(f"{px:.0f},{py:.0f}" for px, py in p) + " " + " ".join(f"{px + w:.0f},{py:.0f}" for px, py in p[1:])
        col = rng.choice((UP, AMBER, BLUE))
        out += (f'<g transform="translate({x},{y})">'
                + "".join(f'<path d="M0,{h * k / 4:.0f} L{w},{h * k / 4:.0f}" stroke="#22303C" stroke-width="{max(1, h / 60):.1f}"/>' for k in (1, 2, 3))
                # the line is two periods long (0 to 2w); cine's drift wraps x into [-w/2, w/2), so shifted by -w/2
                # it always covers the glass [0, w]
                + f'<g data-drift="[{-speed * w / 6:.1f}, 0, {w}]"><g transform="translate({-w / 2:.0f},0)">'
                f'<polyline points="{d}" fill="none" stroke="{col}" stroke-width="{max(2, h / 22):.1f}" stroke-linejoin="round"/></g></g></g>')
    elif kind == "bars":
        n = 9
        bw = w / (n * 1.5)
        for i in range(n):
            bh = rng.uniform(.25, .85) * h
            col = UP if rng.random() < .55 else DOWN
            op = rng.uniform(.6, .9)
            out += (f'<rect x="{x + bw * .5 + i * bw * 1.5:.1f}" y="{y + h - bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{col}" '
                    f'opacity="{op:.2f}" data-flick=\'[{op - .2:.2f},0.35,{rng.randint(0, 9)}]\'/>')
    elif kind == "quote":
        tk = rng.choice(TICKERS).split()[0]
        px = f"{rng.uniform(20, 180):.2f}"                      # invented set-dressing quote, never a real price
        fs = min(h * .42, w * .84 / (len(px) * .62))           # bold digits about 0.62 of the size wide
        sd = rng.randint(0, 9)
        out += (f'<text x="{x + w * .08:.0f}" y="{y + h * .34:.0f}" {FONT} font-size="{fs * .5:.0f}" fill="#9AA6B8">{tk}</text>'
                f'<text x="{x + w * .08:.0f}" y="{y + h * .86:.0f}" {FONT} font-size="{fs:.0f}" fill="{UP}" data-flick=\'[0.5,0.9,{sd}]\'>{px}</text>'
                f'<text x="{x + w * .08:.0f}" y="{y + h * .86:.0f}" {FONT} font-size="{fs:.0f}" fill="{DOWN}" data-flick=\'[0.5,-0.9,{sd}]\'>{px}</text>')
    elif kind == "grid":
        rows = 5
        fs = min(h / (rows + 1.6), w * .88 / (11 * .62))       # "ALDR" + gap + "+1.2%": about 11 characters
        for r, it in enumerate(rng.sample(TICKERS, rows)):
            tk, ch = it.split()
            yy = y + fs * 1.15 * (r + 1)
            sd = rng.randint(0, 9)
            out += (f'<text x="{x + w * .06:.0f}" y="{yy:.0f}" {FONT} font-size="{fs:.0f}" fill="#C9D2DE">{tk}</text>'
                    f'<text x="{x + w * .94:.0f}" y="{yy:.0f}" text-anchor="end" {FONT} font-size="{fs:.0f}" '
                    f'fill="{UP if "+" in ch else DOWN}" data-flick=\'[0.75,0.3,{sd}]\'>{ch}</text>')
    else:
        raise ValueError(kind)
    return out + "</g>" + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#FFFFFF" opacity=".04"/>'


KINDS = ("tape", "chart", "bars", "quote", "grid")


def _desk(rng, uid, kinds):
    """One trading desk drawn for a trader at x 0 on ground 0, unit scale, facing right. Returns (chair, desk)
    svg. Desk top at y -135 (seated hips at about -70, chest at -150), a bank of three monitors (two side by side,
    one above) from x 110 to 360, keyboard, mouse, a dealer turret with lit keys, sometimes a cup or a second
    keyboard."""
    chair = (_r(-120, -75, 170, 22, "#1E222B", rx=8) + _r(-134, -270, 30, 215, "#1E222B", rx=12)
             + _r(-43, -53, 16, 50, "#5A5F6A", sw=2.4)
             + f'<path d="M-100,-2 L30,-2" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>')
    desk = (_r(70, -135, 330, 22, "#5C6577", rx=5, sw=3.5) + _r(92, -113, 286, 110, "#3E4555", sw=3)
            + f'<path d="M110,-70 L360,-70" stroke="#343A48" stroke-width="3"/>')
    # monitor arm and the bank: two below, one above
    desk += _r(226, -320, 14, 186, "#2A2F3A", sw=2.4) + _r(196, -146, 74, 12, "#2A2F3A", rx=4, sw=2.4)
    for k, (mx, my) in enumerate(((112, -258), (236, -258), (174, -360))):
        desk += _r(mx - 6, my - 6, 128, 92, "#0C0F16", rx=6, sw=3)
        desk += screen(mx, my, 116, 80, kinds[k], rng, f"{uid}{k}")
    desk += _r(88, -150, 120, 14, "#2A2F3A", rx=4, sw=2.4) + f'<ellipse cx="226" cy="-140" rx="12" ry="6" fill="#2A2F3A" stroke="{INK}" stroke-width="2"/>'
    # dealer turret: a slanted panel with keys that light up
    tx, ty = 300, -178
    desk += (f'<path d="M{tx},{ty + 42} L{tx + 14},{ty} L{tx + 92},{ty} L{tx + 96},{ty + 42} Z" fill="#2A2F3A" stroke="{INK}" stroke-width="3"/>')
    for r in range(2):
        for c in range(4):
            op = rng.uniform(.3, .9)
            desk += (f'<rect x="{tx + 20 + c * 18 + r * 3}" y="{ty + 8 + r * 16}" width="12" height="9" rx="2" '
                     f'fill="{rng.choice((AMBER, UP, "#F7F5F2"))}" opacity="{op:.2f}" data-flick=\'[{op:.2f},0.4,{rng.randint(0, 9)}]\'/>')
    if rng.random() < .5:
        desk += (f'<path d="M370,-135 L366,-168 L392,-168 L388,-135 Z" fill="#F7F5F2" stroke="{INK}" stroke-width="2.6"/>'
                 f'<path d="M392,-160 Q404,-154 391,-146" fill="none" stroke="{INK}" stroke-width="2.6"/>')
    return chair, desk


def row_svg(name, seed=0):
    """A row's chairs and desks at its scale and ground (two svg strings for the layers either side of the people)."""
    R = ROWS[name]
    rng = random.Random(seed + 101 * R["z"])
    chairs, desks = "", ""
    for i, x in enumerate(R["xs"]):
        kinds = [KINDS[(i + j * 2 + len(name)) % len(KINDS)] for j in range(3)]
        c, d = _desk(rng, f"{name[0]}{i}", kinds)
        g = f'<g transform="translate({x},{R["ground"]}) scale({R["scale"]})">'
        chairs += g + c + "</g>"
        desks += g + d + "</g>"
    # the row's long desk run: a shared back panel joins the desks into one bench
    s, g = R["scale"], R["ground"]
    x0, x1 = R["xs"][0] + 70 * s, R["xs"][-1] + 400 * s
    desks = _r(x0, g - 113 * s, x1 - x0, 110 * s, "#3A4150", sw=3 * s) + desks
    return chairs, desks


# ------------------------------------------------------------------------------------------------ the wall and clocks

CITIES = (("NEW YORK", "America/New_York"), ("LONDON", "Europe/London"), ("HONG KONG", "Asia/Hong_Kong"),
          ("TOKYO", "Asia/Tokyo"))


def clock_times(ny=(9, 30), date=(2026, 12, 14)):
    """The local time in each wall-clock city when it is `ny` in New York on `date` (zoneinfo, so daylight saving is
    right for the date). Returns [(city, hour, minute), ...]."""
    t = dt.datetime(*date, *ny, tzinfo=ZoneInfo("America/New_York"))
    return [(name, t.astimezone(ZoneInfo(tz)).hour, t.astimezone(ZoneInfo(tz)).minute) for name, tz in CITIES]


def _clock(cx, cy, r, h, m, label):
    a_h, a_m = math.radians((h % 12 + m / 60) * 30), math.radians(m * 6)
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#F7F5F2" stroke="{INK}" stroke-width="5"/>'
    out += "".join(f'<path d="M{cx + r * .8 * math.sin(math.radians(k * 30)):.1f},{cy - r * .8 * math.cos(math.radians(k * 30)):.1f} '
                   f'L{cx + r * .92 * math.sin(math.radians(k * 30)):.1f},{cy - r * .92 * math.cos(math.radians(k * 30)):.1f}" stroke="{INK}" stroke-width="3"/>'
                   for k in range(12))
    out += (f'<path d="M{cx},{cy} L{cx + r * .5 * math.sin(a_h):.1f},{cy - r * .5 * math.cos(a_h):.1f}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M{cx},{cy} L{cx + r * .76 * math.sin(a_m):.1f},{cy - r * .76 * math.cos(a_m):.1f}" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>'
            f'<g transform="translate({cx},{cy})"><g data-spin=\'[{1 / 60:.5f}]\'><path d="M0,{r * .15:.0f} L0,{-r * .84:.0f}" stroke="{RED}" stroke-width="2.2"/></g></g>'
            f'<circle cx="{cx}" cy="{cy}" r="4" fill="{RED}"/>'
            f'<text x="{cx}" y="{cy + r + 30}" text-anchor="middle" {FONT} font-size="22" fill="#2A2F3A" letter-spacing="2">{label}</text>')
    return out


def market_wall(seed=3, ny=(9, 30), date=(2026, 12, 14)):
    """The market wall on the back wall layer, hung from the ceiling on two rods: an index line over volume bars
    (left quarter), the headline panel (centre half, "MARKETS / LIVE" until flash()), a quote grid (right quarter), a
    scrolling ticker band under it, and the four world clocks on a beam above."""
    rng = random.Random(seed)
    x, y, w, h = WALL
    hx, hy, hw, hh = HEADLINE
    pw = hx - x - 10                                                       # side panel width
    out = (f'<path d="M{x + 80},-900 L{x + 80},{y - 24} M{x + w - 80},-900 L{x + w - 80},{y - 24}" stroke="#4A5060" stroke-width="8"/>'
           + _r(x - 18, y - 18, w + 36, h + 100, "#0C0F16", rx=12, sw=4))
    out += screen(x, y, pw, h * .6, "chart", rng, "wl", speed=.6)
    out += screen(x, y + h * .6 + 6, pw, h * .4 - 6, "bars", rng, "wb")
    out += (f'<rect x="{hx}" y="{hy}" width="{hw}" height="{hh}" fill="#141A26" stroke="#2C3446" stroke-width="3"/>'
            f'<text x="{hx + hw / 2}" y="{hy + hh / 2 + 12}" text-anchor="middle" {FONT} font-size="34" fill="#5D6A80" letter-spacing="5">MARKETS</text>'
            f'<circle cx="{hx + 20}" cy="{hy + 20}" r="7" fill="{RED}" data-flick=\'[0.6,0.4,2]\'/>'
            f'<text x="{hx + 34}" y="{hy + 27}" {FONT} font-size="19" fill="#9AA6B8" letter-spacing="3">LIVE</text>')
    out += screen(hx + hw + 10, y, pw, h, "grid", rng, "wg")
    out += ticker_strip(x - 18, y + h + 18, w + 36, seed=seed, h=52, speed=-70)
    # the beam above the wall with the four clocks
    out += _r(x - 120, y - 300, w + 240, 190, "#3E4452", rx=8, sw=4)
    for k, (name, hh_, mm) in enumerate(clock_times(ny, date)):
        out += _clock(x - 30 + k * (w + 60) / 3, y - 228, 44, hh_, mm, name)
    return out


def flash(text, t0, sub="", d=None, color=RED):
    """A headline landing on the wall's centre panel at t0 (shot s): the panel flashes white, a red FLASH bar
    blinks in, the words pop (scale 0.6 to 1.06 to 1). Fitted to the panel: at most two lines, size worked from the
    longest line (bold caps about 0.62 of the size wide). d: seconds it stays (default: to the end of the shot).
    Returns (z, svg) for stack(extra=...). Text is the episode's: invented names, or sourced facts only."""
    hx, hy, hw, hh = HEADLINE
    words, lines = text.split(), [""]
    for wd in words:
        if len((lines[-1] + " " + wd).strip()) > 12 and lines[-1]:
            lines.append(wd)
        else:
            lines[-1] = (lines[-1] + " " + wd).strip()
    lines = lines[:2] if len(lines) <= 2 else [lines[0], " ".join(lines[1:])]
    size = min(hh * .26, (hw - 40) / (max(len(s) for s in lines) * .62))
    end = [[t0 + d, 1], [t0 + d + .2, 0]] if d else []
    cx, cy = hx + hw / 2, hy + hh / 2 + 20
    txt = "".join(f'<text x="0" y="{(i - (len(lines) - 1) / 2) * size * 1.08 + size * .35:.0f}" text-anchor="middle" {FONT} '
                  f'font-size="{size:.0f}" fill="#F7F5F2">{s}</text>' for i, s in enumerate(lines))
    if sub:
        txt += f'<text x="0" y="{hh * .38:.0f}" text-anchor="middle" {FONT} font-size="{size * .42:.0f}" fill="{AMBER}">{sub}</text>'
    svg = (f'<g {C.kv(opacity=[[t0 - .01, 0], [t0, 1]] + end)}>'
           f'<rect x="{hx}" y="{hy}" width="{hw}" height="{hh}" fill="#1A2030"/>'
           f'<rect x="{hx}" y="{hy}" width="{hw}" height="38" fill="{color}" {C.kv(opacity=[[t0, 1], [t0 + .25, .55], [t0 + .5, 1], [t0 + .75, .55], [t0 + 1.0, 1]])}/>'
           f'<text x="{hx + 14}" y="{hy + 28}" {FONT} font-size="23" fill="#FFFFFF" letter-spacing="4">FLASH</text>'
           f'<g {C.kv(translate=[[t0, cx, cy, 0, .6], [t0 + .22, cx, cy, 0, 1.06, "out"], [t0 + .4, cx, cy, 0, 1, "inout"]])}>{txt}</g>'
           f'<rect x="{hx}" y="{hy}" width="{hw}" height="{hh}" fill="#FFFFFF" {C.kv(opacity=[[t0, .85], [t0 + .3, 0, "out"]])}/></g>')
    return WALL_Z + .001, svg, dict(size=size, lines=lines)


# ------------------------------------------------------------------------------------------------ the set

def floor(seed=7, ny=(9, 30), date=(2026, 12, 14)):
    """The set. Returns (layers {name: (z, svg)}, anchors). Layers, far to near: wall (z .25: the ceiling with strip
    lights, a floor-to-ceiling glass wall on a daytime skyline with a cloud drifting, the market wall, the clocks),
    then for each row its floor tier (z - .006), chairs (z - .004), [people at z], desks (z + .004): back .42, mid .6,
    front .8; fore (z .95: the near edge of a desk with a phone handset and papers, low in frame). Anchors: rows
    (ROWS), seats (seats()), wall, headline, front_ground, clocks (clock_times()), wall_z."""
    rng = random.Random(seed)
    defs = (C.defs() + '<defs><linearGradient id="tfrSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8DB6D6"/>'
            '<stop offset="1" stop-color="#E6EEF2"/></linearGradient>'
            '<radialGradient id="tfrPool"><stop offset="0" stop-color="#FFF6DE" stop-opacity=".7"/><stop offset="1" stop-color="#FFF6DE" stop-opacity="0"/></radialGradient></defs>')
    gy0, gy1 = -620, 480                                                    # the glass wall, top to sill
    wall = defs + f'<rect x="-2600" y="{gy0}" width="7200" height="{gy1 - gy0}" fill="url(#tfrSky)"/>'
    # the daytime skyline through the glass: far towers (pale), near towers (bluer), window bands
    for far, (hmin, hmax), cols in ((True, (260, 620), ("#B4C7D6", "#A9BECF")), (False, (380, 900), ("#7F98AE", "#8BA3B8", "#738CA2"))):
        x = -1400
        while x < 3300:
            bw, bh = rng.uniform(80, 200), rng.uniform(hmin, hmax)
            wall += f'<rect x="{x:.0f}" y="{gy1 - bh:.0f}" width="{bw:.0f}" height="{bh + 10:.0f}" fill="{rng.choice(cols)}"/>'
            if not far:
                for r in range(int(bh // 30)):
                    wall += f'<path d="M{x + 7:.0f},{gy1 - bh + 16 + r * 30:.0f} L{x + bw - 7:.0f},{gy1 - bh + 16 + r * 30:.0f}" stroke="#C3D3E0" stroke-width="5" opacity=".55"/>'
            x += bw + rng.uniform(6, 30 if far else 60)
    for cx0, cy0, sp in ((300, -460, 7), (1500, -380, 5)):
        wall += (f'<g data-drift="[{sp}, 0, 2400]"><g transform="translate({cx0},{cy0})">'
                 f'<path d="M-110,24 C-122,-12 -72,-36 -44,-16 C-30,-54 30,-54 40,-14 C72,-32 116,-8 102,24 Z" fill="#F7F9FB" opacity=".85"/></g></g>')
    wall += f'<rect x="-2600" y="{gy0}" width="7200" height="{gy1 - gy0}" fill="#FFFFFF" opacity=".08"/>'
    for k in range(-12, 24):                                                # mullions and a transom
        wall += f'<path d="M{k * 210},{gy0} L{k * 210},{gy1}" stroke="#5A6070" stroke-width="12"/>'
    wall += f'<path d="M-2600,{gy0 + 330} L4600,{gy0 + 330}" stroke="#5A6070" stroke-width="8"/>'
    wall += f'<rect x="-2600" y="{gy1 + 30}" width="7200" height="2400" fill="#6E6A63"/>'          # wall under the sill
    wall += f'<rect x="-2600" y="{gy1 - 6}" width="7200" height="40" fill="#8C877E" stroke="{INK}" stroke-width="3"/>'
    # the ceiling: a dark slab with strip lights that hum (a faint flicker)
    wall += f'<rect x="-2600" y="-1600" width="7200" height="{1600 + gy0}" fill="#4A4F5A"/><path d="M-2600,{gy0} L4600,{gy0}" stroke="{INK}" stroke-width="4"/>'
    for k in range(-8, 16):
        op = rng.uniform(.8, 1)
        wall += f'<rect x="{k * 300 + 40}" y="{gy0 - 36}" width="220" height="18" rx="6" fill="#FFF9E8" opacity="{op:.2f}" data-flick=\'[{op:.2f},0.04,{k % 9}]\'/>'
    wall += market_wall(seed, ny, date)
    layers = {"wall": (WALL_Z, wall)}
    # the floor is raked like a stand: each row stands on its own tier, drawn just behind the row
    for k, (name, col) in enumerate((("back", "#565C6B"), ("mid", "#4D5363"), ("front", "#454B5A"))):
        R = ROWS[name]
        top = R["ground"] - (30, 40, 50)[k]
        tier = (f'<rect x="-2600" y="{top}" width="7200" height="2400" fill="{col}"/><path d="M-2600,{top} L4600,{top}" stroke="{INK}" stroke-width="4"/>'
                + f'<ellipse cx="960" cy="{top + 40}" rx="700" ry="50" fill="url(#tfrPool)" opacity=".22"/>'
                + "".join(f'<path d="M{-2600 + j * 260},{top} L{-2600 + j * 260 - 120},{top + 2400}" stroke="#3E4352" stroke-width="2.5"/>' for j in range(30)))
        ch, de = row_svg(name, seed)
        layers[f"{name}_floor"] = (R["z"] - .006, tier)
        layers[f"{name}_chairs"] = (R["z"] - .004, ch)
        layers[f"{name}_desks"] = (R["z"] + .004, de)
    # foreground: the near edge of another desk, a phone handset, papers (low in frame, moves the most)
    fy = 1250
    fore = (_r(-2600, fy, 7200, 30, "#5C6577", sw=4) + _r(-2600, fy + 30, 7200, 600, "#3E4555", sw=3)
            + f'<g transform="translate(560,{fy})"><path d="M0,0 C4,-30 70,-30 74,0 Z" fill="#2A2F3A" stroke="{INK}" stroke-width="3"/></g>'
            + f'<g transform="translate(1260,{fy - 6}) rotate(-5)"><rect width="150" height="10" fill="#F7F5F2" stroke="{INK}" stroke-width="2.4"/></g>'
            + f'<g transform="translate(1300,{fy - 14}) rotate(3)"><rect width="140" height="10" fill="#EFE8DC" stroke="{INK}" stroke-width="2.4"/></g>')
    layers["fore"] = (.95, fore)
    anchors = dict(rows=ROWS, seats=seats(), wall=WALL, headline=HEADLINE, front_ground=ROWS["front"]["ground"],
                   clocks=clock_times(ny, date), wall_z=WALL_Z)
    return layers, anchors


_SHOT_N = [0]


def unique_clips(svg, tag):
    """Give every clipPath in svg its own id for this shot. Why: cine hides the shots that are not playing with
    visibility:hidden, and a clipPath whose element is hidden clips everything away (SVG rule: hidden children do
    not count), while a repeated id resolves to the FIRST copy in the page, the one in shot 0. So a set reused in a
    later shot lost every clipped screen (seen on SP2's first render: blank monitors after shot 1)."""
    import re
    for cid in set(re.findall(r'<clipPath id="([^"]+)"', svg)):
        svg = svg.replace(f'id="{cid}"', f'id="{cid}_{tag}"').replace(f'url(#{cid})', f'url(#{cid}_{tag})')
    return svg


def stack(layers, people=(), extra=None):
    """The shot's layer list in depth order: each (actor, row) from trader()/crowd() goes on its row's people layer
    (between that row's chairs and desks). extra: more (z, svg, ...) items (flash() output, a callout) by depth.
    Clip ids are made unique per call (unique_clips), so the same set works in every shot."""
    _SHOT_N[0] += 1
    tag = f"s{_SHOT_N[0]}"
    items = [(z, unique_clips(svg, tag)) for z, svg in layers.values()]
    by_row = {}
    for a, row in people:
        by_row.setdefault(row, []).append(a["svg"])
    items += [(ROWS[r]["z"], "".join(svgs)) for r, svgs in by_row.items()]
    items += [(e[0], unique_clips(e[1], tag)) for e in (extra or [])]
    return [lay(z, svg) for z, svg in sorted(items, key=lambda zs: zs[0])]


def screen_y(y, z, cy=FLOOR_CY, zoom=FLOOR_ZOOM, h=1920):
    """Where world y on layer z lands on the 1080 x 1920 frame for a camera at centre y cy and zoom (cine's layout()
    formula, the stage fitted to the frame height)."""
    s = (1 + (zoom - 1) * z) * h / 1080
    return h / 2 + s * (y - (540 + (cy - 540) * z))


def check_layout():
    """The floor shot's composition, worked from the camera formula: screen y of each row's heads (seated head about
    285 rig units above the ground, times the row scale) and of the wall's top and band bottom."""
    out = {name: round(screen_y(R["ground"] - 285 * R["scale"], R["z"])) for name, R in ROWS.items()}
    x, y, w, h = WALL
    out["wall_top"] = round(screen_y(y - 18, WALL_Z))
    out["band_bottom"] = round(screen_y(y + h + 18 + 52, WALL_Z))
    return out


def cam(name, d, zoom=None, x=None):
    """Camera keys (shot seconds), each with a slow move so no shot is static. "floor": the wall over the three rows,
    a slow push; "wall": the market wall, push to the headline; "row": the front row's faces, a slow truck right;
    "reveal": the front row's faces, then (from 35% of d) a tilt up the floor to the wall; "trader": one front-row
    face (x = the seat's x)."""
    z = ROWS["front"]["z"]
    if name == "floor":
        zz = zoom or FLOOR_ZOOM
        return [[0, 960, FLOOR_CY, zz], [d, 960, FLOOR_CY - 20, round(zz * 1.06, 3), "inout"]]
    if name == "wall":
        zz = zoom or 1.1
        hx, hy, hw, hh = HEADLINE
        return [[0, cam_x(960, WALL_Z), cam_y(hy + 30, WALL_Z), zz], [d, cam_x(hx + hw / 2, WALL_Z), cam_y(hy + hh / 2 + 20, WALL_Z), round(zz * 1.12, 3), "inout"]]
    if name == "row":
        zz = zoom or 1.0
        xs = ROWS["front"]["xs"]
        return [[0, cam_x(xs[1] - 40, z), cam_y(760, z), zz], [d, cam_x(xs[2] - 40, z), cam_y(760, z), zz, "inout"]]
    if name == "reveal":
        zz = zoom or 1.0
        return [[0, cam_x(960, z), cam_y(800, z), zz], [d * .35, cam_x(960, z), cam_y(790, z), zz],
                [d, 960, FLOOR_CY, FLOOR_ZOOM, "inout"]]
    if name == "trader":
        zz = zoom or 1.5
        xx = (x if x is not None else ROWS["front"]["xs"][1]) + 90            # the face and the first screens
        return [[0, cam_x(xx, z), cam_y(840, z), zz], [d, cam_x(xx, z), cam_y(830, z), round(zz * 1.07, 3), "inout"]]
    raise ValueError(name)


# ------------------------------------------------------------------------------------------------ demo and preview

DEMO_TEXT = "ALDR AGREES TO BUY BKRN"       # invented companies (reel_film.TICKERS), set dressing only


def demo_shots():
    """Four shots: the floor at work (everyone typing), the wall as the headline lands, the reveal (the front row
    looks up in a wave and the camera follows their eyes up to the wall), a close on one trader pointing up."""
    layers, _ = floor()
    s0 = shot(2.6, stack(layers, crowd(prefix="a")), [a for a, _ in crowd(prefix="a")], cam("floor", 2.6), shake=.12)
    head1 = flash(DEMO_TEXT, .6)
    s1 = shot(2.4, stack(layers, [], extra=[head1]), [], cam("wall", 2.4), shake=.1)
    people = crowd(.3, react={"F2": "point_up", "F3": "hands_head", "M2": "phone", "B4": "cheer", "M4": "hands_head"},
                   origin="F2", prefix="c")
    head2 = flash(DEMO_TEXT, -1.0)
    s2 = shot(3.6, stack(layers, people, extra=[head2]), [a for a, _ in people], cam("reveal", 3.6), shake=.12)
    x = ROWS["front"]["xs"][1]
    one = [trader("dF2", "F2", look_keys(.2, react="point_up", hold=9, back=False, seed=1))]
    s3 = shot(2.2, stack(layers, one, extra=[flash(DEMO_TEXT, -1.0)]), [a for a, _ in one], cam("trader", 2.2, x=x), shake=.12)
    return [s0, s1, s2, s3]


PREVIEW_TIMES = [1.4, 4.0, 8.4, 10.2]      # floor at work, the headline lands, the floor looking up, the pointer


def preview(out=HERE / "previews" / "trading_floor_rows.png", work=None):
    """Render four stills of the demo and tile them 2 x 2 into one 1080 x 1920 preview PNG (under 1 MB)."""
    from PIL import Image
    work = pathlib.Path(work or HERE / "work")
    work.mkdir(parents=True, exist_ok=True)
    html, total = C.film_html(demo_shots(), 1080, 1920, mark=False)
    pngs = C.stills(html, PREVIEW_TIMES, work, "tfr", 1080, 1920)
    sheet = Image.new("RGB", (1080, 1920), "#0A0A0A")
    for i, p in enumerate(pngs):
        im = Image.open(p).convert("RGB").resize((536, 953), Image.LANCZOS)
        sheet.paste(im, ((i % 2) * 544, (i // 2) * 967))
    out.parent.mkdir(parents=True, exist_ok=True)
    sheet.quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(out, optimize=True)
    return out, pngs, total


if __name__ == "__main__":
    o, pngs, total = preview()
    print(o, o.stat().st_size, "bytes;", f"demo {total:.1f} s;", [p.name for p in pngs])
