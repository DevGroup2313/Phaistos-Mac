"""Opes's own scene script (Phaistos 3.97): a scene recipe made into a Blender scene, and rendered.

Her approval (29 December 2026) of the recommendation "Chat makes 3D in Blender": "Chat turns your request into a scene recipe. A recipe is
a short list of what to place: shapes, materials, light, camera and size. Opes hands the recipe to its own fixed Blender script. Only that
script builds the scene. Chat never runs code of its own inside Blender."

So this is the only script that builds a scene in Opes. A recipe is data (a JSON file), never code: what to place, of what, where; the
light, the sky, the ground, the camera and the size. Every value is checked here again (the app checks it first): a name from the lists
below or nothing, every number held between its limits, at most 80 shapes and 12 lights, words only as the words of a text shape. The
app runs it, with the computer's own Blender kept by Opes, in the background:

  blender -b --factory-startup -noaudio --python-exit-code 3 --python opes_scene.py -- RECIPE OUT QUALITY LOOK CORES GPU

  RECIPE   the recipe (JSON)            OUT    the work's folder        QUALITY  look (a quick look) or final (the full picture)
  LOOK     day or night                 CORES  processor cores for Cycles (0: all)            GPU  1: the graphics chip, if Cycles can
It writes OUT/<look>_<quality>.png (with two smaller copies as JPEGs, _thumb for the gallery's tile and _view to look at), OUT/scene_<look>.blend
(the scene, kept) and OUT/made_<look>_<quality>.json (what made it)."""
import bpy, json, math, os, sys, time

T0 = time.time()
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
if len(argv) < 4:
    print("OPES: needs RECIPE OUT QUALITY LOOK [CORES] [GPU]")
    sys.exit(2)
RECIPE, OUT, QUALITY, LOOK = argv[0], argv[1], argv[2], argv[3]
CORES = int(argv[4]) if len(argv) > 4 and argv[4].isdigit() else 0
GPU = len(argv) > 5 and argv[5] == "1"
QUALITY = "final" if QUALITY == "final" else "look"
NIGHT = LOOK == "night"
WARN = []

with open(RECIPE, encoding="utf-8") as fh:
    R = json.load(fh)
if not isinstance(R, dict):
    R = {}

# ---------------------------------------------------------------- the checks: names from the lists, numbers between their limits
SHAPES = ("cube", "box", "sphere", "cylinder", "cone", "pyramid", "torus", "plane", "disc", "ico", "monkey", "text", "column", "arch",
          "tree", "rock")
PRESETS = ("plain", "marble", "gold", "silver", "bronze", "copper", "glass", "stone", "wood", "water", "grass", "sand", "terracotta",
           "lapis", "porcelain", "velvet", "mirror", "emerald", "ruby", "sapphire", "ivory", "obsidian", "light")
SIZES = {"head": (2400, 900), "wide": (1920, 1080), "square": (1400, 1400), "phone": (1170, 2532), "ring": (4096, 2048)}
GROUNDS = ("none", "floor", "water", "hills", "sand", "grass", "stone", "marble")


def num(v, lo, hi, d):
    try:
        v = float(v)
    except Exception:
        return d
    if v != v or v in (float("inf"), float("-inf")):
        return d
    return max(lo, min(hi, v))


def vec(v, d, lo=-500.0, hi=500.0):
    if isinstance(v, (int, float)):
        v = [v, v, v]
    if not isinstance(v, (list, tuple)) or len(v) != 3:
        return tuple(d)
    return tuple(num(v[i], lo, hi, d[i]) for i in range(3))


def col(v, d):
    """#rrggbb (or #rgb) into linear red, green and blue, as Blender's colours are"""
    s = str(v or "").strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    try:
        if len(s) != 6:
            raise ValueError
        c = [int(s[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    except Exception:
        c = list(d)

    def lin(x):
        return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4
    return (lin(c[0]), lin(c[1]), lin(c[2]), 1.0)


def word(v, allowed, d):
    v = str(v or "").strip().lower()
    return v if v in allowed else d


def text(v, n):
    return "".join(ch for ch in str(v or "") if ch.isprintable())[:n]


# ---------------------------------------------------------------- an empty scene
for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob, do_unlink=True)
for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.lights, bpy.data.cameras, bpy.data.curves):
    for d in list(coll):
        if d.users == 0:
            coll.remove(d)
SC = bpy.context.scene
SC.unit_settings.system = "METRIC"


def link(ob):
    if ob.name not in SC.collection.objects:
        SC.collection.objects.link(ob)
    return ob


# ---------------------------------------------------------------- materials, each a Principled surface, some with patterns of their own
def bsdf(m):
    nt = m.node_tree
    b = nt.nodes.get("Principled BSDF")
    if b is None:
        b = nt.nodes.new("ShaderNodeBsdfPrincipled")
        out = nt.nodes.get("Material Output") or nt.nodes.new("ShaderNodeOutputMaterial")
        nt.links.new(b.outputs[0], out.inputs[0])
    return b


def put(b, name, value):
    i = b.inputs.get(name)
    if i is not None:
        try:
            i.default_value = value
        except Exception:
            pass


def coord(nt, scale):
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (scale, scale, scale)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    return mp.outputs["Vector"]


def ramp(nt, src, stops):
    r = nt.nodes.new("ShaderNodeValToRGB")
    els = r.color_ramp.elements
    while len(els) > 2:
        els.remove(els[-1])
    for i, (pos, c) in enumerate(stops):
        e = els[i] if i < len(els) else els.new(pos)
        e.position = pos
        e.color = c
    nt.links.new(src, r.inputs["Fac"])
    return r.outputs["Color"]


def bump(nt, b, src, strength, dist=0.02):
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = strength
    bp.inputs["Distance"].default_value = dist
    nt.links.new(src, bp.inputs["Height"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])


def shade(c, k):
    return (c[0] * k, c[1] * k, c[2] * k, 1.0)


GLOWS = []      # the glowing materials: brighter by night, as lit windows and lanterns are


def material(spec, d="plain"):
    if isinstance(spec, str):
        spec = {"preset": spec}
    if not isinstance(spec, dict):
        spec = {}
    pre = word(spec.get("preset") or spec.get("kind"), PRESETS, d)
    base = {"plain": "#c9c3b8", "marble": "#efebe4", "gold": "#e8b94c", "silver": "#dcdfe4", "bronze": "#b0793f", "copper": "#c9774e",
            "glass": "#ffffff", "stone": "#8f887b", "wood": "#8a5a33", "water": "#1d4250", "grass": "#4f7a32", "sand": "#d8c08e",
            "terracotta": "#b8613c", "lapis": "#21408f", "porcelain": "#f4f1ea", "velvet": "#5b2a6e", "mirror": "#eeeeee",
            "emerald": "#2fa36b", "ruby": "#c21f3a", "sapphire": "#2347b8", "ivory": "#efe6d2", "obsidian": "#141218",
            "light": "#ffd9a0"}[pre]
    c = col(spec.get("color"), col(base, (0.8, 0.8, 0.8))[:3]) if spec.get("color") else col(base, (0.8, 0.8, 0.8))
    m = bpy.data.materials.new("opes_" + pre)
    m.use_nodes = True
    nt = m.node_tree
    b = bsdf(m)
    put(b, "Base Color", c)
    rough = {"gold": 0.22, "silver": 0.18, "bronze": 0.34, "copper": 0.28, "glass": 0.0, "marble": 0.14, "water": 0.03,
             "porcelain": 0.1, "mirror": 0.01, "obsidian": 0.06, "emerald": 0.0, "ruby": 0.0, "sapphire": 0.0, "lapis": 0.38,
             "ivory": 0.34, "wood": 0.55, "terracotta": 0.78, "stone": 0.86, "grass": 0.92, "sand": 0.96, "velvet": 0.9}.get(pre, 0.5)
    metal = 1.0 if pre in ("gold", "silver", "bronze", "copper", "mirror") else 0.0
    put(b, "Metallic", num(spec.get("metal"), 0, 1, metal))
    put(b, "Roughness", num(spec.get("rough"), 0, 1, rough))
    glass = 1.0 if pre in ("glass", "emerald", "ruby", "sapphire") else 0.0
    glass = num(spec.get("glass"), 0, 1, glass)
    if glass > 0:
        put(b, "Transmission Weight", glass)
        put(b, "IOR", {"emerald": 1.57, "ruby": 1.76, "sapphire": 1.77}.get(pre, 1.45))
    if pre == "porcelain":
        put(b, "Coat Weight", 0.6)
    if pre == "velvet":
        put(b, "Sheen Weight", 1.0)
    if pre == "ivory":
        put(b, "Subsurface Weight", 0.12)
    # patterns
    if pre == "marble":
        v = coord(nt, 0.6)
        wv = nt.nodes.new("ShaderNodeTexWave")
        wv.inputs["Scale"].default_value = 1.6
        wv.inputs["Distortion"].default_value = 9.0
        wv.inputs["Detail"].default_value = 6.0
        nt.links.new(v, wv.inputs["Vector"])
        nt.links.new(ramp(nt, wv.outputs["Fac"], [(0.0, shade(c, 1.0)), (0.86, shade(c, 0.97)), (0.97, shade(c, 0.55)), (1.0, shade(c, 0.8))]),
                     b.inputs["Base Color"])
    elif pre in ("stone", "sand", "grass", "terracotta"):
        v = coord(nt, {"stone": 1.8, "sand": 4.0, "grass": 2.6, "terracotta": 3.0}[pre])
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 3.0
        nz.inputs["Detail"].default_value = 8.0
        nt.links.new(v, nz.inputs["Vector"])
        k = {"stone": 0.6, "sand": 0.82, "grass": 0.6, "terracotta": 0.8}[pre]
        nt.links.new(ramp(nt, nz.outputs["Fac"], [(0.3, shade(c, k)), (0.7, shade(c, 1.15))]), b.inputs["Base Color"])
        bump(nt, b, nz.outputs["Fac"], {"stone": 0.45, "sand": 0.25, "grass": 0.3, "terracotta": 0.2}[pre])
    elif pre == "wood":
        v = coord(nt, 1.2)
        wv = nt.nodes.new("ShaderNodeTexWave")
        wv.wave_type = "RINGS"
        wv.inputs["Scale"].default_value = 3.0
        wv.inputs["Distortion"].default_value = 4.0
        nt.links.new(v, wv.inputs["Vector"])
        nt.links.new(ramp(nt, wv.outputs["Fac"], [(0.2, shade(c, 0.7)), (0.8, shade(c, 1.2))]), b.inputs["Base Color"])
        bump(nt, b, wv.outputs["Fac"], 0.08)
    elif pre == "water":
        v = coord(nt, 0.4)
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 6.0
        nz.inputs["Detail"].default_value = 4.0
        nt.links.new(v, nz.inputs["Vector"])
        bump(nt, b, nz.outputs["Fac"], 0.12, 0.05)
    elif pre == "lapis":
        v = coord(nt, 4.0)
        vo = nt.nodes.new("ShaderNodeTexVoronoi")
        vo.inputs["Scale"].default_value = 9.0
        nt.links.new(v, vo.inputs["Vector"])
        mix = ramp(nt, vo.outputs["Distance"], [(0.0, col("#e8c25a", (1, 1, 1))), (0.05, c), (1.0, shade(c, 0.85))])
        nt.links.new(mix, b.inputs["Base Color"])
    glow = num(spec.get("glow"), 0, 40, 8.0 if pre == "light" else 0.0)
    if glow > 0:
        gc = col(spec.get("glowColor"), c[:3]) if spec.get("glowColor") else c
        put(b, "Emission Color", gc)
        put(b, "Emission Strength", glow)
        GLOWS.append((b, glow))
    return m


def give(ob, m):
    if ob.data is not None and hasattr(ob.data, "materials"):
        ob.data.materials.clear()
        ob.data.materials.append(m)


def smooth(ob):
    if ob.type == "MESH":
        for p in ob.data.polygons:
            p.use_smooth = True


# ---------------------------------------------------------------- the shapes
def prim(kind):
    o = bpy.ops.mesh
    if kind in ("cube", "box"):
        o.primitive_cube_add(size=1.0)
    elif kind == "sphere":
        o.primitive_uv_sphere_add(radius=0.5, segments=64, ring_count=32)
    elif kind == "cylinder":
        o.primitive_cylinder_add(vertices=64, radius=0.5, depth=1.0)
    elif kind == "cone":
        o.primitive_cone_add(vertices=64, radius1=0.5, radius2=0.0, depth=1.0)
    elif kind == "pyramid":
        o.primitive_cone_add(vertices=4, radius1=0.7071, radius2=0.0, depth=1.0, rotation=(0, 0, math.pi / 4))
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    elif kind == "torus":
        o.primitive_torus_add(major_radius=0.5, minor_radius=0.14, major_segments=72, minor_segments=24)
    elif kind == "plane":
        o.primitive_plane_add(size=1.0)
    elif kind == "disc":
        o.primitive_circle_add(vertices=64, radius=0.5, fill_type="NGON")
    elif kind == "ico":
        o.primitive_ico_sphere_add(subdivisions=1, radius=0.5)
    elif kind == "monkey":
        o.primitive_monkey_add(size=1.0)
    ob = bpy.context.active_object
    if kind not in ("cube", "box", "pyramid", "plane", "disc", "ico"):
        smooth(ob)
    return ob


def join(parts, name):
    for p in parts:
        p.select_set(False)
    for p in parts:
        p.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()
    ob = bpy.context.active_object
    ob.name = name
    return ob


def column(h, m):
    """a column of the old kind: its base, its fluted shaft narrowing a little, and its capital"""
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.62, depth=0.16, location=(0, 0, 0.08))
    a = bpy.context.active_object
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.55, depth=0.12, location=(0, 0, 0.22))
    a2 = bpy.context.active_object
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.46, radius2=0.40, depth=h - 0.62, location=(0, 0, 0.28 + (h - 0.62) / 2))
    s = bpy.context.active_object
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.52, depth=0.1, location=(0, 0, h - 0.29))
    c = bpy.context.active_object
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, h - 0.12))
    ab = bpy.context.active_object
    ab.scale = (1.22, 1.22, 0.24)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    ob = join([a, a2, s, c, ab], "column")
    for p in ob.data.polygons:
        p.use_smooth = abs(p.normal.z) < 0.5
    give(ob, m)
    return ob


def arch(w, h, t, m):
    """an arch: two piers and a half ring over them"""
    r = w / 2.0
    parts = []
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(sx * (r - t / 2), 0, (h - r) / 2))
        p = bpy.context.active_object
        p.scale = (t, t, max(0.01, h - r))
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        parts.append(p)
    bpy.ops.mesh.primitive_torus_add(major_radius=r - t / 2, minor_radius=t / 2, major_segments=64, minor_segments=16,
                                     location=(0, 0, h - r), rotation=(math.pi / 2, 0, 0))
    ring = bpy.context.active_object
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(ring.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -1e-4], context="VERTS")
    bm.to_mesh(ring.data)
    bm.free()
    smooth(ring)
    parts.append(ring)
    ob = join(parts, "arch")
    give(ob, m)
    return ob


def tree(h, m_leaf):
    """a tree: its trunk, and a crown of leaves in three clouds"""
    bark = material({"preset": "wood", "color": "#5a3d27"})
    bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.09 * h, radius2=0.05 * h, depth=0.55 * h, location=(0, 0, 0.275 * h))
    tr = bpy.context.active_object
    smooth(tr)
    give(tr, bark)
    crowns = []
    import mathutils
    for k, (dx, dy, dz, rr) in enumerate(((0, 0, 0.66, 0.30), (0.12, 0.08, 0.80, 0.22), (-0.11, -0.06, 0.78, 0.21), (0.02, -0.1, 0.9, 0.17))):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=rr * h, location=(dx * h, dy * h, dz * h))
        cr = bpy.context.active_object
        seed = mathutils.Vector((k * 3.1 + len(bpy.data.objects), 1.3, 0.7))
        for v in cr.data.vertices:   # leaves in clumps, not a ball
            v.co *= 1.0 + 0.22 * mathutils.noise.noise(v.co * (3.2 / max(0.2, rr * h)) + seed)
        smooth(cr)
        give(cr, m_leaf)
        crowns.append(cr)
    ob = join([tr] + crowns, "tree")
    return ob


def rock(m):
    import mathutils
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=0.5)
    ob = bpy.context.active_object
    seed = mathutils.Vector((len(bpy.data.objects) * 1.7, 3.1, 0.4))
    for v in ob.data.vertices:
        n = mathutils.noise.noise(v.co * 2.3 + seed)
        v.co *= 1.0 + 0.28 * n
        v.co.z *= 0.72
    smooth(ob)
    give(ob, m)
    return ob


def place(spec, i):
    if not isinstance(spec, dict):
        return None
    kind = word(spec.get("shape"), SHAPES, "")
    if not kind:
        WARN.append("shape %d: not one Opes knows" % (i + 1))
        return None
    size = spec.get("size", 1)
    sz = vec(size, (1, 1, 1), 0.01, 200.0)
    at = vec(spec.get("at"), (0, 0, 0))
    turn = vec(spec.get("turn"), (0, 0, 0), -720, 720)
    leaf = "grass" if kind == "tree" else "stone" if kind == "rock" else "marble" if kind in ("column", "arch") else "plain"
    m = material(spec.get("material"), leaf)
    if kind == "text":
        bpy.ops.object.text_add()
        ob = bpy.context.active_object
        ob.data.body = text(spec.get("text") or "Opes", 40) or "Opes"
        ob.data.align_x = "CENTER"
        ob.data.align_y = "BOTTOM"
        ob.data.extrude = 0.06
        ob.data.bevel_depth = 0.008
        ob.rotation_euler = (math.pi / 2, 0, 0)
        ob.data.size = sz[2] if isinstance(size, (list, tuple)) else sz[0]
        give(ob, m)
        ob.location = at
        if any(turn):
            ob.rotation_euler = tuple(math.radians(a) for a in turn)
        return ob
    if kind == "column":
        ob = column(sz[2] if isinstance(size, (list, tuple)) else 4.0 * sz[0], m)
        if isinstance(size, (list, tuple)):
            ob.scale = (sz[0], sz[1], 1.0)
    elif kind == "arch":
        w = sz[0] if isinstance(size, (list, tuple)) else 3.0 * sz[0]
        h = sz[2] if isinstance(size, (list, tuple)) else 4.0 * sz[0]
        t = sz[1] if isinstance(size, (list, tuple)) else 0.5 * sz[0]
        ob = arch(max(0.4, w), max(w / 2 + 0.1, h), max(0.05, min(t, w / 3)), m)
    elif kind == "tree":
        ob = tree(sz[2] if isinstance(size, (list, tuple)) else 5.0 * sz[0], m)
    elif kind == "rock":
        ob = rock(m)
        ob.scale = sz
    else:
        ob = prim(kind)
        ob.scale = sz
        give(ob, m)
    ob.location = at
    ob.rotation_euler = tuple(math.radians(a) for a in turn)
    if spec.get("name"):
        ob.name = text(spec.get("name"), 40) or ob.name
    return ob


# ---------------------------------------------------------------- the ground
G = R.get("ground") if isinstance(R.get("ground"), dict) else {"kind": R.get("ground")}
gk = word(G.get("kind"), GROUNDS, "floor")
if gk != "none":
    gm = material({"preset": {"floor": "plain", "hills": "grass"}.get(gk, gk), "color": G.get("color")} if G.get("color") else
                  {"preset": {"floor": "plain", "hills": "grass"}.get(gk, gk)})
    if gk == "hills":
        import mathutils
        n, span = 180, 260.0
        verts, faces = [], []
        for j in range(n + 1):
            for i in range(n + 1):
                x, y = -span / 2 + span * i / n, -span / 2 + span * j / n
                r = math.hypot(x, y)
                k = max(0.0, min(1.0, (r - 14.0) / 60.0))
                k = k * k * (3 - 2 * k)
                z = k * (9.0 * mathutils.noise.noise(mathutils.Vector((x / 46.0, y / 46.0, 0.3))) + 3.0 * k
                         + 2.2 * mathutils.noise.noise(mathutils.Vector((x / 13.0, y / 13.0, 1.7))))
                verts.append((x, y, z))
        for j in range(n):
            for i in range(n):
                a = j * (n + 1) + i
                faces.append((a, a + 1, a + n + 2, a + n + 1))
        me = bpy.data.meshes.new("hills")
        me.from_pydata(verts, [], faces)
        ground = link(bpy.data.objects.new("ground", me))
        smooth(ground)
    else:
        bpy.ops.mesh.primitive_plane_add(size=400.0)
        ground = bpy.context.active_object
        ground.name = "ground"
    give(ground, gm)

# ---------------------------------------------------------------- what stands on it
objs = R.get("objects") if isinstance(R.get("objects"), list) else []
if len(objs) > 80:
    WARN.append("only the first 80 shapes were placed")
made = 0
for i, spec in enumerate(objs[:80]):
    try:
        if place(spec, i) is not None:
            made += 1
    except Exception as e:
        WARN.append("shape %d: %s" % (i + 1, str(e)[:120]))

# ---------------------------------------------------------------- the sky, by Day and by Night
SK = R.get("sky") if isinstance(R.get("sky"), dict) else {}
sun_h = num((SK.get("sun") or {}).get("height") if isinstance(SK.get("sun"), dict) else None, 2, 89, 38)
sun_t = num((SK.get("sun") or {}).get("turn") if isinstance(SK.get("sun"), dict) else None, -360, 360, 140)
world = bpy.data.worlds.new("opes_" + LOOK)
SC.world = world
world.use_nodes = True
wn = world.node_tree
for nd in list(wn.nodes):
    wn.nodes.remove(nd)
wout = wn.nodes.new("ShaderNodeOutputWorld")
bg = wn.nodes.new("ShaderNodeBackground")
wn.links.new(bg.outputs[0], wout.inputs[0])
kind = word(SK.get("kind"), ("sky", "color", "studio"), "sky")
if NIGHT:
    top, low = col(SK.get("nightTop") or "#04060f", (0, 0, 0)), col(SK.get("nightLow") or "#13204a", (0, 0, 0))
    strength = 0.55
else:
    top = col(SK.get("top") or ("#f2f0ec" if kind == "studio" else "#3d74c4"), (0.5, 0.6, 0.8))
    low = col(SK.get("color") or SK.get("low") or ("#ffffff" if kind == "studio" else "#cfe0f1"), (0.8, 0.85, 0.9))
    strength = 1.0 if kind != "color" else 1.0
if kind == "color" and not NIGHT:
    bg.inputs["Color"].default_value = col(SK.get("color") or "#cfd8e2", (0.8, 0.8, 0.8))
else:
    # a sky that is lighter toward the horizon (and, by Night, a field of small stars)
    tc = wn.nodes.new("ShaderNodeTexCoord")
    sep = wn.nodes.new("ShaderNodeSeparateXYZ")
    wn.links.new(tc.outputs["Generated"], sep.inputs[0])
    # (the direction's height: 0 at the horizon, 1 straight up)
    grad = ramp(wn, sep.outputs["Z"], [(0.0, low), (0.08, low), (0.55, top)])
    if NIGHT and SK.get("stars", True) is not False:
        vo = wn.nodes.new("ShaderNodeTexVoronoi")
        vo.inputs["Scale"].default_value = 150.0
        wn.links.new(tc.outputs["Generated"], vo.inputs["Vector"])
        st = ramp(wn, vo.outputs["Distance"], [(0.0, (2.2, 2.1, 1.9, 1)), (0.05, (0, 0, 0, 1))])
        mx = wn.nodes.new("ShaderNodeMix")
        mx.data_type = "RGBA"
        mx.blend_type = "ADD"
        mx.inputs[0].default_value = 1.0
        wn.links.new(grad, mx.inputs[6])
        wn.links.new(st, mx.inputs[7])
        grad = mx.outputs[2]
    wn.links.new(grad, bg.inputs["Color"])
bg.inputs["Strength"].default_value = strength


def aim_rot(frm, to):
    import mathutils
    d = mathutils.Vector(to) - mathutils.Vector(frm)
    if d.length < 1e-6:
        d = mathutils.Vector((0, 1, 0))
    return d.to_track_quat("-Z", "Y").to_euler()


# the sun, or the moon (from the other side of the sky, cool and faint)
sl = bpy.data.lights.new("sun" if not NIGHT else "moon", "SUN")
if NIGHT:
    sl.energy = 0.22
    sl.color = (0.72, 0.8, 1.0)
    sl.angle = math.radians(0.55)
    h, t = math.radians(34.0), math.radians(sun_t + 180.0)
else:
    sl.energy = num(SK.get("sunPower"), 0, 12, 3.6)
    sl.color = (1.0, 0.95, 0.88)
    sl.angle = math.radians(1.2)
    h, t = math.radians(sun_h), math.radians(sun_t)
so = link(bpy.data.objects.new(sl.name, sl))
so.rotation_euler = aim_rot((math.cos(h) * math.sin(t), -math.cos(h) * math.cos(t), math.sin(h)), (0, 0, 0))

# her own lights
for i, L in enumerate((R.get("lights") if isinstance(R.get("lights"), list) else [])[:12]):
    if not isinstance(L, dict):
        continue
    lk = word(L.get("kind"), ("sun", "point", "spot", "area"), "point")
    ld = bpy.data.lights.new("light_%d" % (i + 1), lk.upper())
    ld.color = col(L.get("color"), (1.0, 0.95, 0.85))[:3]
    ld.energy = num(L.get("power"), 0, 20 if lk == "sun" else 100000, 4 if lk == "sun" else 600)
    if lk in ("point", "spot"):
        ld.shadow_soft_size = num(L.get("size"), 0, 20, 0.25)
    if lk == "area":
        ld.size = num(L.get("size"), 0.01, 50, 2.0)
    if lk == "spot":
        ld.spot_size = math.radians(num(L.get("angle"), 1, 180, 45))
    lo = link(bpy.data.objects.new(ld.name, ld))
    lo.location = vec(L.get("at"), (4, -4, 6))
    lo.rotation_euler = aim_rot(lo.location, vec(L.get("aim"), (0, 0, 0)))

# glowing things shine more by Night
if NIGHT:
    for b, g in GLOWS:
        put(b, "Emission Strength", min(80.0, g * 2.5))

# ---------------------------------------------------------------- the camera
CA = R.get("camera") if isinstance(R.get("camera"), dict) else {}
size_name = word(R.get("size"), tuple(SIZES), "wide")
cd = bpy.data.cameras.new("camera")
cd.lens = num(CA.get("lens"), 12, 200, 35)
cd.clip_end = 2000.0
co = link(bpy.data.objects.new("camera", cd))
co.location = vec(CA.get("at"), (0, -12, 4))
target = vec(CA.get("aim"), (0, 0, 1))
co.rotation_euler = aim_rot(co.location, target)
blur = num(CA.get("blur"), 0, 1, 0)
if blur > 0:
    cd.dof.use_dof = True
    import mathutils
    cd.dof.focus_distance = (mathutils.Vector(target) - co.location).length
    cd.dof.aperture_fstop = max(0.7, 16.0 * (1.0 - blur))
if size_name == "ring":
    cd.type = "PANO"
    try:
        cd.panorama_type = "EQUIRECTANGULAR"
    except Exception:
        try:
            cd.cycles.panorama_type = "EQUIRECTANGULAR"
        except Exception:
            WARN.append("this Blender could not make a view all round")
    co.rotation_euler = (math.pi / 2, 0, 0)
SC.camera = co

# ---------------------------------------------------------------- the render
w, h = SIZES[size_name]
if QUALITY == "look":
    k = min(1.0, 960.0 / max(w, h))
    w, h = int(w * k), int(h * k)
RN = SC.render
RN.engine = "CYCLES"
RN.resolution_x, RN.resolution_y, RN.resolution_percentage = w, h, 100
RN.image_settings.file_format = "PNG"
RN.image_settings.color_mode = "RGB"
RN.film_transparent = False
try:
    SC.view_settings.view_transform = "AgX"
    SC.view_settings.look = "AgX - Medium High Contrast" if not NIGHT else "None"
except Exception:
    pass
cy = SC.cycles
RD = R.get("render") if isinstance(R.get("render"), dict) else {}
cy.samples = 24 if QUALITY == "look" else int(num(RD.get("samples"), 16, 1024, 128))
cy.use_denoising = True
cy.max_bounces = 8
try:
    cy.use_adaptive_sampling = True
except Exception:
    pass
if CORES > 0:
    RN.threads_mode = "FIXED"
    RN.threads = max(1, min(256, CORES))
device = "CPU"
if GPU:
    try:
        pr = bpy.context.preferences.addons["cycles"].preferences
        for kind_ in ("METAL", "OPTIX", "CUDA", "HIP", "ONEAPI"):
            try:
                pr.compute_device_type = kind_
            except Exception:
                continue
            pr.get_devices()
            devs = [d for d in pr.devices if d.type == kind_]
            if devs:
                for d in pr.devices:
                    d.use = d.type == kind_
                cy.device = "GPU"
                device = kind_
                break
    except Exception as e:
        WARN.append("the graphics chip could not be used: %s" % str(e)[:80])
if GPU and device == "CPU":
    WARN.append("Cycles found no graphics chip it can use here, so the processor drew it")

os.makedirs(OUT, exist_ok=True)
pic = os.path.join(OUT, "%s_%s.png" % (LOOK, QUALITY))
RN.filepath = pic
print("OPES: rendering %dx%d, %d samples, on %s" % (w, h, cy.samples, device), flush=True)
bpy.ops.render.render(write_still=True)
blend = os.path.join(OUT, "scene_%s.blend" % LOOK)
try:
    bpy.ops.wm.save_as_mainfile(filepath=blend, compress=True, copy=True)
except Exception as e:
    WARN.append("the scene could not be kept: %s" % str(e)[:80])


def small(src, dst, width):
    """a smaller copy, as a JPEG, for the gallery (its tile, and its view)"""
    try:
        img = bpy.data.images.load(src, check_existing=False)
        w0, h0 = img.size
        if w0 > width:
            img.scale(width, max(1, int(round(h0 * width / float(w0)))))
        img.file_format = "JPEG"
        img.filepath_raw = dst
        img.save()
        bpy.data.images.remove(img)
    except Exception as e:
        WARN.append("a smaller copy could not be made: %s" % str(e)[:80])


small(pic, pic[:-4] + "_thumb.jpg", 360)
small(pic, pic[:-4] + "_view.jpg", 1600)
info = {"blender": bpy.app.version_string, "look": LOOK, "quality": QUALITY, "size": [w, h], "samples": cy.samples, "device": device,
        "shapes": made, "seconds": round(time.time() - T0, 1), "warnings": WARN[:20]}
with open(os.path.join(OUT, "made_%s_%s.json" % (LOOK, QUALITY)), "w", encoding="utf-8") as fh:
    json.dump(info, fh, indent=1)
print("OPES: done %s" % pic, flush=True)
