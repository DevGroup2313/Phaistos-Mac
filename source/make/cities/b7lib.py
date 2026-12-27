"""Babylon, seventh version (8 December 2026): materials and makers. Imported by babylon7.py inside Blender.

Her words on the sixth: "It looks pixalated and like a bunch of lego blocks ... This is beneath standards, please redo it." and "The water
does not even make any sense ... This does not look real or even 3D". So nothing here is a bare box: every wall is lime-plastered mud brick
with softened edges, a parapet, a slight batter and the marks of weather; houses carry doors, windows, beams, balconies, awnings and the
life of their roofs; the palms are real date palms (fronds of leaflets in a V, old fronds hanging, dates); the gardens are planted with
scanned trees and shrubs (Poly Haven, CC0); the Ishtar Gate wears its glazed bricks with aurochs, dragons and rosettes (tex7.py)."""
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix, Euler

HERE = os.path.dirname(os.path.abspath(__file__))
PH = "/home/user/tools/assets/tex"
MODELS = "/home/user/tools/assets/models"
T7 = os.path.join(HERE, "tex7")

# ------------------------------------------------------------------ materials
def img(path, nc=False):
    im = bpy.data.images.load(path, check_existing=True)
    if nc:
        im.colorspace_settings.name = "Non-Color"
    return im


def new_mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    return m, nt, out


def wpos(nt, scale):
    """the world position divided by scale (metres a repeat): every mesh here is built in world space, so no unwrapping is needed"""
    g = nt.nodes.new("ShaderNodeNewGeometry"); vm = nt.nodes.new("ShaderNodeVectorMath"); vm.operation = "SCALE"
    vm.inputs["Scale"].default_value = 1.0 / scale; nt.links.new(g.outputs["Position"], vm.inputs[0]); return vm.outputs[0]


def boxtex(nt, path, vec, nc=False, blend=0.3):
    t = nt.nodes.new("ShaderNodeTexImage"); t.image = img(path, nc); t.projection = "BOX"; t.projection_blend = blend
    nt.links.new(vec, t.inputs[0]); return t


def mix_rgb(nt, a, b, blend="MULTIPLY", fac=1.0):
    m = nt.nodes.new("ShaderNodeMix"); m.data_type = "RGBA"; m.blend_type = blend; m.inputs[0].default_value = fac
    for sock, src in ((6, a), (7, b)):
        if isinstance(src, tuple):
            m.inputs[sock].default_value = src
        else:
            nt.links.new(src, m.inputs[sock])
    return m.outputs[2]


def maprange(nt, src, a, b, c, d, clamp=True):
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.clamp = clamp
    for k, v in (("From Min", a), ("From Max", b), ("To Min", c), ("To Max", d)):
        mr.inputs[k].default_value = v
    nt.links.new(src, mr.inputs["Value"]); return mr.outputs["Result"]


def hash_attr(nt, name="hid"):
    """a value 0..1 fixed for each part (its number, the face attribute name, hashed)"""
    at = nt.nodes.new("ShaderNodeAttribute"); at.attribute_type = "GEOMETRY"; at.attribute_name = name
    wn = nt.nodes.new("ShaderNodeTexWhiteNoise"); wn.noise_dimensions = "1D"; nt.links.new(at.outputs["Fac"], wn.inputs["W"])
    return wn.outputs["Value"]


def ramp(nt, src, stops, constant=True):
    """stops: [(position, (r, g, b))]"""
    r = nt.nodes.new("ShaderNodeValToRGB"); cr = r.color_ramp; cr.interpolation = "CONSTANT" if constant else "LINEAR"
    while len(cr.elements) < len(stops):
        cr.elements.new(0.5)
    for el, (p, c) in zip(cr.elements, stops):
        el.position = p; el.color = (c[0], c[1], c[2], 1.0)
    nt.links.new(src, r.inputs[0]); return r.outputs[0]


MOUND = None      # (where the ground starts to rise, over how far, how high): set by the scene, so a wall's foot is found on the rise
def foot_z(nt, sp, zfoot):
    """the height of the ground under a point: zfoot, or on the city's rise zfoot + A * t * (2 - t), t = (y - y0) / span clamped"""
    if not MOUND:
        return None
    y0, span, A = MOUND
    t = nt.nodes.new("ShaderNodeMapRange"); t.clamp = True; nt.links.new(sp.outputs["Y"], t.inputs["Value"])
    t.inputs["From Min"].default_value = y0; t.inputs["From Max"].default_value = y0 + span; t.inputs["To Min"].default_value = 0.0; t.inputs["To Max"].default_value = 1.0
    a = nt.nodes.new("ShaderNodeMath"); a.operation = "SUBTRACT"; a.inputs[0].default_value = 2.0; nt.links.new(t.outputs[0], a.inputs[1])
    b = nt.nodes.new("ShaderNodeMath"); b.operation = "MULTIPLY"; nt.links.new(t.outputs[0], b.inputs[0]); nt.links.new(a.outputs[0], b.inputs[1])
    c = nt.nodes.new("ShaderNodeMath"); c.operation = "MULTIPLY_ADD"; nt.links.new(b.outputs[0], c.inputs[0]); c.inputs[1].default_value = A; c.inputs[2].default_value = zfoot
    return c.outputs[0]


def weathered(nt, colour, zfoot, foot=1.6, dark=0.78, streak=0.10, mound=False):
    """darker at the foot of a wall (splash and dust) and faint streaks running down from its top; mound: the houses' walls, whose feet
    stand on the city's rise"""
    g = nt.nodes.new("ShaderNodeNewGeometry"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(g.outputs["Position"], sp.inputs[0])
    zf = foot_z(nt, sp, zfoot) if mound else None
    if zf is None:
        f = maprange(nt, sp.outputs["Z"], zfoot, zfoot + foot, dark, 1.0)
    else:   # on the rise: the height over the ground beneath
        dz = nt.nodes.new("ShaderNodeMath"); dz.operation = "SUBTRACT"; nt.links.new(sp.outputs["Z"], dz.inputs[0]); nt.links.new(zf, dz.inputs[1])
        f = maprange(nt, dz.outputs[0], 0.0, foot, dark, 1.0)
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.0; nz.inputs["Detail"].default_value = 3.0
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.4, 1.4, 0.12); nt.links.new(g.outputs["Position"], mp.inputs[0])
    nt.links.new(mp.outputs[0], nz.inputs["Vector"])
    s = maprange(nt, nz.outputs["Fac"], 0.45, 0.75, 1.0, 1.0 - streak)
    m = nt.nodes.new("ShaderNodeMath"); m.operation = "MULTIPLY"; nt.links.new(f, m.inputs[0]); nt.links.new(s, m.inputs[1])
    c = nt.nodes.new("ShaderNodeCombineColor"); [nt.links.new(m.outputs[0], c.inputs[i]) for i in range(3)]
    return mix_rgb(nt, colour, c.outputs[0])


def principled(nt, out):
    b = nt.nodes.new("ShaderNodeBsdfPrincipled"); nt.links.new(b.outputs[0], out.inputs[0]); return b


def mat_plaster(name, stops, zfoot, rough=0.9, scale=2.6, nor=0.55, mound=False):
    """lime-washed mud plaster: a colour for each house from its number, the plaster's own variation and relief, its weather"""
    m, nt, out = new_mat(name); b = principled(nt, out)
    col = ramp(nt, hash_attr(nt), stops)
    v = wpos(nt, scale)
    d = boxtex(nt, f"{PH}/clay_plaster_diff.jpg", v)
    bw = nt.nodes.new("ShaderNodeRGBToBW"); nt.links.new(d.outputs[0], bw.inputs[0])
    var0 = maprange(nt, bw.outputs[0], 0.25, 0.75, 0.86, 1.08)
    pz = nt.nodes.new("ShaderNodeTexNoise"); pz.inputs["Scale"].default_value = 0.42; pz.inputs["Detail"].default_value = 3.0
    nt.links.new(wpos(nt, 1.0), pz.inputs["Vector"]); pv = maprange(nt, pz.outputs["Fac"], 0.35, 0.68, 0.84, 1.06)
    vm = nt.nodes.new("ShaderNodeMath"); vm.operation = "MULTIPLY"; nt.links.new(var0, vm.inputs[0]); nt.links.new(pv, vm.inputs[1]); var = vm.outputs[0]
    vc = nt.nodes.new("ShaderNodeCombineColor"); [nt.links.new(var, vc.inputs[i]) for i in range(3)]
    c = mix_rgb(nt, col, vc.outputs[0])
    c = weathered(nt, c, zfoot, mound=mound)
    nt.links.new(c, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough
    n = boxtex(nt, f"{PH}/clay_plaster_nor.jpg", v, nc=True); nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = nor
    nt.links.new(n.outputs[0], nm.inputs["Color"])
    # the hand-laid wall's own unevenness, larger than the plaster's grain
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.9; nz.inputs["Detail"].default_value = 2.0
    nt.links.new(wpos(nt, 1.0), nz.inputs["Vector"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.18; bp.inputs["Distance"].default_value = 0.08
    nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(nm.outputs[0], bp.inputs["Normal"]); nt.links.new(bp.outputs[0], b.inputs["Normal"])
    return m


def mat_brick(name, tint, zfoot, scale=2.8, rough=0.92, wet_below=None, mound=False):
    """sun-dried and baked brick (clay_block_wall, Poly Haven), tinted; wet and dark at the river's edge where it meets the water"""
    m, nt, out = new_mat(name); b = principled(nt, out)
    v = wpos(nt, scale)
    d = boxtex(nt, f"{PH}/clay_block_wall_diff.jpg", v)
    hs = nt.nodes.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = 0.45; hs.inputs["Value"].default_value = 1.25
    nt.links.new(d.outputs[0], hs.inputs["Color"])
    vary = ramp(nt, hash_attr(nt), [(0.0, (0.95, 0.95, 0.95)), (0.5, (1.03, 1.02, 1.0))], constant=False)
    c = mix_rgb(nt, hs.outputs[0], tint); c = mix_rgb(nt, c, vary)
    c = weathered(nt, c, zfoot, foot=1.2, dark=0.82, streak=0.12, mound=mound)
    rgh = None
    if wet_below is not None:
        g = nt.nodes.new("ShaderNodeNewGeometry"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(g.outputs["Position"], sp.inputs[0])
        wet = maprange(nt, sp.outputs["Z"], wet_below, wet_below + 0.9, 0.42, 1.0)
        wc = nt.nodes.new("ShaderNodeCombineColor"); [nt.links.new(wet, wc.inputs[i]) for i in range(3)]
        c = mix_rgb(nt, c, wc.outputs[0])
        rgh = maprange(nt, sp.outputs["Z"], wet_below, wet_below + 0.9, 0.35, rough)
    nt.links.new(c, b.inputs["Base Color"])
    if rgh is not None:
        nt.links.new(rgh, b.inputs["Roughness"])
    else:
        b.inputs["Roughness"].default_value = rough
    n = boxtex(nt, f"{PH}/clay_block_wall_nor.jpg", v, nc=True); nm = nt.nodes.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = 0.8
    nt.links.new(n.outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"])
    return m


def mat_glaze(name, dim=0.8):
    """the Ishtar Gate's glazed bricks (tex7.py): a tile of 12 m laid by box projection"""
    m, nt, out = new_mat(name); b = principled(nt, out)
    v = wpos(nt, 12.0)
    d = boxtex(nt, os.path.join(T7, "ishtar_col.png"), v, blend=0.1)
    c = mix_rgb(nt, d.outputs[0], (dim, dim, dim * 1.02, 1.0))
    nt.links.new(c, b.inputs["Base Color"])
    r = boxtex(nt, os.path.join(T7, "ishtar_r.png"), v, nc=True, blend=0.1)
    rr = maprange(nt, r.outputs[0], 0.0, 1.0, 0.42, 0.9); nt.links.new(rr, b.inputs["Roughness"])
    h = boxtex(nt, os.path.join(T7, "ishtar_h.png"), v, nc=True, blend=0.1)
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.5; bp.inputs["Distance"].default_value = 0.02
    nt.links.new(h.outputs[0], bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"])
    b.inputs["Specular IOR Level"].default_value = 0.38
    return m


def mat_flat(name, colour, rough=0.8, metal=0.0, emit=None, spec=0.5):
    m, nt, out = new_mat(name); b = principled(nt, out)
    b.inputs["Base Color"].default_value = (*colour, 1.0); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    b.inputs["Specular IOR Level"].default_value = spec
    if emit:
        b.inputs["Emission Color"].default_value = (*emit[0], 1.0); b.inputs["Emission Strength"].default_value = emit[1]
    return m


def mat_hashed(name, stops, rough=0.85, sheen=0.0, attr="hid"):
    """one colour for each part, chosen by its number from a few"""
    m, nt, out = new_mat(name); b = principled(nt, out)
    nt.links.new(ramp(nt, hash_attr(nt, attr), stops), b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough
    if sheen:
        b.inputs["Sheen Weight"].default_value = sheen
    return m


def mat_stain(name):
    """water run down a wall: a dark, earthy film, strongest under the spout and fading toward its end, seen through"""
    m, nt, out = new_mat(name); b = principled(nt, out)
    b.inputs["Base Color"].default_value = (0.11, 0.085, 0.06, 1); b.inputs["Roughness"].default_value = 0.85
    uv = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(uv.outputs["Generated"], sp.inputs[0])
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 9.0; nz.inputs["Detail"].default_value = 4.0
    nt.links.new(uv.outputs["Object"], nz.inputs["Vector"])
    a = maprange(nt, nz.outputs["Fac"], 0.3, 0.7, 0.12, 0.42)
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(a, mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(b.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0])
    m.blend_method = "HASHED" if hasattr(m, "blend_method") else None
    return m


def mat_window(name, night, frac=0.24, strength=2.4, colour=(1.0, 0.40, 0.09)):
    """the openings: dark by day; by night some glow with lamplight (frac of them, window by window, each its own brightness)"""
    m, nt, out = new_mat(name); b = principled(nt, out)
    b.inputs["Base Color"].default_value = (0.018, 0.014, 0.011, 1); b.inputs["Roughness"].default_value = 0.95
    if night:
        g = nt.nodes.new("ShaderNodeNewGeometry"); vm = nt.nodes.new("ShaderNodeVectorMath"); vm.operation = "SNAP"
        vm.inputs[1].default_value = (0.9, 0.9, 0.9); nt.links.new(g.outputs["Position"], vm.inputs[0])
        wn = nt.nodes.new("ShaderNodeTexWhiteNoise"); wn.noise_dimensions = "3D"; nt.links.new(vm.outputs[0], wn.inputs["Vector"])
        t = 1.0 - frac
        on = maprange(nt, wn.outputs["Value"], t - 0.01, t + 0.01, 0.0, 1.0)     # lit where the window's own number is over t
        lvl = maprange(nt, wn.outputs["Value"], t, 1.0, 0.45, 1.2)
        k = nt.nodes.new("ShaderNodeMath"); k.operation = "MULTIPLY"; nt.links.new(on, k.inputs[0]); nt.links.new(lvl, k.inputs[1])
        s = nt.nodes.new("ShaderNodeMath"); s.operation = "MULTIPLY"; s.inputs[1].default_value = strength; nt.links.new(k.outputs[0], s.inputs[0])
        b.inputs["Emission Color"].default_value = (*colour, 1); nt.links.new(s.outputs[0], b.inputs["Emission Strength"])
    return m


def mat_leaf(name, stops, rough=0.55, transl=0.25, attr="pv"):
    """palm fronds: a little glossy, light passing through them"""
    m, nt, out = new_mat(name)
    b = nt.nodes.new("ShaderNodeBsdfPrincipled"); col = ramp(nt, hash_attr(nt, attr), stops, constant=False)
    nt.links.new(col, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough; b.inputs["Specular IOR Level"].default_value = 0.45
    t = nt.nodes.new("ShaderNodeBsdfTranslucent"); nt.links.new(col, t.inputs["Color"])
    mx = nt.nodes.new("ShaderNodeMixShader"); mx.inputs[0].default_value = transl
    nt.links.new(b.outputs[0], mx.inputs[1]); nt.links.new(t.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], out.inputs[0])
    return m


def mat_vine(name, stops):
    """vines and creepers over the garden terraces: greens strand by strand, and a scatter of blossom in blush pink and white"""
    m, nt, out = new_mat(name)
    b = nt.nodes.new("ShaderNodeBsdfPrincipled"); col = ramp(nt, hash_attr(nt, "hid"), stops, constant=False)
    g = nt.nodes.new("ShaderNodeNewGeometry"); vm = nt.nodes.new("ShaderNodeVectorMath"); vm.operation = "SNAP"
    vm.inputs[1].default_value = (0.3, 0.3, 0.3); nt.links.new(g.outputs["Position"], vm.inputs[0])
    wn = nt.nodes.new("ShaderNodeTexWhiteNoise"); wn.noise_dimensions = "3D"; nt.links.new(vm.outputs[0], wn.inputs["Vector"])
    fl = ramp(nt, wn.outputs["Value"], [(0.0, (0, 0, 0)), (0.80, (1, 1, 1))])
    flc = ramp(nt, wn.outputs["Value"], [(0.0, (0.80, 0.42, 0.45)), (0.92, (0.86, 0.83, 0.78))])
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; nt.links.new(fl, mx.inputs[0]); nt.links.new(col, mx.inputs[6]); nt.links.new(flc, mx.inputs[7])
    nt.links.new(mx.outputs[2], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.6
    t = nt.nodes.new("ShaderNodeBsdfTranslucent"); nt.links.new(col, t.inputs["Color"])
    ms = nt.nodes.new("ShaderNodeMixShader"); ms.inputs[0].default_value = 0.2
    nt.links.new(b.outputs[0], ms.inputs[1]); nt.links.new(t.outputs[0], ms.inputs[2]); nt.links.new(ms.outputs[0], out.inputs[0])
    return m


def mat_trunk(name):
    """the date palm's trunk: the bases of old fronds in a staggered lattice (UV: around, and metres along)"""
    m, nt, out = new_mat(name); b = principled(nt, out)
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (7.0, 3.4, 1.0)
    nt.links.new(tc.outputs["UV"], mp.inputs[0])
    br = nt.nodes.new("ShaderNodeTexBrick"); br.offset = 0.5; br.inputs["Scale"].default_value = 1.0; br.inputs["Mortar Size"].default_value = 0.08
    br.inputs["Brick Width"].default_value = 1.0; br.inputs["Row Height"].default_value = 1.0; br.inputs["Mortar Smooth"].default_value = 0.6
    br.inputs["Color1"].default_value = (0.34, 0.28, 0.21, 1); br.inputs["Color2"].default_value = (0.28, 0.23, 0.18, 1)
    br.inputs["Mortar"].default_value = (0.12, 0.10, 0.08, 1)
    nt.links.new(mp.outputs[0], br.inputs["Vector"]); nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.7; bp.inputs["Distance"].default_value = 0.05
    nt.links.new(br.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"]); b.inputs["Roughness"].default_value = 0.95
    return m


def mat_steps(name, tint, rise=0.25):
    """a flight of steps laid as a slope: the treads lit, the risers in their own shade"""
    m, nt, out = new_mat(name); b = principled(nt, out)
    g = nt.nodes.new("ShaderNodeNewGeometry"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(g.outputs["Position"], sp.inputs[0])
    md = nt.nodes.new("ShaderNodeMath"); md.operation = "WRAP"; md.inputs[1].default_value = 0.0; md.inputs[2].default_value = rise
    nt.links.new(sp.outputs["Z"], md.inputs[0])
    f = maprange(nt, md.outputs[0], rise * 0.55, rise * 0.62, 0.45, 1.0)
    fc = nt.nodes.new("ShaderNodeCombineColor"); [nt.links.new(f, fc.inputs[i]) for i in range(3)]
    nt.links.new(mix_rgb(nt, fc.outputs[0], (*tint, 1.0)), b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.9
    return m


# ------------------------------------------------------------------ the builder: one mesh, many materials, a number for every part
class Builder:
    """faces carry a material index and the number of the part they belong to (hid), so one mesh holds a quarter of the city and each
    house still has its own colour and its own lit windows"""

    CHUNK = 12000     # faces in one working mesh: bmesh's operators touch every face of the mesh they work in, so a city built in one
                      # mesh slows to a crawl; built in chunks of this size, each part costs the same however much is already built

    def __init__(self, mats):
        self.mats = mats; self.mi = {n: i for i, n in enumerate(mats)}; self.n = 0; self.chunks = []; self._new()

    def _new(self):
        self.bm = bmesh.new(); self.hid = self.bm.faces.layers.int.new("hid")

    def _flush(self):
        if len(self.bm.faces):
            bmesh.ops.recalc_face_normals(self.bm, faces=list(self.bm.faces))
            me = bpy.data.meshes.new("chunk%d" % len(self.chunks)); self.bm.normal_update(); self.bm.to_mesh(me); self.chunks.append(me)
        self.bm.free(); self._new()

    def next_id(self):
        """a new part begins (nothing built before it is touched again), so here the working mesh may be put aside"""
        if len(self.bm.faces) > self.CHUNK:
            self._flush()
        self.n += 1; return self.n

    def _tag(self, faces, mat, hid):
        mi = self.mi[mat]
        for f in faces:
            f.material_index = mi; f[self.hid] = hid

    def box(self, cx, cy, z0, sx, sy, sz, mat, hid, yaw=0.0, batter=0.0, bevel=0.0, bevel_top=True, shear=(0.0, 0.0)):
        """a block standing on z0, centred on (cx, cy), turned by yaw; batter draws its top in (a sloped wall); shear moves its top
        (a pilaster leaning with the wall it stands against); bevel rounds its edges"""
        bm = self.bm; r = bmesh.ops.create_cube(bm, size=1.0); vs = r["verts"]
        c, s = math.cos(yaw), math.sin(yaw)
        for v in vs:
            top = v.co.z > 0
            k = (1.0 - (2 * batter / max(sx, 0.01))) if top else 1.0
            k2 = (1.0 - (2 * batter / max(sy, 0.01))) if top else 1.0
            x, y = v.co.x * sx * k, v.co.y * sy * k2
            if top:
                x += shear[0]; y += shear[1]
            v.co.x = cx + c * x - s * y; v.co.y = cy + s * x + c * y; v.co.z = z0 + (v.co.z + 0.5) * sz
        faces = list({f for v in vs for f in v.link_faces})
        self._tag(faces, mat, hid)
        if bevel > 0:
            es = list({e for v in vs for e in v.link_edges})
            if not bevel_top:
                es = [e for e in es if abs(e.verts[0].co.z - e.verts[1].co.z) > 1e-4]
            res = bmesh.ops.bevel(bm, geom=es, offset=bevel, offset_type="OFFSET", segments=2, profile=0.5, affect="EDGES", clamp_overlap=True)
            nf = list(res.get("faces", [])); self._tag(nf, mat, hid)
            faces = [f for f in faces if f.is_valid] + nf
        return faces

    def parapet_roof(self, faces, depth=0.55, thick=0.3, roof_mat=None, hid=0):
        """the flat roof behind a parapet: the top face drawn in and sunk"""
        for f in faces:
            if f.is_valid:
                f.normal_update()
        tops = [f for f in faces if f.is_valid and f.normal.z > 0.99]
        if not tops:
            return
        top = max(tops, key=lambda f: f.calc_area())
        bmesh.ops.inset_region(self.bm, faces=[top], thickness=thick, depth=0.0, use_even_offset=True)
        r = bmesh.ops.extrude_face_region(self.bm, geom=[top])
        nv = [e for e in r["geom"] if isinstance(e, bmesh.types.BMVert)]
        bmesh.ops.translate(self.bm, verts=nv, vec=(0, 0, -depth))
        if roof_mat:
            nf = [e for e in r["geom"] if isinstance(e, bmesh.types.BMFace)]
            self._tag(nf, roof_mat, hid)

    def quad(self, pts, mat, hid):
        vs = [self.bm.verts.new(p) for p in pts]; f = self.bm.faces.new(vs); self._tag([f], mat, hid); return f

    def finish(self, name, coll, mats_by_name):
        """the chunks as objects of one collection; returns them"""
        self._flush(); self.bm.free(); obs = []
        for i, me in enumerate(self.chunks):
            for n in self.mats:
                me.materials.append(mats_by_name[n])
            for p in me.polygons:
                p.use_smooth = False
            ob = bpy.data.objects.new("%s%03d" % (name, i), me); coll.objects.link(ob); obs.append(ob)
        return obs


# ------------------------------------------------------------------ instancing (geometry nodes): thousands of palms, trees, jars
def attr_out(node):
    return [o for o in node.outputs if o.name == "Attribute" and o.enabled][0]


def instancer(name, pts, src, coll, coll_mode=False):
    """points (position, euler rotation, scale xyz, which child) drawn as instances of src (an object, or a collection's children)"""
    me = bpy.data.meshes.new(name); me.from_pydata([p[0] for p in pts], [], [])
    for nm, tp in (("rot", "FLOAT_VECTOR"), ("scl", "FLOAT_VECTOR"), ("var", "INT")):
        me.attributes.new(nm, tp, "POINT")
    me.attributes["rot"].data.foreach_set("vector", [c for p in pts for c in p[1]])
    me.attributes["scl"].data.foreach_set("vector", [c for p in pts for c in p[2]])
    me.attributes["var"].data.foreach_set("value", [(p[3] if len(p) > 3 else 0) for p in pts])
    ob = bpy.data.objects.new(name, me); coll.objects.link(ob)
    ng = bpy.data.node_groups.new(name + "_gn", "GeometryNodeTree")
    ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N, L = ng.nodes, ng.links
    gi, go = N.new("NodeGroupInput"), N.new("NodeGroupOutput"); iop = N.new("GeometryNodeInstanceOnPoints")
    if coll_mode:
        ci = N.new("GeometryNodeCollectionInfo"); ci.inputs["Collection"].default_value = src
        ci.inputs["Separate Children"].default_value = True; ci.inputs["Reset Children"].default_value = True
        L.new(ci.outputs[0], iop.inputs["Instance"]); iop.inputs["Pick Instance"].default_value = True
        nv = N.new("GeometryNodeInputNamedAttribute"); nv.data_type = "INT"; nv.inputs["Name"].default_value = "var"
        L.new(attr_out(nv), iop.inputs["Instance Index"])
    else:
        oi = N.new("GeometryNodeObjectInfo"); oi.inputs["Object"].default_value = src; L.new(oi.outputs["Geometry"], iop.inputs["Instance"])
    nr = N.new("GeometryNodeInputNamedAttribute"); nr.data_type = "FLOAT_VECTOR"; nr.inputs["Name"].default_value = "rot"
    e2r = N.new("FunctionNodeEulerToRotation"); L.new(attr_out(nr), e2r.inputs[0]); L.new(e2r.outputs[0], iop.inputs["Rotation"])
    ns = N.new("GeometryNodeInputNamedAttribute"); ns.data_type = "FLOAT_VECTOR"; ns.inputs["Name"].default_value = "scl"
    L.new(attr_out(ns), iop.inputs["Scale"])
    L.new(gi.outputs[0], iop.inputs["Points"]); L.new(iop.outputs[0], go.inputs[0])
    ob.modifiers.new("inst", "NODES").node_group = ng
    return ob


def load_model(name, objects, hide_coll, scale=1.0):
    """objects from a Poly Haven .blend (its textures given back their full paths), parked far below the ground as sources"""
    p = os.path.join(MODELS, name, name + ".blend"); before = set(bpy.data.images)
    with bpy.data.libraries.load(p, link=False) as (src, dst):
        dst.objects = [o for o in src.objects if o in objects]
    for im in set(bpy.data.images) - before:
        if im.filepath.startswith("//"):
            im.filepath = os.path.join(MODELS, name, im.filepath[2:])
    out = []
    for ob in dst.objects:
        if ob is None:
            continue
        hide_coll.objects.link(ob); ob.parent = None; ob.location = (0, 0, -4000); ob.rotation_euler = (0, 0, 0); ob.scale = (scale,) * 3
        out.append(ob)
    return out


# ------------------------------------------------------------------ the date palm
def palm_mesh(name, rng, height, mats, coll, pv):
    """a date palm: a leaning trunk of old leaf bases, a crown of 26 to 36 fronds (each a curved rachis with leaflets set in a V, young
    ones upright, old ones arching down), a skirt of dead fronds hanging, and bunches of dates. About 2,500 faces."""
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new("UVMap"); pvl = bm.faces.layers.int.new("pv")
    MT, ML, MD, MF = 0, 1, 2, 3
    def face(vs, mi, uvs=None):
        f = bm.faces.new(vs); f.material_index = mi; f[pvl] = pv
        if uvs:
            for lp, uv in zip(f.loops, uvs):
                lp[uvl].uv = uv
        return f
    segs, sides = 14, 9
    bend_a = rng.uniform(0, 2 * math.pi); bend = rng.uniform(0.02, 0.09)
    pts = [Vector((math.cos(bend_a) * bend * height * t * t, math.sin(bend_a) * bend * height * t * t, height * t)) for t in [i / segs for i in range(segs + 1)]]
    rings = []
    for i, p in enumerate(pts):
        t = i / segs; r = 0.30 - 0.06 * t + 0.16 * max(0.0, 0.10 - t) / 0.10
        tg = (pts[min(i + 1, segs)] - pts[max(i - 1, 0)]).normalized()
        a1 = tg.cross(Vector((0, 1, 0))).normalized(); a2 = tg.cross(a1).normalized()
        rings.append([bm.verts.new(p + (a1 * math.cos(2 * math.pi * k / sides) + a2 * math.sin(2 * math.pi * k / sides)) * r * rng.uniform(0.97, 1.03)) for k in range(sides)])
    for i in range(segs):
        for k in range(sides):
            k2 = (k + 1) % sides
            face([rings[i][k], rings[i][k2], rings[i + 1][k2], rings[i + 1][k]], MT,
                 [(k / sides, pts[i].z), ((k + 1) / sides, pts[i].z), ((k + 1) / sides, pts[i + 1].z), (k / sides, pts[i + 1].z)])
    top = pts[-1]
    # the crown's base: a collar of leaf bases, a little wider than the trunk
    coll_r = [bm.verts.new(top + Vector((math.cos(2 * math.pi * k / sides) * 0.42, math.sin(2 * math.pi * k / sides) * 0.42, -0.9))) for k in range(sides)]
    coll_t = [bm.verts.new(top + Vector((math.cos(2 * math.pi * k / sides) * 0.36, math.sin(2 * math.pi * k / sides) * 0.36, 0.25))) for k in range(sides)]
    for k in range(sides):
        k2 = (k + 1) % sides; face([coll_r[k], coll_r[k2], coll_t[k2], coll_t[k]], MD)
    face(list(reversed(coll_t)), MD)
    def frond(az, el, L, droop, mi, nleaf, dead=False):
        d0 = Vector((math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)))
        n = 12; ds = L / n; p = top + Vector((0, 0, 0.1)); d = d0.copy(); sp = [p.copy()]; tg = [d.copy()]
        for j in range(n):
            d = (d + Vector((0, 0, -droop * ds))).normalized(); p = p + d * ds; sp.append(p.copy()); tg.append(d.copy())
        # the rachis: a narrow strip
        for j in range(n):
            s = tg[j].cross(Vector((0, 0, 1))).normalized() if abs(tg[j].z) < 0.98 else Vector((1, 0, 0))
            w0, w1 = 0.05 * (1 - j / n) + 0.012, 0.05 * (1 - (j + 1) / n) + 0.012
            face([bm.verts.new(sp[j] - s * w0), bm.verts.new(sp[j] + s * w0), bm.verts.new(sp[j + 1] + s * w1), bm.verts.new(sp[j + 1] - s * w1)], mi)
        # the leaflets, in pairs, set in a V along the outer four fifths
        for q in range(nleaf):
            u = 0.18 + 0.80 * q / max(nleaf - 1, 1); fj = u * n; j = min(int(fj), n - 1); fr = fj - j
            base = sp[j].lerp(sp[j + 1], fr); t = tg[j].lerp(tg[j + 1], fr).normalized()
            side = t.cross(Vector((0, 0, 1))).normalized() if abs(t.z) < 0.98 else Vector((1, 0, 0))
            up = side.cross(t).normalized()
            ll = (0.16 + 0.62 * math.sin(math.pi * min(1.0, u * 1.05))) * rng.uniform(0.85, 1.1)
            for sg in (-1, 1):
                if dead:
                    dl = (side * sg * 0.45 + t * 0.6 + Vector((0, 0, -0.65))).normalized()
                else:
                    vf = math.radians(rng.uniform(22, 38))
                    dl = (side * sg * math.cos(vf) + up * math.sin(vf) + t * 0.62).normalized()
                tip = base + dl * ll + Vector((0, 0, -0.10 * ll))
                wv = dl.cross(t).normalized()
                face([bm.verts.new(base - wv * 0.032), bm.verts.new(base + wv * 0.032), bm.verts.new(tip + wv * 0.006), bm.verts.new(tip - wv * 0.006)], mi)
    nf = rng.randint(26, 36)
    for i in range(nf):
        age = i / nf
        az = i * 2.39996 + rng.uniform(-0.25, 0.25)
        el = math.radians(68 - 100 * age + rng.uniform(-9, 9))
        frond(az, el, rng.uniform(3.4, 4.6), 0.10 + 0.32 * age, ML, rng.randint(26, 32))
    for i in range(rng.randint(5, 10)):
        frond(rng.uniform(0, 2 * math.pi), math.radians(rng.uniform(-88, -72)), rng.uniform(2.4, 3.3), 0.05, MD, 12, dead=True)
    # the dates: bunches hanging under the crown
    for i in range(rng.randint(2, 5)):
        a = rng.uniform(0, 2 * math.pi); c = top + Vector((math.cos(a) * 0.55, math.sin(a) * 0.55, -0.7))
        r = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.24)
        for v in r["verts"]:
            v.co = c + Vector((v.co.x * 0.9, v.co.y * 0.9, v.co.z * 1.5))
        for f in {f for v in r["verts"] for f in v.link_faces}:
            f.material_index = MF; f[pvl] = pv
    me = bpy.data.meshes.new(name); bm.normal_update(); bm.to_mesh(me); bm.free()
    for m in mats:
        me.materials.append(m)
    for p in me.polygons:
        p.use_smooth = p.material_index == MT
    ob = bpy.data.objects.new(name, me); coll.objects.link(ob); ob.location = (0, 0, -4000)
    return ob
