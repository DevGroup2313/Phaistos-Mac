"""Babylon in Blender (Cycles), refined (29 December 2026; from the seventh version of 8 December 2026, v8). Her words of v8: "Your
preview is in the right direction so please continue to refine Babylon with richer houses, moving the gardens and creating the night
version of this beautiful sapphire city". Richer houses: more colours of plaster, painted door frames and lower bands, friezes of blue
glazed brick under the roofs, creepers falling over the walls, gardens on the roofs (pots, bushes, small palms, pergolas under vines).
The sapphire night: a bluer, stronger moon, and the glazed brick (the gate, the friezes, the tower's shrine) glowing softly in its
own blue (GLAZEGLOW), the windows warm against it.

From the seventh version:: the city seen across the Euphrates from a boat's height, for Phaistos's
Home head (pool.js draws it on the far shore of its own live water, mirrored in it, and turns it about when the water is dragged).

Why it was redone: her words on the sixth, "It looks pixalated and like a bunch of lego blocks", "The water does not even make any sense",
"does not have a Day mode look". The sixth looked down on a carpet of tiny boxes from 74 m; this one stands 5 m over the river, 150 m from
the quay, so the city reads as a waterfront (brick quay and steps, boats, palms, three and four storey houses with their doors, windows,
balconies, beams and awnings), with the Ishtar Gate on its square, Etemenanki rising behind the roofs, the Hanging Gardens planted with
scanned trees, the palace and the river walls. Day (a physical sky, the sun behind the eye's left) and night (the moon behind the city,
lamps, torches and lit windows).

    blender -b -P babylon7.py -- <out.png> <width> <height> <samples> <day|night> [pano|head]

pano: the equirectangular band the head carries (longitude +-LON, latitude LAT_MIN..LAT_MAX), sky and river left clear, with its depth.
head: the head's own framing (70.4 degrees across, the horizon 172 of 446 rows from the top) with a water plane and the sky, to judge."""
import bpy, bmesh, math, os, random, sys, json, time
T0 = time.time()
def tick(what):
    print("TIME %-14s %6.1f s" % (what, time.time() - T0), flush=True)
from mathutils import Vector, Euler
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import b7lib as L

A = sys.argv[sys.argv.index("--") + 1:]
OUT, RW, RH, SAMP, MODE = A[0], int(A[1]), int(A[2]), int(A[3]), A[4]
VIEW = A[5] if len(A) > 5 else "pano"
NIGHT = MODE == "night"
DUSK = MODE == "dusk"            # the evening: the sun on the horizon, the first lamps and windows lit
LIT = NIGHT or DUSK              # the lamps and torches burning
def envf(k, d):
    return float(os.environ.get(k, d))
def envc(k, d):
    return tuple(float(x) for x in os.environ.get(k, d).split(","))
R = random.Random(23)
RR = random.Random(29)          # refined: every new detail draws from its own sequence, so the city of v8 keeps its layout

H = 5.0                      # the eye over the water
D0 = 150.0                   # the quay's face at the water, straight ahead
ZC = 3.5                     # the quay's top and the city's ground over the water
FRONT = D0 + 11.0            # the riverfront houses' faces (a promenade of ten metres before them)
LON, LAT_MIN, LAT_MAX = envf("LON", "80"), envf("LATMIN", "-4"), envf("LATMAX", "16")

# v8 (8 December 2026): the city on its own rise. Her words of v7: "The buildings looks fake and flat. They look like legos that are
# only stacked on the front with nothing behind them. I want my cities to look and feel real". From a boat's height the riverfront hid
# every row behind it, so the city read as one row of fronts. Now the ground climbs from the quay (17 m over the first 280 m, most of it
# near the river, as an old city's mound does), so each row of houses stands over the roofs of the one before it and the city is seen
# going back, row on row, to the great tower. The precincts keep the river's level (the gate's square and its Processional Way, the
# gardens' quay, the palace, Etemenanki's court), the rise easing into them over 24 m.
MOUND = (FRONT + 8.0, 280.0, 17.0)       # where the rise starts, over how far, how high
FLAT = []                                  # the precincts on the river's level: (x0, x1, y0, y1), set once the city is laid out
def rise(y):
    t = max(0.0, min(1.0, (y - MOUND[0]) / MOUND[1])); return MOUND[2] * t * (2.0 - t)
def ground(x, y):
    f = 1.0
    for (x0, x1, y0, y1) in FLAT:
        dx = max(x0 - x, 0.0, x - x1); dy = max(y0 - y, 0.0, y - y1); d = math.hypot(dx, dy)
        if d < 24.0:
            t = d / 24.0; f = min(f, t * t * (3.0 - 2.0 * t))
    return ZC + rise(y) * f

bpy.ops.wm.read_factory_settings(use_empty=True)
SC = bpy.context.scene; COLL = SC.collection
HIDE = bpy.data.collections.new("sources"); COLL.children.link(HIDE)

def at(ang, y):
    """the x of a bearing (degrees, right of straight ahead) at depth y"""
    return y * math.tan(math.radians(ang))

# ------------------------------------------------------------------ materials
L.MOUND = (FRONT + 8.0, 280.0, 17.0)
M = {}
M["plaster"] = L.mat_plaster("plaster", [(0.0, (0.68, 0.63, 0.54)), (0.09, (0.60, 0.52, 0.41)), (0.18, (0.74, 0.58, 0.38)),
                                          (0.27, (0.52, 0.43, 0.32)), (0.36, (0.80, 0.77, 0.70)), (0.45, (0.70, 0.55, 0.49)),
                                          (0.54, (0.64, 0.56, 0.44)), (0.63, (0.60, 0.66, 0.70)), (0.72, (0.64, 0.51, 0.44)),
                                          (0.81, (0.66, 0.45, 0.31)), (0.90, (0.61, 0.48, 0.32)), (0.95, (0.78, 0.72, 0.60))], ZC, mound=True)
M["mud"] = L.mat_brick("mud", (0.70, 0.63, 0.54, 1.0), ZC, scale=2.4, mound=True)
M["plaster_far"] = M["plaster"]
M["roof"] = L.mat_plaster("roof", [(0.0, (0.60, 0.53, 0.42)), (0.5, (0.52, 0.45, 0.35))], ZC, nor=0.3)
M["brick"] = L.mat_brick("brick", (0.95, 0.86, 0.72, 1.0), ZC)
M["brick_pale"] = L.mat_brick("brick_pale", (1.02, 0.97, 0.88, 1.0), ZC)
M["quay"] = L.mat_brick("quay", (0.80, 0.68, 0.54, 1.0), -1.0, scale=2.2, wet_below=0.15)
M["zig"] = L.mat_brick("zig", (1.04, 0.98, 0.88, 1.0), ZC, scale=3.4)
M["glaze"] = L.mat_glaze("glaze")
GLOW = envf("GLAZEGLOW", "0.0") if NIGHT else 0.0
def glow(m, k):
    """by night the glazed brick shines softly in its own colours (the sapphire city)"""
    b = m.node_tree.nodes["Principled BSDF"]; ln = b.inputs["Base Color"].links
    if ln:
        m.node_tree.links.new(ln[0].from_socket, b.inputs["Emission Color"])
    else:
        b.inputs["Emission Color"].default_value = b.inputs["Base Color"].default_value
    b.inputs["Emission Strength"].default_value = k
if GLOW > 0:
    glow(M["glaze"], GLOW)
# the friezes of blue glazed brick under the richer houses' roofs, and the white lines that edge them
M["band"] = L.mat_flat("band", (0.030, 0.10, 0.36), 0.22, spec=0.6)
if GLOW > 0:
    glow(M["band"], GLOW * 1.2)
M["lime"] = L.mat_flat("lime", (0.84, 0.82, 0.76), 0.8)
# the paint of door frames and of the walls' lower bands: red ochre, yellow ochre, blue, white, green
M["paint"] = L.mat_hashed("paint", [(0.0, (0.46, 0.17, 0.10)), (0.22, (0.62, 0.42, 0.16)), (0.44, (0.07, 0.17, 0.42)), (0.62, (0.80, 0.78, 0.72)),
                                    (0.80, (0.20, 0.34, 0.24)), (0.90, (0.50, 0.24, 0.14))], 0.8)
def mat_creeper(name):
    """creepers falling over a wall from the roof (refined): leaves in clusters of three greens, a little shade among them, small blossoms
    in white and blush now and then; thick under the parapet, thinning and ragged toward their foot and their sides, the wall seen
    between the leaves there (UV: u across, v up). No cells: every edge is a leaf's, never a square."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); b = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["UV"], sp.inputs[0])
    def op(kind, a_, b_=None, c_=None):
        n = nt.nodes.new("ShaderNodeMath"); n.operation = kind
        for i, v in enumerate((a_, b_, c_)):
            if v is None: continue
            if isinstance(v, float): n.inputs[i].default_value = v
            else: nt.links.new(v, n.inputs[i])
        return n.outputs[0]
    def noise(scale, detail, rough=0.6):
        n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = detail
        n.inputs["Roughness"].default_value = rough; nt.links.new(tc.outputs["Object"], n.inputs["Vector"]); return n.outputs["Fac"]
    leaf = noise(26.0, 3.0, 0.55)                 # the single leaves
    clus = noise(5.5, 6.0, 0.65)                  # their clusters
    shade = noise(11.0, 4.0, 0.5)
    g = nt.nodes.new("ShaderNodeValToRGB"); nt.links.new(shade, g.inputs[0]); cr = g.color_ramp
    cr.elements[0].position = 0.30; cr.elements[0].color = (0.045, 0.11, 0.03, 1); cr.elements[1].position = 0.72; cr.elements[1].color = (0.16, 0.29, 0.07, 1)
    e = cr.elements.new(0.52); e.color = (0.09, 0.20, 0.05, 1)
    vo = nt.nodes.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 16.0; nt.links.new(tc.outputs["Object"], vo.inputs["Vector"])
    bl = op("MULTIPLY", op("LESS_THAN", vo.outputs["Distance"], 0.16), op("GREATER_THAN", vo.outputs["Color"], 0.0))
    bsel = nt.nodes.new("ShaderNodeSeparateColor"); nt.links.new(vo.outputs["Color"], bsel.inputs[0])
    bl = op("MULTIPLY", op("LESS_THAN", vo.outputs["Distance"], 0.16), op("GREATER_THAN", bsel.outputs[0], 0.86))
    bc = nt.nodes.new("ShaderNodeMix"); bc.data_type = "RGBA"; nt.links.new(bsel.outputs[1], bc.inputs[0])
    bc.inputs[6].default_value = (0.86, 0.52, 0.55, 1); bc.inputs[7].default_value = (0.90, 0.88, 0.82, 1)
    col = nt.nodes.new("ShaderNodeMix"); col.data_type = "RGBA"; nt.links.new(bl, col.inputs[0]); nt.links.new(g.outputs[0], col.inputs[6]); nt.links.new(bc.outputs[2], col.inputs[7])
    nt.links.new(col.outputs[2], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.55
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.6; bp.inputs["Distance"].default_value = 0.03
    nt.links.new(leaf, bp.inputs["Height"]); nt.links.new(bp.outputs[0], b.inputs["Normal"])
    tl = nt.nodes.new("ShaderNodeBsdfTranslucent"); nt.links.new(g.outputs[0], tl.inputs["Color"])
    ms = nt.nodes.new("ShaderNodeMixShader"); ms.inputs[0].default_value = 0.18; nt.links.new(b.outputs[0], ms.inputs[1]); nt.links.new(tl.outputs[0], ms.inputs[2])
    # how full: 0.78 under the parapet, 0.10 at the foot; thinner at the sides; leaves and clusters cut the edge
    th = op("MULTIPLY_ADD", sp.outputs["Y"], 0.68, 0.10)
    side = op("MINIMUM", sp.outputs["X"], op("SUBTRACT", 1.0, sp.outputs["X"]))
    full = op("MINIMUM", th, op("MULTIPLY", side, 2.2))
    rag = op("ADD", op("MULTIPLY", clus, 0.75), op("MULTIPLY", leaf, 0.35))
    a_ = op("SMOOTH_MIN", op("GREATER_THAN", op("SUBTRACT", full, rag), -0.42), 1.0, 0.0)
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(a_, mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(ms.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs[0])
    return m
M["creeper"] = mat_creeper("creeper")
CREEP = []          # the creepers' quads (top left, top right, foot right, foot left), made into a mesh of their own with its UVs
M["wood"] = L.mat_flat("wood", (0.16, 0.10, 0.06), 0.8)
M["door"] = L.mat_hashed("door", [(0.0, (0.17, 0.11, 0.07)), (0.55, (0.10, 0.25, 0.50)), (0.8, (0.20, 0.38, 0.52))], 0.7)
M["window"] = L.mat_window("window", LIT, frac=envf("WINFRAC", "0.24"), strength=envf("WINSTR", "2.4"), colour=envc("WINCOL", "1.0,0.40,0.09"))
M["dark"] = L.mat_flat("dark", (0.02, 0.016, 0.012), 0.95)
M["stain"] = L.mat_stain("stain")
M["cloth"] = L.mat_hashed("cloth", [(0.0, (0.86, 0.83, 0.75)), (0.30, (0.11, 0.18, 0.42)), (0.48, (0.82, 0.56, 0.20)),
                                    (0.62, (0.55, 0.16, 0.10)), (0.75, (0.36, 0.56, 0.74)), (0.88, (0.74, 0.68, 0.56))], 0.92, sheen=0.4)
M["reed"] = L.mat_flat("reed", (0.40, 0.31, 0.17), 0.9)
M["paving"] = L.mat_plaster("paving", [(0.0, (0.58, 0.53, 0.45)), (0.5, (0.54, 0.49, 0.41))], ZC - 0.5, nor=0.25, scale=4.0, mound=True)
M["soil"] = L.mat_flat("soil", (0.10, 0.075, 0.05), 0.95)
M["bitumen"] = L.mat_flat("bitumen", (0.035, 0.03, 0.026), 0.42, spec=0.6)
M["sail"] = L.mat_flat("sail", (0.86, 0.83, 0.76), 0.9)
# the gold: by night a deeper, softer gold, so the moon glints on the temple's horns and does not burn them white
M["gold"] = (L.mat_flat("gold", (1.0, 0.77, 0.36), 0.28, metal=1.0) if not LIT else L.mat_flat("gold", (0.62, 0.45, 0.20), 0.62, metal=0.45))
M["steps"] = L.mat_steps("steps", (0.56, 0.47, 0.37))
M["steps_zig"] = L.mat_steps("steps_zig", (0.72, 0.64, 0.52), rise=0.4)
M["leafvine"] = L.mat_vine("leafvine", [(0.0, (0.10, 0.20, 0.07)), (1.0, (0.16, 0.26, 0.09))])
# the torch heads are the same shapes in every light (so every light shares one mask): pitch-dark by day, burning when lit
M["flame"] = (L.mat_flat("flame", (1.0, 0.6, 0.25), 0.5, emit=((1.0, 0.42, 0.10), envf("FLAME", "18.0"))) if LIT
              else L.mat_flat("flame", (0.05, 0.035, 0.025), 0.9))
# the braziers' fire, larger and nearer its own strong light: a deeper orange, less bright, so it reads as fire and not as a white spark
M["flame_b"] = (L.mat_flat("flame_b", (1.0, 0.5, 0.2), 0.5, emit=((1.0, 0.36, 0.07), envf("FLAMEB", "5.5"))) if LIT
                else L.mat_flat("flame_b", (0.05, 0.035, 0.025), 0.9))
M["water"] = L.mat_flat("water", (0.015, 0.035, 0.05), 0.04, spec=0.5)
M["rug"] = L.mat_hashed("rug", [(0.0, (0.42, 0.08, 0.06)), (0.2, (0.09, 0.14, 0.34)), (0.38, (0.62, 0.42, 0.12)), (0.55, (0.78, 0.50, 0.46)),
                                (0.72, (0.40, 0.56, 0.70)), (0.86, (0.80, 0.76, 0.66))], 0.95, sheen=0.5)
M["skin"] = L.mat_flat("skin", (0.30, 0.17, 0.10), 0.6)
M["robe"] = L.mat_hashed("robe", [(0.0, (0.50, 0.45, 0.37)), (0.22, (0.27, 0.19, 0.12)), (0.40, (0.09, 0.13, 0.28)), (0.55, (0.38, 0.09, 0.06)),
                                  (0.68, (0.52, 0.36, 0.11)), (0.80, (0.66, 0.63, 0.56)), (0.90, (0.20, 0.30, 0.40))], 0.95, sheen=0.4)
PALM_MATS = [L.mat_trunk("palm_trunk"), L.mat_leaf("palm_leaf", [(0.0, (0.15, 0.24, 0.13)), (0.5, (0.18, 0.27, 0.17)), (1.0, (0.21, 0.29, 0.12))]),
             L.mat_flat("palm_dead", (0.46, 0.38, 0.25), 0.9), L.mat_flat("palm_dates", (0.72, 0.38, 0.10), 0.6)]
MAT_ORDER = ["plaster", "mud", "stain", "roof", "brick", "brick_pale", "quay", "zig", "glaze", "wood", "door", "window", "dark", "cloth", "reed", "paving",
             "soil", "bitumen", "sail", "gold", "steps", "steps_zig", "leafvine", "flame", "rug", "skin", "robe", "band", "lime", "paint"]
B = L.Builder(MAT_ORDER)
PTS = {"palm": [], "olive": [], "acacia": [], "cypress": [], "bush": [], "shrub": [], "jar": [], "pot": []}
LIGHTS = []        # by night: (position, watts, kind)

def palm(x, y, z=None, s=None):
    z = ground(x, y) if z is None else z
    PTS["palm"].append(((x, y, z), (0, 0, R.uniform(0, 6.283)), (s or R.uniform(0.85, 1.18),) * 3, R.randrange(8)))

# ------------------------------------------------------------------ the river's edge: the quay, its steps, its boats
def quay(x0, x1):
    hid = B.next_id()
    # the face, a little battered, from under the water to the promenade
    B.box((x0 + x1) / 2, D0 + 0.9, -1.6, x1 - x0, 1.8, ZC + 1.6, "quay", hid, batter=0.3)
    B.box((x0 + x1) / 2, D0 + 1.8 + (FRONT - D0 - 1.8) / 2 + 0.2, ZC - 0.6, x1 - x0, FRONT - D0 - 1.4, 0.6, "paving", hid)
    # a coping of baked brick along the edge
    B.box((x0 + x1) / 2, D0 + 0.45, ZC, x1 - x0, 0.9, 0.22, "quay", hid, bevel=0.05)

def stair(xc, w):
    """a flight of fourteen steps from the promenade down into the river, with its cheeks"""
    hid = B.next_id(); n = 14; rise = (ZC + 0.3) / n; run = 0.62
    for k in range(n):
        top = ZC - (k + 1) * rise
        B.box(xc, D0 - (k + 1) * run / 2 + 0.2, -0.8, w, (k + 1) * run + 0.4, top + 0.8, "steps", hid)
    for sg in (-1, 1):
        B.box(xc + sg * (w / 2 + 0.5), D0 - n * run / 2, -0.8, 1.0, n * run, ZC + 0.8 + 0.35, "quay", hid, bevel=0.06)

def quffa(x, y):
    """the round boat of the Euphrates: reeds coated with bitumen"""
    hid = B.next_id(); bm = B.bm
    r = bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=8, radius=1.0); vs = r["verts"]
    sc = R.uniform(1.4, 1.9)
    for v in list(vs):
        if v.co.z > 0.02:
            v.co.z = 0.02
    for v in vs:
        v.co = Vector((x + v.co.x * sc, y + v.co.y * sc, 0.45 + v.co.z * 0.75))
    B._tag(list({f for v in vs for f in v.link_faces}), "bitumen", hid)
    if R.random() < 0.6:   # a load of jars or sacks in it
        B.box(x, y, 0.3, sc * 0.9, sc * 0.7, 0.45, R.choice(["cloth", "reed"]), hid, bevel=0.1)

def reed_boat(x, y, ln, yaw):
    """a long boat of bundled reeds, its ends drawn up"""
    hid = B.next_id(); bm = B.bm; n = 12; sides = 8; rings = []
    c, s = math.cos(yaw), math.sin(yaw)
    for i in range(n + 1):
        t = i / n - 0.5; rr = 0.55 * (1 - (2 * abs(t)) ** 3) + 0.08; lift = 1.6 * (2 * abs(t)) ** 3
        ring = []
        for k in range(sides):
            a = 2 * math.pi * k / sides; lx = t * ln; ly = math.cos(a) * rr * 1.25; lz = 0.25 + lift + math.sin(a) * rr * 0.6
            ring.append(bm.verts.new((x + c * lx - s * ly, y + s * lx + c * ly, lz)))
        rings.append(ring)
    fs = []
    for i in range(n):
        for k in range(sides):
            k2 = (k + 1) % sides; fs.append(bm.faces.new([rings[i][k], rings[i][k2], rings[i + 1][k2], rings[i + 1][k]]))
    B._tag(fs, "reed", hid)

def cargo_boat(x, y, yaw):
    """a wooden river boat with its mast, its sail furled on the yard, and an awning over the cargo"""
    hid = B.next_id(); c, s = math.cos(yaw), math.sin(yaw)
    B.box(x, y, 0.0, 15.0, 4.2, 1.5, "wood", hid, yaw=yaw, batter=0.5, bevel=0.25)
    B.box(x - c * 3.0, y - s * 3.0, 1.5, 5.0, 3.6, 1.6, "cloth", hid, yaw=yaw, bevel=0.2)
    B.box(x + c * 1.5, y + s * 1.5, 1.5, 0.28, 0.28, 11.0, "wood", hid, yaw=yaw)
    B.box(x + c * 1.5, y + s * 1.5, 10.6, 0.6, 7.5, 0.5, "sail", hid, yaw=yaw, bevel=0.2)

# ------------------------------------------------------------------ people: a robe, a head, now and then a load on the head
def person(x, y, z=ZC):
    """a robe falling from the shoulders to the feet, a head under a headcloth; now and then a load carried on the head"""
    hid = B.next_id(); bm = B.bm; ht = R.uniform(1.58, 1.78); yaw = R.uniform(0, 6.283); c, s_ = math.cos(yaw), math.sin(yaw)
    def put(vs, fx):
        for v in vs:
            lx, ly, lz = fx(v.co)
            v.co = Vector((x + c * lx - s_ * ly, y + s_ * lx + c * ly, z + lz))
    r = bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=R.uniform(0.25, 0.30), radius2=0.19, depth=ht * 0.82)
    put(r["verts"], lambda p: (p.x, p.y * 0.62, ht * 0.41 + p.z))
    B._tag(list({f for v in r["verts"] for f in v.link_faces}), "robe", hid)
    r = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.105)
    put(r["verts"], lambda p: (p.x, p.y, ht * 0.89 + p.z * 1.15))
    B._tag(list({f for v in r["verts"] for f in v.link_faces}), "skin", hid)
    r = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.125)
    put(r["verts"], lambda p: (p.x, p.y + 0.02, ht * 0.93 + max(p.z, -0.02) * 0.9))
    B._tag(list({f for v in r["verts"] for f in v.link_faces}), "robe" if R.random() < 0.6 else "sail", hid)
    if R.random() < 0.15:
        B.box(x, y, z + ht + 0.02, 0.42, 0.42, 0.3, R.choice(["reed", "bitumen"]), hid, bevel=0.1)

# ------------------------------------------------------------------ houses
def face_y(y, d, z, z0, h, bat):
    return y - d / 2 + bat * (z - z0) / h

def house(x, y, w, d, floors, rich=1, z0=ZC, yaw=0.0):
    """mud brick, most of it lime-plastered (some left bare), with softened edges and a slight batter; a roof behind its parapet, its
    height its own; on the face toward the river its door (wooden or painted blue) under a lintel, its windows, and for the richer ones a
    balcony, a row of beam ends, an awning, an arcade on the top floor or stepped crenels on the parapet; its waterspouts and their
    stains; and the life of the roof (a stair hut, an upper room set back, a reed shade, jars and plants).
    v8: each house turned a little its own way (yaw, radians), as the houses of an old city are, so each face takes the light its own way
    and throws its shadow on the next; every part of it is placed in the house's own frame (lx along its face, ly from its middle toward
    the back) and turned with it."""
    hid = B.next_id(); fh = 3.1; h = floors * fh + 0.55; bat = 0.03 * h
    c_, s_ = math.cos(yaw), math.sin(yaw)
    def P(lx, ly):
        return (x + c_ * lx - s_ * ly, y + s_ * lx + c_ * ly)
    def bx(lx, ly, z, sx, sy, sz, mat, **kw):
        px, py = P(lx, ly); return B.box(px, py, z, sx, sy, sz, mat, hid if "hid" not in kw else kw.pop("hid"), yaw=yaw, **kw)
    def qd(pts, mat, h_=None):
        return B.quad([P(lx, ly) + (z,) for (lx, ly, z) in pts], mat, hid if h_ is None else h_)
    def fy(z):
        """the face's place at height z, in the house's frame (the wall leans back with its batter)"""
        return -d / 2 + bat * (z - z0) / h
    wall = "mud" if R.random() < 0.22 else "plaster"
    f = bx(0.0, 0.0, z0, w, d, h, wall, batter=bat, bevel=0.22 if rich else 0.16)
    B.parapet_roof(f, depth=R.uniform(0.45, 1.0), thick=R.uniform(0.24, 0.34), roof_mat="roof", hid=hid)
    zr = z0 + h - 0.55
    if rich >= 1:
        dw = R.uniform(1.0, 1.35); dh = R.uniform(2.1, 2.5); dx = R.uniform(-w / 2 + 1.2, w / 2 - 1.2 - dw)
        bx(dx + dw / 2, fy(z0) - 0.02, z0, dw, 0.1, dh, "door")
        bx(dx + dw / 2, fy(z0 + dh) - 0.06, z0 + dh, dw + 0.5, 0.18, 0.18, "wood")
        if RR.random() < 0.62:                          # refined: the door's frame painted (jambs and a broad lintel band)
            for sg in (-1, 1):
                bx(dx + dw / 2 + sg * (dw / 2 + 0.13), fy(z0) - 0.035, z0, 0.24, 0.07, dh + 0.26, "paint", hid=hid)
            bx(dx + dw / 2, fy(z0 + dh + 0.18) - 0.035, z0 + dh + 0.18, dw + 0.5, 0.07, 0.30, "paint", hid=hid)
        nwin = max(1, int(w / 3.0))
        arcade = floors >= 2 and R.random() < 0.16
        for k in range(1 if rich < 2 else 0, floors - (1 if arcade else 0)):
            zw = z0 + k * fh + (1.25 if k else 1.4)
            for i in range(nwin):
                if k == 0 and R.random() < 0.5:
                    continue
                ww, wh = R.uniform(0.55, 0.75), R.uniform(0.8, 1.05)
                wx = -w / 2 + (i + 0.5) * w / nwin + R.uniform(-0.3, 0.3)
                if k == 0 and abs(wx - (dx + dw / 2)) < 1.4:
                    continue
                bx(wx, fy(zw) - 0.02, zw, ww, 0.09, wh, "window")
                if R.random() < 0.35:
                    bx(wx, fy(zw) - 0.06, zw - 0.12, ww + 0.25, 0.16, 0.1, "wood")
        if arcade:                                      # an arcade along the top floor: arched openings, stepped as the gate's are
            za = z0 + (floors - 1) * fh + 0.35; na = max(2, int((w - 1.2) / 1.9))
            for i in range(na):
                ax = -w / 2 + 0.6 + (i + 0.5) * (w - 1.2) / na
                for ww, zo, hh in ((1.15, 0.0, 1.55), (0.95, 1.55, 0.22), (0.66, 1.77, 0.18), (0.32, 1.95, 0.14)):
                    bx(ax, fy(za + zo) - 0.02, za + zo, ww, 0.1, hh, "dark")
        if R.random() < 0.12:                           # stepped crenels along the parapet, as the temples have
            yc = fy(z0 + h) + 0.16; n = max(2, int((w - 1.0) / 1.45))
            for i in range(n + 1):
                cx = -w / 2 + 0.5 + (w - 1.0) * i / n
                bx(cx, yc, z0 + h, 0.78, 0.32, 0.34, wall)
                bx(cx, yc, z0 + h + 0.34, 0.44, 0.32, 0.30, wall)
    if rich >= 1 and RR.random() < 0.26:               # refined: a lower band painted along the street (the colour of the door's frame)
        bx(0.0, fy(z0) - 0.03, z0, w + 0.02, 0.06, RR.uniform(0.75, 1.05), "paint", hid=hid)
    if rich >= 1 and RR.random() < 0.40:               # refined: a frieze of blue glazed brick under the roof, edged with white
        zb = zr - 0.62
        bx(0.0, fy(zb) - 0.04, zb, w - 0.25, 0.08, 0.44, "band")
        for zl in (zb - 0.07, zb + 0.44):
            bx(0.0, fy(zl) - 0.045, zl, w - 0.25, 0.09, 0.07, "lime")
    if rich >= 1 and RR.random() < 0.48:               # refined: creepers falling over the wall from the roof
        for i in range(RR.choice((1, 2, 2))):
            cw = RR.uniform(1.6, min(3.6, w * 0.5)); cxl = RR.uniform(-w / 2 + cw / 2 + 0.2, w / 2 - cw / 2 - 0.2)
            ztop = z0 + h + 0.25; ln = RR.uniform(2.2, min(6.5, h * 0.85)); yc = fy(ztop) - 0.06
            CREEP.append([P(lx_, ly_) + (z_,) for (lx_, ly_, z_) in ((cxl - cw / 2, yc, ztop), (cxl + cw / 2, yc, ztop),
                         (cxl + cw / 2, fy(ztop - ln) - 0.06, ztop - ln), (cxl - cw / 2, fy(ztop - ln) - 0.06, ztop - ln))])
    if rich >= 2:
        if floors >= 2 and R.random() < 0.45:          # a wooden balcony on the first floor, its opening behind
            bw = R.uniform(2.0, min(3.4, w - 1.5)); bxl = R.uniform(-w / 2 + bw / 2 + 0.6, w / 2 - bw / 2 - 0.6); zb = z0 + fh + 0.15
            yb = fy(zb)
            bx(bxl, yb - 0.4, zb, bw, 0.8, 1.15, "wood", bevel=0.03)
            bx(bxl, yb - 0.02, zb + 0.2, bw * 0.55, 0.09, 2.0, "window")
            for sg in (-1, 1):
                bx(bxl + sg * (bw / 2 - 0.2), yb - 0.3, zb - 0.7, 0.14, 0.6, 0.7, "wood")
        if R.random() < 0.45:                           # the ends of the roof beams
            zv = zr - 0.35; yv = fy(zv); n = int((w - 1.0) / 0.62)
            for i in range(n):
                bx(-w / 2 + 0.8 + i * 0.62, yv - 0.22, zv, 0.15, 0.5, 0.15, "wood")
        if R.random() < AWN:                            # an awning over the door, and the shop's goods before it
            aw = R.uniform(2.4, 3.6); ax = R.uniform(-w / 4, w / 4); ya = fy(z0 + 2.7)
            qd([(ax - aw / 2, ya, z0 + 2.75), (ax + aw / 2, ya, z0 + 2.75), (ax + aw / 2, ya - 1.5, z0 + 2.3), (ax - aw / 2, ya - 1.5, z0 + 2.3)], "cloth")
            for sg in (-1, 1):
                bx(ax + sg * aw / 2, ya - 1.45, z0, 0.08, 0.08, 2.3, "wood")
            for i in range(R.randint(1, 4)):
                jx, jy = P(ax + R.uniform(-aw / 2, aw / 2), ya - R.uniform(0.3, 1.3))
                PTS["jar"].append(((jx, jy, z0), (0, 0, R.uniform(0, 6.28)), (R.uniform(1.3, 1.9),) * 3, R.randrange(2)))
            if R.random() < 0.5:
                bx(ax + R.uniform(-aw / 3, aw / 3), ya - 0.9, z0, R.uniform(0.8, 1.4), 0.7, R.uniform(0.5, 0.9), R.choice(["cloth", "reed"]), bevel=0.12)
        if R.random() < 0.22:                           # a rug hung out over the parapet to air
            rw = R.uniform(1.3, 2.2); rl = R.uniform(1.6, 2.6); rx = R.uniform(-w / 2 + rw, w / 2 - rw); zt = zr + 0.55
            yr = fy(zt) - 0.06
            qd([(rx - rw / 2, yr, zt + 0.05), (rx + rw / 2, yr, zt + 0.05), (rx + rw / 2, yr - 0.04, zt - rl), (rx - rw / 2, yr - 0.04, zt - rl)], "rug", B.next_id())
    # the roof's waterspouts (a wooden gutter through the parapet) and the long dark stain each has left down the wall under it
    for i in range(R.choice((0, 1, 1, 2, 2, 3))):
        sxp = R.uniform(-w / 2 + 0.7, w / 2 - 0.7); zs = zr + 0.15
        bx(sxp, fy(zs) - 0.3, zs, 0.13, 0.62, 0.12, "wood")
        ln = R.uniform(0.35, 0.8) * (zs - z0); ws = R.uniform(0.22, 0.42)
        yt, yb = fy(zs) - 0.035, fy(zs - ln) - 0.035
        qd([(sxp - ws / 2, yt, zs), (sxp + ws / 2, yt, zs), (sxp + ws * 0.9, yb, zs - ln), (sxp - ws * 0.7, yb, zs - ln)], "stain")
    # the roof
    if R.random() < 0.55:
        sx = R.choice((-1, 1)) * (w / 2 - 1.7); sy = d / 2 - 1.7
        bx(sx, sy, zr, 2.4, 2.4, 2.3, wall, batter=0.05, bevel=0.08)
        bx(sx, sy - 1.22, zr, 0.8, 0.06, 1.7, "dark")
    if R.random() < 0.38:                               # an upper room set back on the roof, its own window toward the river
        uw, ud = w * R.uniform(0.35, 0.55), d * R.uniform(0.35, 0.5); ux = R.uniform(-(w - uw) / 2 + 0.4, (w - uw) / 2 - 0.4)
        g = bx(ux, d / 2 - ud / 2 - 0.4, zr, uw, ud, 3.1, wall, batter=0.08, bevel=0.1)
        B.parapet_roof(g, depth=0.45, thick=0.22, roof_mat="roof", hid=hid)
        bx(ux, d / 2 - ud - 0.42, zr + 1.1, 0.6, 0.06, 0.8, "window")
    if rich and R.random() < 0.32:                      # a shade of reed mats on four posts (refined: half of them a pergola under vines)
        pxl, pyl = R.uniform(-w / 4, w / 4), R.uniform(-d / 4, d / 4)
        for sx2 in (-1, 1):
            for sy2 in (-1, 1):
                bx(pxl + sx2 * 1.2, pyl + sy2 * 1.2, zr, 0.1, 0.1, 2.15, "wood")
        if RR.random() < 0.5:
            bx(pxl, pyl, zr + 2.15, 2.9, 2.9, 0.1, "reed")
        else:
            bx(pxl, pyl, zr + 2.18, 3.3, 3.3, 0.32, "leafvine", bevel=0.12)
            px_, py_ = P(pxl, pyl)
            PTS["bush"].append(((px_ + 1.0, py_ - 1.0, zr), (0, 0, RR.uniform(0, 6.28)), (RR.uniform(0.40, 0.55),) * 3, RR.randrange(3)))
    if rich and RR.random() < 0.45:                     # refined: a garden on the roof, bushes in their pots along the parapet
        for i in range(RR.randint(2, 4)):
            lx = RR.uniform(-w / 2 + 1.0, w / 2 - 1.0); jx, jy = P(lx, fy(zr) + RR.uniform(0.6, 1.2))
            PTS["jar"].append(((jx, jy, zr), (0, 0, RR.uniform(0, 6.28)), (RR.uniform(1.3, 1.7),) * 3, 1))
            PTS["bush"].append(((jx, jy, zr + 0.35), (0, 0, RR.uniform(0, 6.28)), (RR.uniform(0.34, 0.52),) * 3, RR.randrange(3)))
        if RR.random() < 0.32:                          # and now and then a young palm (its own draw, so the city's palms stay as they were)
            px_, py_ = P(RR.uniform(-w / 3, w / 3), RR.uniform(-d / 4, d / 4))
            PTS["palm"].append(((px_, py_, zr), (0, 0, RR.uniform(0, 6.283)), (RR.uniform(0.45, 0.62),) * 3, RR.randrange(8)))
    if rich:
        for i in range(R.randint(0, 4)):
            jx, jy = P(R.uniform(-w / 2 + 0.8, w / 2 - 0.8), R.uniform(-d / 2 + 0.8, d / 2 - 0.8))
            PTS["jar"].append(((jx, jy, zr), (0, 0, R.uniform(0, 6.28)), (R.uniform(0.9, 1.3),) * 3, R.randrange(2)))
        if R.random() < 0.3:
            jx, jy = P(R.uniform(-w / 2 + 0.9, w / 2 - 0.9), fy(zr) + 0.7)
            PTS["pot"].append(((jx, jy, zr), (0, 0, R.uniform(0, 6.28)), (R.uniform(1.3, 1.8),) * 3, 0))
    return h

AWN = 0.28
def row(x0, x1, yf, depth_rng, floors_fn, rich, gaps=(2.0, 4.0), gap_every=(3, 6), skip=None, jitter=(-1.4, 2.2), turn=None):
    """a row of houses side by side along the river between x0 and x1, their faces at yf (each a little in or out), with alleys;
    v8: the row's line winds a little (a street is never ruled), and each house is turned by up to `turn` degrees (by default 5 at the
    riverfront, 11 further up)"""
    if turn is None:
        turn = 5.0 if yf < FRONT + 10.0 else 11.0
    ph = R.uniform(0.0, 6.28); wl = R.uniform(30.0, 55.0); wa = 0.0 if yf < FRONT + 10.0 else R.uniform(1.5, 3.5)
    x = x0; n_since = 0; next_gap = R.randint(*gap_every)
    while x < x1 - 4.0:
        w = R.uniform(5.5, 11.5); w = min(w, x1 - x)
        if w < 4.0:
            break
        cx = x + w / 2
        if skip and any(a <= cx <= b for a, b in skip):
            x += w; continue
        d = R.uniform(*depth_rng); yo = R.uniform(*jitter) + wa * math.sin(cx / wl + ph)
        fl = floors_fn(cx); yw = math.radians(R.uniform(-turn, turn))
        house(cx, yf + yo + d / 2, w - 0.05, d, fl, rich, z0=ground(cx, yf + yo), yaw=yw)
        x += w; n_since += 1
        if n_since >= next_gap:
            x += R.uniform(*gaps); n_since = 0; next_gap = R.randint(*gap_every)
        if R.random() < 0.10 and rich:
            palm(x + R.uniform(-0.6, 0.6), yf + d + R.uniform(1.0, 5.0), s=R.uniform(1.05, 1.3))

# ------------------------------------------------------------------ fortifications: stepped merlons, walls, towers
def merlons(x0, x1, y, z, step=2.4, w=1.6, d=0.9, mat="brick", hid=0, along_y=False):
    n = int(abs(x1 - x0) / step)
    for i in range(n + 1):
        c = x0 + (x1 - x0) * i / max(n, 1)
        zz = z
        for ww, hh in ((1.0, 0.62), (0.64, 0.52), (0.30, 0.52)):
            if along_y:
                B.box(y, c, zz, d, w * ww, hh, mat, hid)
            else:
                B.box(c, y, zz, w * ww, d, hh, mat, hid)
            zz += hh

def wall_run(x0, x1, y, h=13.0, t=7.0, tower_every=20.0, tw=9.0, th=18.5, mat="brick"):
    hid = B.next_id()
    B.box((x0 + x1) / 2, y + t / 2, ZC, x1 - x0, t, h, mat, hid, batter=0.4, bevel=0.2)
    merlons(x0 + 1.2, x1 - 1.2, y + 0.8, ZC + h, mat=mat, hid=hid)
    x = x0 + tower_every / 2
    while x < x1 - tw / 2:
        th2 = th + R.uniform(-0.6, 0.8)
        B.box(x, y + t / 2 - 1.5, ZC, tw, t + 3.0, th2, mat, hid, batter=0.35, bevel=0.2)
        merlons(x - tw / 2 + 1.0, x + tw / 2 - 1.0, y - 1.5 + 0.6, ZC + th2, mat=mat, hid=hid)
        B.box(x, y - 1.55, ZC + th2 - 4.5, 0.7, 0.1, 1.4, "dark", hid)          # an arrow slit
        if R.random() < 0.35:
            LIGHTS.append(((x, y - 3.0, ZC + th2 + 1.0), 260, "torch"))
        x += tower_every

# ------------------------------------------------------------------ the Ishtar Gate on its square
def ishtar(xc, yf):
    hid = B.next_id()
    # the outer gate: two towers, the gateway between them with its tall arched opening
    for sg in (-1, 1):
        B.box(xc + sg * 11.5, yf + 5.0, ZC, 9.0, 10.0, 21.0, "glaze", hid, bevel=0.12)
        merlons(xc + sg * 11.5 - 3.6, xc + sg * 11.5 + 3.6, yf + 0.5, ZC + 21.0, step=1.8, w=1.25, mat="glaze", hid=hid)
    B.box(xc, yf + 6.0, ZC, 14.0, 10.0, 17.0, "glaze", hid, bevel=0.1)
    merlons(xc - 6.0, xc + 6.0, yf + 1.5, ZC + 17.0, step=1.8, w=1.25, mat="glaze", hid=hid)
    # the arch: a dark passage, its top rounded in steps, cedar doors with bronze
    for ww, z0, hh in ((5.2, 0.0, 9.0), (4.6, 9.0, 0.9), (3.6, 9.9, 0.7), (2.2, 10.6, 0.5)):
        B.box(xc, yf + 0.96, ZC + z0, ww, 0.1, hh, "dark", hid)
    for sg in (-1, 1):
        B.box(xc + sg * 1.35, yf + 0.9, ZC, 2.5, 0.12, 8.6, "wood", hid)
    # a white and gold band round the arch
    B.box(xc, yf + 0.98, ZC + 11.3, 6.4, 0.06, 0.35, "gold", hid)
    # the inner gate behind, larger
    for sg in (-1, 1):
        B.box(xc + sg * 13.5, yf + 24.0, ZC, 12.0, 14.0, 29.0, "glaze", hid, bevel=0.15)
        merlons(xc + sg * 13.5 - 5.0, xc + sg * 13.5 + 5.0, yf + 17.6, ZC + 29.0, step=1.9, w=1.35, mat="glaze", hid=hid)
    B.box(xc, yf + 24.0, ZC, 15.0, 13.0, 25.0, "glaze", hid, bevel=0.12)
    merlons(xc - 6.5, xc + 6.5, yf + 18.2, ZC + 25.0, step=1.9, w=1.35, mat="glaze", hid=hid)
    for ww, z0, hh in ((6.4, 0.0, 12.0), (5.6, 12.0, 1.0), (4.2, 13.0, 0.8), (2.6, 13.8, 0.6)):
        B.box(xc, yf + 17.46, ZC + z0, ww, 0.1, hh, "dark", hid)
    # the walls of the Processional Way going in from either side of the gate, blue too
    for sg in (-1, 1):
        B.box(xc + sg * 9.0, yf + 60.0, ZC, 2.5, 60.0, 12.0, "glaze", hid)
    for sg in (-1, 1):
        LIGHTS.append(((xc + sg * 3.6, yf - 0.8, ZC + 4.2), 420, "torch"))
        LIGHTS.append(((xc + sg * 11.5, yf - 1.2, ZC + 9.0), 520, "torch"))
        LIGHTS.append(((xc + sg * 12.0, yf - 14.0, ZC + 2.5), 380, "brazier"))
    LIGHTS.append(((xc, yf + 10.0, ZC + 6.0), 900, "inside"))

def gate_square(x0, x1, y1):
    hid = B.next_id()
    B.box((x0 + x1) / 2, (FRONT - 1 + y1) / 2, ZC - 0.5, x1 - x0, y1 - FRONT + 2, 0.5, "paving", hid)
    for side in (x0 + 4.0, x1 - 4.0):
        y = FRONT + 6.0
        while y < y1 - 8:
            palm(side + R.uniform(-0.4, 0.4), y, s=R.uniform(1.0, 1.2)); y += R.uniform(10.0, 12.5)
    for sx in (x0 + 9.0, x1 - 9.0):                       # two basins of water with bushes round them
        B.box(sx, y1 - 40.0, ZC, 7.0, 7.0, 0.6, "quay", hid, bevel=0.1)
        for k in range(5):
            PTS["bush"].append(((sx + R.uniform(-4.5, 4.5), y1 - 40 + R.choice((-4.6, 4.6)), ZC), (0, 0, R.uniform(0, 6.28)), (R.uniform(0.7, 1.0),) * 3, R.randrange(3)))
    y = FRONT + 4
    while y < y1 - 10:
        for side in (x0 + 2.0, x1 - 2.0):
            LIGHTS.append(((side, y, ZC + 2.6), 170, "torch"))
        y += 22.0

# ------------------------------------------------------------------ Etemenanki
def ziggurat(xc, yc):
    hid = B.next_id()
    tiers = [(91, 33), (78, 18), (60, 6), (51, 6), (42, 6), (33, 6)]
    z = ZC
    for k, (s, hh) in enumerate(tiers):
        B.box(xc, yc, z, s, s, hh, "zig", hid, batter=min(1.6, hh * 0.06), bevel=0.25)
        # the buttresses: a pilaster every four metres along the three faces the eye can see
        n = int(s / 4.0); bt = min(1.6, hh * 0.06) * (hh - 0.6) / hh
        for i in range(1, n):
            px = xc - s / 2 + i * s / n
            B.box(px, yc - s / 2 + 0.05, z, 1.3, 0.7, hh - 0.6, "zig", hid, shear=(0.0, bt))
        for sg in (-1, 1):
            for i in range(1, n):
                py = yc - s / 2 + i * s / n
                B.box(xc + sg * (s / 2 - 0.05), py, z, 0.7, 1.3, hh - 0.6, "zig", hid, shear=(-sg * bt, 0.0))
        z += hh
    # the temple on the top, glazed blue, horns of gold at its corners
    B.box(xc, yc + 2.0, z, 24.0, 21.0, 15.0, "glaze", hid, bevel=0.15)
    merlons(xc - 11.0, xc + 11.0, yc - 8.0, z + 15.0, step=1.9, w=1.3, mat="glaze", hid=hid)
    for sx in (-1, 1):
        for sy in (-1, 1):
            r = bmesh.ops.create_cone(B.bm, cap_ends=True, segments=8, radius1=0.7, radius2=0.05, depth=3.2)
            for v in r["verts"]:
                v.co = Vector((xc + sx * 11.5 + v.co.x, yc + 2.0 + sy * 10.0 + v.co.y, z + 15.0 + 1.6 + v.co.z))
            B._tag(list({f for v in r["verts"] for f in v.link_faces}), "gold", hid)
    B.box(xc, yc + 2.0 - 10.56, z, 4.0, 0.1, 6.5, "dark", hid)
    # the great stair, straight up to the first tier, and the two along its face that meet it there
    yfront = yc - 45.5; run = 33.0 / math.tan(math.radians(34))
    def ramp(x0, y0, z0, x1, y1, z1, w, along_x=False):
        bm = B.bm
        if along_x:
            pts = [(x0, y0 - w / 2, z0), (x1, y1 - w / 2, z1), (x1, y1 + w / 2, z1), (x0, y0 + w / 2, z0)]
        else:
            pts = [(x0 - w / 2, y0, z0), (x0 + w / 2, y0, z0), (x1 + w / 2, y1, z1), (x1 - w / 2, y1, z1)]
        top = [bm.verts.new(p) for p in pts]; bot = [bm.verts.new((p[0], p[1], ZC)) for p in pts]
        fs = [bm.faces.new(top)]
        for i in range(4):
            j = (i + 1) % 4; fs.append(bm.faces.new([bot[i], bot[j], top[j], top[i]]))
        B._tag(fs[:1], "steps_zig", hid); B._tag(fs[1:], "zig", hid)
    ramp(xc, yfront - run, ZC, xc, yfront, ZC + 33.0, 9.5)
    for sg in (-1, 1):
        ramp(xc + sg * 44.0, yfront - 4.0, ZC, xc + sg * 6.5, yfront - 4.0, ZC + 33.0, 7.0, along_x=True)
    B.box(xc, yfront - 2.0, ZC + 33.0, 14.0, 8.0, 5.5, "zig", hid, bevel=0.2)         # the gatehouse where the stairs meet
    merlons(xc - 6.0, xc + 6.0, yfront - 5.6, ZC + 38.5, step=1.8, w=1.2, mat="zig", hid=hid)
    # the four braziers stand on the top terrace at its corners, on stone stands, and light the glazed temple from below (they floated
    # beside its roof before, and their light burned its gold horns white)
    for sx in (-1, 1):
        for sy, yy in ((-1, yc - 11.5), (1, yc + 14.2)):
            B.box(xc + sx * 14.2, yy, z, 0.9, 0.9, 1.1, "dark", hid, bevel=0.06)
            LIGHTS.append(((xc + sx * 14.2, yy, z + 1.6), 1400, "brazier"))
    for k in range(5):
        t = (k + 0.5) / 5
        LIGHTS.append(((xc + 5.5, yfront - run * (1 - t), ZC + 33.0 * t + 1.5), 300, "torch"))
        LIGHTS.append(((xc - 5.5, yfront - run * (1 - t), ZC + 33.0 * t + 1.5), 300, "torch"))
    return z

# ------------------------------------------------------------------ the Hanging Gardens
def gardens(x0, x1, y0, y1):
    hid = B.next_id(); levels = 5; lh = 5.2
    for k in range(levels):
        ins = k * 3.2; yk = y0 + k * 5.0; zk = ZC + k * lh
        B.box((x0 + x1) / 2, (yk + y1) / 2, zk, (x1 - x0) - 2 * ins, y1 - yk, lh, "brick_pale", hid, bevel=0.15)
        B.box((x0 + x1) / 2, (yk + y1) / 2 + 0.4, zk + lh, (x1 - x0) - 2 * ins - 1.2, y1 - yk - 1.6, 0.25, "soil", hid)
        # its arcade: an arched opening every four metres along the front
        n = int(((x1 - x0) - 2 * ins - 4.0) / 4.0)
        for i in range(n):
            ax = x0 + ins + 2.0 + (i + 0.5) * ((x1 - x0) - 2 * ins - 4.0) / n
            for ww, z0, hh in ((2.3, 0.4, 2.9), (1.9, 3.3, 0.4), (1.3, 3.7, 0.3), (0.6, 4.0, 0.2)):
                B.box(ax, yk - 0.01, zk + z0, ww, 0.08, hh, "dark", hid)
        # the planting on its top: trees, cypresses, palms, bushes along the edge
        zt = zk + lh + 0.25; xa, xb = x0 + ins + 1.5, x1 - ins - 1.5
        for i in range(int((xb - xa) / 3.0)):
            px = xa + (i + 0.5) * (xb - xa) / int((xb - xa) / 3.0)
            PTS["bush"].append(((px + R.uniform(-0.5, 0.5), yk + 2.2, zt), (0, 0, R.uniform(0, 6.28)), (R.uniform(0.55, 0.8),) * 3, R.randrange(3)))
        for i in range(R.randint(3, 5)):
            PTS["olive"].append(((R.uniform(xa + 2, xb - 2), R.uniform(yk + 5.5, min(yk + 12, y1 - 3)), zt), (0, 0, R.uniform(0, 6.28)), (R.uniform(1.2, 1.6),) * 3, R.randrange(2)))
        for i in range(R.randint(2, 4)):
            PTS["cypress"].append(((R.uniform(xa + 1, xb - 1), R.uniform(yk + 4, min(yk + 10, y1 - 2)), zt), (0, 0, R.uniform(0, 6.28)), (R.uniform(4.0, 5.5),) * 3, R.randrange(2)))
        for i in range(R.randint(1, 3)):
            palm(R.uniform(xa + 2, xb - 2), R.uniform(yk + 6, min(yk + 14, y1 - 3)), z=zt, s=R.uniform(0.8, 1.0))
        # vines hanging over the edge of each level, down its face
        for i in range(int((xb - xa) / 0.9)):
            vx = xa + i * 0.9 + R.uniform(-0.3, 0.3); ln = R.uniform(1.2, lh * 0.85)
            vh = B.next_id()
            for j in range(int(ln / 0.22)):
                vz = zk + lh - j * 0.22 + R.uniform(-0.05, 0.05); vy = yk - 0.08 - R.uniform(0.0, 0.35)
                sx = R.uniform(0.18, 0.34)
                B.quad([(vx - sx / 2 + R.uniform(-0.1, 0.1), vy, vz), (vx + sx / 2, vy - 0.02, vz + R.uniform(-0.05, 0.05)),
                        (vx + sx / 2, vy, vz - 0.3), (vx - sx / 2, vy - 0.03, vz - 0.28)], "leafvine", vh)
    # a pavilion on the top level
    zt = ZC + levels * lh + 0.25
    B.box((x0 + x1) / 2, y1 - 7.0, zt, 9.0, 7.0, 4.2, "brick_pale", hid, bevel=0.12)
    merlons((x0 + x1) / 2 - 3.8, (x0 + x1) / 2 + 3.8, y1 - 10.8, zt + 4.2, step=1.6, w=1.0, mat="glaze", hid=hid)
    for k in range(levels):
        LIGHTS.append((((x0 + x1) / 2 + R.uniform(-8, 8), y0 + k * 5.0 - 1.5, ZC + k * lh + 2.0), 160, "lamp"))

# ------------------------------------------------------------------ the palace on the river
def palace(x0, x1):
    hid = B.next_id(); yf = FRONT - 1.0
    B.box((x0 + x1) / 2, yf + 4.0, ZC, x1 - x0, 8.0, 16.0, "brick", hid, batter=0.45, bevel=0.2)
    merlons(x0 + 1.0, x1 - 1.0, yf + 0.9, ZC + 16.0, hid=hid)
    B.box((x0 + x1) / 2, yf - 0.02, ZC + 12.4, x1 - x0 - 2.0, 0.1, 1.3, "glaze", hid)           # a glazed frieze under the merlons
    x = x0 + 6.0
    while x < x1 - 4.0:
        B.box(x, yf + 2.5, ZC, 8.0, 7.5, 21.0, "brick", hid, batter=0.4, bevel=0.2)
        merlons(x - 3.0, x + 3.0, yf - 0.6, ZC + 21.0, hid=hid)
        B.box(x, yf - 1.27, ZC + 16.6, 3.6, 0.1, 1.3, "glaze", hid)
        if R.random() < 0.5:
            LIGHTS.append(((x, yf - 3.0, ZC + 22.5), 300, "torch"))
        x += 16.0
    gx = (x0 + x1) / 2                                    # the river gate, glazed
    B.box(gx, yf + 1.0, ZC, 16.0, 8.0, 19.0, "glaze", hid, bevel=0.12)
    merlons(gx - 7.0, gx + 7.0, yf - 2.4, ZC + 19.0, step=1.8, w=1.25, mat="glaze", hid=hid)
    for ww, z0, hh in ((4.6, 0.0, 7.5), (4.0, 7.5, 0.8), (3.0, 8.3, 0.6), (1.8, 8.9, 0.4)):
        B.box(gx, yf - 3.02, ZC + z0, ww, 0.1, hh, "dark", hid)
    for k, (dx, dy, w, d, h) in enumerate(((-40, 40, 46, 34, 24), (30, 50, 40, 40, 26), (75, 30, 26, 26, 22), (-70, 60, 30, 30, 20))):
        B.box(gx + dx, yf + dy, ZC, w, d, h, "brick_pale", hid, batter=0.4, bevel=0.2)
        merlons(gx + dx - w / 2 + 1.0, gx + dx + w / 2 - 1.0, yf + dy - d / 2 + 0.6, ZC + h, hid=hid)
    for i in range(10):
        palm(R.uniform(x0 + 8, x1 - 8), yf + R.uniform(14, 30), s=R.uniform(1.15, 1.35))
    for i in range(6):
        PTS["cypress"].append(((R.uniform(x0 + 8, x1 - 8), yf + R.uniform(12, 30), ZC), (0, 0, R.uniform(0, 6.28)), (R.uniform(5.0, 6.0),) * 3, R.randrange(2)))

# ------------------------------------------------------------------ the city, laid out
GX = at(-11.5, 280.0)                     # the Ishtar Gate, 11.5 degrees left, its face 280 m away
SQ = (GX - 34.0, GX + 34.0)
ZX, ZY = at(5.0, 600.0), 600.0            # Etemenanki, 5 degrees right, its middle 600 m away
GA = (at(15.0, 235.0) - 20.0, at(15.0, 235.0) + 20.0, 235.0, 279.0)    # the Hanging Gardens, 15 degrees right
GQ = (GA[0] - 8.0, GA[1] + 26.0)          # the garden quay opening before them
PAL = (GQ[1] + 2.0, 330.0)                 # the palace along the river, then the river walls
print("LAYOUT gate", round(GX, 1), "ziggurat", round(ZX, 1), "gardens", [round(v, 1) for v in GA], "palace", [round(v, 1) for v in PAL])
FLAT[:] = [(SQ[0], SQ[1], FRONT - 5.0, 385.0), (GQ[0], GQ[1], FRONT - 5.0, GA[3] + 12.0), (PAL[0], PAL[1], FRONT - 5.0, FRONT + 90.0),
           (ZX - 80.0, ZX + 80.0, ZY - 110.0, ZY + 65.0)]

quay(-1150.0, 1150.0)
for xc, w in ((SQ[0] + 34.0, 30.0), (-160.0, 12.0), (-290.0, 12.0), (-420.0, 10.0), ((GQ[0] + GQ[1]) / 2, 22.0), (PAL[1] + 60.0, 10.0), (-700.0, 10.0), (560.0, 10.0)):
    stair(xc, w)
for i in range(16):                        # boats along the quay, more near the steps
    x = R.uniform(-700, 450); quffa(x, D0 - R.uniform(4.0, 14.0))
for i in range(7):
    reed_boat(R.uniform(-650, 420), D0 - R.uniform(3.0, 9.0), R.uniform(6.5, 9.0), R.uniform(-0.25, 0.25))
cargo_boat(-235.0, D0 - 9.0, 0.06); cargo_boat(128.0, D0 - 12.0, -0.04); cargo_boat(-520.0, D0 - 11.0, 0.03)

def floors_front(cx):
    ang = math.degrees(math.atan2(cx, FRONT))
    if -1.0 < ang < 10.5:                   # lower before Etemenanki, so its first tier shows over the roofs
        return R.choice((1, 2, 2, 2))
    return R.choice((1, 2, 2, 2, 3, 3, 3, 4))

def floors_back(cx):
    return R.choice((2, 2, 3, 3, 4))

# the harbour quarter: the riverfront row, two rows behind it, and quieter houses further in
for (x0, x1) in ((-430.0, SQ[0]), (SQ[1], GQ[0])):
    AWN = 0.5; row(x0, x1, FRONT, (9.0, 14.0), floors_front, 2, jitter=(-0.8, 3.2)); AWN = 0.28
    row(x0 + R.uniform(-3, 3), x1, FRONT + 18.0, (9.0, 13.0), lambda cx: R.choice((2, 2, 3, 3, 4)), 1)
    row(x0 + R.uniform(-3, 3), x1, FRONT + 36.0, (9.0, 13.0), lambda cx: R.choice((2, 3, 3, 4)), 1)
    for k in range(3, 14):
        row(x0 + R.uniform(-5, 5), x1, FRONT + 18.0 * k, (10.0, 14.0), floors_back, 1, gap_every=(2, 5))
# behind the gate square and the garden quay, so their gaps show a city and not an empty plain
for k in range(1, 12):
    row(SQ[0] - 10, SQ[1] + 10, 330.0 + 18.0 * k, (10.0, 14.0), floors_back, 1, gap_every=(2, 5), skip=[(GX - 12, GX + 12)])
    row(GQ[0], GQ[1], 290.0 + 18.0 * k, (10.0, 14.0), floors_back, 1, gap_every=(2, 5))
for k in range(0, 9):                      # the city beyond Etemenanki's precinct, toward the right
    row(GQ[1], PAL[1] + 160, 230.0 + 18.0 * k, (10.0, 14.0), floors_back, 1, gap_every=(2, 5))
# a few tall buildings further in, so the eye knows the city goes on: temple gates and towers over the roofs
for (ang, dist, w, h) in ((-26.0, 520.0, 30.0, 22.0), (-4.0, 420.0, 24.0, 18.0), (22.0, 520.0, 34.0, 24.0), (-40.0, 640.0, 40.0, 26.0), (33.0, 700.0, 28.0, 25.0)):
    x = at(ang, dist); hid = B.next_id(); zg = ground(x, dist - w * 0.4)
    B.box(x, dist, zg, w, w * 0.8, h, "brick_pale", hid, batter=0.5, bevel=0.2)
    merlons(x - w / 2 + 1.0, x + w / 2 - 1.0, dist - w * 0.4 + 0.6, zg + h, mat="glaze", hid=hid)
for i in range(60):                        # palms in the courtyards behind the riverfront, their crowns above the roofs
    palm(R.uniform(-420, GQ[0]), R.uniform(FRONT + 20, FRONT + 120), s=R.uniform(1.15, 1.45))
for i in range(30):
    ox, oy = R.uniform(-420, GQ[0]), R.uniform(FRONT + 22, FRONT + 90)
    PTS["olive"].append(((ox, oy, ground(ox, oy)), (0, 0, R.uniform(0, 6.28)), (R.uniform(1.6, 2.2),) * 3, R.randrange(2)))
for i in range(70):                        # v8: palms and cypresses over the roofs further up the rise, so the city reads as going back
    px, py = R.uniform(-420, PAL[1] + 140), R.uniform(FRONT + 120, FRONT + 330)
    if any(x0 - 6 < px < x1 + 6 and y0 - 6 < py < y1 + 6 for (x0, x1, y0, y1) in FLAT):
        continue
    if R.random() < 0.7:
        palm(px, py, s=R.uniform(1.15, 1.5))
    else:
        PTS["cypress"].append(((px, py, ground(px, py)), (0, 0, R.uniform(0, 6.28)), (R.uniform(4.5, 6.5),) * 3, R.randrange(2)))

# people along the promenade, more at the steps and on the gate square
for i in range(48):                        # in small groups, talking, trading, waiting for a boat
    cx, cy = R.uniform(-420.0, PAL[0] + 20.0), D0 + R.uniform(2.5, 9.0)
    for j in range(R.choice((1, 1, 2, 2, 3, 4))):
        person(cx + R.uniform(-1.6, 1.6), cy + R.uniform(-1.0, 1.0))
for xc, w in ((SQ[0] + 34.0, 30.0), ((GQ[0] + GQ[1]) / 2, 22.0), (-160.0, 12.0), (-290.0, 12.0)):
    for i in range(R.randint(2, 5)):          # at the water's edge: filling jars, washing, stepping into a boat
        k = R.randint(9, 13); person(xc + R.uniform(-w / 2 + 0.5, w / 2 - 0.5), D0 - (k - 0.5) * 0.62, ZC - k * (ZC + 0.3) / 14)
for i in range(16):
    cx, cy = R.uniform(SQ[0] + 6, SQ[1] - 6), R.uniform(FRONT + 4, 262.0)
    for j in range(R.choice((1, 2, 3))):
        person(cx + R.uniform(-1.4, 1.4), cy + R.uniform(-1.0, 1.0))

# the riverfront palms along the promenade
x = -1100.0
while x < 1100.0:
    inside = SQ[0] + 6 < x < SQ[1] - 6 or GQ[0] + 6 < x < GQ[1] - 6
    if not inside:
        palm(x + R.uniform(-1.0, 1.0), D0 + R.uniform(4.0, 7.5), s=R.uniform(0.95, 1.3))
    x += R.uniform(9.0, 17.0)

gate_square(SQ[0], SQ[1], 280.0)
ishtar(GX, 280.0)
ztop = ziggurat(ZX, ZY)
gardens(*GA)
hid = B.next_id()
B.box((GQ[0] + GQ[1]) / 2, (FRONT - 1 + GA[2]) / 2, ZC - 0.5, GQ[1] - GQ[0], GA[2] - FRONT + 2, 0.5, "paving", hid)
for side in (GQ[0] + 3.5, GQ[1] - 3.5):
    y = FRONT + 5.0
    while y < GA[2] - 6:
        palm(side + R.uniform(-0.4, 0.4), y, s=R.uniform(1.0, 1.15)); y += R.uniform(11.0, 13.5)
palace(*PAL)
wall_run(-1150.0, -430.0, FRONT - 1.0)
wall_run(PAL[1], 1150.0, FRONT - 1.0)
for xc in (-430.0, PAL[1]):               # the great towers where the walls meet the harbour
    hid = B.next_id(); B.box(xc, FRONT + 6.0, ZC, 15.0, 16.0, 24.0, "brick", hid, batter=0.5, bevel=0.25)
    merlons(xc - 6.5, xc + 6.5, FRONT - 1.4, ZC + 24.0, hid=hid)
    B.box(xc, FRONT - 2.02, ZC + 16.0, 6.0, 0.1, 1.4, "glaze", hid)
    LIGHTS.append(((xc, FRONT - 4.0, ZC + 25.5), 600, "brazier"))
for i in range(40):                        # palms behind the walls, over them
    palm(R.choice((R.uniform(-1100, -450), R.uniform(PAL[1] + 20, 1100))), FRONT + R.uniform(14, 60), s=R.uniform(1.2, 1.5))
# torches along the promenade (in every light: posts and pitch-dark heads by day, burning by night)
x = -420.0
while x < PAL[0]:
    if not (SQ[0] < x < SQ[1] or GQ[0] < x < GQ[1]):
        LIGHTS.append(((x, D0 + 2.0, ZC + 2.4), 140, "torch"))
        B.box(x, D0 + 2.0, ZC, 0.12, 0.12, 2.2, "wood", B.next_id())
    x += R.uniform(22.0, 30.0)

# the city's ground, under everything: a sheet following the rise (v8), six metres a square
_tb = bmesh.new(); _xs = [-1200.0 + 6.0 * i for i in range(401)]; _ys = [FRONT - 3.0 + 6.0 * j for j in range(151)]
_V = [[_tb.verts.new((gx_, gy_, ground(gx_, gy_) - 0.04)) for gx_ in _xs] for gy_ in _ys]
for j in range(len(_ys) - 1):
    for i in range(len(_xs) - 1):
        _tb.faces.new((_V[j][i], _V[j][i + 1], _V[j + 1][i + 1], _V[j + 1][i]))
_tme = bpy.data.meshes.new("ground"); _tb.to_mesh(_tme); _tb.free(); _tme.materials.append(M["paving"])
COLL.objects.link(bpy.data.objects.new("ground", _tme))
tick("built"); city = B.finish("city", COLL, M); tick("finished")
if CREEP:                                   # refined: the creepers, one mesh with its UVs
    _cb = bmesh.new(); _uv = _cb.loops.layers.uv.new("UVMap")
    for q in CREEP:
        _f = _cb.faces.new([_cb.verts.new(v) for v in q])
        for _l, _t in zip(_f.loops, ((0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0))):
            _l[_uv].uv = _t
    _cm = bpy.data.meshes.new("creepers"); _cb.to_mesh(_cm); _cb.free(); _cm.materials.append(M["creeper"])
    COLL.objects.link(bpy.data.objects.new("creepers", _cm)); print("CREEPERS", len(CREEP))
print("CITY faces", sum(len(o.data.polygons) for o in city), "in", len(city), "chunks")

# ------------------------------------------------------------------ the plants: palms made here, trees and bushes scanned (Poly Haven)
PALMS = bpy.data.collections.new("palms"); HIDE.children.link(PALMS)
for i in range(8):
    L.palm_mesh("palm%d" % i, random.Random(100 + i), R.uniform(9.0, 15.5), PALM_MATS, PALMS, i)
def coll_of(name, objs):
    c = bpy.data.collections.new(name); HIDE.children.link(c)
    for o in objs:
        for c0 in o.users_collection:
            c0.objects.unlink(o)
        c.objects.link(o)
    return c
OLIVE = coll_of("olive", L.load_model("island_tree_01", ["island_tree_01_LOD1"], HIDE) + L.load_model("island_tree_02", ["island_tree_02_LOD1"], HIDE))
ACACIA = coll_of("acacia", L.load_model("tree_small_02", ["tree_small_02_LOD1"], HIDE))
CYP = coll_of("cypress", L.load_model("othonna_cerarioides", ["othonna_cerarioides_a_LOD1", "othonna_cerarioides_b_LOD1"], HIDE))
BUSH = coll_of("bush", L.load_model("searsia_burchellii", ["searsia_burchellii_medium_LOD1", "searsia_burchellii_small_LOD1", "searsia_burchellii_large_LOD2"], HIDE))
JAR = coll_of("jar", L.load_model("ceramic_pot", ["ceramic_pot"], HIDE) + L.load_model("planter_pot_clay", ["planter_pot_clay"], HIDE))
# (the sources stay renderable, parked 4 km under the ground: hiding them hides every copy; the instancer resets their place)
for name, src in (("palm", PALMS), ("olive", OLIVE), ("cypress", CYP), ("bush", BUSH), ("jar", JAR)):
    pts = PTS[name]
    if pts:
        n = len(src.objects)
        pts = [(p[0], p[1], p[2], (p[3] if len(p) > 3 else 0) % n) for p in pts]
        L.instancer("inst_" + name, pts, src, COLL, coll_mode=True)
        print("INSTANCES", name, len(pts))

if os.environ.get("NOTREES"):
    # 3.36: the plants unseen by the eye, their shadows kept (the city as it stands behind them), for the live 3D model: there the
    # trees and palms stand as cards of their own, and the city behind them must hold its own walls, not the trees' picture
    for name in ("palm", "olive", "cypress", "bush"):
        ob = bpy.data.objects.get("inst_" + name)
        if ob: ob.visible_camera = False
    for c in (PALMS, OLIVE, CYP, BUSH):
        for o in c.objects: o.visible_camera = False
    print("NOTREES: the plants hidden from the eye, their shadows kept")
tick("plants")
# ------------------------------------------------------------------ light
world = bpy.data.worlds.new("world"); SC.world = world; world.use_nodes = True; wn = world.node_tree; wn.nodes.clear()
wout = wn.nodes.new("ShaderNodeOutputWorld"); bg = wn.nodes.new("ShaderNodeBackground"); wn.links.new(bg.outputs[0], wout.inputs[0])
sun = bpy.data.lights.new("sun", "SUN"); so = bpy.data.objects.new("sun", sun); COLL.objects.link(so)
if not NIGHT:
    # the sun behind the eye's left, 36 degrees up: the faces toward the river lit, the sides toward the left bright, shade to the right
    # (the lights of the day move it: SUNAZ, SUNEL, SUNSTR, SUNCOL, SKYSTR, DUST; the evening, DUSK, puts it low with the first lamps)
    SUN_AZ, SUN_EL = envf("SUNAZ", "116"), envf("SUNEL", "31")
    sk = wn.nodes.new("ShaderNodeTexSky"); sk.sky_type = "NISHITA"; sk.sun_disc = False
    sk.sun_elevation = math.radians(SUN_EL); sk.altitude = 0.0; sk.air_density = 1.0; sk.dust_density = envf("DUST", "2.2"); sk.ozone_density = 1.0
    sk.sun_rotation = math.radians(90.0 + SUN_AZ)          # Nishita's rotation is measured from +x; straight ahead is +y
    wn.links.new(sk.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = envf("SKYSTR", "0.30")
    sun.energy = envf("SUNSTR", "4.2"); sun.angle = math.radians(1.2); sun.color = envc("SUNCOL", "1.0,0.93,0.82")
    az = math.radians(SUN_AZ); el = math.radians(SUN_EL)
    to_sun = Vector((-math.sin(az) * math.cos(el), math.cos(az) * math.cos(el), math.sin(el)))
else:
    # the moon behind the eye's left, as the sun by day, so the city's faces are silver in its light and the gate's blue shows; the night
    # sky's own light in the shade (her night look before had the moon behind the city, and the city was only a silhouette)
    SUN_AZ, SUN_EL = envf("SUNAZ", "140"), envf("SUNEL", "28")
    bg.inputs[0].default_value = (*envc("NIGHTSKY", "0.010,0.017,0.045"), 1); bg.inputs[1].default_value = envf("SKYSTR", "1.0")
    sun.energy = envf("SUNSTR", "0.65"); sun.angle = math.radians(0.6); sun.color = envc("MOONCOL", "0.62,0.74,1.0")
    az = math.radians(SUN_AZ); el = math.radians(SUN_EL)
    to_sun = Vector((-math.sin(az) * math.cos(el), math.cos(az) * math.cos(el), math.sin(el)))
so.rotation_euler = (-to_sun).to_track_quat("-Z", "Y").to_euler()
LAMPK = envf("LAMPK", "0.75")
for i, (p, w, kind) in enumerate(LIGHTS):
    if LIT and LAMPK > 0:                  # the lamps burn only in the evening and the nights; their heads are there in every light
        lt = bpy.data.lights.new("l%d" % i, "POINT"); lt.energy = w * LAMPK; lt.shadow_soft_size = 0.25 if kind != "inside" else 1.5
        lt.color = (1.0, 0.52, 0.18) if kind != "lamp" else (1.0, 0.62, 0.30)
        lo = bpy.data.objects.new("l%d" % i, lt); lo.location = p; COLL.objects.link(lo)
    if kind in ("torch", "brazier"):
        hid = 0; bm = bmesh.new()
        r = bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=0.22 if kind == "torch" else 0.5, radius2=0.0, depth=0.7 if kind == "torch" else 1.2)
        for v in r["verts"]:
            v.co = Vector((p[0] + v.co.x, p[1] + v.co.y, p[2] + v.co.z + 0.1))
        me = bpy.data.meshes.new("fl%d" % i); bm.to_mesh(me); bm.free(); me.materials.append(M["flame"] if kind == "torch" else M["flame_b"])
        fo = bpy.data.objects.new("fl%d" % i, me); COLL.objects.link(fo); fo.visible_shadow = False
print("LIGHTS", len(LIGHTS))

# ------------------------------------------------------------------ the eye
cam = bpy.data.cameras.new("cam"); cam.clip_start = 0.5; cam.clip_end = 6000
co = bpy.data.objects.new("cam", cam); COLL.objects.link(co); SC.camera = co; co.location = (0.0, 0.0, H)
if VIEW == "pano":
    cam.type = "PANO"; cam.panorama_type = "EQUIRECTANGULAR"
    cam.longitude_min, cam.longitude_max = math.radians(-LON), math.radians(LON)
    cam.latitude_min, cam.latitude_max = math.radians(LAT_MIN), math.radians(LAT_MAX)
    co.rotation_euler = Euler((math.radians(90.0), 0, 0), "XYZ")
    SC.render.film_transparent = True
else:
    # the head: 1127 by 446 CSS pixels, 16 to a degree, the horizon 172 rows down
    cam.type = "PERSP"; cam.sensor_fit = "HORIZONTAL"; cam.angle = math.radians(envf("HEADFOV", "70.4"))   # 44: the app's own scale
    co.rotation_euler = Euler((math.radians(90.0 - envf("PITCH", "3.65")), 0, math.radians(float(os.environ.get("TURN", "0")))), "XYZ")
    SC.render.film_transparent = False
    wbm = bmesh.new(); bmesh.ops.create_grid(wbm, x_segments=1, y_segments=1, size=1.0)
    for v in wbm.verts:
        v.co = Vector((v.co.x * 3000.0, v.co.y * (D0 + 2.0) / 2 + (D0 + 2.0) / 2 - 0.5, 0.0))
    wme = bpy.data.meshes.new("water"); wbm.to_mesh(wme); wbm.free(); wme.materials.append(M["water"])
    wo = bpy.data.objects.new("water", wme); COLL.objects.link(wo)
    # its ripples: a fine noise in the normal
    wt = M["water"].node_tree; wb = wt.nodes["Principled BSDF"]
    nz = wt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.6; nz.inputs["Detail"].default_value = 4.0
    mp = wt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (0.5, 2.2, 1.0)
    tc = wt.nodes.new("ShaderNodeTexCoord"); wt.links.new(tc.outputs["Object"], mp.inputs[0]); wt.links.new(mp.outputs[0], nz.inputs["Vector"])
    bp = wt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.12; bp.inputs["Distance"].default_value = 0.02
    wt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); wt.links.new(bp.outputs[0], wb.inputs["Normal"])
open(os.path.splitext(OUT)[0] + ".json", "w").write(json.dumps({"lon": LON, "latMin": LAT_MIN, "latMax": LAT_MAX, "eye": [0.0, 0.0, H],
    "mode": MODE, "view": VIEW, "shore": D0, "sun": [SUN_AZ, SUN_EL]}))

# ------------------------------------------------------------------ the render
SC.render.engine = "CYCLES"; cy = SC.cycles; cy.device = "CPU"; cy.samples = SAMP; cy.filter_width = 1.35
cy.use_adaptive_sampling = True; cy.adaptive_threshold = envf("ADAPT", "0.015" if not LIT else "0.02")
cy.use_denoising = True; cy.denoiser = "OPENIMAGEDENOISE"; cy.max_bounces = 6; cy.diffuse_bounces = 3; cy.glossy_bounces = 3
cy.transparent_max_bounces = 8; cy.light_sampling_threshold = 0.01
SC.render.resolution_x, SC.render.resolution_y, SC.render.resolution_percentage = RW, RH, 100
if os.environ.get("BORDER"):
    _b = [float(x) for x in os.environ["BORDER"].split(",")]; SC.render.use_border = True; SC.render.use_crop_to_border = True
    SC.render.border_min_x, SC.render.border_max_x, SC.render.border_min_y, SC.render.border_max_y = _b
SC.view_settings.view_transform = "AgX"
try:
    SC.view_settings.look = os.environ.get("LOOK", "AgX - Medium High Contrast")
except TypeError as e:
    print("LOOK NOT FOUND", e); SC.view_settings.look = "AgX - Punchy"
SC.view_settings.exposure = envf("EXPO", "0.0" if not NIGHT else "0.6")
SC.render.image_settings.file_format = "PNG"; SC.render.image_settings.color_mode = "RGBA"; SC.render.filepath = OUT
vl = SC.view_layers[0]; vl.use_pass_z = True
if VIEW == "pano":
    SC.use_nodes = True; ct = SC.node_tree; ct.nodes.clear()
    rl = ct.nodes.new("CompositorNodeRLayers"); comp = ct.nodes.new("CompositorNodeComposite"); ct.links.new(rl.outputs["Image"], comp.inputs[0])
    fo = ct.nodes.new("CompositorNodeOutputFile"); fo.base_path = os.path.dirname(os.path.abspath(OUT)); fo.format.file_format = "OPEN_EXR"
    fo.format.color_depth = "32"; fo.file_slots[0].path = os.path.splitext(os.path.basename(OUT))[0] + "_depth_"
    ct.links.new(rl.outputs["Depth"], fo.inputs[0])
if os.environ.get("SAVEBLEND"):
    bpy.ops.wm.save_as_mainfile(filepath=os.environ["SAVEBLEND"])
tick("render start"); bpy.ops.render.render(write_still=True); tick("rendered")
print("RENDERED", OUT)
