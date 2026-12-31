"""3D pieces for the carousels: real objects, lit and rendered in Blender (bpy, from PyPI). One slide = one still.

World: X right, Y away from the camera, Z up, floor at z = 0. The camera frames about 7.4 units across; titles own the top third
of the slide, so build inside x -3.1..3.1 and z 0..5. Text on an object is real raised type in Source Serif 4."""
import math
import pathlib

import bpy
from mathutils import Vector

import look as L

HERE = pathlib.Path(__file__).resolve().parent
FONTS = HERE.parent / "fonts"
CACHE = HERE.parent / "out" / "carousel3d-cache"
_fonts, _mats = {}, {}


def lin(hexcol):
    v = [int(hexcol[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in v) + (1.0,)


def font(name="serif700"):
    if name not in _fonts:
        CACHE.mkdir(parents=True, exist_ok=True)
        ttf = CACHE / f"{name}.ttf"
        if not ttf.exists():
            from fontTools.ttLib import TTFont
            f = TTFont(FONTS / f"{name}.woff2")
            f.flavor = None
            f.save(ttf)
        _fonts[name] = bpy.data.fonts.load(str(ttf))
    return _fonts[name]


def mat(name, glow=0.0, rough=None, metal=None):
    key = (name, glow, rough, metal)
    if key not in _mats:
        m = bpy.data.materials.new(str(key))
        m.use_nodes = True
        b = m.node_tree.nodes["Principled BSDF"].inputs
        c = lin(L.COL[name])
        gold = name == "gold"
        b["Base Color"].default_value = c
        b["Metallic"].default_value = metal if metal is not None else (.5 if gold else 0)
        b["Roughness"].default_value = rough if rough is not None else (.27 if gold else .38)
        b["Coat Weight"].default_value = 0 if gold else .35
        b["Coat Roughness"].default_value = .15
        if gold and not glow:
            glow = .17
        if glow:
            b["Emission Color"].default_value = c
            b["Emission Strength"].default_value = glow
        _mats[key] = m
    return _mats[key]


def _finish(o, material, bevel=.09, smooth=True):
    if bevel:
        m = o.modifiers.new("bevel", "BEVEL")
        m.width, m.segments, m.limit_method = bevel, 5, "ANGLE"
    o.data.materials.append(material)
    if smooth and hasattr(o.data, "polygons"):
        o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
        m = o.modifiers.new("wn", "WEIGHTED_NORMAL")
        m.keep_sharp = True
    return o


def box(w, d, h, at=(0, 0, 0), col="mint", rot=0, bevel=.09, tilt=0, **kw):
    """A rounded block; `at` is the middle of its underside."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=(at[0], at[1], at[2] + h / 2))
    o = bpy.context.object
    o.scale = (w, d, h)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.rotation_euler = (math.radians(tilt), 0, math.radians(rot))
    return _finish(o, mat(col, **kw) if isinstance(col, str) else col, min(bevel, .45 * min(w, d, h)))


def text(s, at, size=.5, col="white", rot=0, tilt=0, width=None, depth=.035, glow=.55, align="CENTER", face="serif700"):
    """Raised type standing upright, facing the camera; `at` is its middle. `width` shrinks it to fit."""
    bpy.ops.object.text_add(location=at)
    o = bpy.context.object
    o.data.body, o.data.font = s, font(face)
    o.data.size, o.data.extrude, o.data.bevel_depth = size, depth if col != "ink" else min(depth, .014), .002
    o.data.align_x, o.data.align_y = align, "CENTER"
    o.data.space_line = .92
    bpy.context.view_layer.update()
    if width and o.dimensions.x > width:
        o.data.size *= width / o.dimensions.x
    o.rotation_euler = (math.radians(90 + tilt), 0, math.radians(rot))
    o.data.materials.append(mat(col, glow=glow if col != "ink" else 0, rough=.5, metal=0))
    return o


def face(o_at, d, rot, dx, z, gap=.012):
    """A point on the front face of a block at o_at with depth d turned by rot."""
    a = math.radians(rot)
    y = -d / 2 - gap
    return (o_at[0] + dx * math.cos(a) - y * math.sin(a), o_at[1] + dx * math.sin(a) + y * math.cos(a), z)


def block(w, h, at=(0, 0, 0), col="mint", label=None, value=None, d=1.5, rot=0, ink=None, size=.46, **kw):
    """A block with its name and its number standing on the front face."""
    o = box(w, d, h, at, col, rot, **kw)
    ink = ink or ("white" if col in ("slate", "ink", "coral") else "ink")
    mid = at[2] + h / 2
    if label and value:
        room = min(1.0, h / 1.05)
        text(label, face(at, d, rot, 0, mid + .27 * room), size * .72 * room, ink, rot, width=w * .86)
        text(value, face(at, d, rot, 0, mid - .2 * room), size * 1.22 * room, ink, rot, width=w * .86)
    elif label or value:
        text(label or value, face(at, d, rot, 0, mid), min(size, h * .62), ink, rot, width=w * .86)
    return o


def ghost(w, h, at, d=1.5, rot=0, col="gold", r=.028):
    """A wire outline: the space something should fill."""
    a = math.radians(rot)

    def P(x, y, z):
        return Vector((at[0] + x * math.cos(a) - y * math.sin(a), at[1] + x * math.sin(a) + y * math.cos(a), at[2] + z))
    X, Y = (-w / 2, w / 2), (-d / 2, d / 2)
    E = [(P(X[0], y, z), P(X[1], y, z)) for y in Y for z in (0, h)] + [(P(x, Y[0], z), P(x, Y[1], z)) for x in X for z in (0, h)] \
        + [(P(x, y, 0), P(x, y, h)) for x in X for y in Y]
    for p, q in E:
        rod(p, q, r, col, glow=.8)


def rod(p, q, r=.04, col="white", glow=0.0):
    p, q = Vector(p), Vector(q)
    v = q - p
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=v.length, location=(p + q) / 2, vertices=20)
    o = bpy.context.object
    o.rotation_mode, o.rotation_quaternion = "QUATERNION", v.to_track_quat("Z", "Y")
    return _finish(o, mat(col, glow=glow), 0)


def arrow(p, q, r=.07, col="gold", glow=.25):
    p, q = Vector(p), Vector(q)
    v = (q - p).normalized()
    rod(p, q - v * r * 4, r, col, glow)
    bpy.ops.mesh.primitive_cone_add(radius1=r * 2.8, depth=r * 5.5, location=q - v * r * 2.7, vertices=40)
    o = bpy.context.object
    o.rotation_mode, o.rotation_quaternion = "QUATERNION", v.to_track_quat("Z", "Y")
    _finish(o, mat(col, glow=glow), .015)


def coin(at, r=.42, t=.11, col="gold", rot=0, stand=False, mark=None):
    """A coin lying flat (at = middle of the underside) or standing to face the camera (at = its middle)."""
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=t, vertices=72, location=(at[0], at[1], at[2] + (0 if stand else t / 2)))
    o = bpy.context.object
    o.rotation_euler = (math.radians(90) if stand else 0, 0, math.radians(rot))
    _finish(o, mat(col), .022)
    if stand:
        bpy.ops.mesh.primitive_torus_add(major_radius=r * .82, minor_radius=r * .028, major_segments=72, location=face(at, t, rot, 0, at[2], 0))
        k = bpy.context.object
        k.rotation_euler = o.rotation_euler
        _finish(k, mat(col), 0)
        if mark:
            text(mark, face(at, t, rot, 0, at[2], .01), r * 1.15, "ink", rot, depth=.02)


def coins(at, n, r=.42, t=.11, col="gold", seed=3):
    for i in range(n):
        j = math.sin(seed * 12.9 + i * 78.2) * .035
        coin((at[0] + j, at[1] - j * .7, at[2] + i * t * 1.04), r, t, col)


def ring(at, r=1.25, frac=1.0, col="gold", back="slate", tube=.11, rot=0, glow=.5):
    """An upright dial: a dark ring with a lit arc of `frac`, clockwise from the top."""
    a = math.radians(rot)
    for f, c, t, g in ((1.0, back, tube, 0), (frac, col, tube * 1.25, glow)):
        cu = bpy.data.curves.new("arc", "CURVE")
        cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = "3D", t, 8, True
        s = cu.splines.new("POLY")
        n = max(3, int(120 * f))
        s.points.add(n - 1)
        for i in range(n):
            th = math.pi / 2 - 2 * math.pi * f * i / (n - 1)
            x, z = r * math.cos(th), r * math.sin(th)
            s.points[i].co = (at[0] + x * math.cos(a), at[1] + x * math.sin(a) - (.02 if f < 1 else 0), at[2] + z, 1)
        o = bpy.data.objects.new("arc", cu)
        bpy.context.collection.objects.link(o)
        cu.materials.append(mat(c, glow=g))


def card(w, h, rows, at=(0, 0, 0), col="slate", rot=0, d=.22, size=.4, ink=None, tilt=0, align="CENTER", gap=1.3):
    """An upright slab carrying lines of type. rows: str or (str, colour) or (str, colour, size factor)."""
    box(w, d, h, at, col, rot, bevel=.08, tilt=tilt)
    rows = [(r, None, 1) if isinstance(r, str) else (tuple(r) + (1,))[:3] for r in rows]
    tot = sum(size * f * gap for _, _, f in rows)
    z = at[2] + h / 2 + tot / 2
    for s, c, f in rows:
        z -= size * f * gap / 2
        dx = 0 if align == "CENTER" else -w / 2 + .28
        text(s, face(at, d, rot, dx, z), size * f, c or ink or ("ink" if col in ("ivory", "mint", "gold", "blue") else "white"), rot,
             width=w - .5, align=align, tilt=tilt)
        z -= size * f * gap / 2


def picture(img, w, at=(0, 0, 0), rot=0, d=.34, pages=True, col="ink"):
    """A real printed thing: a book or a sheet whose front is the picture `img` (png or jpg)."""
    im = bpy.data.images.load(str(img), check_existing=True)
    h = w * im.size[1] / im.size[0]
    if pages:
        box(w * .97, d * .72, h * .975, (at[0], at[1], at[2] + h * .012), "ivory", rot, bevel=.01, rough=.8)
        for s in (-1, 1):
            p = face(at, 0, rot, 0, 0, s * d * .43)
            box(w, d * .14, h, (p[0], p[1], at[2]), col, rot, bevel=.02)
        front = d
    else:
        box(w, d, h, at, "ivory", rot, bevel=.02)
        front = d
    p = face(at, front, rot, 0, at[2] + h / 2, .006)
    bpy.ops.mesh.primitive_plane_add(size=1, location=p, rotation=(math.radians(90), 0, math.radians(rot)))
    o = bpy.context.object
    o.scale = (w * .992, h * .992, 1)
    m = bpy.data.materials.new("pic")
    m.use_nodes = True
    n, li = m.node_tree.nodes, m.node_tree.links
    t = n.new("ShaderNodeTexImage")
    t.image = im
    b = n["Principled BSDF"]
    li.new(t.outputs["Color"], b.inputs["Base Color"])
    li.new(t.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = .22
    b.inputs["Roughness"].default_value = .45
    o.data.materials.append(m)
    return h


def calendar(at, month, day, w=2.3, rot=0, col="coral", note=None):
    h = w * 1.02
    box(w, .5, h, at, "ivory", rot, bevel=.1)
    top = (at[0], at[1], at[2] + h * .72)
    box(w * 1.02, .56, h * .3, top, col, rot, bevel=.09)
    text(month, face(at, .56, rot, 0, at[2] + h * .87), w * .17, "white" if col == "coral" else "ink", rot, width=w * .85)
    text(str(day), face(at, .5, rot, 0, at[2] + h * (.38 if not note else .43)), w * .52, "ink", rot, width=w * .8)
    if note:
        text(note, face(at, .5, rot, 0, at[2] + h * .13), w * .115, "ink", rot, width=w * .86)
    for s in (-.28, .28):
        p = face(at, .5, rot, s * w, 0)
        rod((p[0], p[1] + .1, at[2] + h * .97), (p[0], p[1] + .1, at[2] + h * 1.1), .055, "gold")


def tower(at, w=1.3, floors=9, d=1.2, col="slate", rot=0, lit=.55, seed=1, sign=None):
    """An office tower of ours, never a real building."""
    fh = .36
    h = floors * fh + .3
    box(w, d, h, at, col, rot, bevel=.05)
    cols = max(3, int(w / .3))
    for i in range(floors):
        for c in range(cols):
            on = (math.sin(seed * 91.7 + i * 12.99 + c * 78.23) * 43758.5) % 1 < lit
            x = (c - (cols - 1) / 2) * (w * .86 / cols)
            p = face(at, d, rot, x, at[2] + .3 + i * fh, -.005)
            box(w * .55 / cols, .03, fh * .55, p, "gold" if on else "ink", rot, bevel=.006, glow=.6 if on else 0, **({"metal": 0} if on else {}))
    if sign:
        text(sign, (at[0], at[1] - d / 2, at[2] + h + .3), .42, "white", rot)
    return h


def sheet(at, w=2.0, rot=0, hot=None, name="YOUR NAME", tilt=0):
    """A one-page resume with grey lines; `hot` = index of the line that is lit."""
    h = w * 1.36
    box(w, .06, h, at, "ivory", rot, bevel=.02, rough=.7)
    text(name, face(at, .06, rot, 0, at[2] + h * .91, .01), w * .1, "ink", rot, depth=.008)
    for i in range(11):
        full = i % 4 != 0
        ww = w * (.8 if full else .42) * (1 - .12 * ((i * 7) % 3))
        z = at[2] + h * (.81 - i * .07)
        p = face(at, .06, rot, -w * .4 + ww / 2, z, .012)
        box(ww, .02, h * (.026 if full else .032), p, "gold" if i == hot else ("slate" if not full else "blue"), rot, bevel=.004,
            **({"glow": .6, "metal": 0} if i == hot else {}))
    return h


def laptop(at, rows, w=4.4, rot=0, size=.4, col="slate"):
    h = w * .62
    box(w, w * .62, .14, (at[0], at[1] - w * .3, at[2]), "slate", rot, bevel=.05)
    for i in range(4):
        for j in range(11):
            k = face((at[0], at[1] - w * .3), 0, rot, (j - 5) * w * .077, 0, w * (.14 - i * .062) - w * .03)
            box(w * .062, w * .046, .035, (k[0], k[1], at[2] + .135), "ink", rot, bevel=.01)
    card(w, h, rows, (at[0], at[1] + .05, at[2] + .1), "ink", rot, .12, size)


def door(at, w=2.2, h=4.0, open_deg=50, rot=0, col="blue"):
    """An open door with light behind it."""
    t = .22
    a = math.radians(rot)
    for s in (-1, 1):
        box(t, .5, h, (at[0] + s * (w / 2 + t / 2) * math.cos(a), at[1] + s * (w / 2 + t / 2) * math.sin(a), at[2]), "ivory", rot, bevel=.03)
    box(w + 2 * t, .5, t, (at[0], at[1], at[2] + h), "ivory", rot, bevel=.03)
    box(w, .04, h, (at[0], at[1] + .3, at[2]), "gold", rot, bevel=0, glow=.75, metal=0)
    hinge = Vector((at[0] - w / 2 * math.cos(a), at[1] - .2, at[2]))
    b = math.radians(rot - open_deg)
    c = hinge + Vector((math.cos(b), math.sin(b), 0)) * (w / 2)
    box(w * .98, .12, h * .985, tuple(c), col, rot - open_deg, bevel=.03)
    k = hinge + Vector((math.cos(b), math.sin(b), 0)) * (w * .87) + Vector((math.sin(b), -math.cos(b), 0)) * .16
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.11, location=(k.x, k.y, at[2] + h * .47))
    _finish(bpy.context.object, mat("gold"), 0)


# ------------------------------------------------------------------ stage
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _fonts.clear()
    _mats.clear()


def _area(at, target, size, power, col=(1, 1, 1), glossy=True):
    li = bpy.data.lights.new("area", "AREA")
    li.shape, li.size, li.energy, li.color = "DISK", size, power, col
    o = bpy.data.objects.new("area", li)
    o.location = at
    o.rotation_euler = (Vector(target) - Vector(at)).to_track_quat("-Z", "Y").to_euler()
    o.visible_camera = False
    o.visible_glossy = glossy
    bpy.context.collection.objects.link(o)


def stage(cam=None):
    """Ground, light and camera: the same on every slide. cam: dict(x, z, dist, look, across, drop)."""
    c = dict(x=4.2, z=6.4, dist=14, look=(0, 0, 1.9), across=7.4, drop=.12)
    c.update(cam or {})
    s = bpy.context.scene
    s.render.resolution_x, s.render.resolution_y = L.W, L.H
    w = bpy.data.worlds.new("w")
    s.world = w
    w.use_nodes = True
    n, li = w.node_tree.nodes, w.node_tree.links
    n.clear()
    out, mix, lp = n.new("ShaderNodeOutputWorld"), n.new("ShaderNodeMixShader"), n.new("ShaderNodeLightPath")
    see, amb = n.new("ShaderNodeBackground"), n.new("ShaderNodeBackground")
    tc, sep, ramp = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeSeparateXYZ"), n.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color, ramp.color_ramp.elements[1].color = lin(L.NAVY_END), lin(L.NAVY_TOP)
    amb.inputs["Color"].default_value, amb.inputs["Strength"].default_value = lin("#5B7FB0"), .5
    li.new(tc.outputs["Window"], sep.inputs[0])
    li.new(sep.outputs["Y"], ramp.inputs["Fac"])
    li.new(ramp.outputs["Color"], see.inputs["Color"])
    li.new(lp.outputs["Is Camera Ray"], mix.inputs[0])
    li.new(amb.outputs[0], mix.inputs[1])
    li.new(see.outputs[0], mix.inputs[2])
    li.new(mix.outputs[0], out.inputs[0])
    # floor: a dark mirror that dissolves into the ground colour
    bpy.ops.mesh.primitive_circle_add(vertices=96, radius=11, fill_type="NGON", location=(0, 0, 0))
    f = bpy.context.object
    f.name = "floor"
    m = bpy.data.materials.new("floor")
    m.use_nodes = True
    n, li = m.node_tree.nodes, m.node_tree.links
    b = n["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin("#0B1C30")
    b.inputs["Roughness"].default_value = .22
    tr, mx = n.new("ShaderNodeBsdfTransparent"), n.new("ShaderNodeMixShader")
    tc, ln, rp = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeVectorMath"), n.new("ShaderNodeMapRange")
    ln.operation = "LENGTH"
    rp.interpolation_type = "SMOOTHSTEP"
    rp.inputs["From Min"].default_value, rp.inputs["From Max"].default_value = 2.6, 8.0
    li.new(tc.outputs["Object"], ln.inputs[0])
    li.new(ln.outputs["Value"], rp.inputs["Value"])
    li.new(rp.outputs["Result"], mx.inputs[0])
    li.new(b.outputs[0], mx.inputs[1])
    li.new(tr.outputs[0], mx.inputs[2])
    li.new(mx.outputs[0], n["Material Output"].inputs[0])
    f.data.materials.append(m)
    _area((-6, -7, 9), (0, 0, 1.5), 5, 1150, (1, .97, .92))      # key, upper left
    _area((7, -5, 4), (0, 0, 2), 5, 260, (.75, .87, 1))          # fill
    _area((3.5, 6.5, 7), (0, 0, 2), 3.5, 900, (.55, .75, 1), False)     # cool rim, from behind
    _area((-6, 5, 3), (0, 0, 2), 3, 380, (.5, .9, .85), False)
    cd = bpy.data.cameras.new("cam")
    o = bpy.data.objects.new("cam", cd)
    bpy.context.collection.objects.link(o)
    o.location = (c["x"], -c["dist"], c["z"])
    look = Vector(c["look"])
    o.rotation_euler = (look - o.location).to_track_quat("-Z", "Y").to_euler()
    cd.sensor_fit, cd.sensor_width = "HORIZONTAL", 36
    cd.lens = 36 * (look - o.location).length / c["across"]
    cd.shift_y = c["drop"]
    s.camera = o


def extent():
    """Where the picture sits on the slide, in pixels: left, top, right, bottom (the floor does not count)."""
    from bpy_extras.object_utils import world_to_camera_view as see
    s = bpy.context.scene
    bpy.context.view_layer.update()
    pts = [see(s, s.camera, o.matrix_world @ Vector(c)) for o in s.objects if o.type in ("MESH", "FONT", "CURVE") and o.name != "floor"
           for c in o.bound_box]
    return [round(v) for v in (min(p.x for p in pts) * L.W, (1 - max(p.y for p in pts)) * L.H, max(p.x for p in pts) * L.W,
                               (1 - min(p.y for p in pts)) * L.H)]


def shoot(path, samples=40, scale=100):
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device, s.cycles.samples = "CPU", samples
    s.cycles.use_adaptive_sampling, s.cycles.adaptive_threshold = True, .04
    s.cycles.use_denoising = True
    s.cycles.max_bounces, s.cycles.diffuse_bounces, s.cycles.glossy_bounces, s.cycles.transparent_max_bounces = 5, 2, 3, 4
    s.render.resolution_percentage = scale
    s.view_settings.view_transform = "Standard"
    s.render.image_settings.file_format = "PNG"
    s.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
