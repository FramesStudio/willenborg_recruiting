"""Blender-Szene: Vom Rohbau zum Lieblingsraum (Maler Willenborg).
Aufruf: Blender -b -P build_room.py -- <texdir> <outdir> <states z.B. 0,3,6> <cams desk,mob> <preview|final|save>
"save" speichert die Szene (fertiger Raum) als raum_willenborg.blend, ohne zu rendern.
"""
import bpy, bmesh, sys, os, json, math, random
from mathutils import Vector, Euler

argv = sys.argv[sys.argv.index("--") + 1:]
TEX, OUT = argv[0], argv[1]
STATES = [int(s) for s in argv[2].split(",")]
CAMS = argv[3].split(",")
QUALITY = argv[4]
os.makedirs(OUT, exist_ok=True)
random.seed(11)
LINES = json.load(open(os.path.join(TEX, "lines.json")))

# ------------------------------------------------------------------ Grundszene
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = "CYCLES"
try:
    cp = bpy.context.preferences.addons["cycles"].preferences
    cp.compute_device_type = "METAL"
    cp.get_devices()
    for d in cp.devices:
        d.use = True
    scene.cycles.device = "GPU"
except Exception as e:
    print("GPU setup failed", e)
scene.cycles.samples = 48 if QUALITY == "preview" else 200
scene.cycles.use_denoising = True
try:
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
except Exception:
    pass
scene.cycles.max_bounces = 10
scene.cycles.diffuse_bounces = 5
scene.cycles.glossy_bounces = 4
scene.cycles.transparent_max_bounces = 8
scene.cycles.sample_clamp_indirect = 8
scene.cycles.caustics_reflective = False
scene.cycles.caustics_refractive = False
for vt, look in (("AgX", "AgX - Medium High Contrast"), ("AgX", "Medium High Contrast"), ("Filmic", "Medium High Contrast")):
    try:
        scene.view_settings.view_transform = vt
        try:
            scene.view_settings.look = look
        except Exception:
            pass
        break
    except Exception:
        continue
scene.view_settings.exposure = 0.35

COLL = {}


def coll(name):
    if name not in COLL:
        c = bpy.data.collections.new(name)
        scene.collection.children.link(c)
        COLL[name] = c
    return COLL[name]


def link(obj, cname):
    for c in obj.users_collection:
        c.objects.unlink(obj)
    coll(cname).objects.link(obj)
    return obj


def srgb(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (1.0,)


# ------------------------------------------------------------------ Materialien
def new_mat(name):
    m = bpy.data.materials.new(name)
    try:
        m.use_nodes = True
    except Exception:
        pass
    return m, m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes.get("Principled BSDF")


def setin(bsdf, key, val):
    if key in bsdf.inputs:
        bsdf.inputs[key].default_value = val


def principled(name, color, rough=0.8, metal=0.0, spec=0.5, sheen=0.0, bump=0.0, bump_scale=60.0, var=0.0):
    m, n, l, b = new_mat(name)
    setin(b, "Base Color", srgb(color))
    setin(b, "Roughness", rough)
    setin(b, "Metallic", metal)
    setin(b, "Specular IOR Level", spec)
    setin(b, "Sheen Weight", sheen)
    if var > 0:  # leichte Farbvariation
        noise = n.new("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value = 6.0
        bw = n.new("ShaderNodeMath"); bw.operation = "MULTIPLY_ADD"
        bw.inputs[1].default_value = var * 0.6; bw.inputs[2].default_value = 1.0 - var * 0.3
        l.new(noise.outputs["Fac"], bw.inputs[0])
        hsv = n.new("ShaderNodeHueSaturation"); hsv.inputs["Color"].default_value = srgb(color)
        l.new(bw.outputs[0], hsv.inputs["Value"]); l.new(hsv.outputs[0], b.inputs["Base Color"])
    if bump > 0:
        nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = bump_scale; nz.inputs["Detail"].default_value = 8
        bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump
        l.new(nz.outputs["Fac"], bp.inputs["Height"]); l.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m


def image_mat(name, path, a, oa, sa, bcomp, ob, sb, rough=0.8, bump=0.0, extend=False, spec=0.4):
    """Bildtextur über Objekt-/Weltkoordinaten: u=(a+oa)*sa, v=(b+ob)*sb."""
    m, n, l, b = new_mat(name)
    tc = n.new("ShaderNodeTexCoord")
    sep = n.new("ShaderNodeSeparateXYZ"); l.new(tc.outputs["Object"], sep.inputs[0])
    def lin(comp, off, sc):
        add = n.new("ShaderNodeMath"); add.operation = "ADD"; add.inputs[1].default_value = off
        mul = n.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; mul.inputs[1].default_value = sc
        l.new(sep.outputs[comp], add.inputs[0]); l.new(add.outputs[0], mul.inputs[0]); return mul
    u, v = lin(a, oa, sa), lin(bcomp, ob, sb)
    comb = n.new("ShaderNodeCombineXYZ"); l.new(u.outputs[0], comb.inputs[0]); l.new(v.outputs[0], comb.inputs[1])
    tex = n.new("ShaderNodeTexImage"); tex.image = bpy.data.images.load(path)
    tex.interpolation = "Cubic"
    if extend:
        tex.extension = "EXTEND"
    l.new(comb.outputs[0], tex.inputs["Vector"]); l.new(tex.outputs["Color"], b.inputs["Base Color"])
    setin(b, "Roughness", rough); setin(b, "Specular IOR Level", spec)
    if bump > 0:
        bw = n.new("ShaderNodeRGBToBW"); l.new(tex.outputs["Color"], bw.inputs[0])
        nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 90
        mix = n.new("ShaderNodeMath"); mix.operation = "ADD"
        l.new(bw.outputs[0], mix.inputs[0]); l.new(nz.outputs["Fac"], mix.inputs[1])
        bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump
        l.new(mix.outputs[0], bp.inputs["Height"]); l.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m


def emission_mat(name, color, strength):
    m, n, l, b = new_mat(name)
    setin(b, "Emission Color", srgb(color)); setin(b, "Emission Strength", strength)
    setin(b, "Base Color", srgb(color))
    return m


def glass_mat(name):
    m, n, l, b = new_mat(name)
    n.remove(b)
    out = n.get("Material Output")
    tr = n.new("ShaderNodeBsdfTransparent")
    gl = n.new("ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value = 0.02
    fr = n.new("ShaderNodeFresnel"); fr.inputs["IOR"].default_value = 1.5
    mx = n.new("ShaderNodeMixShader")
    l.new(fr.outputs[0], mx.inputs[0]); l.new(tr.outputs[0], mx.inputs[1]); l.new(gl.outputs[0], mx.inputs[2])
    l.new(mx.outputs[0], out.inputs["Surface"])
    return m


M = {
    "raw": principled("raw", "#A9A49C", rough=0.97, bump=0.45, bump_scale=28, var=0.55),
    "primer": principled("primer", "#ECE8E1", rough=0.9, bump=0.05, bump_scale=120),
    "ceiling": principled("ceiling", "#F1EEE9", rough=0.92),
    "concrete": principled("concrete", "#9C968D", rough=0.85, bump=0.2, bump_scale=18, var=0.35),
    "fleece": principled("fleece", "#8E8981", rough=1.0, sheen=0.4, bump=0.35, bump_scale=260),
    "tape": principled("tape", "#EFC13F", rough=0.75, bump=0.05, bump_scale=400),
    "white": principled("white", "#F4F2EE", rough=0.45),
    "frame": principled("frame", "#F7F6F3", rough=0.35),
    "alu": principled("alu", "#C9CDD2", rough=0.35, metal=0.9),
    "black": principled("black", "#1E2126", rough=0.5),
    "matteblack": principled("matteblack", "#202226", rough=0.7),
    "fabric": principled("fabric", "#1B1D21", rough=0.98, sheen=0.2, bump=0.3, bump_scale=700, var=0.12),
    "pink_fabric": principled("pink_fabric", "#CF0162", rough=0.95, sheen=0.6, bump=0.15, bump_scale=500),
    "green_fabric": principled("green_fabric", "#029961", rough=0.95, sheen=0.6, bump=0.15, bump_scale=500),
    "oak": principled("oak", "#C69D6E", rough=0.5, bump=0.08, bump_scale=200, var=0.2),
    "plant": principled("plant", "#2F6B40", rough=0.45, var=0.3),
    "ceramic": principled("ceramic", "#EFECE6", rough=0.25),
    "terracotta": principled("terracotta", "#B5694A", rough=0.8),
    "brass": principled("brass", "#C9A24E", rough=0.25, metal=1.0),
    "mirror": principled("mirror", "#E8EEF0", rough=0.02, metal=1.0),
    "bucket": principled("bucket", "#F3F1EC", rough=0.4),
    "paint_pink": principled("paint_pink", "#CF0162", rough=0.25),
    "tray": principled("tray", "#5A5F66", rough=0.6),
    "roller": principled("roller", "#F2D7E2", rough=1.0, sheen=0.8),
    "wood": principled("wood", "#C8A579", rough=0.7, var=0.2),
    "outside": principled("outside", "#7F9B6B", rough=1.0),
    "glass": glass_mat("glass"),
    "bulb": emission_mat("bulb", "#FFD9A0", 30.0),
    "mural": image_mat("mural", os.path.join(TEX, "mural.png"), "X", 3.0, 1 / 6.0, "Z", 0.0, 1 / 2.8, rough=0.85, bump=0.04, extend=True, spec=0.25),
    "wallpaper": image_mat("wallpaper", os.path.join(TEX, "wallpaper.png"), "Y", 0.0, 1 / 0.32, "Z", 0.0, 1 / 0.32, rough=0.6, bump=0.05),
    "vinyl": image_mat("vinyl", os.path.join(TEX, "vinyl.png"), "X", 0.0, 1 / 2.44, "Y", 0.0, 1 / 2.34, rough=0.42, bump=0.06, spec=0.5),
    "rug": image_mat("rug", os.path.join(TEX, "rug.png"), "X", 2.25, 1 / 2.9, "Y", -0.05, 1 / 1.7, rough=1.0, bump=0.2, extend=True),
}


# ------------------------------------------------------------------ Geometrie-Helfer
def mesh_obj(name, verts, faces, mat, cname, smooth=False):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    ob = bpy.data.objects.new(name, me)
    coll(cname).objects.link(ob)
    if mat:
        ob.data.materials.append(mat)
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    return ob


def quad(name, a, b, c, d, mat, cname):
    return mesh_obj(name, [a, b, c, d], [(0, 1, 2, 3)], mat, cname)


def box(name, x0, x1, y0, y1, z0, z1, mat, cname, bevel=0.0, seg=3, subsurf=0):
    v = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    ob = mesh_obj(name, v, f, mat, cname, smooth=bevel > 0 or subsurf > 0)
    if bevel > 0:
        md = ob.modifiers.new("Bevel", "BEVEL"); md.width = bevel; md.segments = seg
        try:
            md.harden_normals = False
        except Exception:
            pass
    if subsurf:
        md = ob.modifiers.new("Sub", "SUBSURF"); md.levels = subsurf; md.render_levels = subsurf
    return ob


def cyl(name, x, y, z0, h, r, mat, cname, verts=48, fill=True):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=h, location=(x, y, z0 + h / 2),
                                        end_fill_type="NGON" if fill else "NOTHING")
    ob = bpy.context.active_object; ob.name = name
    for p in ob.data.polygons:
        p.use_smooth = True
    ob.data.materials.append(mat)
    return link(ob, cname)


def strip(name, p0, p1, width, mat, cname, y=None, x=None):
    """Klebeband auf einer Wand. p0/p1 = (a, z) Wandkoordinaten."""
    (a0, z0), (a1, z1) = p0, p1
    da, dz = a1 - a0, z1 - z0
    L = math.hypot(da, dz)
    na, nz = -dz / L * width / 2, da / L * width / 2
    pts = [(a0 + na, z0 + nz), (a1 + na, z1 + nz), (a1 - na, z1 - nz), (a0 - na, z0 - nz)]
    if y is not None:      # Rückwand: a = x
        vs = [(a, y, z) for a, z in pts]
    else:                  # linke Wand: a = y
        vs = [(x, a, z) for a, z in pts]
    ob = mesh_obj(name, vs, [(0, 1, 2, 3)], mat, cname)
    md = ob.modifiers.new("Solid", "SOLIDIFY"); md.thickness = 0.0012
    return ob


def rod(name, p0, p1, r, mat, cname, verts=20):
    p0, p1 = Vector(p0), Vector(p1)
    d = p1 - p0
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=d.length, location=(p0 + p1) / 2)
    ob = bpy.context.active_object; ob.name = name
    ob.rotation_euler = Vector((0, 0, 1)).rotation_difference(d.normalized()).to_euler()
    for pp in ob.data.polygons:
        pp.use_smooth = True
    ob.data.materials.append(mat)
    return link(ob, cname)


# ------------------------------------------------------------------ Raum (immer sichtbar)
X0, X1, Y0, Y1, H = -3.0, 3.0, -3.0, 2.5, 2.8
WIN = dict(y0=0.15, y1=1.75, z0=0.85, z1=2.45, depth=0.28)

quad("floor", (X0, Y0, 0), (X1, Y0, 0), (X1, Y1, 0), (X0, Y1, 0), M["concrete"], "room")
quad("ceiling", (X0, Y0, H), (X0, Y1, H), (X1, Y1, H), (X1, Y0, H), M["ceiling"], "room")
back = quad("back", (X0, Y1, 0), (X1, Y1, 0), (X1, Y1, H), (X0, Y1, H), M["raw"], "room")
right = quad("right", (X1, Y1, 0), (X1, Y0, 0), (X1, Y0, H), (X1, Y1, H), M["raw"], "room")
quad("front", (X1, Y0, 0), (X0, Y0, 0), (X0, Y0, H), (X1, Y0, H), M["primer"], "room")
# linke Wand mit Fensteröffnung
lv, lf = [], []
def lrect(y0, y1, z0, z1):
    i = len(lv); lv.extend([(X0, y1, z0), (X0, y0, z0), (X0, y0, z1), (X0, y1, z1)]); lf.append((i, i + 1, i + 2, i + 3))
lrect(Y0, Y1, 0, WIN["z0"]); lrect(Y0, Y1, WIN["z1"], H); lrect(Y0, WIN["y0"], WIN["z0"], WIN["z1"]); lrect(WIN["y1"], Y1, WIN["z0"], WIN["z1"])
left = mesh_obj("left", lv, lf, M["raw"], "room")
# Laibung
xo = X0 - WIN["depth"]
box("sill", xo, X0 + 0.06, WIN["y0"], WIN["y1"], WIN["z0"] - 0.03, WIN["z0"], M["white"], "room", bevel=0.004)
quad("reveal_top", (xo, WIN["y0"], WIN["z1"]), (X0, WIN["y0"], WIN["z1"]), (X0, WIN["y1"], WIN["z1"]), (xo, WIN["y1"], WIN["z1"]), M["primer"], "room")
quad("reveal_l", (xo, WIN["y0"], WIN["z0"]), (X0, WIN["y0"], WIN["z0"]), (X0, WIN["y0"], WIN["z1"]), (xo, WIN["y0"], WIN["z1"]), M["primer"], "room")
quad("reveal_r", (X0, WIN["y1"], WIN["z0"]), (xo, WIN["y1"], WIN["z0"]), (xo, WIN["y1"], WIN["z1"]), (X0, WIN["y1"], WIN["z1"]), M["primer"], "room")
# Fensterrahmen
fx0, fx1, fw = xo + 0.08, xo + 0.15, 0.06
box("fr_b", fx0, fx1, WIN["y0"], WIN["y1"], WIN["z0"], WIN["z0"] + fw, M["frame"], "room", bevel=0.005)
box("fr_t", fx0, fx1, WIN["y0"], WIN["y1"], WIN["z1"] - fw, WIN["z1"], M["frame"], "room", bevel=0.005)
box("fr_l", fx0, fx1, WIN["y0"], WIN["y0"] + fw, WIN["z0"], WIN["z1"], M["frame"], "room", bevel=0.005)
box("fr_r", fx0, fx1, WIN["y1"] - fw, WIN["y1"], WIN["z0"], WIN["z1"], M["frame"], "room", bevel=0.005)
ym = (WIN["y0"] + WIN["y1"]) / 2
box("fr_m", fx0, fx1, ym - 0.035, ym + 0.035, WIN["z0"], WIN["z1"], M["frame"], "room", bevel=0.005)
quad("glass", (fx0 + 0.03, WIN["y0"], WIN["z0"]), (fx0 + 0.03, WIN["y1"], WIN["z0"]), (fx0 + 0.03, WIN["y1"], WIN["z1"]), (fx0 + 0.03, WIN["y0"], WIN["z1"]), M["glass"], "room")
# draußen: Rasen und Hecke
quad("lawn", (-40, -30, -0.3), (xo - 0.01, -30, -0.3), (xo - 0.01, 30, -0.3), (-40, 30, -0.3), M["outside"], "room")
for i in range(9):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=random.uniform(1.4, 2.4), location=(-14 - random.random() * 4, -6 + i * 2.4, random.uniform(0.6, 1.6)))
    tr_ = bpy.context.active_object; tr_.data.materials.append(principled(f"tree{i}", "#C4CFBA", rough=1, bump=0.8, bump_scale=3)); link(tr_, "room")

# ------------------------------------------------------------------ Zustände
# s1: Abkleben + Vlies + Leiter
lines = LINES["lines"]
for k, ((u0, z0), (u1, z1)) in enumerate(lines):
    strip(f"tape_{k}", (u0 + X0, z0), (u1 + X0, z1), 0.03, M["tape"], "tape", y=Y1 - 0.002)
tw = 0.03
for name, p0, p1 in (("tb", (X0, tw / 2), (X1, tw / 2)), ("tt", (X0, H - tw / 2), (X1, H - tw / 2)),
                     ("tl", (X0 + tw / 2, 0), (X0 + tw / 2, H)), ("tr", (X1 - tw / 2, 0), (X1 - tw / 2, H))):
    strip("tape_" + name, p0, p1, tw, M["tape"], "tape", y=Y1 - 0.002)
# Vlies mit Falten
bm = bmesh.new()
bmesh.ops.create_grid(bm, x_segments=90, y_segments=80, size=1.0)
for v in bm.verts:
    v.co.x = v.co.x * 2.94 + 0.0
    v.co.y = v.co.y * 2.71 - 0.25
    v.co.z = 0.004 + 0.012 * (math.sin(v.co.x * 3.1 + v.co.y * 1.7) * math.sin(v.co.y * 4.3 - v.co.x * 0.8)) ** 2 + random.random() * 0.002
me = bpy.data.meshes.new("fleece"); bm.to_mesh(me); bm.free()
fl = bpy.data.objects.new("fleece", me); coll("fleece").objects.link(fl); fl.data.materials.append(M["fleece"])
for p in me.polygons:
    p.use_smooth = True


def ladder(cname, x, y, rot):
    h, s_, w = 1.6, 0.34, 0.44
    ca, sa = math.cos(rot), math.sin(rot)
    T = lambda px, py, pz: (x + px * ca - py * sa, y + px * sa + py * ca, pz)
    for sx in (-w / 2, w / 2):
        rod("lad_f", T(sx, -s_, 0), T(sx * 0.9, 0, h), 0.016, M["alu"], cname)
        rod("lad_b", T(sx, s_, 0), T(sx * 0.9, 0, h), 0.014, M["alu"], cname)
    for i in range(1, 6):
        z = i * h / 6.3
        yy = -s_ * (1 - z / h)
        wz = w * (1 - 0.1 * z / h)
        pass
    # Stufen als Stäbe
    for i in range(1, 6):
        z = i * h / 6.3
        yy = -s_ * (1 - z / h)
        rod("lad_rung", T(-w / 2 * (1 - 0.1 * z / h), yy, z), T(w / 2 * (1 - 0.1 * z / h), yy, z), 0.022, M["alu"], cname)
    cx, cy, _ = T(0, 0, 0)
    top = box("lad_top", -w / 2, w / 2, -0.07, 0.07, h - 0.02, h + 0.03, M["tray"], cname, bevel=0.008)
    top.location = (cx, cy, 0); top.rotation_euler = (0, 0, rot)


ladder("tools_ladder", -1.75, 1.5, math.radians(28))
for i, (x, y) in enumerate(((0.35, 1.2), (0.55, 1.05))):
    cyl(f"taperoll{i}", x, y, 0.004, 0.05, 0.05, M["tape"], "tools_tape", verts=40)
    cyl(f"tapecore{i}", x, y, 0.005, 0.051, 0.036, M["white"], "tools_tape", verts=40)

# s2: Tapete links + Tapeziertisch
wp = mesh_obj("wp", [(X0 + 0.0015, a[1], a[2]) for a in lv], lf, M["wallpaper"], "wallpaper")
tbl_x0, tbl_x1, tbl_y0, tbl_y1, th = -2.0, -1.4, -1.6, 0.7, 0.78
box("tt_top", tbl_x0, tbl_x1, tbl_y0, tbl_y1, th - 0.02, th, M["wood"], "tools_table", bevel=0.004)
for yy in (tbl_y0 + 0.35, tbl_y1 - 0.35):
    for xx, rot in ((tbl_x0 + 0.08, 0.25), (tbl_x1 - 0.08, -0.25)):
        lg = box("tt_leg", -0.02, 0.02, -0.25, 0.25, 0, th - 0.02, M["wood"], "tools_table", bevel=0.003)
        lg.location = (xx, yy, 0)
        lg.rotation_euler = (0, rot, 0)
quad("wp_strip", (tbl_x0 + 0.04, tbl_y0 + 0.3, th + 0.001), (tbl_x1 - 0.04, tbl_y0 + 0.3, th + 0.001), (tbl_x1 - 0.04, tbl_y1 - 0.4, th + 0.001), (tbl_x0 + 0.04, tbl_y1 - 0.4, th + 0.001), M["wallpaper"], "tools_table")
r = cyl("wp_roll", (tbl_x0 + tbl_x1) / 2, tbl_y1 - 0.25, th, 0.53, 0.055, M["wallpaper"], "tools_table")
r.rotation_euler = (0, math.radians(90), 0); r.location = ((tbl_x0 + tbl_x1) / 2, tbl_y1 - 0.25, th + 0.055)

# s3: Akzentwand gestrichen (Material-Wechsel) + Eimer, Wanne, Rolle
cyl("bucket", 0.75, 1.45, 0.004, 0.27, 0.15, M["bucket"], "tools_paint", verts=56)
cyl("bucket_band", 0.75, 1.45, 0.08, 0.07, 0.1525, M["paint_pink"], "tools_paint", verts=56)
cyl("bucket_paint", 0.75, 1.45, 0.2, 0.06, 0.142, M["paint_pink"], "tools_paint", verts=56)
box("tray", 0.05, 0.4, 0.95, 1.38, 0.004, 0.06, M["tray"], "tools_paint", bevel=0.01)
box("tray_paint", 0.08, 0.37, 1.0, 1.2, 0.055, 0.062, M["paint_pink"], "tools_paint", bevel=0.005)
rl = cyl("roller", 0.22, 1.12, 0.06, 0.24, 0.032, M["roller"], "tools_paint")
rl.rotation_euler = (0, math.radians(90), 0); rl.location = (0.22, 1.12, 0.095)
h1 = cyl("roller_frame", 0.36, 1.12, 0.095, 0.02, 0.004, M["alu"], "tools_paint")
h2 = cyl("roller_handle", 0.36, 0.86, 0.1, 0.5, 0.012, M["matteblack"], "tools_paint")
h2.rotation_euler = (math.radians(-80), 0, 0); h2.location = (0.36, 0.86, 0.12)
# s4: zusammengeknülltes Band
for i in range(6):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=0.028 + random.random() * 0.012,
                                          location=(-0.4 + random.random() * 1.6, 0.6 + random.random() * 1.4, 0.03))
    ob = bpy.context.active_object; ob.name = f"tapeball{i}"
    for v in ob.data.vertices:
        v.co *= 0.8 + random.random() * 0.45
    ob.data.materials.append(M["tape"]); link(ob, "tapeballs")

# s5: Sockelleisten
for name, a, b2 in (("sk_back", (X0, Y1 - 0.016), (X1, Y1)), ("sk_left", (X0, Y0), (X0 + 0.016, Y1)), ("sk_right", (X1 - 0.016, Y0), (X1, Y1))):
    box(name, a[0], b2[0], a[1], b2[1], 0, 0.075, M["white"], "skirting", bevel=0.003)

# s6: Möbel
box("sofa_base", -2.05, 0.45, 1.5, 2.42, 0.07, 0.4, M["fabric"], "furniture", bevel=0.04, seg=4)
box("sofa_back", -1.97, 0.37, 2.1, 2.42, 0.38, 0.86, M["fabric"], "furniture", bevel=0.07, seg=5)
box("sofa_arm_l", -2.05, -1.81, 1.5, 2.42, 0.07, 0.62, M["fabric"], "furniture", bevel=0.06, seg=5)
box("sofa_arm_r", 0.21, 0.45, 1.5, 2.42, 0.07, 0.62, M["fabric"], "furniture", bevel=0.06, seg=5)
box("sofa_seat1", -1.82, -0.81, 1.52, 2.12, 0.38, 0.54, M["fabric"], "furniture", bevel=0.06, seg=5)
box("sofa_seat2", -0.79, 0.22, 1.52, 2.12, 0.38, 0.54, M["fabric"], "furniture", bevel=0.06, seg=5)
for xx in (-1.98, 0.38):
    for yy in (1.56, 2.36):
        cyl("foot", xx, yy, 0, 0.07, 0.025, M["oak"], "furniture", verts=24)
p1 = box("pillow_pink", -1.75, -1.3, 1.95, 2.1, 0.5, 0.92, M["pink_fabric"], "furniture", bevel=0.08, seg=6)
p1.rotation_euler = (math.radians(-12), 0, math.radians(8))
p2 = box("pillow_green", -0.05, 0.12, 1.98, 2.12, 0.5, 0.86, M["green_fabric"], "furniture", bevel=0.07, seg=6)
p2.rotation_euler = (math.radians(-12), 0, math.radians(-6))
# Couchtisch, Teppich
cyl("table_top", -0.75, 0.85, 0.37, 0.035, 0.45, M["oak"], "furniture", verts=72)
cyl("table_leg", -0.75, 0.85, 0.02, 0.35, 0.045, M["black"], "furniture")
cyl("table_base", -0.75, 0.85, 0.0, 0.02, 0.22, M["black"], "furniture")
cyl("vase", -0.6, 0.95, 0.405, 0.22, 0.06, M["ceramic"], "furniture")
box("book1", -1.05, -0.75, 0.6, 0.82, 0.405, 0.435, M["green_fabric"], "furniture", bevel=0.004)
box("book2", -1.02, -0.78, 0.62, 0.8, 0.435, 0.46, M["white"], "furniture", bevel=0.004)
quad("rug", (-2.25, 0.05, 0.005), (0.65, 0.05, 0.005), (0.65, 1.75, 0.005), (-2.25, 1.75, 0.005), M["rug"], "furniture")
# Dreibein-Stehleuchte rechts neben dem Sofa
LX, LY, LH = 0.98, 2.05, 1.42
for k in range(3):
    a = k / 3 * math.tau + 0.4
    rod("lamp_leg", (LX + math.cos(a) * 0.28, LY + math.sin(a) * 0.28, 0), (LX, LY, LH - 0.12), 0.013, M["oak"], "furniture", verts=16)
cyl("lamp_neck", LX, LY, LH - 0.14, 0.12, 0.012, M["brass"], "furniture", verts=16)
shade_m = principled("shade_linen", "#F1E8D8", rough=1.0, sheen=0.4)
try:
    shade_m.node_tree.nodes.get("Principled BSDF").inputs["Transmission Weight"].default_value = 0.0
except Exception:
    pass
cyl("lamp_shade", LX, LY, LH - 0.05, 0.32, 0.23, shade_m, "furniture", verts=64, fill=False).modifiers.new("Solid", "SOLIDIFY").thickness = 0.004
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.045, location=(LX, LY, LH + 0.08))
bl2 = bpy.context.active_object; bl2.data.materials.append(M["bulb"]); link(bl2, "furniture")
fl_l = bpy.data.lights.new("floorlamp", "POINT"); fl_l.energy = 45; fl_l.color = (1.0, 0.8, 0.58); fl_l.shadow_soft_size = 0.1
flo = bpy.data.objects.new("floorlamp", fl_l); flo.location = (LX, LY, LH + 0.08); coll("furniture").objects.link(flo)
# Beistelltisch links mit Vase und Zweigen
cyl("side_top", -2.4, 1.95, 0.5, 0.03, 0.22, M["oak"], "furniture", verts=48)
cyl("side_leg", -2.4, 1.95, 0.0, 0.5, 0.03, M["black"], "furniture", verts=24)
cyl("side_vase", -2.4, 1.95, 0.53, 0.28, 0.07, M["terracotta"], "furniture", verts=40)
for k in range(5):
    a = k / 5 * math.tau
    rod("branch", (-2.4, 1.95, 0.75), (-2.4 + math.cos(a) * 0.16, 1.95 + math.sin(a) * 0.12, 1.25 + random.random() * 0.25), 0.004, principled("branch", "#5B4636", rough=0.9), "furniture", verts=8)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.025, location=(-2.4 + math.cos(a) * 0.13, 1.95 + math.sin(a) * 0.1, 1.15 + random.random() * 0.2))
    lfb = bpy.context.active_object; lfb.scale = (1, 0.4, 1.6); lfb.data.materials.append(M["plant"]); link(lfb, "furniture")

# Spiegel an der Tapetenwand
bpy.ops.mesh.primitive_torus_add(major_radius=0.36, minor_radius=0.018, location=(X0 + 0.02, -0.75, 1.55), rotation=(0, math.radians(90), 0))
t = bpy.context.active_object; t.name = "mirror_frame"; t.data.materials.append(M["brass"]); link(t, "furniture")
for p in t.data.polygons:
    p.use_smooth = True
c = cyl("mirror", X0 + 0.015, -0.75, 1.55, 0.008, 0.355, M["mirror"], "furniture", verts=72)
c.rotation_euler = (0, math.radians(90), 0); c.location = (X0 + 0.02, -0.75, 1.55)
# Leinenvorhänge links und rechts vom Fenster
lin = principled("linen", "#EEE8DD", rough=1.0, sheen=0.5, bump=0.2, bump_scale=600)
for y0c, y1c in ((WIN["y0"] - 0.42, WIN["y0"] + 0.06), (WIN["y1"] - 0.06, WIN["y1"] + 0.42)):
    bm = bmesh.new()
    nx, nz = 40, 2
    vs = []
    for iz in range(nz + 1):
        for ix in range(nx + 1):
            t = ix / nx
            yy = y0c + (y1c - y0c) * t
            xx = X0 + 0.09 + 0.035 * math.sin(t * math.pi * 9)
            vs.append(bm.verts.new((xx, yy, 0.02 + (H - 0.12) * iz / nz)))
    bm.verts.ensure_lookup_table()
    for iz in range(nz):
        for ix in range(nx):
            a_ = iz * (nx + 1) + ix
            bm.faces.new((vs[a_], vs[a_ + 1], vs[a_ + nx + 2], vs[a_ + nx + 1]))
    me_c = bpy.data.meshes.new("curtain"); bm.to_mesh(me_c); bm.free()
    cu = bpy.data.objects.new("curtain", me_c); coll("furniture").objects.link(cu); cu.data.materials.append(lin)
    for pp in me_c.polygons:
        pp.use_smooth = True
    md_c = cu.modifiers.new("Solid", "SOLIDIFY"); md_c.thickness = 0.004
rod("curtain_rod", (X0 + 0.11, WIN["y0"] - 0.5, H - 0.08), (X0 + 0.11, WIN["y1"] + 0.5, H - 0.08), 0.012, M["brass"], "furniture")
# Rohbau: Kabel mit Lüsterklemme an der Decke
rod("cable", (-0.75, 0.85, H), (-0.75, 0.85, 2.35), 0.005, M["black"], "cable")
box("clamp", -0.765, -0.735, 0.835, 0.865, 2.31, 2.35, M["white"], "cable", bevel=0.002)

# Pendelleuchte
cyl("cord", -0.75, 0.85, 1.55, H - 1.55, 0.004, M["black"], "furniture", verts=12)
bpy.ops.mesh.primitive_cone_add(vertices=64, radius1=0.25, radius2=0.035, depth=0.2, location=(-0.75, 0.85, 1.47), end_fill_type="NOTHING")
sh = bpy.context.active_object; sh.name = "shade"; sh.data.materials.append(M["matteblack"]); link(sh, "furniture")
md = sh.modifiers.new("Solid", "SOLIDIFY"); md.thickness = 0.006
for p in sh.data.polygons:
    p.use_smooth = True
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.055, location=(-0.75, 0.85, 1.4))
bl = bpy.context.active_object; bl.name = "bulb"; bl.data.materials.append(M["bulb"]); link(bl, "furniture")
lamp = bpy.data.lights.new("lamp", "POINT"); lamp.energy = 70; lamp.color = (1.0, 0.82, 0.6); lamp.shadow_soft_size = 0.05
lo = bpy.data.objects.new("lamp", lamp); lo.location = (-0.75, 0.85, 1.36); coll("furniture").objects.link(lo)

# ------------------------------------------------------------------ Licht
world = bpy.data.worlds.new("World"); scene.world = world
try:
    world.use_nodes = True
except Exception:
    pass
wn, wl = world.node_tree.nodes, world.node_tree.links
bg = wn.get("Background")
try:
    sky = wn.new("ShaderNodeTexSky")
    sky.sky_type = "MULTIPLE_SCATTERING"
    sky.sun_disc = False
    sky.sun_elevation = math.radians(30)
    sky.sun_rotation = math.radians(250)
    wl.new(sky.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = 1.0
except Exception as e:
    print("sky fallback", e)
    bg.inputs[0].default_value = (0.55, 0.7, 0.95, 1); bg.inputs[1].default_value = 1.2
sun = bpy.data.lights.new("sun", "SUN"); sun.energy = 6.5; sun.angle = math.radians(1.2); sun.color = (1.0, 0.95, 0.88)
so = bpy.data.objects.new("sun", sun); scene.collection.objects.link(so)
d = Vector((0.82, 0.32, -0.48)).normalized()
so.rotation_euler = (-d).to_track_quat("Z", "Y").to_euler()
fill = bpy.data.lights.new("fill", "AREA"); fill.energy = 25; fill.size = 3.0; fill.color = (1.0, 0.97, 0.93)
fo = bpy.data.objects.new("fill", fill); fo.location = (0.4, -1.2, 2.7); scene.collection.objects.link(fo)
fo.rotation_euler = (0, 0, 0)
portal = bpy.data.lights.new("portal", "AREA"); portal.shape = "RECTANGLE"
portal.size = WIN["y1"] - WIN["y0"]; portal.size_y = WIN["z1"] - WIN["z0"]
try:
    portal.cycles.is_portal = True
except Exception:
    pass
po = bpy.data.objects.new("portal", portal); scene.collection.objects.link(po)
po.location = (X0 - 0.02, (WIN["y0"] + WIN["y1"]) / 2, (WIN["z0"] + WIN["z1"]) / 2)
po.rotation_euler = (0, math.radians(90), 0)

# ------------------------------------------------------------------ Kameras
def make_cam(name, loc, target, lens):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.sensor_width = 36
    co = bpy.data.objects.new(name, cd); scene.collection.objects.link(co)
    co.location = loc
    co.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    cd.shift_y = 0.02
    return co


CAM = {
    "desk": (make_cam("cam_desk", (1.05, -1.75, 1.22), (-0.75, 2.5, 1.02), 22), (1920, 1080) if QUALITY == "final" else (960, 540)),
    "mob": (make_cam("cam_mob", (0.75, -1.05, 1.2), (-0.65, 2.5, 1.05), 20), (1080, 1350) if QUALITY == "final" else (540, 675)),
}

# ------------------------------------------------------------------ Zustandslogik
SHOW = {
    0: {"cable"},
    1: {"tape", "fleece", "tools_ladder", "tools_tape", "cable"},
    2: {"tape", "fleece", "tools_ladder", "wallpaper", "tools_table", "cable"},
    3: {"tape", "fleece", "tools_ladder", "wallpaper", "tools_paint", "cable"},
    4: {"fleece", "wallpaper", "tools_paint", "tapeballs", "cable"},
    5: {"wallpaper", "skirting", "cable"},
    6: {"wallpaper", "skirting", "furniture"},
}
OPTIONAL = ["cable", "tape", "fleece", "tools_ladder", "tools_tape", "wallpaper", "tools_table", "tools_paint", "tapeballs", "skirting", "furniture"]


def set_state(s):
    for name in OPTIONAL:
        hide = name not in SHOW[s]
        c = coll(name)
        c.hide_render = hide
    back.data.materials[0] = M["raw"] if s == 0 else (M["primer"] if s < 3 else M["mural"])
    left.data.materials[0] = M["raw"] if s == 0 else M["primer"]
    right.data.materials[0] = M["raw"] if s == 0 else M["primer"]
    bpy.data.objects["floor"].data.materials[0] = M["vinyl"] if s >= 5 else M["concrete"]
    fill.energy = 25 if s < 6 else 12
    scene.view_settings.exposure = 0.9 if s < 6 else 0.75


if QUALITY == "save":
    set_state(6)
    scene.camera = CAM["desk"][0]
    scene.render.resolution_x, scene.render.resolution_y = 1920, 1080
    for img in bpy.data.images:
        try:
            img.pack()
        except Exception:
            pass
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "raum_willenborg.blend"))
    print("SAVED", flush=True)
    CAMS = []
for camname in CAMS:
    cobj, (rx, ry) = CAM[camname]
    scene.camera = cobj
    scene.render.resolution_x, scene.render.resolution_y = rx, ry
    scene.render.resolution_percentage = 100
    for s in STATES:
        set_state(s)
        scene.render.filepath = os.path.join(OUT, f"{camname}_s{s}.png")
        bpy.ops.render.render(write_still=True)
        print("RENDERED", camname, s, flush=True)
print("DONE")
