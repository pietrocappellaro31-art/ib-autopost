"""
Scene pack SP1 (13 Dec 2026): the interview room at night, with interviewer and candidate poses.

A late superday round on a high floor: floor-to-ceiling glass on an invented night skyline (windows that flicker,
a moon, a mast whose red light blinks, a plane light that crosses the sky, the room's lamp reflected in the glass),
a proper desk between two office chairs (a desk lamp with a warm pool of light, a laptop facing the interviewer, the
candidate's CV, a glass of water, a pen), a wall clock and a plant. Same drawing style as build/reel_film.py sets
(flat fills, ink outlines 3 to 5 px, depth layers that never blur) and the same anchors as reel_film.interview_room,
so an episode can swap one for the other.

Poses (build/cine.py pose fields; all seated, merged onto SEATED):
    candidate:   "listen", "think" (hand to chin, eyes up), "answer" (open hand, mouth moving), "nervous"
    interviewer: "listen", "ask" (leans in, open hand, brows up), "note" (writes on the CV), "nod"
talk(...) makes pose keys for a person speaking (mouth shapes and a hand beat alternate); think_keys(...) a person
going quiet to think (hand rises to the chin, eyes up, then back).

Use in a film shot (vertical Reel, build/reel_film.py):

    import sys; sys.path.insert(0, "build/scene_pack")
    import interview_room_night as IR
    from reel_film import shot, lay

    layers, anc = IR.room()                                  # {name: (z, svg)}, anchors
    cand = IR.candidate("cd", [[0, IR.seated("listen")], *IR.think_keys(1.2, 2.4), *IR.talk(3.0, 5.6, "answer")])
    intv = IR.interviewer("iv", IR.talk(0.0, 1.4, "ask") + [[1.8, IR.seated("listen", who="interviewer")]])
    sh = shot(6.0, IR.stack(layers, [cand, intv]), [cand, intv], IR.cam("two", 6.0), over=[...])

IR.stack() puts the people between the chairs and the desk (actor layer z .8) and returns the layer list in depth
order. IR.cam(name, d) gives camera keys for "two" (two-shot, slow push), "cand" (on the candidate), "intv" (on the
interviewer), "window" (the skyline, then down to the desk). The sound to go with it: a clock tick ("tick") and the
room tone (reel_film.sound adds office ambience); a "quill" event while the interviewer notes.

    python3 build/scene_pack/interview_room_night.py          writes previews/interview_room_night.png
"""

import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))

import cine as C                                    # noqa: E402
import cine_lib as CL                               # noqa: E402
from reel_film import lay, cam_x, cam_y, shot, _r, INK, RED, TEAL, MUSTARD   # noqa: E402

# Geometry (world px), the same as reel_film.interview_room so episodes can swap sets
CAND_X, INT_X, GROUND = 760, 1160, 1060
SEAT_Y, DESK_Y = 985, 925
ACTOR_Z = .8
CHAIR_Z, FLOOR_Z = .79, .78     # at the actors' depth, so seats and floor stay under them whatever the camera
CANDIDATE_LOOK = "modern_navy"
INTERVIEWER_LOOK = "modern_suit_f"
NIGHT = dict(sky_top="#0D1226", sky_low="#2A2F57", glow="#5B4A7A", tower=("#151A2E", "#1B2138", "#222944"),
             lit=("#F2C35B", "#FFE3A3", "#CFE3FF"), wall="#2E3140", floor="#3A3A44", frame="#1A1C24")

# ------------------------------------------------------------------------------------------------ poses

SEATED = dict(hipF=84, knF=-86, hipB=80, knB=-82, rootY=80, ftF=4, ftB=4)

# Arm angles: shF/shB swing the upper arm forward (90 = straight ahead), elF/elB bend the forearm further forward
# and up. Worked on the rig (shoulder at torso (7, -134), hand 66 + 70 from it, chin at about torso (20, -160)):
# "think" (shF 60, elF 157) puts the elbow at (64, -101) and the hand at (22, -158), under the chin; the check is
# think_hand() below, run by the test.
CANDIDATE_POSES = {
    "listen":  dict(lean=4, shF=34, elF=64, shB=26, elB=66, head=2, brow=0, mouth=0),
    "think":   dict(lean=2, shF=60, elF=157, shB=30, elB=70, head=-8, eyeY=-1.4, brow=.7, mouth=-1),
    "answer":  dict(lean=8, shF=62, elF=38, shB=30, elB=64, head=-2, brow=.4, mouth=2),
    "nervous": dict(lean=-2, shF=20, elF=96, shB=22, elB=96, head=6, eyeY=1, brow=-1, mouth=-1),
}
INTERVIEWER_POSES = {
    "listen":  dict(lean=2, shF=30, elF=72, shB=24, elB=70, head=3, brow=0, mouth=0),
    "ask":     dict(lean=10, shF=56, elF=44, shB=28, elB=66, head=-3, brow=.9, mouth=2),
    "note":    dict(lean=16, shF=40, elF=58, shB=26, elB=60, head=18, eyeY=1.4, brow=0, mouth=0),
    "nod":     dict(lean=4, shF=30, elF=72, shB=24, elB=70, head=10, brow=.3, mouth=1),
}


def seated(name, who="candidate", **over):
    """A seated pose dict for cine pose keys: SEATED legs plus the named upper-body pose, plus any overrides."""
    table = CANDIDATE_POSES if who == "candidate" else INTERVIEWER_POSES
    d = dict(SEATED)
    d.update(table[name])
    d.update(over)
    return d


def talk(t0, t1, name, who=None, rate=.17, beat=.9):
    """Pose keys for speaking from t0 to t1 (shot seconds) in pose `name`: the mouth cycles open, half, closed every
    `rate` s, and every `beat` s the front hand makes a small emphasis (shoulder +8 degrees, elbow -10) and the brows
    lift a touch; at t1 the mouth closes. who defaults to the table that has the pose (interviewer for "ask"/"note"/
    "nod", else candidate)."""
    who = who or ("interviewer" if name in ("ask", "note", "nod") else "candidate")
    base = seated(name, who)
    keys, t, k = [], t0, 0
    while t < t1 - 1e-6:
        p = dict(base, mouth=(2, 1, 0, 2, .5)[k % 5])
        if int((t - t0) / beat) % 2 == 1:
            p.update(shF=base["shF"] + 8, elF=base["elF"] - 10, brow=base.get("brow", 0) + .3)
        keys.append([round(t, 3), p, "sine"])
        t += rate
        k += 1
    keys.append([round(t1, 3), dict(base, mouth=0), "out"])
    return keys


def think_keys(t0, t1, before="listen", after="listen", who="candidate"):
    """Going quiet to think: from `before`, the hand rises to the chin and the eyes go up (t0 to t0 + .5), hold
    with a slow head tilt, then back to `after` by t1."""
    a, th, b = seated(before, who), seated("think", who), seated(after, who)
    th2 = dict(th, head=th["head"] - 4)
    return [[round(t0, 3), a], [round(t0 + .5, 3), th, "out"], [round(max(t0 + .6, t1 - .45), 3), th2, "sine"],
            [round(t1, 3), b, "inout"]]


def think_hand(lean=0.0):
    """Where the "think" pose puts the front hand, in torso units (x forward, y down), from the arm angles alone:
    hand = shoulder + 66 (sin a, cos a) + 70 (sin(a + e), cos(a + e)). The test checks it is within 12 of the chin."""
    import math
    p = CANDIDATE_POSES["think"]
    a, e = math.radians(p["shF"]), math.radians(p["shF"] + p["elF"])
    return 7 + 66 * math.sin(a) + 70 * math.sin(e), -134 + 66 * math.cos(a) + 70 * math.cos(e)


CHIN = (20, -160)


def candidate(aid, pose_keys, look=CANDIDATE_LOOK, seed=3, x=CAND_X):
    """The candidate, seated on the left chair, facing right (toward the interviewer)."""
    return C.actor(aid, look, pos=[[0, x, GROUND]], pose_keys=pose_keys, dir=1, walk=False, seed=seed)


def interviewer(aid, pose_keys, look=INTERVIEWER_LOOK, seed=6, x=INT_X):
    """The interviewer, seated on the right chair, facing left (toward the candidate)."""
    return C.actor(aid, look, pos=[[0, x, GROUND]], pose_keys=pose_keys, dir=-1, walk=False, seed=seed)


# ------------------------------------------------------------------------------------------------ the set

def _blink(op_on, period, on, phase, d=60.0):
    """Opacity keys for a light that is on for `on` s every `period` s (aircraft warning light)."""
    keys, t = [[0, 0]], phase
    while t < d:
        keys += [[round(t, 3), 0], [round(t + .05, 3), op_on], [round(t + on, 3), op_on], [round(t + on + .05, 3), 0]]
        t += period
    return keys


def _skyline(rng, x0, x1, base, hmin, hmax, cols, lit_p, win=(10, 14), step=(26, 32), far=False):
    out, x = "", x0
    while x < x1:
        bw, bh = rng.uniform(80, 190), rng.uniform(hmin, hmax)
        top = base - bh
        out += f'<rect x="{x:.0f}" y="{top:.0f}" width="{bw:.0f}" height="{bh + 40:.0f}" fill="{rng.choice(cols)}"/>'
        if not far and rng.random() < .35:                                   # a stepped crown on some towers
            out += f'<rect x="{x + bw * .25:.0f}" y="{top - 40:.0f}" width="{bw * .5:.0f}" height="42" fill="{rng.choice(cols)}"/>'
        for r in range(int(bh // step[1]) - 1):
            for c in range(int((bw - 12) // step[0])):
                if rng.random() < lit_p:
                    op = rng.uniform(.45, .95) * (.7 if far else 1)
                    out += (f'<rect x="{x + 8 + c * step[0]:.0f}" y="{top + 12 + r * step[1]:.0f}" width="{win[0]}" height="{win[1]}" '
                            f'fill="{rng.choice(NIGHT["lit"])}" opacity="{op:.2f}" data-flick=\'[{op:.2f},0.07,{rng.randint(0, 9)}]\'/>')
        x += bw + rng.uniform(6, 22)
    return out


def room(seed=21, clock=(9, 10)):
    """The set. Returns (layers {name: (z, svg)}, anchors). Layers, far to near: sky (z .2: the night sky, moon, far
    towers, the plane light), city (z .3: nearer towers, the mast with the blinking light), wall (z .35: the glass
    wall's frame and mullions, the lamp's reflection, the clock, the plant), floor (z .6), chairs (z .72), desk
    (z .86: desk, lamp, laptop, CV, glass, pen). People go on the actor layer (z .8) between chairs and desk; use
    stack(). Anchors: cand_x, int_x, ground, seat_y, desk_y, cv (x, y of the CV's top-left on the desk layer, for a
    close-up), lamp (x, y), window (x, y, w, h on the wall layer)."""
    rng = random.Random(seed)
    wx, wy, ww, wh = -500, 40, 2900, 1000                                   # glass wall, world px on the wall layer
    defs = (C.defs() + '<defs>'
            f'<linearGradient id="irnSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NIGHT["sky_top"]}"/>'
            f'<stop offset=".72" stop-color="{NIGHT["sky_low"]}"/><stop offset="1" stop-color="{NIGHT["glow"]}"/></linearGradient>'
            '<radialGradient id="irnMoon"><stop offset="0" stop-color="#FFF4DC" stop-opacity=".55"/><stop offset="1" stop-color="#FFF4DC" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="irnLamp"><stop offset="0" stop-color="#FFD58A" stop-opacity=".85"/><stop offset=".45" stop-color="#FFC266" stop-opacity=".3"/>'
            '<stop offset="1" stop-color="#FFC266" stop-opacity="0"/></radialGradient></defs>')
    # far: sky, stars, moon, far towers, a plane crossing
    sky = defs + f'<rect x="-2600" y="-1600" width="7200" height="4200" fill="url(#irnSky)"/>'
    for _ in range(70):
        sx, sy, op = rng.uniform(-900, 3200), rng.uniform(-300, 520), rng.uniform(.3, .8)
        sky += f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="{rng.uniform(1.2, 2.6):.1f}" fill="#FFF4DC" opacity="{op:.2f}" data-flick=\'[{op:.2f},0.25,{rng.randint(0, 9)}]\'/>'
    sky += ('<circle cx="1110" cy="330" r="150" fill="url(#irnMoon)"/>'
            f'<circle cx="1110" cy="330" r="56" fill="#F4EBD6" stroke="{INK}" stroke-width="3"/>'
            '<circle cx="1092" cy="314" r="11" fill="#E2D6BC"/><circle cx="1130" cy="348" r="7" fill="#E2D6BC"/>')
    sky += _skyline(rng, -900, 3300, 1000, 180, 420, NIGHT["tower"], .22, win=(7, 9), step=(18, 24), far=True)
    plane = (f'<g {C.kv(translate=[[0, -700, 330], [60, 3300, 250, "lin"]])}>'
             f'<circle r="4" fill="#FFF4DC"/><circle cx="-14" r="3" fill="#FF6B5B" {C.kv(opacity=_blink(1, 1.2, .25, .3))}/></g>')
    sky += plane
    # near city: taller towers and a mast whose warning light blinks
    city = _skyline(rng, -900, 3300, 1040, 300, 760, ("#10142A", "#161B32", "#1C2240"), .3)
    mx, mtop = 1180, 150
    city += (f'<rect x="{mx - 70}" y="{mtop + 150}" width="140" height="900" fill="#0E1226"/>'
             f'<path d="M{mx},{mtop + 150} L{mx},{mtop}" stroke="#0E1226" stroke-width="10"/>'
             f'<circle cx="{mx}" cy="{mtop - 4}" r="26" fill="#FF3B2F" opacity=".25" {C.kv(opacity=_blink(.35, 1.6, .6, .2))}/>'
             f'<circle cx="{mx}" cy="{mtop - 4}" r="8" fill="#FF6B5B" {C.kv(opacity=_blink(1, 1.6, .6, .2))}/>')
    for r in range(18):
        for c in range(4):
            if rng.random() < .55:
                op = rng.uniform(.5, .95)
                city += (f'<rect x="{mx - 56 + c * 30}" y="{mtop + 172 + r * 40}" width="14" height="18" fill="{rng.choice(NIGHT["lit"])}" '
                         f'opacity="{op:.2f}" data-flick=\'[{op:.2f},0.06,{rng.randint(0, 9)}]\'/>')
    # the glass wall: a dark frame with mullions, a sill, the desk lamp reflected, a wall clock and a plant
    wall = (f'<path d="M-2600,-1600 L4600,-1600 L4600,2600 L-2600,2600 Z M{wx},{wy} L{wx},{wy + wh} L{wx + ww},{wy + wh} '
            f'L{wx + ww},{wy} Z" fill="{NIGHT["wall"]}" fill-rule="evenodd"/>')
    wall += f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="none" stroke="{NIGHT["frame"]}" stroke-width="28"/>'
    for k in range(1, 9):
        x = wx + k * ww / 9
        wall += f'<path d="M{x:.0f},{wy} L{x:.0f},{wy + wh}" stroke="{NIGHT["frame"]}" stroke-width="16"/>'
    wall += f'<path d="M{wx},{wy + 210} L{wx + ww},{wy + 210}" stroke="{NIGHT["frame"]}" stroke-width="10"/>'
    wall += (f'<ellipse cx="1010" cy="760" rx="120" ry="70" fill="url(#irnLamp)" opacity=".35"/>'      # lamp in the glass
             f'<path d="M640,120 L700,120 L560,1020 L500,1020 Z" fill="#FFFFFF" opacity=".035"/>'      # sheen streaks
             f'<path d="M1500,120 L1530,120 L1400,1020 L1370,1020 Z" fill="#FFFFFF" opacity=".03"/>')
    wall += f'<rect x="{wx - 40}" y="{wy + wh - 30}" width="{ww + 80}" height="40" fill="#24262F" stroke="{INK}" stroke-width="3"/>'
    hh, mm = clock
    a_h, a_m = (hh % 12 + mm / 60) * 30, mm * 6
    import math
    hxy = (1640 + 30 * math.sin(math.radians(a_h)), -60 - 30 * math.cos(math.radians(a_h)))
    mxy = (1640 + 44 * math.sin(math.radians(a_m)), -60 - 44 * math.cos(math.radians(a_m)))
    wall += (f'<circle cx="1640" cy="-60" r="62" fill="#F7F5F2" stroke="{INK}" stroke-width="6"/>'
             + "".join(f'<path d="M{1640 + 50 * math.sin(math.radians(k * 30)):.1f},{-60 - 50 * math.cos(math.radians(k * 30)):.1f} '
                       f'L{1640 + 56 * math.sin(math.radians(k * 30)):.1f},{-60 - 56 * math.cos(math.radians(k * 30)):.1f}" stroke="{INK}" stroke-width="3"/>'
                       for k in range(12))
             + f'<path d="M1640,-60 L{hxy[0]:.1f},{hxy[1]:.1f}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
             + f'<path d="M1640,-60 L{mxy[0]:.1f},{mxy[1]:.1f}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
             + f'<g transform="translate(1640,-60)"><g data-spin=\'[{1 / 60:.5f}]\'><path d="M0,10 L0,-52" stroke="{RED}" stroke-width="2.5"/></g></g>'
             + f'<circle cx="1640" cy="-60" r="5" fill="{RED}"/>')
    # a tall plant in the left corner (leaves sway)
    plant = _r(330, 900, 110, 150, "#B5553A", rx=8, sw=4)
    for k, (ang, ln) in enumerate([(-38, 230), (-14, 300), (8, 280), (30, 240), (52, 190), (-60, 170)]):
        plant += (f'<g transform="translate(385,905) rotate({ang})"><g data-swing=\'[2.5,{.35 + k * .05:.2f},{k},0,0]\'>'
                  f'<path d="M0,0 C-30,{-ln * .4:.0f} -24,{-ln * .8:.0f} 0,{-ln} C24,{-ln * .8:.0f} 30,{-ln * .4:.0f} 0,0 Z" '
                  f'fill="{("#2F6B4A", "#3A7D57", "#2A5E42")[k % 3]}" stroke="{INK}" stroke-width="3"/>'
                  f'<path d="M0,-6 L0,{-ln + 16}" stroke="{INK}" stroke-width="2"/></g></g>')
    wall += plant
    fy = GROUND - 50                                                       # the floor starts just behind the feet
    floor = (f'<rect x="-2600" y="{fy}" width="7200" height="1600" fill="{NIGHT["floor"]}"/>'
             + f'<path d="M-2600,{fy} L4600,{fy}" stroke="{INK}" stroke-width="4"/>'
             + "".join(f'<path d="M{-2600 + k * 220},{fy} L{-2600 + k * 220 - 300},2660" stroke="#30303A" stroke-width="3"/>' for k in range(34))
             + f'<ellipse cx="960" cy="{GROUND + 40}" rx="520" ry="60" fill="#FFC266" opacity=".08"/>')
    # two office chairs: backrests behind each person (candidate faces right, so his back is on the left)
    def chair(x, back_left):
        bx = x - 84 if back_left else x + 54                                  # the backrest just behind the sitter's back
        return (_r(x - 90 if back_left else x - 60, SEAT_Y, 150, 22, "#22252E", rx=8)
                + _r(bx, 770, 32, 236, "#22252E", rx=14)
                + _r(bx - 6, 750, 44, 130, "#2C303B", rx=16, sw=3)
                + _r(x - 43 if back_left else x + 27, SEAT_Y + 22, 16, 44, "#5A5F6A", sw=2.4)
                + f'<path d="M{x - 100 if back_left else x - 30},{GROUND - 4} L{x + 30 if back_left else x + 100},{GROUND - 4}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
                + "".join(f'<circle cx="{cx}" cy="{GROUND}" r="7" fill="#15171C"/>' for cx in ((x - 100, x + 30) if back_left else (x - 30, x + 100))))
    # the lamp's pool of light sits BEHIND the people (on the chair layer), so it warms them without hazing faces
    chairs = (f'<ellipse cx="1030" cy="{DESK_Y - 50}" rx="300" ry="220" fill="url(#irnLamp)" opacity=".5"/>'
              + chair(CAND_X, True) + chair(INT_X, False))
    # the desk: top, a modesty panel to the floor, lamp, laptop (back to the candidate), CV, water, pen
    dx0, dx1 = 830, 1090
    desk = (_r(dx0, DESK_Y, dx1 - dx0, 26, "#5B4636", rx=6, sw=4)
            + _r(dx0 + 22, DESK_Y + 26, dx1 - dx0 - 44, 120, "#46362A", sw=3.5)
            + f'<path d="M{dx0 + 40},{DESK_Y + 70} L{dx1 - 40},{DESK_Y + 70}" stroke="#3A2C22" stroke-width="3"/>'
            + _r(dx0 + 30, DESK_Y + 146, 20, GROUND - DESK_Y - 146, "#3A2C22", sw=3) + _r(dx1 - 50, DESK_Y + 146, 20, GROUND - DESK_Y - 146, "#3A2C22", sw=3))
    # desk lamp (a banker's lamp, green shade), warm light on
    lx, ly = 1040, DESK_Y
    desk += (_r(lx - 30, ly - 10, 60, 10, "#C9A14A", rx=4, sw=3) + _r(lx - 4, ly - 56, 8, 48, "#C9A14A", sw=2.4)
             + f'<path d="M{lx - 46},{ly - 54} Q{lx},{ly - 90} {lx + 46},{ly - 54} Z" fill="#2F6B4A" stroke="{INK}" stroke-width="3.5"/>'
             + f'<path d="M{lx - 40},{ly - 54} L{lx + 40},{ly - 54}" stroke="#FFE3A3" stroke-width="5" data-flick=\'[1,0.05,3]\'/>')
    # laptop open toward the interviewer: from here we see its back (lid) and a glowing edge
    desk += (f'<path d="M{dx1 - 170},{DESK_Y - 2} L{dx1 - 70},{DESK_Y - 2}" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
             f'<path d="M{dx1 - 150},{DESK_Y - 4} L{dx1 - 176},{DESK_Y - 104} L{dx1 - 168},{DESK_Y - 106} L{dx1 - 142},{DESK_Y - 6} Z" fill="#9AA3B2" stroke="{INK}" stroke-width="3"/>')
    # the candidate's CV, a glass of water, a pen
    cvx, cvy = dx0 + 26, DESK_Y - 8
    desk += (f'<g transform="translate({cvx},{cvy}) rotate(-4)"><rect x="0" y="0" width="96" height="9" fill="#F7F5F2" stroke="{INK}" stroke-width="2.4"/></g>'
             f'<g transform="translate({dx0 + 140},{DESK_Y})">'
             f'<path d="M-14,-46 L14,-46 L11,0 L-11,0 Z" fill="#CFE3FF" opacity=".55" stroke="{INK}" stroke-width="2.6"/>'
             f'<path d="M-12,-26 L12,-26 L10,-2 L-10,-2 Z" fill="#9EC3F0" opacity=".6"/></g>'
             f'<path d="M{dx0 + 60},{DESK_Y - 4} L{dx0 + 108},{DESK_Y - 8}" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    layers = dict(sky=(.2, sky), city=(.3, city), wall=(.35, wall), floor=(FLOOR_Z, floor), chairs=(CHAIR_Z, chairs), desk=(.86, desk))
    anchors = dict(cand_x=CAND_X, int_x=INT_X, ground=GROUND, seat_y=SEAT_Y, desk_y=DESK_Y, cv=(cvx, cvy), lamp=(lx, ly),
                   window=(wx, wy, ww, wh), actor_z=ACTOR_Z)
    return layers, anchors


def stack(layers, actors=(), extra=None):
    """The shot's layer list in depth order, with the people (their svg) on the actor layer z .8 between the chairs
    and the desk. extra: more (z, svg) pairs (a whiteboard, a thought bubble) slotted in by depth."""
    items = list(layers.values()) + [(ACTOR_Z, "".join(a["svg"] for a in actors))] + list(extra or [])
    return [lay(z, svg) for z, svg in sorted(items, key=lambda zs: zs[0])]


def cam(name, d, zoom=None):
    """Camera keys (shot seconds) for the set's standard framings, each with a slow move so no shot is static:
    "two": both people, a slow push in; "cand" / "intv": one face, a slow push; "window": the skyline, then a tilt
    down to the desk and the two of them."""
    z = ACTOR_Z
    mid = (CAND_X + INT_X) / 2
    if name == "two":
        zz = zoom or 1.0
        return [[0, cam_x(mid, z), cam_y(760, z), zz], [d, cam_x(mid, z), cam_y(780, z), round(zz * 1.1, 3), "inout"]]
    if name in ("cand", "intv"):
        x = CAND_X + 40 if name == "cand" else INT_X - 40
        zz = zoom or 1.5
        return [[0, cam_x(x, z), cam_y(830, z), zz], [d, cam_x(x, z), cam_y(820, z), round(zz * 1.08, 3), "inout"]]
    if name == "window":
        zz = zoom or 1.0
        return [[0, cam_x(1120, .25), cam_y(470, .25), zz], [d * .3, cam_x(1120, .25), cam_y(470, .25), zz],
                [d, cam_x(mid, z), cam_y(760, z), zz, "inout"]]
    raise ValueError(name)


# ------------------------------------------------------------------------------------------------ demo and preview

def demo_shots():
    """Three shots that use every pose: she asks (two-shot), he thinks (on him), he answers while she notes, then
    nods (two-shot). Used by the preview and the test."""
    layers, _ = room()
    iv = interviewer("iv1", talk(0.0, 1.6, "ask") + [[2.0, seated("listen", "interviewer")]])
    cd = candidate("cd1", [[0, seated("listen")], [1.6, seated("nervous")], [2.6, seated("listen")]])
    s1 = shot(3.0, stack(layers, [cd, iv]), [cd, iv], cam("two", 3.0), shake=.15)
    cd2 = candidate("cd2", think_keys(0.2, 2.6, before="listen", after="answer"))
    iv2 = interviewer("iv2", [[0, seated("listen", "interviewer")]])
    s2 = shot(2.8, stack(layers, [cd2, iv2]), [cd2, iv2], cam("cand", 2.8), shake=.15)
    cd3 = candidate("cd3", talk(0.0, 2.6, "answer") + [[3.0, seated("listen")]])
    iv3 = interviewer("iv3", [[0, seated("listen", "interviewer")], [.6, seated("note", "interviewer")],
                              [2.2, seated("note", "interviewer")], [2.6, seated("nod", "interviewer")]])
    s3 = shot(3.4, stack(layers, [cd3, iv3]), [cd3, iv3], cam("two", 3.4, zoom=1.12), shake=.15)
    s0 = shot(2.4, stack(layers, []), [], cam("window", 2.4), shake=.1)
    return [s0, s1, s2, s3]


PREVIEW_TIMES = [1.0, 3.6, 6.6, 8.6]      # window, she asks, he thinks, he answers while she notes


def preview(out=HERE / "previews" / "interview_room_night.png", work=None):
    """Render four stills of the demo and tile them 2 x 2 into one 1080 x 1920 preview PNG (under 1 MB)."""
    from PIL import Image
    work = pathlib.Path(work or HERE / "work")
    work.mkdir(parents=True, exist_ok=True)
    html, total = C.film_html(demo_shots(), 1080, 1920, mark=False)
    pngs = C.stills(html, PREVIEW_TIMES, work, "irn", 1080, 1920)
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
