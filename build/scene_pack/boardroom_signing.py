"""
Scene pack SP4 (14 Dec 2026): the boardroom and the deal-signing moment.

A boardroom at golden hour: a wood-panelled wall with two tall windows on a late-afternoon skyline (a low sun, clouds
that drift, a few windows already lit), a wall screen between them that shows the two companies' logos, a long
signing table with a navy cloth, tent-card nameplates, two leather folios, a pen stand and water glasses, two
high-backed chairs. Two chief executives sign side by side, stand, step in and shake hands while their advisers
applaud and press cameras flash; the screen flips to AGREEMENT SIGNED; a deal toy (the lucite block bankers give out
after a deal) rises onto the table. An insert shot of the signature page has a hand with a fountain pen signing
each block for real (the ink follows the nib), then an EXECUTED stamp lands.

The two companies, ORRINTH HOLDINGS (acquirer, a ringed-planet mark) and QUELLMAR GROUP (target, three peaks), are
invented for this pack; neither name turned up as a company in a web search on 14 Dec 2026 (see the PLAN run log).
Pass your own names and colours with Company(...) for another story. No real brand, person or figure appears.

Same drawing style as build/reel_film.py and build/cine.py: flat fills, ink outlines, depth layers that never blur,
the cine rig for people, and the same anchors as reel_film.interview_room (people at x 800 / 1120 on the actor
layer z .8, ground 1060, table top y 925 on z .86), so episodes can cut between the sets.

People and poses (cine pose fields; arms placed by inverse kinematics in world coordinates, arm_to()):
    signer(aid, "a" | "b", keys)          seated at the table, a and b face each other across the pen stand
    sign_keys(t0, t1, side)               head down, the pen hand writes a small signature on the folio (IK keys)
    seated_pose("listen" | "proud" | "sign_rest")
    shake_keys(t_stand, side, ...)        stand up, step in to the middle, reach, three pumps, let go
    adviser(aid, "a" | "b", keys)         standing behind, on each side; clap_keys(t0, t1, side) applauds
Props: screen(t_flip) (logos, then the flip to AGREEMENT SIGNED), flashes(times) (press camera flashes, at most
three a second and never above 45% white), deal_toy(t_in), and the insert set page() with a SignPen.

Use in a film shot (vertical Reel, build/reel_film.py):

    import sys; sys.path.insert(0, "build/scene_pack")
    import boardroom_signing as BR
    from reel_film import shot

    layers, anc = BR.room()                                       # {name: (z, svg)}, anchors
    a = BR.signer("sa", "a", BR.sign_keys(.3, 2.0, "a") + [[2.4, BR.seated_pose("proud")]])
    b = BR.signer("sb", "b", [[0, BR.seated_pose("listen", "b")], *BR.sign_keys(.9, 2.6, "b")])
    sh = shot(3.2, BR.stack(layers, [a, b], extra=[BR.screen()]), [a, b], BR.cam("two", 3.2))

    # the handshake, the flip and the flashes in one wide shot
    a2 = BR.signer("ha", "a", BR.shake_keys(.2, "a"), pos=BR.shake_pos(.2, "a"), pen=False)
    b2 = BR.signer("hb", "b", BR.shake_keys(.2, "b"), pos=BR.shake_pos(.2, "b"), pen=False)
    v1 = BR.adviser("va", "a", BR.clap_keys(1.9, 3.6, "a"))
    fx = [BR.screen(t_flip=1.9), BR.flashes([2.1, 2.6, 3.2]), BR.deal_toy(t_in=None)]
    sh2 = shot(4.2, BR.stack(layers, [v1, a2, b2], extra=fx), [v1, a2, b2], BR.cam("wide", 4.2))

    # the insert: the signature page, signed by a hand with a fountain pen
    pen = BR.SignPen("sg")
    pg = BR.page(pen, t_a=.4, t_b=2.2, t_stamp=3.6)               # dict(layers, events, info)
    sh3 = shot(4.4, BR.stack(pg["layers"], [], pen=pen), [], BR.page_cam(4.4, .4, 2.2))
    fx_sound = pg["events"]                                        # "quill" per stroke, "stamp" as it lands

BR.stack() puts people on the actor layer between the chairs and the table, the pen's hand on the page, and gives
every shot its own element and clip ids. BR.cam(name, d): "screen" (the logos, then a tilt down to the two of them),
"two" (both signers, slow push), "a" / "b" (one signer's face and hands), "wide" (screen, advisers and table, slow
push), "shake" (the handshake, close), "toy" (the deal toy on the table). page_cam(d, t_a, t_b) frames the page and
pushes to each signature block as it is signed. Sound: "quill" while signing (sign_events), "paper" as a page
settles, "stamp" for the stamp, "clink" as the deal toy lands; sfx has no applause or camera shutter, so those
moments carry only the room tone.

    python3 build/scene_pack/boardroom_signing.py          writes previews/boardroom_signing.png
"""

import html as _html
import math
import pathlib
import random
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

import cine as C                                                        # noqa: E402
from reel_film import lay, cam_x, cam_y, shot, _r, INK, RED, TEAL, MUSTARD   # noqa: E402
from interview_room_night import SEATED                                 # noqa: E402
from trading_floor_rows import reach, hand, unique_clips, SHOULDER_F, SHOULDER_B   # noqa: E402
import whiteboard_diagrams as WB                                        # noqa: E402

# Geometry (world px), the reel_film.interview_room anchors
X = dict(a=800, b=1120)                  # the signers' seats; a faces right, b faces left
DIR = dict(a=1, b=-1)
GROUND, SEAT_Y, TABLE_Y = 1060, 985, 925
# The table sits just in front of the people (z .81, not reel_film's .86): with more depth between them the camera's
# parallax lifts the table edge over the writing hands (16 world px at zoom 1, more pushed in); at .81 it rises at
# most 4 world px in every camera here (the test works it from cine's layout formula), so the hands stay in view.
ACTOR_Z, CHAIR_Z, FLOOR_Z, TABLE_Z, WALL_Z, SKY_Z, FLASH_Z = .8, .79, .78, .81, .35, .2, .97
MID = (X["a"] + X["b"]) / 2              # 960: the pen stand and the handshake
SCREEN = (735, 250, 450, 255)            # the wall screen (x, y, w, h on the wall layer z .35)
WRITE_FWD, WRITE_Y = 95, 902             # where a signer's hand writes: 95 px in front of the hip, just over the folio
SHAKE_FWD, SHAKE_Y = 92, 820             # handshake: each hand 92 px in front of its owner, at y 820
ADVISER_X = dict(a=640, b=1280)          # standing just outside the chairs (layer ADVISER_Z), so claps clear the backs
ADVISER_Z = .785
ADVISER_GROUND, ADVISER_SCALE = 1040, .96
HIP = C.HIP_H
FONT = "font-family=\"'Sans',sans-serif\" font-weight=\"700\""
SERIF = "font-family=\"'Serif',serif\" font-weight=\"700\""
LOOKS = dict(a="modern_navy", b="modern_suit_f2", va="modern_grey", vb="modern_suit_f")
GOLD = dict(sky_top="#5A6FA0", sky_mid="#E9A86B", sky_low="#F6D29A", sun="#FFF1C9", tower=("#6E6A78", "#7B7484", "#625E6E"),
            wall="#6B4A33", panel="#7A563C", trim="#4E3524", floor="#5E4B3E", cloth="#1F2A44", cloth2="#18213A")


# ------------------------------------------------------------------------------------------------ the companies

class Company:
    """An invented company: name (the wordmark), legal (the signature block), mark ("ring" or "peaks"), colours."""

    def __init__(self, name, legal, mark, color, color2):
        self.name, self.legal, self.mark, self.color, self.color2 = name, legal, mark, color, color2


ACQUIRER = Company("ORRINTH", "ORRINTH HOLDINGS, INC.", "ring", TEAL, MUSTARD)
TARGET = Company("QUELLMAR", "QUELLMAR GROUP LTD.", "peaks", RED, "#F2C35B")


def mark_svg(co, s=1.0):
    """The company's mark, centred on (0, 0), about 100 * s across."""
    if co.mark == "ring":
        return (f'<g transform="scale({s})"><circle r="36" fill="{co.color}" stroke="{INK}" stroke-width="4"/>'
                f'<ellipse rx="56" ry="15" transform="rotate(-18)" fill="none" stroke="{co.color2}" stroke-width="7"/>'
                f'<path d="M-36,2 A36,36 0 0,0 36,-2" transform="rotate(-18)" fill="none" stroke="{co.color}" stroke-width="7"/>'
                f'<circle cx="42" cy="-30" r="7" fill="{co.color2}" stroke="{INK}" stroke-width="2.5"/></g>')
    if co.mark == "peaks":
        return (f'<g transform="scale({s})">'
                f'<path d="M-52,30 L-20,-24 L4,14 L22,-12 L52,30 Z" fill="{co.color}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
                f'<path d="M-20,-24 L-11,-9 L-27,-12 Z M22,-12 L29,-2 L15,-1 Z" fill="#F7F5F2" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>'
                f'<path d="M-52,40 L52,40" stroke="{co.color2}" stroke-width="7" stroke-linecap="round"/></g>')
    raise ValueError(co.mark)


NAMEPLATE_TEXT_W = 92                      # room for the name on a tent card, right of the mark (nx - 32 to nx + 60)


def nameplate_size(co, size=14.0):
    """The font size that fits the company name on its tent card (letter-spacing 1 per character included)."""
    return min(size, (NAMEPLATE_TEXT_W - len(co.name)) * size / WB.textw(co.name, size))


def lockup(co, s=1.0, color=INK):
    """Mark over wordmark, centred on (0, 0); about 150 * s wide, 150 * s tall."""
    fam = SERIF if co.mark == "ring" else FONT
    return (f'<g transform="scale({s})"><g transform="translate(0,-28)">{mark_svg(co)}</g>'
            f'<text x="0" y="62" text-anchor="middle" {fam} font-size="30" letter-spacing="4" fill="{color}">{co.name}</text></g>')


# ------------------------------------------------------------------------------------------------ arms by IK

def to_torso(target, x, ground, dir_=1, scale=1.0, rootY=0.0, lean=0.0):
    """World point -> torso units of an actor at (x, ground): the inverse of cine's root and torso transforms
    (translate(x, ground) scale(dir * scale, scale), then translate(0, -HIP + rootY) rotate(lean))."""
    lx = dir_ * (target[0] - x) / scale
    ly = (target[1] - ground) / scale - (-HIP + rootY)
    a = math.radians(-lean)
    return lx * math.cos(a) - ly * math.sin(a), lx * math.sin(a) + ly * math.cos(a)


def to_world(p, x, ground, dir_=1, scale=1.0, rootY=0.0, lean=0.0):
    """Torso units -> world (cine's forward transform), used by the test to check arm_to()."""
    a = math.radians(lean)
    rx, ry = p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a)
    return x + dir_ * scale * rx, ground + scale * (ry - HIP + rootY)


def arm_to(target, x, ground, dir_=1, scale=1.0, rootY=0.0, lean=0.0, back=False):
    """(shoulder, elbow) angles that put the front (or back) hand on a WORLD point."""
    return reach(to_torso(target, x, ground, dir_, scale, rootY, lean), SHOULDER_B if back else SHOULDER_F)


# ------------------------------------------------------------------------------------------------ poses

SEATED_POSES = {
    "listen":    dict(lean=4, shF=34, elF=64, shB=26, elB=66, head=2, eyeY=0, brow=0, mouth=0),
    "proud":     dict(lean=0, shF=30, elF=60, shB=24, elB=62, head=-5, eyeY=-.4, brow=.5, mouth=1),
    "sign_rest": dict(lean=16, head=16, eyeY=1.3, brow=0, mouth=0),
}
SIGN_LEAN = 16


def _write_point(side):
    return X[side] + DIR[side] * WRITE_FWD, WRITE_Y


def seated_pose(name, side="a", **over):
    """A seated pose dict: the SP1 SEATED legs plus the named upper body. "sign_rest" places both hands by IK: the
    pen hand on the folio's writing point, the other flat on the folio nearer the body."""
    d = dict(SEATED)
    d.update(SEATED_POSES[name])
    if name == "sign_rest":
        kw = dict(x=X[side], ground=GROUND, dir_=DIR[side], rootY=SEATED["rootY"], lean=SIGN_LEAN)
        d["shF"], d["elF"] = arm_to(_write_point(side), **kw)
        d["shB"], d["elB"] = arm_to((X[side] + DIR[side] * (WRITE_FWD - 34), WRITE_Y + 2), back=True, **kw)
    d.update(over)
    return d


def scribble_path(t, seed=0):
    """The pen hand's small signature on the folio, world offset (dx, dy) at fraction t of the signing: a run of
    loops 30 px wide, 7 px tall, rising slightly. The page insert draws the same kind of hand large."""
    k = 5 + seed % 2
    u = 2 * math.pi * k * t
    return -15 + 30 * t - 4.2 * math.sin(u), -3.5 * math.cos(u) - 2 * t


def sign_keys(t0, t1, side, step=.06, seed=0, before="listen", after="proud"):
    """Signing from t0 to t1 (shot s): lean over the folio (0.35 s), the pen hand runs scribble_path (IK keys every
    `step` s, linear, so the nib stays on the folio), a flick for the final stroke, then sit back to `after`."""
    rest = seated_pose("sign_rest", side)
    kw = dict(x=X[side], ground=GROUND, dir_=DIR[side], rootY=SEATED["rootY"], lean=SIGN_LEAN)
    wx, wy = _write_point(side)
    keys = [[round(max(0, t0 - .4), 3), seated_pose(before, side)], [round(t0, 3), rest, "inout"]]
    t, n = t0 + step, max(4, int((t1 - t0) / step))
    for i in range(1, n + 1):
        f = i / n
        dx, dy = scribble_path(f, seed)
        sh, el = arm_to((wx + DIR[side] * dx, wy + dy), **kw)
        keys.append([round(t0 + (t1 - t0) * f, 3), dict(rest, shF=sh, elF=el, head=rest["head"] + 2 * math.sin(f * 6)), "lin"])
        t += step
    keys.append([round(t1 + .5, 3), seated_pose(after, side), "inout"])
    return keys


def sign_events(t0, t1, gain=.3, side="a"):
    """Pen-on-paper sound for sign_keys (sfx "quill"), panned to the signer's side."""
    return [("quill", round(t0, 3), gain, -.3 if side == "a" else .3, dict(sec=round(t1 - t0, 3)))]


SHAKE = dict(stand=.8, step=.6, reach=.35, pump=.24, pumps=3, hold=.5)


def shake_x(side, scale=1.0):
    """Where each signer stands to shake hands: SHAKE_FWD in front of the hip, the two hands meeting at MID."""
    return MID - DIR[side] * SHAKE_FWD * scale


def shake_pos(t0, side):
    """Position keys for shake_keys: up from the chair (t0 to t0 + stand), then a step in to shake_x."""
    t_walk = t0 + SHAKE["stand"]
    return [[0, X[side], GROUND], [round(t_walk, 3), X[side], GROUND], [round(t_walk + SHAKE["step"], 3), shake_x(side), GROUND, "inout"]]


def shake_times(t0):
    """(reach starts, first pump, last pump ends, let go) in shot seconds for a handshake starting at t0."""
    t_reach = t0 + SHAKE["stand"] + SHAKE["step"]
    t_pump = t_reach + SHAKE["reach"]
    t_end = t_pump + SHAKE["pump"] * 2 * SHAKE["pumps"]
    return t_reach, t_pump, t_end, t_end + SHAKE["hold"]


def shake_keys(t0, side, let_go=True):
    """Stand up at t0 (cine.stand_keys), step in (shake_pos), reach for the other hand at (MID, SHAKE_Y), pump three
    times (8 px up and down), smile, let go. The back arm hangs relaxed. Both sides share the same targets, so the
    two hands meet: the test works both hands' world positions from the angles."""
    t_reach, t_pump, t_end, t_go = shake_times(t0)
    kw = dict(x=shake_x(side), ground=GROUND, dir_=DIR[side], lean=3)
    base = dict(C.pose("relaxed"), lean=3, head=-2, brow=.4, mouth=1)
    proud = seated_pose("proud", side)
    keys = [[0, proud], [round(t0, 3), proud], *C.stand_keys(t0, start="seated", end="relaxed")[1:]]
    keys[-1][1] = dict(keys[-1][1], mouth=1)
    sh, el = arm_to((MID, SHAKE_Y), **kw)
    keys.append([round(t_reach, 3), dict(base)])
    keys.append([round(t_pump, 3), dict(base, shF=sh, elF=el), "out"])
    t = t_pump
    for k in range(SHAKE["pumps"]):
        for dy in (8, 0):
            t += SHAKE["pump"]
            s2, e2 = arm_to((MID, SHAKE_Y + dy), **kw)
            keys.append([round(t, 3), dict(base, shF=s2, elF=e2, mouth=2 if dy else 1), "sine"])
    if let_go:
        keys.append([round(t_go, 3), dict(base, shF=sh, elF=el)])
        keys.append([round(t_go + .45, 3), dict(base), "inout"])
    return keys


def hand_world(keys_pose, side, x=None, back=False):
    """Where a standing pose puts the hand in the world (forward kinematics), for the test."""
    p = keys_pose
    sh, el = (p["shB"], p["elB"]) if back else (p["shF"], p["elF"])
    return to_world(hand(sh, el, SHOULDER_B if back else SHOULDER_F), x if x is not None else shake_x(side), GROUND,
                    DIR[side], 1.0, p.get("rootY", 0), p.get("lean", 0))


CLAP_AT = (40, -98)                       # the hands meet in front of the chest (torso units)


def clap_keys(t0, t1, side, rate=.2):
    """An adviser applauding from t0 to t1: both hands meet at CLAP_AT and part by 24 px, every `rate` s (IK for
    both arms), smiling; before and after, hands loosely together at the waist."""
    calm = dict(C.pose("relaxed"), shF=26, elF=64, shB=22, elB=66, head=0, mouth=0)
    happy = dict(calm, head=-4, brow=.6, mouth=1)
    keys = [[0, calm], [round(max(0, t0 - .3), 3), calm]]
    t, k = t0, 0
    while t < t1 - 1e-6:
        gap = 0 if k % 2 == 0 else 12
        sF, eF = reach((CLAP_AT[0] + gap, CLAP_AT[1] - 2), SHOULDER_F)
        sB, eB = reach((CLAP_AT[0] - gap, CLAP_AT[1] + 2), SHOULDER_B)
        keys.append([round(t, 3), dict(happy, shF=sF, elF=eF, shB=sB, elB=eB), "sine"])
        t += rate
        k += 1
    keys.append([round(t1 + .4, 3), happy, "inout"])
    return keys


def signer(aid, side, pose_keys, pos=None, look=None, seed=None, pen=True):
    """A chief executive at the table: side "a" (left, faces right) or "b" (right, faces left). The pen is in the
    front hand (pen=False for the handshake). pos: position keys (shake_pos), else seated at X[side]."""
    pen = (f'<path d="M-2,-8 L3,22" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
           f'<path d="M3,22 L4,28" stroke="{MUSTARD}" stroke-width="3" stroke-linecap="round"/>') if pen else ""
    return C.actor(aid, look or LOOKS[side], pos=pos or [[0, X[side], GROUND]], pose_keys=pose_keys, dir=DIR[side],
                   walk=pos is not None, seed=seed or (3 if side == "a" else 6), holdF=pen)


def adviser(aid, side, pose_keys, look=None):
    """An adviser standing behind each chair (a: left, facing right), a little smaller, on layer ADVISER_Z."""
    a = C.actor(aid, look or LOOKS["v" + side], pos=[[0, ADVISER_X[side], ADVISER_GROUND]], pose_keys=pose_keys,
                dir=DIR[side], walk=False, seed=9 if side == "a" else 12, scale=ADVISER_SCALE)
    a["z"] = ADVISER_Z                                  # stack() puts them behind the chairs
    return a


# ------------------------------------------------------------------------------------------------ the set

def _clouds(rng, n=7):
    out = ""
    for k in range(n):
        cx, cy, w = rng.uniform(-200, 2200), rng.uniform(40, 420), rng.uniform(160, 340)
        puffs = "".join(f'<ellipse cx="{cx + dx:.0f}" cy="{cy + dy:.0f}" rx="{w * r:.0f}" ry="{w * r * .42:.0f}" fill="#FCE3C0" opacity=".75"/>'
                        for dx, dy, r in ((0, 0, .5), (w * .35, -12, .35), (-w * .35, 6, .32)))
        out += f'<g data-drift="[{rng.uniform(6, 14):.1f}, 0, 2800]">{puffs}</g>'
    return out


def room(seed=29):
    """The set. Returns (layers {name: (z, svg)}, anchors). Far to near: sky (z .2: golden-hour sky, the low sun,
    drifting clouds, towers with a few lit windows), wall (z .35: wood panels with two tall windows, sun shafts and
    dust, the wall screen's bezel at SCREEN; the episode adds screen()), floor (z .78), chairs (z .79: two high-backed
    chairs, a warm pool of light), table (z .86: the signing table, cloth, nameplates, folios, pen stand, glasses).
    People go on the actor layer (z .8) via stack()."""
    rng = random.Random(seed)
    defs = (C.defs() + '<defs>'
            f'<linearGradient id="brSky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD["sky_top"]}"/>'
            f'<stop offset=".55" stop-color="{GOLD["sky_mid"]}"/><stop offset="1" stop-color="{GOLD["sky_low"]}"/></linearGradient>'
            '<radialGradient id="brSun"><stop offset="0" stop-color="#FFF6DC" stop-opacity=".95"/><stop offset=".3" stop-color="#FFD58A" stop-opacity=".5"/>'
            '<stop offset="1" stop-color="#FFC266" stop-opacity="0"/></radialGradient>'
            '<radialGradient id="brPool"><stop offset="0" stop-color="#FFD58A" stop-opacity=".55"/><stop offset="1" stop-color="#FFD58A" stop-opacity="0"/></radialGradient>'
            '</defs>')
    sky = defs + '<rect x="-2600" y="-1600" width="7200" height="4200" fill="url(#brSky)"/>'
    sky += '<circle cx="1500" cy="560" r="260" fill="url(#brSun)"/><circle cx="1500" cy="560" r="62" fill="#FFF1C9"/>'
    sky += _clouds(rng)
    x = -900
    while x < 3200:                                           # towers, warm grey in the low sun, a few windows lit
        bw, bh = rng.uniform(90, 200), rng.uniform(260, 700)
        top = 1000 - bh
        sky += f'<rect x="{x:.0f}" y="{top:.0f}" width="{bw:.0f}" height="{bh + 60:.0f}" fill="{rng.choice(GOLD["tower"])}"/>'
        sky += f'<rect x="{x:.0f}" y="{top:.0f}" width="{bw * .18:.0f}" height="{bh + 60:.0f}" fill="#F6D29A" opacity=".25"/>'
        for r in range(int(bh // 34) - 1):
            for c in range(int((bw - 10) // 26)):
                if rng.random() < .08:
                    op = rng.uniform(.5, .9)
                    sky += (f'<rect x="{x + 8 + c * 26:.0f}" y="{top + 12 + r * 34:.0f}" width="11" height="15" fill="#FFE3A3" '
                            f'opacity="{op:.2f}" data-flick=\'[{op:.2f},0.08,{rng.randint(0, 9)}]\'/>')
        x += bw + rng.uniform(8, 30)
    # the wall: panels with two window openings (left and right of the screen), trim, shafts of sun, dust
    wins = [(380, 60, 300, 900), (1240, 60, 300, 900)]
    holes = "".join(f" M{wx},{wy} L{wx},{wy + wh} L{wx + ww},{wy + wh} L{wx + ww},{wy} Z" for wx, wy, ww, wh in wins)
    wall = f'<path d="M-2600,-1600 L4600,-1600 L4600,2600 L-2600,2600 Z{holes}" fill="{GOLD["wall"]}" fill-rule="evenodd"/>'
    for px in range(-1100, 3000, 170):                        # tall raised panels between the openings
        if any(wx - 150 < px < wx + ww + 10 for wx, _, ww, _ in wins):
            continue
        wall += _r(px + 14, 80, 142, 380, GOLD["panel"], rx=4, sw=2.4) + _r(px + 14, 490, 142, 470, GOLD["panel"], rx=4, sw=2.4)
    wall += f'<rect x="-2600" y="40" width="7200" height="22" fill="{GOLD["trim"]}"/><rect x="-2600" y="960" width="7200" height="30" fill="{GOLD["trim"]}"/>'
    for wx, wy, ww, wh in wins:
        wall += f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" fill="none" stroke="{GOLD["trim"]}" stroke-width="22"/>'
        wall += f'<path d="M{wx + ww / 2},{wy} L{wx + ww / 2},{wy + wh} M{wx},{wy + 240} L{wx + ww},{wy + 240}" stroke="{GOLD["trim"]}" stroke-width="12"/>'
        wall += f'<path d="M{wx + 40},{wy + 20} L{wx + 90},{wy + 20} L{wx + 10},{wy + wh - 20} L{wx - 40},{wy + wh - 20} Z" fill="#FFFFFF" opacity=".06"/>'
    wall += C.shaft(1230, 140, 150, 900, angle=38, op=.22) + C.shaft(1330, 160, 110, 800, angle=38, op=.16)
    wall += C.motes(500, 300, 1000, 600, n=40, op=.55, spd=8, seed=seed)
    sx, sy, sw_, sh_ = SCREEN
    wall += (_r(sx - 20, sy - 20, sw_ + 40, sh_ + 40, "#15171C", rx=12, sw=4)
             + f'<rect x="{sx}" y="{sy}" width="{sw_}" height="{sh_}" fill="#F4EFE6"/>'
             + f'<circle cx="{sx + sw_ + 6}" cy="{sy + sh_ + 10}" r="3.5" fill="#7FD6C2" data-flick=\'[0.8,0.2,4]\'/>')
    fy = GROUND - 50
    floor = (f'<rect x="-2600" y="{fy}" width="7200" height="1600" fill="{GOLD["floor"]}"/>'
             + f'<path d="M-2600,{fy} L4600,{fy}" stroke="{INK}" stroke-width="4"/>'
             + "".join(f'<path d="M{-2600 + k * 200},{fy} L{-2600 + k * 200 - 280},2660" stroke="#54433A" stroke-width="3"/>' for k in range(38))
             + f'<ellipse cx="{MID}" cy="{GROUND + 30}" rx="560" ry="70" fill="#FFC266" opacity=".1"/>')

    def chair(x, back_left):
        bx = x - 92 if back_left else x + 56
        return (_r(bx, 690, 40, 300, "#3A2A22", rx=18, sw=3.5)
                + _r(bx + 6, 706, 28, 150, "#4A372C", rx=12, sw=2)
                + "".join(f'<circle cx="{bx + 20}" cy="{730 + k * 34}" r="3" fill="#2A1E18"/>' for k in range(4))
                + _r(x - 90 if back_left else x - 60, SEAT_Y, 150, 22, "#3A2A22", rx=8)
                + _r(x - 43 if back_left else x + 27, SEAT_Y + 22, 16, 44, "#5A5F6A", sw=2.4))
    chairs = f'<ellipse cx="{MID}" cy="{TABLE_Y - 70}" rx="420" ry="200" fill="url(#brPool)"/>' + chair(X["a"], True) + chair(X["b"], False)
    t0x, t1x = 560, 1360
    table = (_r(t0x, TABLE_Y - 8, t1x - t0x, 18, "#5B4636", rx=5, sw=4)
             + _r(t0x + 8, TABLE_Y + 10, t1x - t0x - 16, 240, GOLD["cloth"], sw=4)
             + "".join(f'<path d="M{t0x + 30 + k * 62},{TABLE_Y + 14} L{t0x + 22 + k * 62},{TABLE_Y + 246}" stroke="{GOLD["cloth2"]}" stroke-width="5"/>'
                       for k in range(13))
             + f'<path d="M{t0x + 8},{TABLE_Y + 30} L{t1x - 8},{TABLE_Y + 30}" stroke="{MUSTARD}" stroke-width="4" opacity=".8"/>')
    for side, co in (("a", ACQUIRER), ("b", TARGET)):
        wx, wy = _write_point(side)
        table += (_r(wx - 52, TABLE_Y - 14, 104, 7, "#6E1E1E", rx=2, sw=2.4)                    # leather folio, open
                  + f'<path d="M{wx - 46},{TABLE_Y - 15} L{wx + 46},{TABLE_Y - 15}" stroke="#F7F5F2" stroke-width="3"/>')
        nx = X[side] - DIR[side] * 34                                                           # clear of the writing hand
        fs = nameplate_size(co)
        table += (f'<path d="M{nx - 71},{TABLE_Y - 8} L{nx - 64},{TABLE_Y - 46} L{nx + 64},{TABLE_Y - 46} L{nx + 71},{TABLE_Y - 8} Z" '
                  f'fill="#F7F5F2" stroke="{INK}" stroke-width="2.6"/>'
                  f'<g transform="translate({nx - 46},{TABLE_Y - 27})">{mark_svg(co, .18)}</g>'
                  f'<text x="{nx + 14}" y="{TABLE_Y - 20}" text-anchor="middle" {FONT} font-size="{fs:.1f}" letter-spacing="1" fill="{INK}">{co.name}</text>')
    table += (_r(MID - 34, TABLE_Y - 16, 68, 10, "#D9D2C6", rx=3, sw=2.4)                       # pen stand, holders empty
              + f'<path d="M{MID - 16},{TABLE_Y - 16} L{MID - 24},{TABLE_Y - 40} M{MID + 16},{TABLE_Y - 16} L{MID + 24},{TABLE_Y - 40}" '
                f'stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
    for gx in (690, 1230):
        table += (f'<path d="M{gx - 13},{TABLE_Y - 58} L{gx + 13},{TABLE_Y - 58} L{gx + 10},{TABLE_Y - 8} L{gx - 10},{TABLE_Y - 8} Z" '
                  f'fill="#DDEFF2" fill-opacity=".6" stroke="{INK}" stroke-width="2.4"/>'
                  f'<path d="M{gx - 11},{TABLE_Y - 34} L{gx + 11},{TABLE_Y - 34} L{gx + 9},{TABLE_Y - 10} L{gx - 9},{TABLE_Y - 10} Z" fill="#9EC3F0" opacity=".55"/>')
    layers = dict(sky=(SKY_Z, sky), wall=(WALL_Z, wall), floor=(FLOOR_Z, floor), chairs=(CHAIR_Z, chairs), table=(TABLE_Z, table))
    anchors = dict(x=dict(X), mid=MID, ground=GROUND, table_y=TABLE_Y, screen=SCREEN, write=dict(a=_write_point("a"), b=_write_point("b")),
                   shake=(MID, SHAKE_Y), toy=TOY, actor_z=ACTOR_Z)
    return layers, anchors


def screen(t_flip=None, a=ACQUIRER, b=TARGET, top="SIGNING CEREMONY", banner="AGREEMENT SIGNED"):
    """The wall screen's picture, an extra (z, svg) for stack(): the two lockups either side of a cross under a small
    heading. At t_flip (shot s) the logos slide in, the cross turns into a plus and a red AGREEMENT SIGNED banner
    pops up from the bottom edge. t_flip=None: the logos only; t_flip < 0: already flipped."""
    sx, sy, sw_, sh_ = SCREEN
    cx, cy = sx + sw_ / 2, sy + sh_ / 2 - 6
    f = t_flip if t_flip is not None else 1e6         # keys start at the flip; before the first key cine holds it
    lift = -16                                        # the logos rise to make room for the banner
    la = f'<g {C.kv(translate=[[f, 0, 0], [f + .5, 10, lift, "inout"]])}><g transform="translate({cx - 130},{cy}) scale(.9)">{lockup(a)}</g></g>'
    lb = f'<g {C.kv(translate=[[f, 0, 0], [f + .5, -10, lift, "inout"]])}><g transform="translate({cx + 130},{cy}) scale(.9)">{lockup(b)}</g></g>'
    cross = (f'<g transform="translate({cx},{cy - 22})"><g {C.kv(translate=[[f, 0, 0, 0], [f + .5, 0, lift, 45, "inout"]])}>'
             f'<path d="M-14,-14 L14,14 M14,-14 L-14,14" stroke="{INK}" stroke-width="6" stroke-linecap="round"/></g></g>')
    head = f'<text x="{cx}" y="{sy + 34}" text-anchor="middle" {FONT} font-size="18" letter-spacing="5" fill="#6B6F78">{_html.escape(top)}</text>'
    bw = 330
    ban = (f'<g transform="translate({cx},{sy + sh_ - 34})">'
           f'<g {C.kv(translate=[[f + .35, 0, 70, 0, .6], [f + .75, 0, 0, -2, 1.06, "out"], [f + .95, 0, 0, -2, 1.0, "inout"]], opacity=[[f + .35, 0], [f + .45, 1, "lin"]])}><rect x="{-bw / 2}" y="-24" width="{bw}" height="44" rx="6" fill="{RED}" stroke="{INK}" stroke-width="3"/>'
           f'<text x="0" y="8" text-anchor="middle" {FONT} font-size="24" letter-spacing="3" fill="#FFFFFF">{_html.escape(banner)}</text></g></g>')
    clip = f'<defs><clipPath id="brScr"><rect x="{sx}" y="{sy}" width="{sw_}" height="{sh_}"/></clipPath></defs>'
    return (WALL_Z + .001, clip + f'<g clip-path="url(#brScr)">{head}{la}{lb}{cross}{ban if t_flip is not None else ""}</g>')


MAX_FLASH, FLASH_GAP = .45, 1 / 3


def flashes(times, peak=MAX_FLASH):
    """Press camera flashes (extra item for stack(), near the lens): a warm-white wash with a hot spot off one side,
    up in 0.04 s and gone in 0.2 s. Refuses flashes closer than 1/3 s or brighter than 45% (photosensitivity: no more
    than three a second)."""
    ts = sorted(times)
    for p, q in zip(ts, ts[1:]):
        if q - p < FLASH_GAP - 1e-9:
            raise ValueError(f"flashes {p} and {q} are closer than {FLASH_GAP:.2f} s")
    if peak > MAX_FLASH:
        raise ValueError("flash too bright")
    out = '<defs><radialGradient id="brFlash"><stop offset="0" stop-color="#FFFFFF" stop-opacity="1"/><stop offset="1" stop-color="#FFF6E8" stop-opacity="0"/></radialGradient></defs>'
    for k, t in enumerate(ts):
        keys = [[0, 0], [round(max(0, t - .01), 3), 0], [round(t + .04, 3), peak, "lin"], [round(t + .24, 3), 0, "out"]]
        hx = 520 if k % 2 == 0 else 1400
        out += (f'<g {C.kv(opacity=keys)}><rect x="-2600" y="-1600" width="7200" height="4200" fill="#FFF8EE" opacity=".55"/>'
                f'<ellipse cx="{hx}" cy="700" rx="700" ry="900" fill="url(#brFlash)"/></g>')
    return (FLASH_Z, out)


TOY = (MID - 56, TABLE_Y - 144, 112, 136)  # the deal toy rises in front of the pen stand, centre of the table


def deal_toy(t_in=None, a=ACQUIRER, b=TARGET, line="MERGER", year="2026"):
    """The deal toy: a lucite block on a dark plinth, the two marks etched inside, the names, a line and a year, a
    glint sweeping across. t_in (shot s): it rises onto the table (0.5 s, sound "clink" at t_in + .45); None: there
    from the start."""
    x, y, w, h = TOY
    cx = x + w / 2
    f = -10 if t_in is None else t_in
    glint = (f'<g clip-path="url(#brToy)"><g data-drift="[90, 0, 320]"><path d="M{cx - 30},{y - 10} L{cx - 6},{y - 10} L{cx - 46},{y + h + 10} '
             f'L{cx - 70},{y + h + 10} Z" fill="#FFFFFF" opacity=".55"/></g></g>')
    body = (f'<defs><clipPath id="brToy"><rect x="{x}" y="{y}" width="{w}" height="{h - 16}" rx="6"/></clipPath></defs>'
            + _r(x - 6, y + h - 16, w + 12, 16, "#1E222B", rx=3, sw=2.6)
            + f'<rect x="{x}" y="{y}" width="{w}" height="{h - 16}" rx="6" fill="#E4F3F5" fill-opacity=".86" stroke="{INK}" stroke-width="2.8"/>'
            + f'<rect x="{x + 6}" y="{y + 6}" width="{w - 12}" height="{h - 28}" rx="4" fill="none" stroke="#FFFFFF" stroke-width="2" opacity=".7"/>'
            + f'<g transform="translate({cx - 25},{y + 32})" opacity=".9">{mark_svg(a, .34)}</g>'
            + f'<g transform="translate({cx + 25},{y + 34})" opacity=".9">{mark_svg(b, .34)}</g>'
            + f'<text x="{cx}" y="{y + 72}" text-anchor="middle" {FONT} font-size="12" letter-spacing="1" fill="#2E3D4C">{a.name}</text>'
            + f'<text x="{cx}" y="{y + 87}" text-anchor="middle" {FONT} font-size="12" letter-spacing="1" fill="#2E3D4C">{b.name}</text>'
            + f'<text x="{cx}" y="{y + 108}" text-anchor="middle" {FONT} font-size="10" letter-spacing="2" fill="#5A6A7A">{line} {year}</text>'
            + glint)
    keys = [[f, 0, 60], [f + .5, 0, 0, "out"]]
    return (TABLE_Z + .001, f'<g {C.kv(translate=keys, opacity=[[f, 0], [f + .12, 1, "lin"]])}>{body}</g>')


def toy_events(t_in, gain=.25):
    return [("clink", round(t_in + .45, 3), gain, .3)]


# ------------------------------------------------------------------------------------------------ the signature page

PAGE_Z, DESK_Z = .5, .45
PAPER = (580, -60, 760, 980)               # the signature page (x, y, w, h on the page layer)
INK_BLUE = "#1F3A7A"
WITNESS = ("IN WITNESS WHEREOF, the parties have caused this Agreement to be executed by their duly authorised "
           "officers as of the date first written above.")


class SignPen(WB.Pen):
    """A Pen (build/scene_pack/whiteboard_diagrams.py: records strokes, the tip follows the ink) held as a fountain
    pen: lacquered barrel, gold clip and nib. Rests off the page, lower right."""

    def __init__(self, uid="sg"):
        super().__init__(uid, rest=(PAPER[0] + PAPER[2] + 500, PAPER[1] + PAPER[3] + 700))

    def hand_svg(self, look="modern_navy", scale=1.0, rest=None):
        L = C.LOOKS.get(look, C.LOOKS["modern_navy"])
        skin, coat, cuff = L["skin"], L["coat"], L.get("cuff", "#F7F5F2")
        body = (f'<path d="M-3,-14 L0,0 L3,-14 Z" fill="{MUSTARD}" stroke="{INK}" stroke-width="1.6"/>'
                f'<rect x="-8" y="-42" width="16" height="28" rx="4" fill="#C9A14A" stroke="{INK}" stroke-width="2.2"/>'
                f'<rect x="-10" y="-150" width="20" height="110" rx="8" fill="#14161C" stroke="{INK}" stroke-width="2.4"/>'
                f'<rect x="7" y="-140" width="4" height="48" rx="2" fill="#C9A14A"/>'
                f'<path d="M-4,-140 L-4,-60" stroke="#FFFFFF" stroke-width="3" opacity=".25"/>')
        handp = (f'<path d="M-30,-120 C-44,-96 -38,-58 -14,-46 C2,-38 26,-44 34,-62 C42,-82 40,-112 30,-126 Z" fill="{skin}" '
                 f'stroke="{INK}" stroke-width="3.2"/>'
                 f'<path d="M-24,-60 C-30,-50 -22,-40 -10,-42" fill="none" stroke="{INK}" stroke-width="2.4"/>'
                 f'<ellipse cx="-24" cy="-84" rx="11" ry="24" transform="rotate(14,-24,-84)" fill="{skin}" stroke="{INK}" stroke-width="2.8"/>')
        sleeve = (f'<rect x="-38" y="-170" width="78" height="40" rx="6" fill="{cuff}" stroke="{INK}" stroke-width="3"/>'
                  f'<rect x="-6" y="-168" width="10" height="10" rx="2" fill="{MUSTARD}" stroke="{INK}" stroke-width="1.6"/>'
                  f'<rect x="-46" y="-1700" width="94" height="1540" rx="10" fill="{coat}" stroke="{INK}" stroke-width="3.5"/>')
        inner = f'<g transform="rotate(140) scale({scale})">{sleeve}{handp}{body}</g>'
        return f'<g {C.kv(translate=self.keys(rest))}>{inner}</g>'

    def events(self, gain=.3, pan=0.0):
        """A "quill" scratch per stroke (sfx), instead of the marker's squeak."""
        return [("quill", round(m["t0"], 3), gain, pan, dict(sec=round(max(.2, m["t1"] - m["t0"]), 3)))
                for m in sorted(self.moves, key=lambda m: m["t0"])]


def signature_strokes(x, y, w, h, seed=0):
    """A signature as polylines (world units): a tall first loop, a run of smaller cursive loops that rise a touch
    (a prolate trochoid: the pen moves right while circling, which makes loops), then an underline flourish. The
    letters are invented shapes, not anyone's name."""
    rng = random.Random(seed)
    k = 5 + seed % 3
    r = .55 * w / k
    amps = [h * .6] + [h * rng.uniform(.12, .42) for _ in range(k)]           # a tall capital, then mixed letters
    rads = [r * 1.2] + [r * rng.uniform(.55, 1.1) for _ in range(k)]
    pts, N = [], 30 * k
    for i in range(N + 1):
        u = i / N
        ph = 2 * math.pi * k * u
        j = min(int(u * k), k - 1)
        q = u * k - j
        a = amps[j] + (amps[j + 1] - amps[j]) * q
        rr = rads[j] + (rads[j + 1] - rads[j]) * q
        pts.append((x + w * u - rr * math.sin(ph), y - a * (1 - math.cos(ph)) * .9 - h * .12 * u + h * .1))
    flourish = [(x - .02 * w + w * 1.06 * v, y + h * .28 - h * .2 * math.sin(math.pi * v) * (1 - v) - h * .06 * v) for v in (i / 24 for i in range(25))]
    return [pts, flourish]


def _wrap(text, size, maxw, family="Serif"):
    lines, cur = [], ""
    for word in text.split():
        nxt = (cur + " " + word).strip()
        if WB.textw(nxt, size, family) <= maxw or not cur:
            cur = nxt
        else:
            lines.append(cur)
            cur = word
    return lines + ([cur] if cur else [])


def page(pen, t_a=.4, t_b=2.2, sign_d=1.4, t_stamp=None, a=ACQUIRER, b=TARGET, seed=3):
    """The signature page on a walnut desk, signed. Returns dict(layers, events, info, rects): layers for stack()
    (desk z .45, page z .5), events (a "quill" per stroke, "stamp" when the stamp lands), info (block positions,
    the signature lines), rects ("a", "b": each signature block, for page_cam or a detail camera). Each block's
    signature is inked by pen between t_a (t_b) and + sign_d; t_stamp: the red EXECUTED stamp lands."""
    px, py, pw, ph = PAPER
    m = 70
    desk = ('<rect x="-2600" y="-1600" width="7200" height="4200" fill="#4A3426"/>'
            + "".join(f'<path d="M-2600,{-1500 + k * 46 + (k * 37) % 19} C-800,{-1480 + k * 46} 900,{-1530 + k * 46} 4600,{-1490 + k * 46}" '
                      f'stroke="#3E2B1F" stroke-width="{2 + k % 3}" fill="none" opacity=".8"/>' for k in range(90))
            + _r(px - 60, py + 120, pw + 120, ph - 40, "#6E1E1E", rx=10, sw=4)                       # the folio under the page
            + f'<rect x="{px - 44}" y="{py + 136}" width="{pw + 88}" height="{ph - 72}" rx="6" fill="none" stroke="#C9A14A" stroke-width="3" stroke-dasharray="10 8"/>')
    paper = (f'<rect x="{px + 14}" y="{py + 16}" width="{pw}" height="{ph}" fill="#000" opacity=".3"/>'
             f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#FBF8F1" stroke="{INK}" stroke-width="3"/>')
    yy = py + 90
    for line in _wrap(WITNESS, 26, pw - 2 * m):
        paper += f'<text x="{px + m}" y="{yy}" font-family="\'Serif\',serif" font-weight="400" font-size="26" fill="#2A2522">{_html.escape(line)}</text>'
        yy += 38
    rects, info, svg_ink, events = {}, {}, "", []
    for key, co, y0, t0 in (("a", a, py + 300, t_a), ("b", b, py + 610, t_b)):
        x0 = px + m
        paper += f'<text x="{x0}" y="{y0}" {FONT} font-size="28" letter-spacing="1.5" fill="{INK}">{_html.escape(co.legal)}</text>'
        ly = y0 + 120
        paper += (f'<text x="{x0}" y="{ly}" font-family="\'Serif\',serif" font-size="26" fill="#2A2522">By:</text>'
                  f'<path d="M{x0 + 50},{ly + 4} L{px + pw - m},{ly + 4}" stroke="#2A2522" stroke-width="2"/>'
                  f'<text x="{x0 + 50}" y="{ly + 44}" font-family="\'Serif\',serif" font-size="24" fill="#2A2522">Title: Chief Executive Officer</text>')
        sx0, sw_ = x0 + 90, pw - 2 * m - 150
        strokes = signature_strokes(sx0, ly - 10, sw_, 92, seed=seed + (0 if key == "a" else 4))
        L0, L1 = WB._len(strokes[0]), WB._len(strokes[1])
        t_mid = t0 + sign_d * L0 / (L0 + L1) - .06
        svg_ink += pen.stroke(strokes[0], t0, t_mid, INK_BLUE, width=4.2)
        svg_ink += pen.stroke(strokes[1], t_mid + .12, t0 + sign_d, INK_BLUE, width=3.6)
        rects[key] = (x0 - 10, y0 - 40, pw - 2 * m + 20, 220)
        info[key] = dict(company=co.legal, line_y=ly + 4, strokes=strokes, t=(t0, t0 + sign_d))
    paper += (f'<text x="{px + pw / 2}" y="{py + ph - 70}" text-anchor="middle" font-family="\'Serif\',serif" font-size="22" '
              f'font-style="italic" fill="#5A5550">[Signature Page to Merger Agreement]</text>'
              f'<text x="{px + pw - 24}" y="{py + ph - 22}" text-anchor="end" {FONT} font-size="16" fill="#8E96A3">Illustrative. Invented companies.</text>')
    if t_stamp is not None:
        cx, cy = px + pw - 190, py + ph - 175
        paper += (f'<g transform="translate({cx},{cy}) rotate(-9)"><g {C.kv(translate=[[0, 0, 0, 0, 1.5], [t_stamp - .12, 0, 0, 0, 1.5], [t_stamp, 0, 0, 0, 1, "in"]], opacity=[[0, 0], [t_stamp - .12, 0], [t_stamp - .08, .85, "lin"]])}>'
                  f'<rect x="-130" y="-38" width="260" height="76" rx="6" fill="none" stroke="#C8372D" stroke-width="6"/>'
                  f'<rect x="-120" y="-28" width="240" height="56" rx="3" fill="none" stroke="#C8372D" stroke-width="2"/>'
                  f'<text x="0" y="14" text-anchor="middle" {FONT} font-size="38" letter-spacing="6" fill="#C8372D">EXECUTED</text></g></g>')
        events.append(("stamp", round(t_stamp, 3), .45, .2))
        rects["stamp"] = (cx - 150, cy - 70, 300, 140)
    events = pen.events() + events
    layers = dict(desk=(DESK_Z, desk), page=(PAGE_Z, paper + svg_ink))
    return dict(layers=layers, events=events, info=info, rects=rects)


def page_cam(d, t_a=.4, t_b=2.2, sign_d=1.4, z=PAGE_Z):
    """The insert's camera: the whole page, a push to block a as it is signed, a move down to block b for its
    signature, then ease back out a little. Frames worked with whiteboard_diagrams.frame (Instagram's safe area)."""
    px, py, pw, ph = PAPER
    full = WB.frame(PAPER, z, .97)
    ra = (px + 40, py + 240, pw - 80, 300)
    rb = (px + 40, py + 550, pw - 80, 300)
    A, B = WB.frame(ra, z, .9), WB.frame(rb, z, .9)
    keys = [[0, *full], [max(.01, t_a - .2), *full], [t_a + .4, *A, "inout"], [max(t_a + .5, t_b - .3), *A], [t_b + .2, *B, "inout"]]
    end = max(t_b + sign_d + .3, keys[-1][0] + .1)
    if end < d:
        keys.append([round(end, 3), *B])
        keys.append([d, *WB.frame(PAPER, z, .99), "inout"])
    return keys


# ------------------------------------------------------------------------------------------------ stacking and cameras

_SHOT_N = [0]


def stack(layers, actors=(), extra=None, pen=None):
    """The shot's layer list in depth order: signers on the actor layer (z .8) between chairs and table, advisers
    on ADVISER_Z just behind the chairs, extra (z, svg) items by depth (screen(), flashes(), deal_toy()), the pen's
    hand on the page layer. Clip and pen ids are made unique per call, so a set works in every shot."""
    _SHOT_N[0] += 1
    tag = f"br{_SHOT_N[0]}"
    layers = dict(layers)
    if pen is not None:
        z, base = layers["page"]
        layers["page"] = (z, base + pen.hand_svg())
    items = [(z, svg) for z, svg in layers.values()]
    by_z = {}
    for a in actors:
        by_z.setdefault(a.get("z", ACTOR_Z), []).append(a["svg"])
    items += [(z, "".join(svgs)) for z, svgs in by_z.items()]
    items += list(extra or [])
    out = []
    for z, svg in sorted(items, key=lambda zs: zs[0]):
        svg = unique_clips(svg, tag).replace("wbid-", f"wbid-{tag}-")
        out.append(lay(z, svg))
    return out


def screen_xy(x, y, z, camk, w=1080, h=1920):
    """Where world (x, y) on layer z lands on screen for camera [cx, cy, zoom] (cine's layout formula)."""
    return WB.to_screen(x, y, camk, z, w, h)


def cam(name, d, zoom=None):
    """Camera keys (shot seconds) for the set's framings, each with a slow move so no shot is static."""
    z = ACTOR_Z
    if name == "two":
        zz = zoom or 1.2
        return [[0, cam_x(MID, z), cam_y(800, z), zz], [d, cam_x(MID, z), cam_y(805, z), round(zz * 1.08, 3), "inout"]]
    if name in ("a", "b"):
        zz = zoom or 1.55
        x = X[name] + DIR[name] * 50
        return [[0, cam_x(x, z), cam_y(850, z), zz], [d, cam_x(x, z), cam_y(845, z), round(zz * 1.07, 3), "inout"]]
    if name == "wide":
        zz = zoom or .8
        return [[0, cam_x(MID, z), cam_y(760, z), zz], [d, cam_x(MID, z), cam_y(765, z), round(zz * 1.06, 3), "inout"]]
    if name == "shake":
        zz = zoom or 1.3
        return [[0, cam_x(MID, z), cam_y(760, z), zz], [d, cam_x(MID, z), cam_y(765, z), round(zz * 1.08, 3), "inout"]]
    if name == "screen":
        x, y, w, h = SCREEN
        a = WB.frame((x - 30, y - 30, w + 60, h + 60), WALL_Z, 1.0, area=(60, 300, 930, 1100))
        return [[0, *a], [d * .35, *a], [d, cam_x(MID, z), cam_y(760, z), 1.0, "inout"]]
    if name == "toy":
        x, y, w, h = TOY
        a = WB.frame((x - 190, y - 300, w + 380, h + 330), TABLE_Z, 1.0, area=(60, 260, 930, 1360))
        b = WB.frame((x - 150, y - 250, w + 300, h + 280), TABLE_Z, 1.0, area=(60, 260, 930, 1360))
        return [[0, *a], [d, *b, "inout"]]
    raise ValueError(name)


# ------------------------------------------------------------------------------------------------ demo and preview

DEMO_DURS = [3.0, 3.4, 5.4, 4.4, 2.2]


def demo_shots():
    """Five shots: the screen, tilt down to the table; both sign (two-shot); the insert of the page being signed and
    stamped; the wide shot (they stand, step in and shake hands, advisers clap, the screen flips, cameras flash); the
    deal toy rising onto the table. Used by the preview and the test."""
    layers, _ = room()
    a0 = signer("d0a", "a", [[0, seated_pose("listen", "a")], [1.6, seated_pose("listen", "a", head=-6)]])
    b0 = signer("d0b", "b", [[0, seated_pose("listen", "b")], [1.9, seated_pose("proud", "b")]])
    s0 = shot(DEMO_DURS[0], stack(layers, [a0, b0], extra=[screen()]), [a0, b0], cam("screen", DEMO_DURS[0]), shake=.1)
    a1 = signer("d1a", "a", sign_keys(.3, 2.0, "a"))
    b1 = signer("d1b", "b", [[0, seated_pose("listen", "b")], *sign_keys(1.0, 2.7, "b", seed=1)])
    s1 = shot(DEMO_DURS[1], stack(layers, [a1, b1], extra=[screen()]), [a1, b1], cam("two", DEMO_DURS[1]), shake=.12)
    pen = SignPen("dsg")
    pg = page(pen, t_a=.5, t_b=2.5, t_stamp=4.4)
    s2 = shot(DEMO_DURS[2], stack(pg["layers"], pen=pen), [], page_cam(DEMO_DURS[2], .5, 2.5), shake=.08)
    t_go = .2
    _, t_pump, t_end, _ = shake_times(t_go)
    a3 = signer("d3a", "a", shake_keys(t_go, "a"), pos=shake_pos(t_go, "a"), pen=False)
    b3 = signer("d3b", "b", shake_keys(t_go, "b"), pos=shake_pos(t_go, "b"), pen=False)
    va = adviser("d3va", "a", clap_keys(t_pump, t_end + .6, "a"))
    vb = adviser("d3vb", "b", clap_keys(t_pump + .1, t_end + .6, "b"))
    fx = [screen(t_flip=t_pump - .2), flashes([t_pump + .1, t_pump + .6, t_pump + 1.15])]
    s3 = shot(DEMO_DURS[3], stack(layers, [va, vb, a3, b3], extra=fx), [va, vb, a3, b3], cam("wide", DEMO_DURS[3]), shake=.12)
    s4 = shot(DEMO_DURS[4], stack(layers, [], extra=[screen(t_flip=-1), deal_toy(.3)]), [], cam("toy", DEMO_DURS[4]), shake=.08)
    return [s0, s1, s2, s3, s4]


def demo_starts():
    return [round(sum(DEMO_DURS[:k]), 3) for k in range(len(DEMO_DURS))]


def preview_times():
    """Both signing, the page being signed (block b), the handshake under the flash, the deal toy."""
    st = demo_starts()
    _, t_pump, _, _ = shake_times(.2)
    return [st[1] + 1.5, st[2] + 3.3, st[3] + t_pump + .5, st[4] + 1.6]


def preview(out=HERE / "previews" / "boardroom_signing.png", work=None):
    """Render four stills of the demo and tile them 2 x 2 into one 1080 x 1920 preview PNG (under 1 MB)."""
    from PIL import Image
    work = pathlib.Path(work or HERE / "work")
    work.mkdir(parents=True, exist_ok=True)
    html, total = C.film_html(demo_shots(), 1080, 1920, mark=False)
    pngs = C.stills(html, preview_times(), work, "brs", 1080, 1920)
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
