"""Starter scene in the style of a patent engraving: cream paper, ruled-line shading, inked outlines, one red accent.

Shows the whole pipeline on two parts, a flat arm pushed into depth and a round knob spun about an axis,
with a small wheel following the arm by arithmetic (a motion “set by ratio”: nothing in the scene pushes it). Replace the outlines with ones traced from the drawing.

In Blender:   /Applications/Blender.app/Contents/MacOS/Blender --python blender_engraving.py
Without it:   pip install bpy     (each bpy release needs one exact version of Python; check before installing)
              python3 blender_engraving.py --still 40        writes frame_0040.png
              python3 blender_engraving.py --frames 1 96     writes them all; run two copies with --step 2
"""
import bpy, bmesh, math, os, sys
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.getcwd()
U = .01                                   # one unit of the traced drawing
PAPER, INK, RED = (.86, .80, .67, 1), (.022, .017, .013, 1), (.50, .085, .035, 1)
LIGHT = (-.5, .68, .53)                   # upper left, as engravers drew it
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
TOOL = bpy.data.collections.new('Machine'); S.collection.children.link(TOOL)     # only this collection is outlined

# ---------- ink ----------
def node(t, kind, **kw):
    n = t.nodes.new(kind)
    for a, v in kw.items(): setattr(n, a, v)
    return n
def calc(t, op, a, b=None, clamp=False):
    n = node(t, 'ShaderNodeMath', operation=op, use_clamp=clamp)
    for i, v in enumerate((a, b)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: t.links.new(v, n.inputs[i])
    return n.outputs[0]
def engraved(name, pitch=.05, along=(0, 0, 1), paper=PAPER):
    """Ruled lines that thicken on the side away from the light. No lamps: the ink is worked out from each face's angle."""
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear()
    g = node(t, 'ShaderNodeNewGeometry'); tc = node(t, 'ShaderNodeTexCoord')
    def dot(v, c):
        d = node(t, 'ShaderNodeVectorMath', operation='DOT_PRODUCT'); t.links.new(v, d.inputs[0]); d.inputs[1].default_value = c; return d.outputs['Value']
    width = calc(t, 'ADD', calc(t, 'MULTIPLY', dot(g.outputs['Normal'], LIGHT), -.32), .30, True)
    def rule(way): return calc(t, 'LESS_THAN', calc(t, 'FRACT', calc(t, 'ADD', calc(t, 'DIVIDE', dot(tc.outputs['Object'], way), pitch), 1000.)), width)
    flat = calc(t, 'GREATER_THAN', calc(t, 'ABSOLUTE', dot(tc.outputs['Normal'], along)), .9)      # a face square to the ruling would come out solid black or blank,
    across = (.5, 1, 0) if along[2] else (0, .3, 1)                                                 # so rule those the other way
    line = calc(t, 'ADD', calc(t, 'MULTIPLY', rule(along), calc(t, 'SUBTRACT', 1., flat)), calc(t, 'MULTIPLY', rule(across), flat))
    mix = node(t, 'ShaderNodeMix', data_type='RGBA'); mix.inputs[6].default_value = paper; mix.inputs[7].default_value = INK; t.links.new(line, mix.inputs[0])
    e = node(t, 'ShaderNodeEmission'); t.links.new(mix.outputs[2], e.inputs[0]); o = node(t, 'ShaderNodeOutputMaterial'); t.links.new(e.outputs[0], o.inputs[0]); return m

# ---------- the two ways to make most parts ----------
def add(name, bm, mat, parent=None, at=(0, 0, 0)):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(mat)
    o = bpy.data.objects.new(name, me); TOOL.objects.link(o); o.parent = parent; o.location = at; return o
def prism(name, outline, z0, z1, mat, **k):
    """a traced outline pushed into depth, like a cookie cutter"""
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x * U, y * U, z0 * U)) for x, y in outline]); r = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, vec=(0, 0, (z1 - z0) * U), verts=[v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)]); return add(name, bm, mat, **k)
def lathe(name, profile, mat, n=96, **k):
    """a profile of (radius, height) spun about an axis, like wood on a lathe"""
    bm = bmesh.new(); rings = [[bm.verts.new((r * U * math.cos(math.tau * i / n), r * U * math.sin(math.tau * i / n), z * U)) for i in range(n)] for r, z in profile]
    for a, b in zip(rings, rings[1:]):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bm.faces.new(rings[0]); bm.faces.new(rings[-1]); return add(name, bm, mat, **k)

# ---------- parts: name each with the inventor's own letter or number ----------
IRON, STEEL, ACCENT = engraved('Iron'), engraved('Steel', .04), engraved('The part to watch', .05, paper=RED)
half = [(60 * math.cos(math.radians(a)), 60 * math.sin(math.radians(a))) for a in range(90, 271, 10)]; tip = [(300 + 32 * math.cos(math.radians(a)), 32 * math.sin(math.radians(a))) for a in range(-90, 91, 10)]
arm = prism('Arm 1', half + tip, -14, 14, IRON)
knob = lathe('Knob 2', [(22, 14), (22, 60), (30, 72), (30, 100), (20, 110)], ACCENT, parent=arm, at=(300 * U, 0, 0))
hub = lathe('Shaft 3', [(24, -90), (24, 60)], STEEL)
wheel = prism('Wheel 4', [((74 if i % 4 < 2 else 62) * math.cos(math.tau * i / 48), (74 if i % 4 < 2 else 62) * math.sin(math.tau * i / 48)) for i in range(48)], -80, -50, STEEL, at=(-150 * U, 0, 0))

# ---------- motion: one part leads, the others follow by arithmetic ----------
END, RATIO = 96, -1.5
for f in range(1, END + 1):
    a = math.tau * (f - 1) / END; arm.rotation_euler.z = a; wheel.rotation_euler.z = a * RATIO
    for o in (arm, wheel): o.keyframe_insert('rotation_euler', index=2, frame=f)
S.frame_start, S.frame_end = 1, END

# ---------- camera, paper, outlines ----------
w = bpy.data.worlds.new('Paper'); S.world = w; w.use_nodes = True
for n in w.node_tree.nodes:
    if n.type == 'BACKGROUND': n.inputs[0].default_value = PAPER
cd = bpy.data.cameras.new('Camera'); cd.type = 'ORTHO'; cd.ortho_scale = 11; cam = bpy.data.objects.new('Camera', cd); S.collection.objects.link(cam); S.camera = cam
cam.rotation_euler = (math.radians(38), 0, math.radians(-16)); cam.location = cam.rotation_euler.to_matrix() @ Vector((0, 0, 20))
r = S.render; r.engine = 'CYCLES'; S.cycles.samples = 12; S.cycles.use_denoising = False; S.cycles.max_bounces = 0     # flat ink needs no light bounces
S.view_settings.view_transform = 'Standard'; r.resolution_x, r.resolution_y, r.fps = 1920, 1080, 24
r.use_freestyle = True; VL = S.view_layers[0]; VL.use_freestyle = True; fs = VL.freestyle_settings; fs.crease_angle = math.radians(140)
while fs.linesets: fs.linesets.remove(fs.linesets[0])
ls = fs.linesets.new('Outlines'); ls.select_by_collection = True; ls.collection = TOOL; ls.select_silhouette = ls.select_border = ls.select_crease = True
if ls.linestyle is None: ls.linestyle = bpy.data.linestyles.new('Ink')
ls.linestyle.color = INK[:3]; ls.linestyle.thickness = 4
S.frame_set(1)

A = sys.argv
if '--still' in A or '--frames' in A:
    i = A.index('--still') if '--still' in A else A.index('--frames'); first = int(A[i + 1]); last = first if '--still' in A else int(A[i + 2]); step = int(A[A.index('--step') + 1]) if '--step' in A else 1
    r.threads_mode = 'FIXED'; r.threads = 1 if step > 1 else (os.cpu_count() or 1)
    for f in range(first, last + 1, step):
        S.frame_set(f); r.filepath = os.path.join(os.getcwd(), f'frame_{f:04d}.png'); bpy.ops.render.render(write_still=True)
elif bpy.app.background: bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, 'engraving_starter.blend'))
