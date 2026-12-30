"""Mentes, the water clock made anew (30 December 2026), after her words of the live one: "The water inside of the water clock ... look
really fake and does not look real and refined enough", and then: "The water and instrument still look very fake."

An inflow clock as Ctesibius made them: a tall glass vessel, a little wider at its lip, in a gilt frame of three fluted columns; water
falls in a thin stream from a gilt urn above and rises in the glass; the hours are gilt lines and numerals laid on the glass, and a gilt
float with its index rides the water. The frame's band and the plinth carry Phaistos's own mark, the Minoan running spiral; nothing here
comes from Ingenium (no star, no engine turning, no seal). The plinth is the palette's own stone: lapis (Sky, Peach) or a deep garnet
(Blush), by Day and by Night alike.

What makes it real is drawn, not painted: Cycles carries light through the glass and the water, so the city of the head behind it is
seen through them, bent and turned over as a real glass of water bends it. For that, the head's own picture (taken without the
instrument) stands behind the clock, seen only through glass and water; the clock is then laid over that same picture.

    blender -b -P ipv_waterclock2.py -- OUT.png BG.png LOOK PALETTE LEVEL BOX_X BOX_Y BOX_W BOX_H [SAMPLES] [SCALE]
LOOK day|night; PALETTE sky|blush|peach; LEVEL 0..1 (how full); BOX the instrument's box in the picture's pixels."""
import math
import os
import sys

import bpy
import bmesh
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ipv_common as C

ARGS = sys.argv[sys.argv.index('--') + 1:]
OUT, BG, LOOK, PAL = ARGS[0], ARGS[1], ARGS[2], ARGS[3]
LEVEL = float(ARGS[4])
BX, BY, BW, BH = (int(v) for v in ARGS[5:9])
SAMPLES = int(ARGS[9]) if len(ARGS) > 9 else 160
SCALE = float(ARGS[10]) if len(ARGS) > 10 else 1.0
NIGHT = LOOK == 'night'
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = '/home/user/tools/assets'
FONT = os.environ.get('PHX_FONT', os.path.join(HERE, '..', '..', '..', 'cormorant600.ttf'))

# ---------------- the shape (in the clock's own units: its plinth's foot at 0, its urn near 2.5) ----------------
Z_PLAT = 0.40          # the top of the plinth, where the glass stands
Z_G0, Z_G1 = 0.41, 2.05  # the glass, foot to lip
R_G0, R_G1 = 0.25, 0.30  # its outer radius at foot and lip
WALL = 0.013           # its wall
FLOOR = 0.07           # its thick foot
Z_W0 = Z_G0 + FLOOR    # the water's floor
Z_W1 = Z_G1 - 0.10     # the water's highest
ZL = Z_W0 + (Z_W1 - Z_W0) * max(0.04, min(1.0, LEVEL))   # the water's level now
COL_R = 0.45           # the columns stand on this circle
Z_RING = 2.20          # the frame's ring above the glass


def r_out(z):
    t = (z - Z_G0) / (Z_G1 - Z_G0)
    return R_G0 + (R_G1 - R_G0) * t


def r_in(z):
    return r_out(z) - WALL


# ---------------- materials ----------------
def principled(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    return m, nt, b


def setv(b, k, v):
    if k in b.inputs: b.inputs[k].default_value = v


def gold_mat(name='gilt', rough=0.17, tone=(1.0, 0.76, 0.36)):
    """gilding: a warm gold whose polish varies a little, as worked metal does"""
    m, nt, b = principled(name)
    setv(b, 'Base Color', (*tone, 1)); setv(b, 'Metallic', 1.0); setv(b, 'Roughness', rough)
    tc = nt.nodes.new('ShaderNodeTexCoord'); n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 38; n.inputs['Detail'].default_value = 6
    nt.links.new(tc.outputs['Object'], n.inputs['Vector'])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['To Min'].default_value = rough * 0.6; mr.inputs['To Max'].default_value = rough * 1.6
    nt.links.new(n.outputs['Fac'], mr.inputs['Value']); nt.links.new(mr.outputs['Result'], b.inputs['Roughness'])
    return m


def stone_mat():
    """the plinth: lapis for Sky and Peach, a deep garnet for Blush; polished, with its own veins and flecks of gold"""
    if PAL == 'blush':
        a, c, vein, coat = (0.10, 0.007, 0.020), (0.22, 0.022, 0.045), (0.30, 0.07, 0.10), 1.0
    else:
        a, c, vein, coat = (0.008, 0.020, 0.13), (0.026, 0.060, 0.27), (0.11, 0.16, 0.34), 1.0
    m, nt, b = principled('stone')
    tc = nt.nodes.new('ShaderNodeTexCoord')
    n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 4.2; n.inputs['Detail'].default_value = 9; n.inputs['Roughness'].default_value = 0.62
    nt.links.new(tc.outputs['Object'], n.inputs['Vector'])
    ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].color = (*a, 1); ramp.color_ramp.elements[1].color = (*c, 1)
    ramp.color_ramp.elements[0].position = 0.32; ramp.color_ramp.elements[1].position = 0.72
    nt.links.new(n.outputs['Fac'], ramp.inputs['Fac'])
    wv = nt.nodes.new('ShaderNodeTexWave'); wv.inputs['Scale'].default_value = 1.6; wv.inputs['Distortion'].default_value = 16; wv.inputs['Detail'].default_value = 9
    nt.links.new(tc.outputs['Object'], wv.inputs['Vector'])
    vr = nt.nodes.new('ShaderNodeValToRGB'); vr.color_ramp.elements[0].position = 0.0; vr.color_ramp.elements[0].color = (1, 1, 1, 1)
    vr.color_ramp.elements[1].position = 0.0035; vr.color_ramp.elements[1].color = (0, 0, 0, 1)
    nt.links.new(wv.outputs['Fac'], vr.inputs['Fac'])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['B'].default_value = (*vein, 1)
    nt.links.new(vr.outputs['Color'], mx.inputs['Factor']); nt.links.new(ramp.outputs['Color'], mx.inputs['A'])
    vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 70
    nt.links.new(tc.outputs['Object'], vo.inputs['Vector'])
    th = nt.nodes.new('ShaderNodeMath'); th.operation = 'LESS_THAN'; th.inputs[1].default_value = 0.075
    nt.links.new(vo.outputs['Distance'], th.inputs[0])
    mx2 = nt.nodes.new('ShaderNodeMix'); mx2.data_type = 'RGBA'; mx2.inputs['B'].default_value = (1.0, 0.76, 0.34, 1)
    nt.links.new(th.outputs[0], mx2.inputs['Factor']); nt.links.new(mx.outputs['Result'], mx2.inputs['A'])
    nt.links.new(mx2.outputs['Result'], b.inputs['Base Color']); nt.links.new(th.outputs[0], b.inputs['Metallic'])
    setv(b, 'Roughness', 0.22); setv(b, 'Coat Weight', coat); setv(b, 'Coat Roughness', 0.05)
    return m


def enamel_mat():
    m, nt, b = principled('enamel')
    col = (0.20, 0.012, 0.035) if PAL == 'blush' else (0.010, 0.030, 0.16)
    setv(b, 'Base Color', (*col, 1)); setv(b, 'Roughness', 0.18); setv(b, 'Coat Weight', 1.0); setv(b, 'Coat Roughness', 0.03)
    return m


def glass_mat():
    """clear glass, a little green in its depth as old glass is"""
    m, nt, b = principled('glass')
    setv(b, 'Base Color', (1, 1, 1, 1)); setv(b, 'Transmission Weight', 1.0); setv(b, 'IOR', 1.52); setv(b, 'Roughness', 0.0)
    out = nt.nodes['Material Output']
    va = nt.nodes.new('ShaderNodeVolumeAbsorption'); va.inputs['Color'].default_value = (0.80, 0.95, 0.90, 1); va.inputs['Density'].default_value = 3.0
    nt.links.new(va.outputs['Volume'], out.inputs['Volume'])
    return m


def water_mat():
    """clear water; it takes a little red from the light that crosses it, so a deep glass of it shows faintly blue-green"""
    m, nt, b = principled('water')
    setv(b, 'Base Color', (1, 1, 1, 1)); setv(b, 'Transmission Weight', 1.0); setv(b, 'IOR', 1.333); setv(b, 'Roughness', 0.0)
    out = nt.nodes['Material Output']
    va = nt.nodes.new('ShaderNodeVolumeAbsorption'); va.inputs['Color'].default_value = (0.78, 0.94, 0.95, 1); va.inputs['Density'].default_value = 0.9
    nt.links.new(va.outputs['Volume'], out.inputs['Volume'])
    return m


def air_mat():
    m, nt, b = principled('air')
    setv(b, 'Base Color', (1, 1, 1, 1)); setv(b, 'Transmission Weight', 1.0); setv(b, 'IOR', 0.75); setv(b, 'Roughness', 0.0)
    return m


# ---------------- shapes ----------------
def mesh_obj(name, verts, faces, mat=None, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    # points that meet on the axis made one, and every face turned outward (glass and water bend light by which side they face)
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free(); me.update()
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob)
    if smooth:
        for p in me.polygons: p.use_smooth = True
    if mat: ob.data.materials.append(mat)
    return ob


def lathe(name, prof, segs=192, mat=None, closed=False):
    """a turned shape from a profile of (radius, height); closed joins its last point back to its first"""
    verts, faces = [], []
    n = len(prof)
    for k in range(segs):
        a = 2 * math.pi * k / segs
        for r, z in prof: verts.append((r * math.cos(a), r * math.sin(a), z))
    m = n if closed else n - 1
    for k in range(segs):
        k2 = (k + 1) % segs
        for j in range(m):
            j2 = (j + 1) % n
            faces.append((k * n + j, k2 * n + j, k2 * n + j2, k * n + j2))
    return mesh_obj(name, verts, faces, mat)


def rope(name, R, r, z, mat, strands=3, twists=None, segs=900, sec=18):
    """a twisted rope bent into a ring: three strands wound about its circle"""
    twists = twists or int(R * 2 * math.pi / (r * 2.6))
    verts, faces = [], []
    for s in range(strands):
        base = len(verts)
        for i in range(segs):
            u = 2 * math.pi * i / segs; ph = twists * u + 2 * math.pi * s / strands
            cx, cy = (R + 0.55 * r * math.cos(ph)) * math.cos(u), (R + 0.55 * r * math.cos(ph)) * math.sin(u)
            cz = z + 0.55 * r * math.sin(ph)
            tu = Vector((-math.sin(u), math.cos(u), 0)); rad = Vector((math.cos(u), math.sin(u), 0)); up = Vector((0, 0, 1))
            for j in range(sec):
                v = 2 * math.pi * j / sec; rr = 0.5 * r
                p = Vector((cx, cy, cz)) + rad * (rr * math.cos(v)) + up * (rr * math.sin(v))
                verts.append(tuple(p))
        for i in range(segs):
            i2 = (i + 1) % segs
            for j in range(sec):
                j2 = (j + 1) % sec
                faces.append((base + i * sec + j, base + i2 * sec + j, base + i2 * sec + j2, base + i * sec + j2))
    return mesh_obj(name, verts, faces, mat)


def beads(name, R, z, r, n, mat):
    obs = []
    for k in range(n):
        a = 2 * math.pi * k / n
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=14, ring_count=8, location=(R * math.cos(a), R * math.sin(a), z))
        o = bpy.context.active_object
        for p in o.data.polygons: p.use_smooth = True
        obs.append(o)
    ob = C.join(name, obs); ob.data.materials.clear(); ob.data.materials.append(mat)
    return ob


def fluted_column(name, x, y, z0, z1, r, mat, flutes=20):
    """a slender column with its flutes cut, its base and its capital turned"""
    verts, faces = [], []
    segs, rows = flutes * 8, 40
    for i in range(rows + 1):
        z = z0 + (z1 - z0) * i / rows
        taper = 1.0 - 0.10 * (i / rows)
        for k in range(segs):
            a = 2 * math.pi * k / segs
            f = math.cos(flutes * a)
            rr = r * taper * (1.0 - 0.07 * max(0.0, f) ** 0.6)
            verts.append((x + rr * math.cos(a), y + rr * math.sin(a), z))
    for i in range(rows):
        for k in range(segs):
            k2 = (k + 1) % segs
            faces.append((i * segs + k, i * segs + k2, (i + 1) * segs + k2, (i + 1) * segs + k))
    shaft = mesh_obj(name + ' shaft', verts, faces, mat)
    base = lathe(name + ' base', [(0.0, z0 - 0.05), (r * 1.7, z0 - 0.05), (r * 1.75, z0 - 0.035), (r * 1.55, z0 - 0.02), (r * 1.25, z0 - 0.012),
                                   (r * 1.32, z0 - 0.004), (r * 1.08, z0), (0.0, z0)], 64, mat)
    base.location = (x, y, 0)
    cap = lathe(name + ' capital', [(0.0, z1), (r * 0.92, z1), (r * 1.05, z1 + 0.012), (r * 1.0, z1 + 0.02), (r * 1.45, z1 + 0.05),
                                     (r * 1.62, z1 + 0.068), (r * 1.62, z1 + 0.085), (0.0, z1 + 0.085)], 64, mat)
    cap.location = (x, y, 0)
    return [shaft, base, cap]


def spiral_band_image(path, w=4096, h=192, light=False):
    """Phaistos's own mark: the Minoan running spiral, drawn as a band (white where the gold stands proud of the enamel)"""
    from PIL import Image, ImageDraw
    im = Image.new('L', (w, h), 0); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, int(h * 0.10)], fill=255); d.rectangle([0, int(h * 0.90), w, h], fill=255)
    n = 28; step = w / n; cy = h / 2; R = h * 0.30
    for i in range(n):
        cx = step * (i + 0.5); sgn = 1 if i % 2 == 0 else -1
        pts = []
        for t in range(0, 181):
            th = t / 180 * 2.6 * math.pi; rr = R * (1 - t / 200)
            pts.append((cx + sgn * rr * math.cos(th), cy + rr * math.sin(th) * (1 if i % 2 == 0 else -1)))
        d.line(pts, fill=255, width=max(3, int(h * 0.045)))
        # the S that joins one spiral to the next
        x0, x1 = cx + R * 0.95, cx + step - R * 0.95
        d.line([(x0, cy - R * 0.9 * (1 if i % 2 == 0 else -1)), ((x0 + x1) / 2, cy), (x1, cy + R * 0.9 * (1 if i % 2 == 0 else -1))], fill=255, width=max(3, int(h * 0.045)))
    im.save(path)
    return path


def band_mat(img_path, enamel):
    """gold proud of an enamel ground, after the spiral picture"""
    m, nt, b = principled('spiral band')
    tc = nt.nodes.new('ShaderNodeTexCoord'); im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(img_path)
    im.image.colorspace_settings.name = 'Non-Color'; im.extension = 'REPEAT'
    nt.links.new(tc.outputs['UV'], im.inputs['Vector'])
    ecol = enamel.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['A'].default_value = ecol; mx.inputs['B'].default_value = (1.0, 0.76, 0.36, 1)
    nt.links.new(im.outputs['Color'], mx.inputs['Factor']); nt.links.new(mx.outputs['Result'], b.inputs['Base Color'])
    nt.links.new(im.outputs['Color'], b.inputs['Metallic'])
    rr = nt.nodes.new('ShaderNodeMapRange'); rr.inputs['To Min'].default_value = 0.16; rr.inputs['To Max'].default_value = 0.2
    nt.links.new(im.outputs['Color'], rr.inputs['Value']); nt.links.new(rr.outputs['Result'], b.inputs['Roughness'])
    cw = nt.nodes.new('ShaderNodeMapRange'); cw.inputs['To Min'].default_value = 1.0; cw.inputs['To Max'].default_value = 0.0
    nt.links.new(im.outputs['Color'], cw.inputs['Value']); nt.links.new(cw.outputs['Result'], b.inputs['Coat Weight'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.35; bp.inputs['Distance'].default_value = 0.004
    nt.links.new(im.outputs['Color'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


def band(name, r, z0, z1, mat, segs=384, repeat=1.0):
    """an upright band round the axis, with its picture wrapped once round it"""
    verts, faces, uvs = [], [], []
    for k in range(segs + 1):
        a = 2 * math.pi * k / segs
        verts.append((r * math.cos(a), r * math.sin(a), z0)); verts.append((r * math.cos(a), r * math.sin(a), z1))
    for k in range(segs):
        faces.append((2 * k, 2 * k + 2, 2 * k + 3, 2 * k + 1))
    ob = mesh_obj(name, verts, faces, mat)
    uv = ob.data.uv_layers.new(name='UVMap')
    for poly in ob.data.polygons:
        for li in poly.loop_indices:
            vi = ob.data.loops[li].vertex_index; k = vi // 2
            uv.data[li].uv = (k / segs * repeat, 1.0 if vi % 2 else 0.0)
    return ob


def text_on_glass(txt, z, angle_mid, size, mat, depth=0.0016, out=0.0012):
    """gilt letters laid on the glass's face, bent round it"""
    cu = bpy.data.curves.new('t', 'FONT'); cu.body = txt; cu.size = size; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.extrude = depth
    if FONT and os.path.exists(FONT): cu.font = bpy.data.fonts.load(FONT)
    ob = bpy.data.objects.new('t', cu); bpy.context.collection.objects.link(ob)
    bpy.ops.object.select_all(action='DESELECT')
    bpy.context.view_layer.objects.active = ob; ob.select_set(True)
    bpy.ops.object.convert(target='MESH')
    me = ob.data
    for v in me.vertices:
        x, y, zz = v.co.x, v.co.y, v.co.z           # x along the glass, y up, z out
        zw = z + y; rr = r_out(zw) + out + zz
        a = angle_mid + x / rr
        v.co = (rr * math.cos(a), rr * math.sin(a), zw)
    ob.data.materials.clear(); ob.data.materials.append(mat)
    for p in me.polygons: p.use_smooth = False
    return ob


def build():
    tone = tuple(float(v) for v in os.environ.get('WC_GOLD', '1.0,0.64,0.22').split(','))     # (4.11) a warmer, fuller gold, as the heads' other instruments now have
    g, gp = gold_mat('gilt', 0.17, tone), gold_mat('gilt pale', 0.24, (min(1.0, tone[0]), min(1.0, tone[1] * 1.12), min(1.0, tone[2] * 1.45)))
    st, en, gl, wa, air = stone_mat(), enamel_mat(), glass_mat(), water_mat(), air_mat()
    img = spiral_band_image(os.path.join(os.path.dirname(OUT), '_spiral_band.png'))
    bm = band_mat(img, en)

    # the plinth: a gilt foot ring with beads, the stone turned in an ogee, a rope round its shoulder, a gilt platform
    lathe('foot ring', [(0.0, 0.0), (0.66, 0.0), (0.68, 0.01), (0.68, 0.035), (0.665, 0.046), (0.0, 0.046)], 256, g)
    beads('foot beads', 0.682, 0.023, 0.013, 130, g)
    lathe('plinth stone', [(0.0, 0.046), (0.645, 0.046), (0.655, 0.06), (0.648, 0.085), (0.625, 0.12), (0.61, 0.16), (0.605, 0.235),
                           (0.61, 0.255), (0.6, 0.28), (0.0, 0.28)], 256, st)
    band('plinth band', 0.6085, 0.17, 0.228, bm, repeat=1.5)
    rope('plinth rope', 0.60, 0.026, 0.296, g)
    lathe('platform', [(0.0, 0.31), (0.585, 0.31), (0.59, 0.322), (0.565, 0.345), (0.52, 0.362), (0.50, 0.38), (0.49, Z_PLAT), (0.0, Z_PLAT)], 256, g)
    lathe('glass seat', [(0.0, Z_PLAT), (R_G0 + 0.045, Z_PLAT), (R_G0 + 0.05, Z_PLAT + 0.012), (R_G0 + 0.015, Z_PLAT + 0.022), (0.0, Z_PLAT + 0.022)], 192, gp)

    # the glass: tapered, a thick foot, a rolled lip; inside it, the water
    zs = [Z_G0 + (Z_G1 - Z_G0) * i / 60 for i in range(61)]
    outer = [(r_out(z), z) for z in zs]
    lip = [(r_out(Z_G1) + 0.008, Z_G1 + 0.004), (r_out(Z_G1) + 0.006, Z_G1 + 0.016), (r_out(Z_G1) - 0.004, Z_G1 + 0.02), (r_in(Z_G1) - 0.002, Z_G1 + 0.012)]
    inner = [(r_in(z), z) for z in reversed(zs) if z >= Z_W0 - 0.0001]
    prof = [(0.0, Z_G0), (r_out(Z_G0) - 0.01, Z_G0), (r_out(Z_G0), Z_G0 + 0.01)] + outer[1:] + lip + inner + [(r_in(Z_W0) - 0.012, Z_W0), (0.0, Z_W0)]
    lathe('glass', prof, 256, gl)
    # gilt bands at the lip and above the foot, as fine glass is finished
    band('lip gilding', r_out(Z_G1 - 0.03) + 0.0012, Z_G1 - 0.045, Z_G1 - 0.018, g)
    band('foot gilding', r_out(Z_G0 + 0.09) + 0.0012, Z_G0 + 0.08, Z_G0 + 0.098, g)

    # the upper vessel: a glass bowl of water held in the frame's ring, its gilt tap below letting a thin stream fall into the tall glass
    BZ = Z_RING + 0.10                            # the bowl's foot: it stands above the ring, in a gilt cradle
    bout = [(0.016, BZ), (0.05, BZ + 0.01), (0.11, BZ + 0.04), (0.18, BZ + 0.09), (0.24, BZ + 0.15), (0.275, BZ + 0.21), (0.29, BZ + 0.26), (0.295, BZ + 0.28)]
    bw = 0.011
    flange = [(0.305, BZ + 0.288), (0.31, BZ + 0.296), (0.304, BZ + 0.302), (0.286, BZ + 0.298)]
    binn = [(r - bw, z + bw * 0.6) for r, z in reversed(bout)]
    lathe('bowl', [(0.016, BZ - 0.002)] + bout + flange + binn + [(0.012, BZ + bw)], 256, gl, closed=True)
    BL = BZ + 0.20                                 # the bowl's water level
    def bowl_r(z):
        for (r0, z0), (r1, z1) in zip(bout, bout[1:]):
            if z0 <= z <= z1: return r0 + (r1 - r0) * (z - z0) / (z1 - z0) - bw + 0.0015
        return bout[-1][0] - bw
    bprof = [(0.0, BZ + bw * 0.6)] + [(bowl_r(BZ + bw * 0.6 + (BL - BZ - bw * 0.6) * t / 20), BZ + bw * 0.6 + (BL - BZ - bw * 0.6) * t / 20) for t in range(1, 21)]
    bprof += [(bowl_r(BL) - 0.006, BL + 0.004), (bowl_r(BL) * 0.6, BL + 0.0008), (0.0, BL)]
    lathe('bowl water', bprof, 192, wa, closed=True)
    # the cradle: three gilt arms that rise from the ring and hold the bowl at its belly, with a collar about its foot
    for k, ang in enumerate((30, 150, 270)):
        a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
        C.tube('cradle %d' % k, [((COL_R - 0.05) * ca, (COL_R - 0.05) * sa, Z_RING + 0.07), ((COL_R - 0.09) * ca, (COL_R - 0.09) * sa, Z_RING + 0.13),
                                  (0.262 * ca, 0.262 * sa, BZ + 0.16), (0.272 * ca, 0.272 * sa, BZ + 0.20)], 0.0085, g)
        C.sphere('cradle knop %d' % k, 0.014, g, loc=(0.275 * ca, 0.275 * sa, BZ + 0.205), segs=24)
        C.tube('stay %d' % k, [((COL_R - 0.05) * ca, (COL_R - 0.05) * sa, Z_RING + 0.07), (0.16 * ca, 0.16 * sa, Z_RING + 0.07), (0.04 * ca, 0.04 * sa, BZ - 0.035)], 0.006, g)
    lathe('collar', [(0.0, BZ - 0.045), (0.034, BZ - 0.045), (0.04, BZ - 0.03), (0.036, BZ - 0.004), (0.02, BZ), (0.0, BZ)], 64, g)
    # the tap: a short gilt pipe with its key, and a tapered nozzle
    lathe('tap', [(0.0, BZ - 0.002), (0.022, BZ - 0.002), (0.024, BZ - 0.012), (0.016, BZ - 0.02), (0.017, BZ - 0.05), (0.026, BZ - 0.056),
                  (0.026, BZ - 0.072), (0.014, BZ - 0.078), (0.009, BZ - 0.10), (0.0, BZ - 0.10)], 64, g)
    C.cyl('tap key', 0.005, 0.07, g, loc=(0.035, 0.0, BZ - 0.064), rot=(0, math.radians(90), 0), verts=16)
    C.torus('tap key wheel', 0.018, 0.0045, g, loc=(0.072, 0.0, BZ - 0.064), rot=(0, math.radians(90), 0), major=48, minor=10)
    sx, sy = 0.0, 0.0
    pts = []
    zt, zb = BZ - 0.10, ZL - 0.004
    for i in range(41):
        t = i / 40; z = zt + (zb - zt) * t
        pts.append((sx + 0.0008 * math.sin(t * 23), sy + 0.0007 * math.cos(t * 17), z))
    cu = bpy.data.curves.new('stream', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.0075; cu.bevel_resolution = 6; cu.resolution_u = 8
    sp = cu.splines.new('POLY'); sp.points.add(len(pts) - 1)
    for i, (p, q) in enumerate(zip(sp.points, pts)):
        p.co = (*q, 1); p.radius = 1.0 - 0.45 * (i / 40) ** 0.7
    so = bpy.data.objects.new('stream', cu); bpy.context.collection.objects.link(so); so.data.materials.append(wa)

    # the water, a little into the glass's wall so no air lies between; its surface rises in a meniscus at the wall, and rings spread
    # from where the stream falls in
    rw = r_in(ZL) + 0.0015
    verts, faces = [], []
    nr, na = 48, 256
    side = [(r_in(Z_W0) + 0.0015, Z_W0 - 0.002)] + [(r_in(z) + 0.0015, z) for z in [Z_W0 + (ZL - 0.012 - Z_W0) * i / 30 for i in range(1, 31)]]
    for k in range(na):
        a = 2 * math.pi * k / na
        for r, z in side: verts.append((r * math.cos(a), r * math.sin(a), z))
    ns = len(side)
    for k in range(na):
        k2 = (k + 1) % na
        for j in range(ns - 1):
            faces.append((k * ns + j, k2 * ns + j, k2 * ns + j + 1, k * ns + j + 1))
    top0 = len(verts)
    for i in range(1, nr + 1):
        t = 1 - (1 - i / nr) ** 1.8; r = rw * t
        for k in range(na):
            a = 2 * math.pi * k / na; x, y = r * math.cos(a), r * math.sin(a)
            d = math.hypot(x - sx, y - sy)
            menis = 0.011 * math.exp(-(rw - r) / 0.012) if r > rw * 0.5 else 0.0
            ripple = 0.0016 * math.cos(d * 95.0) * math.exp(-d * 9.0) + 0.0004 * math.sin(x * 61 + y * 47) * math.sin(y * 53 - x * 29)
            verts.append((x, y, ZL + menis + ripple if i < nr else ZL + 0.011))
    cen = len(verts); verts.append((0.0, 0.0, ZL + 0.0001))
    for k in range(na):
        k2 = (k + 1) % na
        faces.append((cen, top0 + k2, top0 + k))
    for i in range(nr - 1):
        for k in range(na):
            k2 = (k + 1) % na
            faces.append((top0 + i * na + k, top0 + i * na + k2, top0 + (i + 1) * na + k2, top0 + (i + 1) * na + k))
    # the top's rim to the side's last ring
    last = top0 + (nr - 1) * na
    for k in range(na):
        k2 = (k + 1) % na
        faces.append((last + k, last + k2, k2 * ns + ns - 1, k * ns + ns - 1))
    # the floor
    fc = len(verts); verts.append((0.0, 0.0, Z_W0 - 0.002))
    for k in range(na):
        k2 = (k + 1) % na
        faces.append((fc, k2 * ns, k * ns))
    w = mesh_obj('water', verts, faces, wa)

    # air drawn down by the stream: a thin plume of small bubbles under where it falls in
    import random
    rnd = random.Random(7)
    for i in range(34):
        depth = (rnd.random() ** 1.6) * min(0.42, (ZL - Z_W0) * 0.8)
        rr = 0.004 + 0.007 * rnd.random() * (1 - depth / 0.5)
        C.sphere('bubble', rr, air, loc=(sx + rnd.gauss(0, 0.012 + depth * 0.05), sy + rnd.gauss(0, 0.012 + depth * 0.05), ZL - 0.012 - depth), segs=16)

    # the hours: gilt lines on the glass's face, every third longer, with their numerals
    amid = math.radians(-90 - 26)        # the face turned a little toward the light
    for k in range(13):
        z = Z_W0 + (Z_W1 - Z_W0) * k / 12; long = k % 3 == 0
        half = (0.075 if long else 0.04) / r_out(z)
        pts = []
        for j in range(21):
            a = amid - half + 2 * half * j / 20; rr = r_out(z) + 0.0016
            pts.append((rr * math.cos(a), rr * math.sin(a), z))
        C.tube('hour', pts, 0.0042 if long else 0.003, g, res=2)
    for k, txt in ((3, 'III'), (6, 'VI'), (9, 'IX'), (12, 'XII')):
        z = Z_W0 + (Z_W1 - Z_W0) * k / 12
        text_on_glass(txt, z + 0.002, amid + 0.13 / r_out(z), 0.075, g)

    # the frame: three fluted columns, the ring above with its enamel band of spirals, finials over the columns
    for k, ang in enumerate((90, 210, 330)):
        a = math.radians(ang); x, y = COL_R * math.cos(a), COL_R * math.sin(a)
        fluted_column('column %d' % k, x, y, Z_PLAT + 0.05, Z_RING - 0.09, 0.034, g)
        lathe('finial %d' % k, [(0.0, Z_RING + 0.075), (0.04, Z_RING + 0.075), (0.046, Z_RING + 0.1), (0.03, Z_RING + 0.125), (0.04, Z_RING + 0.16),
                                (0.022, Z_RING + 0.2), (0.008, Z_RING + 0.25), (0.0, Z_RING + 0.27)], 48, g).location = (x, y, 0)
    lathe('ring', [(COL_R - 0.07, Z_RING - 0.01), (COL_R + 0.08, Z_RING - 0.01), (COL_R + 0.09, Z_RING), (COL_R + 0.08, Z_RING + 0.01),
                   (COL_R + 0.08, Z_RING + 0.06), (COL_R + 0.09, Z_RING + 0.07), (COL_R - 0.07, Z_RING + 0.07), (COL_R - 0.08, Z_RING + 0.055),
                   (COL_R - 0.08, Z_RING + 0.005)], 256, g, closed=True)
    band('ring band', COL_R + 0.0815, Z_RING + 0.011, Z_RING + 0.059, bm, repeat=1.2)
    beads('ring beads', COL_R + 0.085, Z_RING - 0.012, 0.0085, 140, g)



# ---------------- light ----------------
def light_day(s):
    w = bpy.data.worlds.new('day'); s.world = w; w.use_nodes = True; nt = w.node_tree
    bg = nt.nodes['Background']; env = nt.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(os.path.join(ASSETS, 'kloofendal_48d_partly_cloudy_puresky_2k.hdr'))
    mp = nt.nodes.new('ShaderNodeMapping'); tc = nt.nodes.new('ShaderNodeTexCoord'); mp.inputs['Rotation'].default_value = (0, 0, math.radians(150))
    nt.links.new(tc.outputs['Generated'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], env.inputs['Vector'])
    nt.links.new(env.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = 0.55
    sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = 2.6; sun.angle = math.radians(1.5); sun.color = (1.0, 0.96, 0.90)
    o = bpy.data.objects.new('sun', sun); s.collection.objects.link(o); o.rotation_euler = (math.radians(52), math.radians(-20), math.radians(-38))
    fill = bpy.data.lights.new('fill', 'AREA'); fill.energy = 90; fill.size = 5; fill.color = (0.92, 0.95, 1.0)
    f = bpy.data.objects.new('fill', fill); s.collection.objects.link(f); f.location = (-2.5, -5.0, 2.2); f.rotation_euler = (math.radians(68), 0, math.radians(-24))


def light_night(s):
    w = bpy.data.worlds.new('night'); s.world = w; w.use_nodes = True; nt = w.node_tree
    bg = nt.nodes['Background']; env = nt.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(os.path.join(ASSETS, 'skies', 'solitude_night.jpg'))
    nt.links.new(env.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = 0.35
    warm = (1.0, 0.72, 0.42)
    for name, loc, rot, en, size in (('lamp left', (-3.0, -3.2, 0.9), (82, 0, -42), 260, 2.6), ('lamp right', (3.4, -2.6, 1.4), (78, 0, 50), 160, 2.2),
                                     ('lamp low', (0.4, -4.0, 0.1), (95, 0, 6), 90, 3.0)):
        L = bpy.data.lights.new(name, 'AREA'); L.energy = en * float(os.environ.get('NIGHTK', '0.55')); L.size = size; L.color = warm
        o = bpy.data.objects.new(name, L); s.collection.objects.link(o); o.location = loc; o.rotation_euler = tuple(math.radians(v) for v in rot)
    moon = bpy.data.lights.new('moon', 'AREA'); moon.energy = 120; moon.size = 4.0; moon.color = (0.72, 0.80, 1.0)
    m = bpy.data.objects.new('moon', moon); s.collection.objects.link(m); m.location = (2.0, 3.6, 4.0); m.rotation_euler = (math.radians(-40), 0, math.radians(160))


# ---------------- the head behind: seen only through the glass and the water ----------------
def backdrop(s, cam, dist):
    from PIL import Image
    W, H = Image.open(BG).size
    cd = cam.data
    fov = 2 * math.atan(cd.sensor_width / 2 / cd.lens)
    frame_w = 2 * dist * math.tan(fov / 2)              # the camera's view at that distance (square render)
    px = frame_w / BW                                  # one pixel of the picture, in the clock's units, at that distance
    # the picture's centre against the box's centre
    cx = (W / 2 - (BX + BW / 2)) * px; cy = -(H / 2 - (BY + BH / 2)) * px
    me = bpy.data.meshes.new('bg'); hw, hh = W * px / 2, H * px / 2
    pad = 3.0
    verts = [(-hw * pad, -hh * pad, 0), (hw * pad, -hh * pad, 0), (hw * pad, hh * pad, 0), (-hw * pad, hh * pad, 0)]
    me.from_pydata(verts, [], [(0, 1, 2, 3)]); me.update()
    uv = me.uv_layers.new(name='UVMap')
    for li, (u, v) in enumerate([(0.5 - pad / 2, 0.5 - pad / 2), (0.5 + pad / 2, 0.5 - pad / 2), (0.5 + pad / 2, 0.5 + pad / 2), (0.5 - pad / 2, 0.5 + pad / 2)]):
        uv.data[li].uv = (u, v)
    ob = bpy.data.objects.new('bg', me); s.collection.objects.link(ob)
    m = bpy.data.materials.new('bg'); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(BG); im.extension = 'EXTEND'; im.interpolation = 'Cubic'
    e = nt.nodes.new('ShaderNodeEmission'); e.inputs['Strength'].default_value = 1.0
    o = nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(im.outputs['Color'], e.inputs['Color']); nt.links.new(e.outputs['Emission'], o.inputs['Surface'])
    me.materials.append(m)
    # placed square to the camera, at that distance, its centre offset as the box lies in the picture
    fwd = cam.matrix_world.to_quaternion() @ Vector((0, 0, -1)); right = cam.matrix_world.to_quaternion() @ Vector((1, 0, 0)); up = cam.matrix_world.to_quaternion() @ Vector((0, 1, 0))
    ob.location = cam.location + fwd * dist + right * cx + up * cy
    ob.rotation_euler = cam.rotation_euler
    ob.visible_camera = False; ob.visible_diffuse = False; ob.visible_shadow = False; ob.visible_volume_scatter = False
    return ob


def main():
    s = C.reset()
    build()
    (light_night if NIGHT else light_day)(s)
    # the camera: a little above, a little to the left, a long lens; framed so the clock fills its box as the live one does
    cam = C.camera(s, target=(0, 0, 1.25), dist=9.0, el=9.0, az=-14.0, lens=85)
    s.render.resolution_x = s.render.resolution_y = int(BW * SCALE)
    bpy.context.view_layer.update()
    # frame: the clock's height takes about 88% of the box
    import bpy_extras
    pts = []
    for ob in s.objects:
        if ob.type in ('MESH', 'CURVE'):
            for c in ob.bound_box: pts.append(ob.matrix_world @ Vector(c))
    lo = Vector([min(p[i] for p in pts) for i in range(3)]); hi = Vector([max(p[i] for p in pts) for i in range(3)])
    mid = (lo + hi) / 2; mid.z = (lo.z + hi.z) / 2
    fwd = (mid - cam.location).normalized(); cam.rotation_euler = fwd.to_track_quat('-Z', 'Y').to_euler()
    for _ in range(10):
        bpy.context.view_layer.update()
        cs = [bpy_extras.object_utils.world_to_camera_view(s, cam, p) for p in pts]
        ext = max(max(abs(c.x - 0.5), abs(c.y - 0.5)) for c in cs) * 2
        d = (cam.location - mid).length; cam.location = mid - fwd * d * (ext / 0.88)
    bpy.context.view_layer.update()
    dist = (cam.location - mid).length + 14.0
    backdrop(s, cam, dist)

    s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'
    s.cycles.samples = SAMPLES; s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = 0.01
    s.cycles.use_denoising = True; s.cycles.denoiser = 'OPENIMAGEDENOISE'
    s.cycles.max_bounces = 32; s.cycles.transmission_bounces = 32; s.cycles.transparent_max_bounces = 16
    s.cycles.glossy_bounces = 8; s.cycles.diffuse_bounces = 3; s.cycles.volume_bounces = 2
    s.cycles.caustics_reflective = False; s.cycles.caustics_refractive = True; s.cycles.blur_glossy = 0.6
    s.cycles.sample_clamp_indirect = 8.0
    s.render.film_transparent = True
    try: s.cycles.film_transparent_glass = False
    except Exception: pass
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; s.view_settings.exposure = 0.0; s.view_settings.gamma = 1.0
    s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'; s.render.image_settings.color_depth = '8'
    s.render.filepath = OUT
    bpy.ops.render.render(write_still=True)
    print('rendered', OUT)


main()
