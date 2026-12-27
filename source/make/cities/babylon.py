"""Babylon in Blender (Cycles): the Ishtar Gate, the walls and the moat before it, the Processional Way into the city, courtyard houses,
date palms, the terraced gardens and Etemenanki, under a photographed golden-hour sky (Poly Haven, CC0). Metres; z up; the gate faces -y.
    blender -b -P babylon.py -- <out.png> <width> <height> <samples> <day|night> [preview]"""
import bpy, bmesh, math, random, os, sys
from mathutils import Vector, Euler

A = sys.argv[sys.argv.index("--") + 1:]
OUT, RW, RH, SAMP, MODE = A[0], int(A[1]), int(A[2]), int(A[3]), A[4]
PREVIEW = len(A) > 5 and A[5] == "preview"
HERE = os.path.dirname(os.path.abspath(__file__))
TEX, PH = os.path.join(HERE, "tex"), "/home/user/tools/assets/tex"
HDRI = "/home/user/tools/assets/kloofendal_48d_partly_cloudy_puresky_2k.hdr"
R = random.Random(11)
NIGHT = MODE == "night"

bpy.ops.wm.read_factory_settings(use_empty=True)
SC = bpy.context.scene
COLL = SC.collection
HIDE = bpy.data.collections.new("sources"); COLL.children.link(HIDE)
# the models the instances are made of: renderable (hiding them would hide every copy), parked far underground where no eye reaches

# ------------------------------------------------------------------ materials
def img(path, non_color=False):
    im = bpy.data.images.load(path, check_existing=True)
    if non_color:
        im.colorspace_settings.name = "Non-Color"
    return im

def pbr(name, diff, nor=None, rough=None, scale=1.0, tint=None, rand_tint=0.0, rough_val=None, glossy=None, hsv=None):
    """an image-based material laid on by box projection in object space (no unwrapping), scale metres per repeat"""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N, L = nt.nodes, nt.links; N.clear()
    out = N.new("ShaderNodeOutputMaterial"); b = N.new("ShaderNodeBsdfPrincipled"); L.new(b.outputs[0], out.inputs[0])
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1 / scale,) * 3
    L.new(tc.outputs["Object"], mp.inputs[0])
    def tex(path, nc):
        t = N.new("ShaderNodeTexImage"); t.image = img(path, nc); t.projection = "BOX"; t.projection_blend = 0.25; L.new(mp.outputs[0], t.inputs[0]); return t
    d = tex(diff, False); c = d.outputs[0]
    if hsv:
        hs = N.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = hsv[0]; hs.inputs["Value"].default_value = hsv[1]; L.new(c, hs.inputs["Color"]); c = hs.outputs[0]
    if tint or rand_tint:
        mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.blend_type = "MULTIPLY"; mix.inputs[0].default_value = 1.0
        L.new(c, mix.inputs[6])
        if rand_tint:
            oi = N.new("ShaderNodeObjectInfo"); ramp = N.new("ShaderNodeValToRGB")
            ramp.color_ramp.elements[0].color = tint[0] if tint else (0.9, 0.84, 0.74, 1); ramp.color_ramp.elements[1].color = tint[1] if tint else (1.05, 1.0, 0.95, 1)
            L.new(oi.outputs["Random"], ramp.inputs[0]); L.new(ramp.outputs[0], mix.inputs[7])
        else:
            mix.inputs[7].default_value = tint
        c = mix.outputs[2]
    L.new(c, b.inputs["Base Color"])
    if nor:
        n = tex(nor, True); nm = N.new("ShaderNodeNormalMap"); nm.inputs[0].default_value = 1.0; L.new(n.outputs[0], nm.inputs[1]); L.new(nm.outputs[0], b.inputs["Normal"])
    if rough:
        r = tex(rough, True); L.new(r.outputs[0], b.inputs["Roughness"])
    elif rough_val is not None:
        b.inputs["Roughness"].default_value = rough_val
    if glossy:
        b.inputs["Coat Weight"].default_value = glossy; b.inputs["Coat Roughness"].default_value = 0.12
    return m

def flat(name, color, rough=0.6, emit=None, metal=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = color; b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = emit[0]; b.inputs["Emission Strength"].default_value = emit[1]
    return m

M = {}
M["mud"] = pbr("mudbrick", f"{PH}/clay_block_wall_diff.jpg", f"{PH}/clay_block_wall_nor.jpg", f"{PH}/clay_block_wall_rough.jpg", scale=3.0, tint=((0.9, 0.82, 0.7, 1), (1.04, 0.97, 0.86, 1)), rand_tint=1, hsv=(0.8, 1.08))
def grime(m, height=2.2, dark=0.62):
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]; lk = [l for l in nt.links if l.to_socket == b.inputs["Base Color"]][0]; src = lk.from_socket
    tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Object"], sep.inputs[0])
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.0; mr.inputs["From Max"].default_value = height; mr.inputs["To Min"].default_value = dark; mr.inputs["To Max"].default_value = 1.0
    nt.links.new(sep.outputs["Z"], mr.inputs[0])
    mul = nt.nodes.new("ShaderNodeMix"); mul.data_type = "RGBA"; mul.blend_type = "MULTIPLY"; mul.inputs[0].default_value = 1.0
    cc = nt.nodes.new("ShaderNodeCombineColor"); nt.links.new(mr.outputs[0], cc.inputs[0]); nt.links.new(mr.outputs[0], cc.inputs[1]); nt.links.new(mr.outputs[0], cc.inputs[2])
    nt.links.new(src, mul.inputs[6]); nt.links.new(cc.outputs[0], mul.inputs[7]); nt.links.new(mul.outputs[2], b.inputs["Base Color"])
grime(M["mud"])
M["plaster"] = pbr("plaster", f"{PH}/clay_plaster_diff.jpg", f"{PH}/clay_plaster_nor.jpg", f"{PH}/clay_plaster_rough.jpg", scale=4.0,
                   tint=((0.86, 0.8, 0.68, 1), (1.1, 1.06, 0.98, 1)), rand_tint=1, hsv=(0.72, 1.3))
M["glaze"] = pbr("glaze", f"{TEX}/glaze_diff.png", f"{TEX}/glaze_nor.png", f"{TEX}/glaze_rough.png", scale=8.0, glossy=0.35)
M["glazeplain"] = flat("glaze_plain", (0.03, 0.1, 0.36, 1), 0.25)
M["ground"] = pbr("ground", f"{PH}/brown_mud_dry_diff.jpg", f"{PH}/brown_mud_dry_nor.jpg", f"{PH}/brown_mud_dry_rough.jpg", scale=6.0, tint=(1.05, 0.92, 0.75, 1))
M["sand"] = pbr("sand", f"{PH}/coast_sand_01_diff.jpg", f"{PH}/coast_sand_01_nor.jpg", f"{PH}/coast_sand_01_rough.jpg", scale=5.0, tint=(1.02, 0.92, 0.78, 1))
M["pave"] = pbr("paving", f"{PH}/coast_sand_01_diff.jpg", f"{PH}/coast_sand_01_nor.jpg", None, scale=3.0, tint=(1.15, 1.1, 1.0, 1), rough_val=0.75)
M["dark"] = flat("doorway", (0.02, 0.015, 0.01, 1), 0.9)
M["wood"] = flat("wood", (0.16, 0.09, 0.04, 1), 0.8)
M["gold"] = flat("gold", (0.9, 0.62, 0.2, 1), 0.28, metal=1.0)
M["lamp"] = flat("lamp", (1, 0.6, 0.25, 1), 0.5, emit=((1.0, 0.55, 0.2, 1), 40.0 if NIGHT else 0.0))
# water: a dark green river that mirrors the sky, its surface stirred by small waves
w = bpy.data.materials.new("water"); w.use_nodes = True; nt = w.node_tree; b = nt.nodes["Principled BSDF"]
b.inputs["Base Color"].default_value = (0.02, 0.06, 0.05, 1); b.inputs["Roughness"].default_value = 0.04; b.inputs["IOR"].default_value = 1.33
nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.6; nz.inputs["Detail"].default_value = 8
bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.08; bump.inputs["Distance"].default_value = 0.3
tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (0.25, 1.0, 1.0)
nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], nz.inputs[0]); nt.links.new(nz.outputs[0], bump.inputs["Height"]); nt.links.new(bump.outputs[0], b.inputs["Normal"])
M["water"] = w
# palm leaves: the frond picture, its leaflets cut out by alpha, the light coming through them
f = bpy.data.materials.new("frond"); f.use_nodes = True; nt = f.node_tree; N, L = nt.nodes, nt.links
b = N["Principled BSDF"]; t = N.new("ShaderNodeTexImage"); t.image = img(f"{TEX}/frond.png"); t.interpolation = "Closest" if PREVIEW else "Linear"
L.new(t.outputs[0], b.inputs["Base Color"]); L.new(t.outputs[1], b.inputs["Alpha"]); b.inputs["Roughness"].default_value = 0.55
b.inputs["Subsurface Weight"].default_value = 0.0; b.inputs["Transmission Weight"].default_value = 0.0
oi = N.new("ShaderNodeObjectInfo"); hsv = N.new("ShaderNodeHueSaturation"); L.new(t.outputs[0], hsv.inputs["Color"]); L.new(hsv.outputs[0], b.inputs["Base Color"])
mr = N.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = 0.8; mr.inputs["To Max"].default_value = 1.15; L.new(oi.outputs["Random"], mr.inputs[0]); L.new(mr.outputs[0], hsv.inputs["Value"])
M["frond"] = f
M["bark"] = pbr("bark", f"{TEX}/bark_diff.png", f"{TEX}/bark_nor.png", None, scale=1.2, rough_val=0.85)
M["leaf"] = flat("leafmass", (0.06, 0.12, 0.04, 1), 0.7)
M["deadfrond"] = M["frond"].copy(); M["deadfrond"].name = "deadfrond"
_hs = [n for n in M["deadfrond"].node_tree.nodes if n.bl_idname == "ShaderNodeHueSaturation"][0]; _hs.inputs["Hue"].default_value = 0.42; _hs.inputs["Saturation"].default_value = 0.55
M["dates"] = flat("dates", (0.55, 0.22, 0.04, 1), 0.5)
# the fields round the city: the dry ground and green crops mixed by a large slow pattern
_g = M["ground"].node_tree; _b = _g.nodes["Principled BSDF"]; _lk = [l for l in _g.links if l.to_socket == _b.inputs["Base Color"]][0]; _src = _lk.from_socket
_bk = _g.nodes.new("ShaderNodeTexBrick"); _bk.inputs["Scale"].default_value = 1.0; _bk.inputs["Brick Width"].default_value = 46; _bk.inputs["Row Height"].default_value = 28
_bk.inputs["Mortar Size"].default_value = 1.6; _bk.inputs["Color1"].default_value = (0, 0, 0, 1); _bk.inputs["Color2"].default_value = (1, 1, 1, 1); _bk.offset = 0.37
_tc = _g.nodes.new("ShaderNodeTexCoord"); _g.links.new(_tc.outputs["Object"], _bk.inputs[0])
_cr = _g.nodes.new("ShaderNodeValToRGB"); _el = _cr.color_ramp.elements; _cr.color_ramp.interpolation = "CONSTANT"
_el[0].position = 0.0; _el[0].color = (0.11, 0.19, 0.05, 1); _el[1].position = 0.3; _el[1].color = (0.24, 0.28, 0.08, 1)
for _p, _c in ((0.55, (0.36, 0.33, 0.14, 1)), (0.75, (0.16, 0.25, 0.06, 1)), (0.9, (0.42, 0.34, 0.2, 1))):
    _n = _el.new(_p); _n.color = _c
_g.links.new(_bk.outputs["Color"], _cr.inputs[0])
_mx = _g.nodes.new("ShaderNodeMix"); _mx.data_type = "RGBA"; _g.links.new(_bk.outputs["Fac"], _mx.inputs[0]); _g.links.new(_cr.outputs[0], _mx.inputs[6]); _g.links.new(_src, _mx.inputs[7])
_mul = _g.nodes.new("ShaderNodeMix"); _mul.data_type = "RGBA"; _mul.blend_type = "MULTIPLY"; _mul.inputs[0].default_value = 0.55
_g.links.new(_mx.outputs[2], _mul.inputs[6]); _g.links.new(_src, _mul.inputs[7]); _g.links.new(_mul.outputs[2], _b.inputs["Base Color"])

# ------------------------------------------------------------------ geometry helpers
def mesh_obj(name, bm, mat, coll=None):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if isinstance(mat, list):
        for m in mat: me.materials.append(m)
    else:
        me.materials.append(mat)
    ob = bpy.data.objects.new(name, me); (coll or COLL).objects.link(ob); return ob

def box(name, sx, sy, sz, x, y, z, mat, coll=None, bevel=0.0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co.x = v.co.x * sx + x; v.co.y = v.co.y * sy + y; v.co.z = v.co.z * sz + z + sz / 2
    if bevel:
        bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bevel, segments=1, affect="EDGES")
    return mesh_obj(name, bm, mat, coll)

def add_box(bm, sx, sy, sz, x, y, z, mi=0):
    r = bmesh.ops.create_cube(bm, size=1.0)
    for v in r["verts"]:
        v.co.x = v.co.x * sx + x; v.co.y = v.co.y * sy + y; v.co.z = v.co.z * sz + z + sz / 2
    for fc in {f for v in r["verts"] for f in v.link_faces}:
        fc.material_index = mi

def merlon_mesh(name, w=2.0, d=0.9, mat=None):
    """the stepped crenel of Mesopotamian walls: three steps up to a point"""
    bm = bmesh.new()
    for k, (ww, hh) in enumerate(((1.0, 0.6), (0.66, 0.55), (0.33, 0.55))):
        add_box(bm, w * ww, d, hh, 0, 0, sum(x[1] for x in ((1.0, 0.6), (0.66, 0.55), (0.33, 0.55))[:k]))
    ob = mesh_obj(name, bm, mat, HIDE); ob.location = (0, 0, -3000); return ob

def attr_out(node):
    """the Named Attribute node keeps an output per data type under one name: the one in use is the enabled one"""
    return [o for o in node.outputs if o.name == "Attribute" and o.enabled][0]

def instancer(name, pts, src, coll_mode=False):
    """points with rot (euler xyz), scl (xyz) and var (which child, for a collection) set as attributes, drawn as instances of src"""
    me = bpy.data.meshes.new(name); me.from_pydata([p[0] for p in pts], [], [])
    for nm, tp in (("rot", "FLOAT_VECTOR"), ("scl", "FLOAT_VECTOR"), ("var", "INT")):
        me.attributes.new(nm, tp, "POINT")
    # written only once all exist, each by name afresh: adding an attribute moves the others' storage
    me.attributes["rot"].data.foreach_set("vector", [c for p in pts for c in p[1]])
    me.attributes["scl"].data.foreach_set("vector", [c for p in pts for c in p[2]])
    me.attributes["var"].data.foreach_set("value", [(p[3] if len(p) > 3 else 0) for p in pts])
    ob = bpy.data.objects.new(name, me); COLL.objects.link(ob)
    ng = bpy.data.node_groups.new(name + "_gn", "GeometryNodeTree")
    ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry"); ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N, L = ng.nodes, ng.links
    gi, go = N.new("NodeGroupInput"), N.new("NodeGroupOutput")
    iop = N.new("GeometryNodeInstanceOnPoints")
    if coll_mode:
        ci = N.new("GeometryNodeCollectionInfo"); ci.inputs["Collection"].default_value = src; ci.inputs["Separate Children"].default_value = True; ci.inputs["Reset Children"].default_value = True
        L.new(ci.outputs[0], iop.inputs["Instance"]); iop.inputs["Pick Instance"].default_value = True
        nv = N.new("GeometryNodeInputNamedAttribute"); nv.data_type = "INT"; nv.inputs["Name"].default_value = "var"; L.new(attr_out(nv), iop.inputs["Instance Index"])
    else:
        oi = N.new("GeometryNodeObjectInfo"); oi.inputs["Object"].default_value = src; L.new(oi.outputs["Geometry"], iop.inputs["Instance"])
    nr = N.new("GeometryNodeInputNamedAttribute"); nr.data_type = "FLOAT_VECTOR"; nr.inputs["Name"].default_value = "rot"
    e2r = N.new("FunctionNodeEulerToRotation"); L.new(attr_out(nr), e2r.inputs[0]); L.new(e2r.outputs[0], iop.inputs["Rotation"])
    ns = N.new("GeometryNodeInputNamedAttribute"); ns.data_type = "FLOAT_VECTOR"; ns.inputs["Name"].default_value = "scl"; L.new(attr_out(ns), iop.inputs["Scale"])
    L.new(gi.outputs[0], iop.inputs["Points"]); L.new(iop.outputs[0], go.inputs[0])
    mod = ob.modifiers.new("inst", "NODES"); mod.node_group = ng
    return ob

# ------------------------------------------------------------------ the ground, the moat, the fields beyond
def plane(name, sx, sy, x, y, z, mat):
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5)
    for v in bm.verts:
        v.co.x = v.co.x * sx + x; v.co.y = v.co.y * sy + y; v.co.z = z
    return mesh_obj(name, bm, mat)
plane("ground", 8000, 6526, 0, 3237, 0, M["ground"])
plane("moat", 4000, 46, 0, -52, -0.6, M["water"])
box("moat_bank_out", 4000, 3, 1.4, 0, -76.5, -1.2, M["sand"])
box("moat_bank_in", 4000, 3, 1.4, 0, -27.5, -1.2, M["mud"])
box("moat_bed", 4000, 50, 0.3, 0, -52, -1.6, M["sand"])
plane("ground_out", 8000, 3000, 0, -78 - 1500, 0, M["ground"])     # the land beyond the moat; the moat lies in the slot between

# ------------------------------------------------------------------ the walls of the city along the moat, with towers and stepped crenels
MER = merlon_mesh("merlon", mat=M["mud"]); MERB = merlon_mesh("merlon_blue", mat=M["glazeplain"])
mer_pts, merb_pts = [], []
def wall(x0, x1, y, h, t, tower_every=20, tower_w=7, tower_h=None, blue_top=False):
    box(f"wall_{x0}_{y}", x1 - x0, t, h, (x0 + x1) / 2, y, 0, M["mud"], bevel=0.05)
    xn = x0 + 2.5
    while xn < x1 - 2.5:                                  # the buttresses of the curtain wall, standing out a little, their shadows between
        box(f"butt_{xn}_{y}", 1.6, 0.45, h - 0.6, xn, y - t / 2 - 0.22, 0, M["mud"]); xn += 5
    if blue_top:
        box(f"wallband_{x0}_{y}", x1 - x0, t + 0.2, 1.1, (x0 + x1) / 2, y, h - 1.1, M["glazeplain"])
    xs = x0
    while xs <= x1:
        th = tower_h or h + 4
        box(f"tower_{xs}_{y}", tower_w, t + 4, th, xs, y - 2, 0, M["mud"], bevel=0.06)
        for q in (-1, 1):
            box(f"tbutt_{xs}_{y}_{q}", 1.4, 0.4, th - 0.5, xs + q * tower_w * 0.28, y - 2 - (t + 4) / 2 - 0.2, 0, M["mud"])
        for k in range(int(tower_w / 2.2)):
            (merb_pts if blue_top else mer_pts).append(((xs - tower_w / 2 + 1.1 + k * 2.2, y - 2 - (t + 4) / 2 + 0.45, th), (0, 0, 0), (1, 1, 1)))
        xs += tower_every
    n = int((x1 - x0) / 2.2)
    for k in range(n):
        (merb_pts if blue_top else mer_pts).append(((x0 + 1.1 + k * 2.2, y - t / 2 + 0.45, h), (0, 0, 0), (1, 1, 1)))
# the outer wall (Nebuchadnezzar's double wall), left and right of the gate
for (a, b2) in ((-1400, -24), (24, 1400)):
    wall(a, b2, -22, 12, 7, blue_top=False)
    wall(a, b2, -6, 16, 7, tower_every=20, blue_top=True)

# ------------------------------------------------------------------ the Ishtar Gate: the outer gate, the inner gate behind it, the passage
def gate_block(name, sx, sy, sz, x, y):
    return box(name, sx, sy, sz, x, y, 0, M["glaze"], bevel=0.04)
# outer gate: two towers flanking the arch, the front wall between them
for sd in (-1, 1):
    gate_block(f"og_tower_{sd}", 9, 14, 18, sd * 10.5, -24)
    gate_block(f"og_wall_{sd}", 8, 10, 15, sd * 22, -22)
gate_block("og_front", 12.5, 10, 15, 0, -22)
# inner gate: taller, set back
for sd in (-1, 1):
    gate_block(f"ig_tower_{sd}", 11, 18, 28, sd * 12.5, -4)
    gate_block(f"ig_wall_{sd}", 10, 12, 24, sd * 26, -2)
gate_block("ig_front", 15, 12, 24, 0, -2)
# the arched passages, cut as dark recesses with round heads
def arch(name, w, h, x, y, depth):
    box(name + "_hole", w, depth, h - w / 2, x, y, 0, M["dark"])
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=w / 2, radius2=w / 2, depth=depth)
    for v in bm.verts:
        v.co = Vector((v.co.x, v.co.z, v.co.y))
    ob = mesh_obj(name + "_head", bm, M["dark"]); ob.location = (x, y, h - w / 2)
arch("og_arch", 5.2, 11.5, 0, -27.1, 0.5)
arch("ig_arch", 6.0, 16.0, 0, -11.1, 0.5)
# the stepped crenels of the gate, blue, and gold horns at the tower corners (as the reconstructions show)
for (cx, cy, w2, d2, h2) in ((-10.5, -24, 9, 14, 18), (10.5, -24, 9, 14, 18), (0, -22, 12.5, 10, 15), (-22, -22, 8, 10, 15), (22, -22, 8, 10, 15),
                             (-12.5, -4, 11, 18, 28), (12.5, -4, 11, 18, 28), (0, -2, 15, 12, 24), (-26, -2, 10, 12, 24), (26, -2, 10, 12, 24)):
    for k in range(int(w2 / 1.5)):
        merb_pts.append(((cx - w2 / 2 + 0.75 + k * 1.5, cy - d2 / 2 + 0.35, h2), (0, 0, 0), (1, 1, 1)))
for sd in (-1, 1):
    for (cx, cy, h2) in ((sd * 10.5, -31, 18), (sd * 12.5, -13, 28)):
        box(f"horn_{cx}_{cy}", 0.6, 0.6, 2.2, cx + sd * 4.2, cy, h2, M["gold"])
if NIGHT:
    for sd in (-1, 1):
        box(f"torch_{sd}", 0.5, 0.5, 0.8, sd * 3.6, -27.6, 6, M["lamp"])

# ------------------------------------------------------------------ the Processional Way: paved, between blue-banded walls, into the city
plane("procession", 22, 1400, 0, 700, 0.05, M["pave"])
for sd in (-1, 1):
    box(f"pw_wall_{sd}", 5, 1400, 11, sd * 13.5, 700, 0, M["mud"], bevel=0.05)
    box(f"pw_band_{sd}", 5.2, 1400, 3.2, sd * 13.5, 700, 6.4, M["glaze"])
    for k in range(0, 1400, 2):
        merb_pts.append(((sd * 13.5, 4 + k, 11), (0, 0, math.pi / 2), (1, 1, 1)))

# ------------------------------------------------------------------ houses: flat roofs and parapets round inner courts, beams showing, doors dark
HV = bpy.data.collections.new("house_variants"); HIDE.children.link(HV)
def house_variant(i):
    bm = bmesh.new(); r = random.Random(100 + i)
    W, D, H = r.uniform(9, 18), r.uniform(9, 18), (r.uniform(4.5, 6.5) if r.random() < 0.6 else r.uniform(8, 11))
    court = r.random() < 0.8
    t = 2.4
    if court:
        add_box(bm, W, t, H, 0, -D / 2 + t / 2, 0); add_box(bm, W, t, H, 0, D / 2 - t / 2, 0)
        add_box(bm, t, D - 2 * t, H, -W / 2 + t / 2, 0, 0); add_box(bm, t, D - 2 * t, H, W / 2 - t / 2, 0, 0)
    else:
        add_box(bm, W, D, H, 0, 0, 0)
    for (px, py, pw, pd) in ((0, -D / 2 + 0.15, W, 0.3), (0, D / 2 - 0.15, W, 0.3), (-W / 2 + 0.15, 0, 0.3, D), (W / 2 - 0.15, 0, 0.3, D)):
        add_box(bm, pw, pd, 0.8, px, py, H)                                  # the parapet round the roof
    if r.random() < 0.6:
        rw = r.uniform(3, 5); add_box(bm, rw, rw, 2.6, r.uniform(-W / 4, W / 4), -D / 2 + rw / 2 + 0.4, H)   # a room on the roof
    add_box(bm, 1.4, 0.3, 2.4, r.uniform(-W / 3, W / 3), -D / 2 - 0.05, 0, 1)                       # the door
    for k in range(int(W / 1.6)):
        add_box(bm, 0.22, 0.7, 0.22, -W / 2 + 0.8 + k * 1.6, -D / 2 - 0.3, H - 0.7, 2)               # the ends of the roof beams
    me = bpy.data.meshes.new(f"house{i}"); bm.to_mesh(me); bm.free()
    for m in (M["plaster"], M["dark"], M["wood"]):
        me.materials.append(m)
    ob = bpy.data.objects.new(f"house{i}", me); HV.objects.link(ob); ob.location = (0, 0, -3000); return ob
for i in range(16):
    house_variant(i)
hp = []
for gx in range(-1100, 1100, 17):
    for gy in range(30, 1500, 17):
        if abs(gx) < 24 or (gx % 120) < 14 or (gy % 140) < 12:
            continue                                                       # the Processional Way, the main streets
        if (gx + 230) ** 2 / 110 ** 2 + (gy - 150) ** 2 / 80 ** 2 < 1:      # the terraced gardens
            continue
        if abs(gx - 300) < 90 and abs(gy - 900) < 90:                       # Etemenanki's precinct
            continue
        if R.random() < 0.18:
            continue
        s = R.uniform(0.7, 1.2)
        hp.append(((gx + R.uniform(-1.5, 1.5), gy + R.uniform(-1.5, 1.5), 0), (0, 0, R.choice((0, math.pi / 2, math.pi, -math.pi / 2))), (s, s, R.uniform(0.85, 1.2)), R.randrange(16)))
for gx in range(-1400, 1400, 23):                                            # a few farmsteads far out to the sides only
    for gy in range(-600, -90, 23):
        if abs(gx) < 520 or R.random() < 0.8:
            continue
        s = R.uniform(0.7, 1.0)
        hp.append(((gx + R.uniform(-4, 4), gy + R.uniform(-4, 4), 0), (0, 0, R.choice((0, math.pi / 2))), (s, s, s), R.randrange(16)))
TEMPLES = [(-520, 420), (420, 330), (-760, 820), (640, 640), (-300, 1050), (120, 520), (880, 1000), (-980, 360), (360, 1250), (-620, 1300)]
for (tx, ty) in TEMPLES:
    tw, td, th = R.uniform(34, 52), R.uniform(30, 46), R.uniform(10, 14)
    box(f"temple_{tx}", tw, td, th, tx, ty, 0, M["mud"], bevel=0.06); box(f"templeband_{tx}", tw + 0.3, td + 0.3, 1.4, tx, ty, th - 1.4, M["glazeplain"])
    box(f"templecella_{tx}", tw * 0.4, td * 0.4, th + 6, tx, ty + td * 0.15, 0, M["mud"]); box(f"templedoor_{tx}", 3.0, 0.4, 6.5, tx, ty - td / 2 - 0.15, 0, M["dark"])
    for k in range(int(tw / 2.2)):
        merb_pts.append(((tx - tw / 2 + 1.1 + k * 2.2, ty - td / 2 + 0.45, th), (0, 0, 0), (1, 1, 1)))
hp = [h_ for h_ in hp if not any(abs(h_[0][0] - tx) < 34 and abs(h_[0][1] - ty) < 30 for (tx, ty) in TEMPLES)]
instancer("houses", hp, HV, coll_mode=True)
instancer("merlons", mer_pts, MER); instancer("merlons_blue", merb_pts, MERB)

# ------------------------------------------------------------------ date palms: a curved ringed trunk, a crown of arching fronds
PV = bpy.data.collections.new("palm_variants"); HIDE.children.link(PV)
def palm_variant(i):
    r = random.Random(300 + i); H = r.uniform(11, 17); lean = r.uniform(-0.12, 0.12)
    bm = bmesh.new(); segs = 10; ring = 10
    prev = None
    for k in range(segs + 1):
        t = k / segs; z = t * H; xo = lean * H * t * t; rad = 0.42 - 0.12 * t
        cur = [bm.verts.new((xo + math.cos(a * 2 * math.pi / ring) * rad, math.sin(a * 2 * math.pi / ring) * rad, z)) for a in range(ring)]
        if prev:
            for a in range(ring):
                bm.faces.new((prev[a], prev[(a + 1) % ring], cur[(a + 1) % ring], cur[a]))
        prev = cur
    top = Vector((lean * H, 0, H))
    nf = r.randint(28, 34)
    for j in range(nf):
        az = j * 2 * math.pi / nf + r.uniform(-0.1, 0.1); up = r.uniform(-0.15, 0.95) if j % 3 else r.uniform(-0.7, -0.2)
        Lf, Wf = r.uniform(4.6, 6.0), 1.25
        steps = 8; pts = []
        for k in range(steps + 1):
            t = k / steps; el = up - t * t * 1.4
            d = Vector((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el)))
            pts.append(top + d * (t * Lf) if k == 0 else pts[-1] + d * (Lf / steps))
        side = Vector((-math.sin(az), math.cos(az), 0))
        vs = []
        for k, p in enumerate(pts):
            t = k / steps; ww = Wf * (0.4 + 0.6 * math.sin(min(1, t * 1.15) * math.pi * 0.95))
            vs.append((bm.verts.new(p - side * ww), bm.verts.new(p + side * ww)))
        for k in range(steps):
            fc = bm.faces.new((vs[k][0], vs[k][1], vs[k + 1][1], vs[k + 1][0])); fc.material_index = 1 if up > -0.5 else 2
    for j in range(5):                                                       # the dates, hanging in orange clusters
        az = r.uniform(0, 6.28); c = top + Vector((math.cos(az) * 0.9, math.sin(az) * 0.9, -0.9))
        res = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.45)
        for v in res["verts"]:
            v.co += c
        for fc in {f for v in res["verts"] for f in v.link_faces}:
            fc.material_index = 3
    me = bpy.data.meshes.new(f"palm{i}"); bm.to_mesh(me); bm.free()
    me.materials.append(M["bark"]); me.materials.append(M["frond"]); me.materials.append(M["deadfrond"]); me.materials.append(M["dates"])
    # the frond picture runs along each leaf from base to tip
    uvl = me.uv_layers.new();
    for poly in me.polygons:
        if poly.material_index == 1:
            idx = list(poly.loop_indices)
            for n, li in enumerate(idx):
                vi = me.loops[li].vertex_index
                uvl.data[li].uv = (0.0 if n in (0, 3) else 1.0, 0.0 if n in (0, 1) else 1.0)
    ob = bpy.data.objects.new(f"palm{i}", me); PV.objects.link(ob); ob.location = (0, 0, -3000)
    return ob
for i in range(6):
    palm_variant(i)
pp = []
def palm_at(x, y, z=0, s=None):
    s = s or R.uniform(0.8, 1.2); pp.append(((x, y, z), (0, 0, R.uniform(0, 6.28)), (s, s, s), R.randrange(6)))
for k in range(2600):                                                        # among the houses, thicker near the gate and the gardens
    x, y = R.uniform(-1100, 1100), R.uniform(30, 1500)
    if abs(x) < 20:
        continue
    palm_at(x, y)
for k in range(2600):                                                        # the groves beyond the moat, the avenue to the gate left open
    x, y = R.uniform(-1500, 1500), R.uniform(-800, -84)
    if abs(x) < 16:
        continue
    palm_at(x, y)
box("causeway", 14, 54, 1.0, 0, -52, -0.4, M["mud"], bevel=0.05)
for sd in (-1, 1):
    box(f"causeway_wall_{sd}", 0.8, 54, 1.4, sd * 6.6, -52, 0.6, M["mud"])
plane("avenue", 14, 700, 0, -430, 0.04, M["pave"])
for x in range(-1400, 1400, 9):                                              # a row along the outer bank of the moat
    palm_at(x + R.uniform(-3, 3), -80 - R.uniform(0, 6))
# fix the frond UVs: each strip's quad k carries the v range of its step
for ob in PV.objects:
    me = ob.data; uvl = me.uv_layers[0]
    leaf = [p for p in me.polygons if p.material_index == 1]
    for j, poly in enumerate(leaf):
        k = j % 8
        for n, li in enumerate(poly.loop_indices):
            u = 0.0 if n in (0, 3) else 1.0
            v = 1.0 - (k + (0 if n in (0, 1) else 1)) / 8.0    # the picture's base is at its top
            uvl.data[li].uv = (u, v)

# ------------------------------------------------------------------ the terraced gardens (the Hanging Gardens of the stories), left of the gate
GX, GY = -230, 150
for k, (w3, d3, h3) in enumerate(((180, 120, 9), (150, 98, 9), (120, 78, 9), (90, 58, 9), (62, 40, 8))):
    z0 = sum(x[2] for x in ((180, 120, 9), (150, 98, 9), (120, 78, 9), (90, 58, 9), (62, 40, 8))[:k])
    box(f"terrace{k}", w3, d3, h3, GX, GY, z0, M["mud"], bevel=0.08)
    box(f"terracetop{k}", w3 - 1, d3 - 1, 0.4, GX, GY, z0 + h3, M["ground"])
    box(f"terraceband{k}", w3 + 0.2, d3 + 0.2, 1.0, GX, GY, z0 + h3 - 1.0, M["glazeplain"])
    for j in range(int(w3 / 4)):                                              # palms on each terrace, and the arches of the vaults below
        for rr in range(2):
            palm_at(GX - w3 / 2 + 2 + j * 4 + R.uniform(-1, 1), GY - d3 / 2 + 2.5 + rr * 5 + R.uniform(0, 2), z0 + h3, R.uniform(0.5, 0.85))
    for j in range(int(w3 / 6)):
        box(f"vault{k}_{j}", 2.4, 0.4, h3 * 0.55, GX - w3 / 2 + 3 + j * 6, GY - d3 / 2 - 0.05, z0, M["dark"])
    for j in range(int(w3 / 5)):                                              # green hanging over each edge
        box(f"hang{k}_{j}", R.uniform(3.5, 5.5), 1.4, R.uniform(3.5, 6.5), GX - w3 / 2 + 2 + j * 5, GY - d3 / 2 - 0.4, z0 + h3 - 6.0, M["leaf"])
for k in range(5200):
    x, y = R.uniform(-2600, 2600), R.uniform(1500, 3600)
    palm_at(x, y)
for k in range(1400):                                                        # thick along the river's banks
    x = R.uniform(-3000, 3000); yr = 2150 + x * 0.12
    palm_at(x, yr + R.choice((-1, 1)) * R.uniform(95, 160))
_rv = plane("euphrates", 7000, 170, 0, 2150, 0.06, M["water"]); _rv.rotation_euler = (0, 0, math.atan(0.12))
instancer("palms", pp, PV, coll_mode=True)

# ------------------------------------------------------------------ Etemenanki: seven stages, the great stair, the blue shrine on top
ZX, ZY = 300, 900
z0 = 0
for k, (s3, h3) in enumerate(((91, 33), (78, 18), (60, 6), (51, 6), (42, 6), (33, 6))):
    box(f"zig{k}", s3, s3, h3, ZX, ZY, z0, M["mud"], bevel=0.1)
    for j in range(int(s3 / 6)):                                             # the buttresses that pattern each face
        box(f"zbut{k}_{j}", 2.2, 1.0, h3, ZX - s3 / 2 + 3 + j * 6, ZY - s3 / 2 - 0.5, z0, M["mud"])
    z0 += h3
box("shrine", 24, 21, 15, ZX, ZY, z0, M["glaze"], bevel=0.05)
box("shrine_door", 3.2, 0.4, 6, ZX, ZY - 10.6, z0, M["dark"])
def ramp(name, w, x, y0, y1, h, mat):
    """a wedge rising from the ground at y0 to height h at y1: the stairs"""
    bm = bmesh.new(); V = [bm.verts.new(c) for c in ((x - w / 2, y0, 0), (x + w / 2, y0, 0), (x + w / 2, y1, 0), (x - w / 2, y1, 0), (x - w / 2, y1, h), (x + w / 2, y1, h))]
    for fv in ((0, 1, 2, 3), (0, 3, 4), (1, 5, 2), (0, 4, 5, 1), (3, 2, 5, 4)):
        bm.faces.new([V[i] for i in fv])
    return mesh_obj(name, bm, mat)
for sd in (-1, 0, 1):
    ramp(f"stair{sd}", 9.5 if sd == 0 else 6, ZX + sd * 22, ZY - 45.5 - 72, ZY - 45.5, 33 if sd else 51, M["mud"])
if NIGHT:
    box("shrine_fire", 2, 2, 1.4, ZX, ZY - 11, z0 + 0.2, M["lamp"])

# ------------------------------------------------------------------ the sky, the sun, the camera
world = bpy.data.worlds.new("sky"); SC.world = world; world.use_nodes = True; wn = world.node_tree
env = wn.nodes.new("ShaderNodeTexEnvironment"); env.image = img(HDRI)
mp = wn.nodes.new("ShaderNodeMapping"); tcw = wn.nodes.new("ShaderNodeTexCoord"); mp.inputs["Rotation"].default_value = (0, 0, math.radians(-38))
wn.links.new(tcw.outputs["Generated"], mp.inputs[0]); wn.links.new(mp.outputs[0], env.inputs[0])
bg = wn.nodes["Background"]
# what the camera sees: the same photographed sky turned to its finest side (full cumulus on deep blue); what lights the scene: that sky
# turned so its own sun agrees with the sun lamp (set below). Mixed by the light path: camera rays see the first, every other ray the second.
env_view = wn.nodes.new("ShaderNodeTexEnvironment"); env_view.image = env.image
mpv = wn.nodes.new("ShaderNodeMapping"); mpv.inputs["Rotation"].default_value = (0, 0, math.radians(0)); wn.links.new(tcw.outputs["Generated"], mpv.inputs[0]); wn.links.new(mpv.outputs[0], env_view.inputs[0])
lp = wn.nodes.new("ShaderNodeLightPath"); skymix = wn.nodes.new("ShaderNodeMix"); skymix.data_type = "RGBA"
cool = wn.nodes.new("ShaderNodeMix"); cool.data_type = "RGBA"; cool.blend_type = "MULTIPLY"; cool.inputs[0].default_value = 1.0; cool.inputs[7].default_value = (0.62, 0.68, 0.8, 1)
wn.links.new(env.outputs[0], cool.inputs[6])     # the sky's light into the shadows, a little cooler and softer than the sun
wn.links.new(lp.outputs["Is Camera Ray"], skymix.inputs[0]); wn.links.new(cool.outputs[2], skymix.inputs[6]); wn.links.new(env_view.outputs[0], skymix.inputs[7])
wn.links.new(skymix.outputs[2], bg.inputs[0])
bg.inputs[1].default_value = 0.08 if NIGHT else 1.0
if NIGHT:
    hs = wn.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = 0.4
    tint = wn.nodes.new("ShaderNodeMix"); tint.data_type = "RGBA"; tint.blend_type = "MULTIPLY"; tint.inputs[0].default_value = 1; tint.inputs[7].default_value = (0.35, 0.45, 0.9, 1)
    wn.links.new(env.outputs[0], hs.inputs["Color"]); wn.links.new(hs.outputs[0], tint.inputs[6]); wn.links.new(tint.outputs[2], bg.inputs[0])
def hdri_sun_azimuth(im):
    """the brightest pixel of the photographed sky (its sun), as an azimuth in Blender's equirectangular frame"""
    import numpy as np
    w2, h2 = im.size; px = np.empty(w2 * h2 * 4, dtype=np.float32); im.pixels.foreach_get(px); px = px.reshape(h2, w2, 4)
    lum = px[..., 0] * 0.2126 + px[..., 1] * 0.7152 + px[..., 2] * 0.0722; iy, ix = np.unravel_index(np.argmax(lum), lum.shape)
    return math.pi - 2 * math.pi * (ix + 0.5) / w2
sun = bpy.data.lights.new("sun", "SUN"); sun.energy = 0.25 if NIGHT else 7.5; sun.angle = math.radians(0.6)
sun.color = (0.6, 0.7, 1.0) if NIGHT else (1.0, 0.76, 0.52)
so = bpy.data.objects.new("sun", sun); COLL.objects.link(so)
so.rotation_euler = Euler((math.radians(74 if not NIGHT else 40), 0, math.radians(-50)), "XYZ")      # low: long shadows, golden       # late afternoon, low from the left: the towers' shadows fall across the walls
cam = bpy.data.cameras.new("cam"); cam.lens = 22; cam.sensor_width = 36; cam.clip_end = 12000
co = bpy.data.objects.new("cam", cam); COLL.objects.link(co); SC.camera = co
_ld = so.rotation_euler.to_matrix() @ Vector((0, 0, -1)); _to_sun = -_ld
_theta = hdri_sun_azimuth(env.image) - math.atan2(_to_sun.y, _to_sun.x)
mp.inputs["Rotation"].default_value = (0, 0, _theta)
print("SKY TURNED", round(math.degrees(_theta), 1))
co.location = (26, -300, 90)
co.rotation_euler = Euler((math.radians(83), 0, math.radians(6)), "XYZ")
cam.shift_x = -0.05

# ------------------------------------------------------------------ the render, and the haze of distance in the compositor
SC.render.engine = "CYCLES"; cy = SC.cycles; cy.device = "CPU"; cy.samples = SAMP; cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.02
cy.use_denoising = True; cy.denoiser = "OPENIMAGEDENOISE"; cy.max_bounces = 4 if PREVIEW else 6; cy.transparent_max_bounces = 8; cy.diffuse_bounces = 2 if PREVIEW else 3
SC.render.resolution_x, SC.render.resolution_y, SC.render.resolution_percentage = RW, RH, 100
SC.render.film_transparent = False; SC.view_settings.view_transform = "AgX"; SC.view_settings.look = "AgX - Punchy"
SC.view_settings.exposure = 0.6 if NIGHT else 0.4
vl = SC.view_layers[0]; vl.use_pass_mist = True; vl.use_pass_z = True
world.mist_settings.start = 400; world.mist_settings.depth = 3000; world.mist_settings.falloff = "QUADRATIC"
SC.use_nodes = True; ct = SC.node_tree; ct.nodes.clear()
rl = ct.nodes.new("CompositorNodeRLayers"); comp = ct.nodes.new("CompositorNodeComposite")
mix = ct.nodes.new("CompositorNodeMixRGB"); mix.blend_type = "MIX"; mix.inputs[2].default_value = (0.36, 0.4, 0.62, 1) if NIGHT else (0.72, 0.8, 0.9, 1)
mm = ct.nodes.new("CompositorNodeMath"); mm.operation = "MULTIPLY"; mm.inputs[1].default_value = 0.32
geo = ct.nodes.new("CompositorNodeMath"); geo.operation = "LESS_THAN"; geo.inputs[1].default_value = 1.0e5     # the land, not the sky
m2 = ct.nodes.new("CompositorNodeMath"); m2.operation = "MULTIPLY"
ct.links.new(rl.outputs["Depth"], geo.inputs[0]); ct.links.new(rl.outputs["Mist"], mm.inputs[0]); ct.links.new(mm.outputs[0], m2.inputs[0]); ct.links.new(geo.outputs[0], m2.inputs[1])
ct.links.new(m2.outputs[0], mix.inputs[0]); ct.links.new(rl.outputs["Image"], mix.inputs[1])
# the grade a photographer would give a late afternoon: a little warmth in the light, a little more colour
cb = ct.nodes.new("CompositorNodeColorBalance"); cb.correction_method = "LIFT_GAMMA_GAIN"
cb.gain = (1.07, 1.0, 0.9) if not NIGHT else (0.95, 0.98, 1.06); cb.lift = (1.0, 1.0, 1.02)
hsvn = ct.nodes.new("CompositorNodeHueSat"); hsvn.inputs["Saturation"].default_value = 1.18 if not NIGHT else 1.0
ct.links.new(mix.outputs[0], cb.inputs[1]); ct.links.new(cb.outputs[0], hsvn.inputs["Image"]); ct.links.new(hsvn.outputs[0], comp.inputs[0])
SC.render.image_settings.file_format = "PNG"; SC.render.filepath = OUT
bpy.ops.render.render(write_still=True)
print("RENDERED", OUT)
