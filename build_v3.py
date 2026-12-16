# Plan v3 in 3D: apply PLAN_v3.md section 6 to Gemini's room_v2.blend and save room_v3.blend.
#   blender -b room_v2.blend --python build_v3.py
# Keeps v2's models and materials. Changes: daybed instead of the sofa bed, round table 50 cm under the
# pendant, desk 25 cm further from the balcony, credenza 120, plant to the balcony corner, no ficus,
# and the plan's lamps (lumens + colour temperature), each on a SunTime_Controls dimmer.
import bpy, bmesh, math, os
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "room_v3.blend")
O = bpy.data.objects
ctl = O["SunTime_Controls"]
col_f = bpy.data.collections.get("V2_Furniture") or bpy.context.scene.collection
col_l = bpy.data.collections.get("V2_Lighting") or bpy.context.scene.collection

def group(*prefixes):
    return [o for o in O if o.name.startswith(prefixes)]

def bbox(objs):
    pts = [o.matrix_world @ Vector(c) for o in objs if o.type == 'MESH' for c in o.bound_box]
    return (Vector([min(p[i] for p in pts) for i in range(3)]), Vector([max(p[i] for p in pts) for i in range(3)]))

def xform(objs, M):
    s = set(objs)
    for o in objs:
        if o.parent not in s: o.matrix_world = M @ o.matrix_world
    bpy.context.view_layer.update()

def move(objs, d):
    xform(objs, Matrix.Translation(Vector(d)))

def hide(objs):
    for o in objs:
        o.hide_render = True; o.hide_viewport = True

def box(name, x0, y0, z0, x1, y1, z1, mat, col=col_f, bevel=0.0):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = Vector(((x0 + x1) / 2 + v.co.x * (x1 - x0), (y0 + y1) / 2 + v.co.y * (y1 - y0), (z0 + z1) / 2 + v.co.z * (z1 - z0)))
    bm.to_mesh(me); bm.free(); me.materials.append(mat)
    o = bpy.data.objects.new(name, me); col.objects.link(o)
    if bevel:
        m = o.modifiers.new("Bevel", 'BEVEL'); m.width = bevel; m.segments = 3
    return o

def cyl(name, r, h, loc, mat, rot=(0, 0, 0), col=col_f, verts=32):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=r, depth=h, location=loc, rotation=rot)
    o = bpy.context.active_object; o.name = name; o.data.materials.append(mat)
    for c in list(o.users_collection): c.objects.unlink(o)
    col.objects.link(o); bpy.ops.object.shade_smooth(); return o

def mat_of(name, fallback_rgb=(0.5, 0.5, 0.5)):
    o = O.get(name)
    if o and o.active_material: return o.active_material
    m = bpy.data.materials.new(name + "_mat"); m.use_nodes = True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*fallback_rgb, 1); return m

# ------------------------------------------------------------------ furniture
walnut = mat_of("V2_Desk_Top", (0.12, 0.06, 0.03))
fabric = mat_of("V2_Sofa_Seat_1", (0.45, 0.15, 0.07))       # rust corduroy from v2
black = mat_of("V2_Desk_LegN_L", (0.02, 0.02, 0.02))

# daybed: single slatted frame 97 x 196 on the high-window wall, head at the balcony end
sofa = group("V2_Sofa_")
hide(sofa)
DB = (0.02, 0.99, 3.42, 5.38)            # x0, x1, y0, y1
x0, x1, y0, y1 = DB
box("V3_Daybed_Frame", x0, y0, 0.08, x1, y1, 0.24, walnut, bevel=0.006)
for i, (x, y) in enumerate(((x0 + 0.05, y0 + 0.05), (x1 - 0.05, y0 + 0.05), (x0 + 0.05, y1 - 0.05), (x1 - 0.05, y1 - 0.05))):
    cyl(f"V3_Daybed_Leg{i}", 0.02, 0.08, (x, y, 0.04), black)
box("V3_Daybed_Mattress", x0 + 0.01, y0 + 0.01, 0.24, x1 - 0.01, y1 - 0.01, 0.42, fabric, bevel=0.03)
for i, yc in enumerate((y0 + 0.50, y0 + 1.45)):                 # two long bolsters against the wall
    cyl(f"V3_Daybed_Bolster{i}", 0.11, 0.90, (x0 + 0.13, yc, 0.53), fabric, rot=(math.pi / 2, 0, 0))
pillows = group("V2_Pillow_")
pmn, pmx = bbox(pillows)
move(pillows, (0.30 - (pmn.x + pmx.x) / 2 + 0.05, (y1 - 0.45) - (pmn.y + pmx.y) / 2, 0.42 - pmn.z))

# C-shaped side table that slides over the daybed head (phone, book); base under the frame
box("V3_CTable_Top", 0.62, 4.98, 0.60, 0.98, 5.30, 0.62, walnut, bevel=0.004)
box("V3_CTable_Post", 0.95, 5.10, 0.02, 0.97, 5.18, 0.60, black)
box("V3_CTable_Foot", 0.60, 5.08, 0.0, 0.97, 5.20, 0.02, black)

# round coffee table 50 cm, under the pendant, 45 cm off the daybed front
tbl = group("V2_CoffeeTable_", "V2_CoffeeBook", "V2_CoffeeMug")
tmn, tmx = bbox(group("V2_CoffeeTable_"))
c = Vector(((tmn.x + tmx.x) / 2, (tmn.y + tmx.y) / 2, 0))
sc = 0.50 / (tmx.x - tmn.x)
xform(tbl, Matrix.Translation(Vector((1.69, 3.95, 0))) @ Matrix.Diagonal((sc, sc, 1, 1)) @ Matrix.Translation(-c))

# desk 25 cm further from the balcony, with everything on it and the chair
desk = group("V2_Desk_", "V2_Keyboard", "V2_Laptop", "V2_Monitor", "V2_Mouse", "V2_Chair_", "V2_L3_")
move(desk, (0, -0.25, 0))

# credenza 140 -> 120, anchored at the door end; art centred over it
cred = group("V2_Credenza_", "V2_USM_")
cmn, cmx = bbox(cred)
xform(cred, Matrix.Translation(Vector((0, cmn.y, 0))) @ Matrix.Diagonal((1, 1.20 / (cmx.y - cmn.y), 1, 1)) @ Matrix.Translation(Vector((0, -cmn.y, 0))))
art = group("V2_Art_")
amn, amx = bbox(art)
move(art, (0, (cmn.y + 0.60) - (amn.y + amx.y) / 2, 0))

# plants: monstera to the balcony corner behind the chair, ficus gone
mon = group("V2_Monstera_")
mmn, mmx = bbox(mon)
move(mon, (3.36 - (mmn.x + mmx.x) / 2, 5.08 - (mmn.y + mmx.y) / 2, 0))
hide(group("V2_Ficus_"))

# floor lamp beside the daybed head, out of the door's glass as far as it goes
fl = group("V2_L1_")
fmn, fmx = bbox([o for o in fl if o.type == 'MESH'])
move(fl, (1.18 - (fmn.x + fmx.x) / 2, 5.06 - (fmn.y + fmx.y) / 2, 0))

# lamps the plan drops
hide(group("V2_L4_", "V2_L7_"))
for n in ("V2_L1_CeilingBounce", "V2_L6_WarmRoomBounce", "V2_L3_LightBar"):
    if O.get(n): hide([O[n]])

# ------------------------------------------------------------------ lights (PLAN_v3 section 2.2)
if "Reading_Spot" not in ctl.keys(): ctl["Reading_Spot"] = 0.0

def drive(light_data, lm, dimmer, factor=1.0):
    light_data["lm"] = float(lm); light_data["dimmer"] = dimmer
    try: light_data.driver_remove("energy")
    except TypeError: pass
    fc = light_data.driver_add("energy"); dr = fc.driver; dr.type = 'SCRIPTED'
    for v in list(dr.variables): dr.variables.remove(v)
    a = dr.variables.new(); a.name = "lm"; a.targets[0].id_type = 'LIGHT'; a.targets[0].id = light_data; a.targets[0].data_path = '["lm"]'
    b = dr.variables.new(); b.name = "v"; b.targets[0].id = ctl; b.targets[0].data_path = f'["{dimmer}"]'
    dr.expression = f"lm*0.0014641*v*{factor}"

def light(name, kind, loc, lm, dimmer, kelvin, aim=None, size=0.03, spot_deg=None, area_xy=None):
    o = O.get(name)
    if o is None:
        ld = bpy.data.lights.new(name, kind); o = bpy.data.objects.new(name, ld); col_l.objects.link(o)
    ld = o.data
    if ld.type != kind: ld.type = kind
    o.location = loc; o.hide_render = False; o.hide_viewport = False
    if aim is not None:
        o.rotation_euler = Vector(aim).to_track_quat('-Z', 'Y').to_euler()
    ld.use_temperature = True; ld.temperature = kelvin; ld.color = (1, 1, 1)
    if kind == 'SPOT':
        ld.spot_size = math.radians(spot_deg); ld.spot_blend = 0.4; ld.shadow_soft_size = size
        factor = 2.0 / (1 - math.cos(ld.spot_size / 2))        # Blender spots spread their watts like a point light
    elif kind == 'AREA':
        ld.shape = 'RECTANGLE'; ld.size, ld.size_y = area_xy; factor = 1.0
    else:
        ld.shadow_soft_size = size; factor = 1.0
    drive(ld, lm, dimmer, factor if kind == 'SPOT' else 1.0)
    return o

pend = O["V2_L5_PendantLight"]
light("V2_L5_PendantLight", 'POINT', tuple(pend.location), 1520, "Ceiling_Light", 2700, size=0.25)
fmn, fmx = bbox([o for o in fl if o.type == 'MESH'])
head = Vector(((fmn.x + fmx.x) / 2, (fmn.y + fmx.y) / 2, fmx.z - 0.10))
light("V2_L1_Spot", 'POINT', tuple(head), 1100, "Desk_And_Accent_Lights", 2700, size=0.05)      # shade, bounces off the ceiling
light("V3_Reading_Spot", 'SPOT', (head.x - 0.10, head.y - 0.05, 1.20), 300, "Reading_Spot", 2700,
      aim=(-0.55, -0.25, -0.8), size=0.03, spot_deg=70)
d3 = O["V2_L3_DeskSpot"]
light("V2_L3_DeskSpot", 'SPOT', (d3.location.x, d3.location.y, max(d3.location.z, 1.20)), 400, "Desk_Lamp", 2900,
      aim=(0.3, -0.1, -1.0), size=0.04, spot_deg=110)
light("V2_L2_AkariLight", 'POINT', tuple(O["V2_L2_AkariLight"].location), 450, "Desk_And_Accent_Lights", 2500, size=0.12)
light("V3_WallStrip_Daybed", 'AREA', (0.06, (DB[2] + DB[3]) / 2, 0.66), 300, "Desk_And_Accent_Lights", 2700,
      aim=(0.0, 0.0, 1.0), area_xy=(0.03, 1.70))             # warm strip behind the bolsters, washing the wall
light("V3_Plant_Uplight", 'SPOT', (3.48, 5.30, 0.06), 200, "Desk_And_Accent_Lights", 2700, aim=(-0.1, -0.1, 1.0), size=0.02, spot_deg=60)
light("V3_Kitchen_Window_Strip", 'AREA', (0.50, 0.08, 2.02), 1200, "Kitchen_Light", 3000, aim=(0, 0.35, -1), area_xy=(0.60, 0.05))
light("Kitchen ceiling light (house)", 'AREA', (1.15, 1.05, 2.44), 800, "Kitchen_Ceiling", 3500, aim=(0, 0, -1), area_xy=(0.30, 0.30))
light("V3_Cart_Lamp", 'SPOT', (0.95, 1.40, 1.35), 120, "Kitchen_Light", 3000, aim=(0, -0.2, -1), size=0.02, spot_deg=100)
light("Entrance light (house)", 'POINT', (2.27, 0.22, 2.38), 400, "Entrance_Light", 2700, size=0.04)
light("V3_Hall_Night_Light", 'POINT', (1.85, 1.95, 0.25), 60, "Entrance_Light", 2400, size=0.02)

# glowing shades follow their dimmer (the pendant blob came from a fixed glow and a high exposure)
def drive_glow(obj_name, dimmer, base):
    o = O.get(obj_name)
    if not o or not o.active_material: return
    for n in o.active_material.node_tree.nodes:
        if n.bl_idname == "ShaderNodeEmission":
            s = n.inputs["Strength"]
            fc = s.driver_add("default_value"); dr = fc.driver; dr.type = 'SCRIPTED'
            v = dr.variables.new(); v.name = "v"; v.targets[0].id = ctl; v.targets[0].data_path = f'["{dimmer}"]'
            dr.expression = f"{base}*v"
drive_glow("V2_Pendant_Shade", "Ceiling_Light", 0.8)
drive_glow("V2_L2_AkariShade", "Desk_And_Accent_Lights", 0.6)

# ------------------------------------------------------------------ modes, exposure, cameras
MODES = {  # PLAN_v3 section 2.3
    "A": dict(Ceiling_Light=0.3, Desk_Lamp=1, Desk_And_Accent_Lights=1, Reading_Spot=0, Kitchen_Light=0.4, Kitchen_Ceiling=0, Entrance_Light=0),
    "B": dict(Ceiling_Light=0, Desk_Lamp=0, Desk_And_Accent_Lights=1, Reading_Spot=0, Kitchen_Light=1, Kitchen_Ceiling=1, Entrance_Light=1),
    "C": dict(Ceiling_Light=0.3, Desk_Lamp=0, Desk_And_Accent_Lights=1, Reading_Spot=1, Kitchen_Light=0, Kitchen_Ceiling=0, Entrance_Light=0),
    "D": dict(Ceiling_Light=1, Desk_Lamp=1, Desk_And_Accent_Lights=1, Reading_Spot=1, Kitchen_Light=1, Kitchen_Ceiling=1, Entrance_Light=1),
}
ctl["Modes_note"] = "A evening desk, B cooking, C sofa/relax, D everything: see PLAN_v3.md 2.3; set_mode() in render_v3.py"
for k, v in MODES["A"].items(): ctl[k] = v
ctl["_night_exposure"] = 1.1
ctl["_day_exposure"] = 1.8
def aim_cam(name, loc, target):
    c = O.get(name)
    if c:
        c.location = loc; c.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
aim_cam("Cam_from_sofa_to_desk", (0.50, 4.30, 1.12), (3.70, 3.30, 0.85))   # sitting on the daybed
aim_cam("Cam_kitchen", (1.95, 1.75, 1.55), (0.30, 0.15, 0.85))             # from the hall, door side
cam = O.get("Cam_from_balcony_corner")
if cam:
    cam.location = (2.95, 5.38, 1.60)
    cam.rotation_euler = (Vector((0.6, 2.4, 0.9)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
for img in bpy.data.images:                    # v2 pointed at an absolute path on another machine
    if img.filepath.endswith("kloofendal_48d_partly_cloudy_puresky_2k.exr"):
        img.filepath = "//hdri/kloofendal_48d_partly_cloudy_puresky_2k.exr"
bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True)
print("saved", OUT)
