# Plan v5: the owner's own layout with the real items. blender -b room_v4.blend --python build_v5.py -> room_v5.blend
# Chair against the high-window wall, desk facing the room (balcony on the left), wagon under the desk,
# grey IKEA LANGSTED 170x240, pine table 100x50x35. No invented cabinet, no fake daylight lights.
import bpy, bmesh, math, os
from mathutils import Matrix, Vector
HERE = os.path.dirname(os.path.abspath(__file__)); O = bpy.data.objects
col_f = bpy.data.collections["V2_Furniture"]; col_l = bpy.data.collections["V2_Lighting"]; black = O["V2_Desk_LegN_L"].active_material
src = open(os.path.join(HERE, "build_v4.py")).read()
exec(src[src.index("def group("):src.index("walnut = O[")])          # group, drop, shift, bbox, box, plain
box.__defaults__ = (0.0, 0.0, col_f)

def tint(name, base, dark, light):
    m = O["V2_Desk_Top"].active_material.copy(); m.name = name; done = False
    for n in m.node_tree.nodes:
        if n.bl_idname == "ShaderNodeValToRGB":
            e = n.color_ramp.elements; e[0].color = (*dark, 1); e[-1].color = (*light, 1); done = True
    return m if done else plain(name, base, 0.45)
pine = tint("V5_Pine", (0.50, 0.24, 0.08), (0.36, 0.15, 0.045), (0.58, 0.29, 0.10))
rustic = tint("V5_Rustic_Brown", (0.16, 0.08, 0.04), (0.05, 0.028, 0.018), (0.30, 0.15, 0.07))
white = plain("V5_Chair_White", (0.82, 0.82, 0.80), 0.55); wplast = plain("V5_Chair_Plastic", (0.75, 0.75, 0.74), 0.35)
blackboard = plain("V5_Wagon_Side", (0.02, 0.02, 0.022), 0.6)

drop(group("V2_Credenza_", "V2_USM_", "V2_Art_", "V2_L2_", "V2_Chair_", "V2_Rug_", "V4_Table_", "V2_Daylight", "V3_Plant_Uplight", "Futon_Day_", "V2_Ficus", "V2_L4_", "V2_L7_"))

# ---- desk turned round: you sit by the high window and face the room, balcony door on your left
drop([o for o in group("V2_Desk_") if not o.name.startswith(("V2_Desk_Top", "V2_Desk_Mat"))])
desk = group("V2_Desk_", "V2_Keyboard", "V2_Laptop", "V2_Monitor", "V2_Mouse", "V2_L3_")
a, b = bbox([O["V2_Desk_Top"]]); c = (a + b) / 2; c.z = 0
R = Matrix.Translation(Vector((1.14, 4.50, 0))) @ Matrix.Rotation(math.pi, 4, 'Z') @ Matrix.Translation(-c)
for o in desk: o.matrix_world = R @ o.matrix_world
bpy.context.view_layer.update()

walnut = O["V2_Desk_Top"].active_material; zt = bbox([O["V2_Desk_Top"]])[1].z; drop([O["V2_Desk_Top"]])
DX0, DX1, DY0, DY1 = .80, 1.50, 3.80, 5.20
box("V5_Desk_Top", DX0, DY0, zt - .025, DX1, DY1, zt, walnut, bevel=.006)
for i, y in enumerate((4.02 - .13, 4.98 + .13)):
    box(f"V5_Desk_Column{i}", 1.115, y - .035, .05, 1.185, y + .035, zt - .06, black); box(f"V5_Desk_Foot{i}", .84, y - .035, 0, 1.46, y + .035, .05, black, bevel=.01); box(f"V5_Desk_Arm{i}", .87, y - .03, zt - .06, 1.43, y + .03, zt - .025, black)
box("V5_Desk_Beam", 1.11, 3.89, zt - .075, 1.19, 5.11, zt - .03, black); box("V5_Desk_Control", .81, 4.88, zt - .05, .85, 5.00, zt - .025, black)

# ---- white chair on wheels (placeholder shape: no photo of the real one)
CX, CY = 0.44, 4.62
box("V5_Chair_Seat", CX - .24, CY - .24, .43, CX + .24, CY + .24, .51, white, bevel=0.035)
back = box("V5_Chair_Back", -.03, -.22, 0, .03, .22, .46, white, bevel=0.028)
back.location = (CX - .25, CY, .80); back.rotation_euler = (0, math.radians(-9), 0)
box("V5_Chair_Arm", CX - .27, CY - .03, .44, CX - .22, CY + .03, .72, wplast)
def rod(name, p, q, r, mat):
    p, q = Vector(p), Vector(q); bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=r, depth=(q - p).length, location=(p + q) / 2)
    o = bpy.context.active_object; o.name = name; o.rotation_euler = (q - p).to_track_quat('Z', 'Y').to_euler(); o.data.materials.append(mat)
    for k in list(o.users_collection): k.objects.unlink(o)
    col_f.objects.link(o)
rod("V5_Chair_Post", (CX, CY, .10), (CX, CY, .43), .025, wplast)
for i in range(5):
    t = math.radians(72 * i + 18); e = (CX + .27 * math.cos(t), CY + .27 * math.sin(t))
    rod(f"V5_Chair_Star{i}", (CX, CY, .11), (*e, .075), .017, wplast); rod(f"V5_Chair_Wheel{i}", (e[0] - .02, e[1], .03), (e[0] + .02, e[1], .03), .03, black)

# ---- Nitori wagon N Stain F40 BR, 40.3 x 48.6 x 55.2, under the desk on your right, drawers towards you
wx0, wx1, wy0, wy1 = .83, 1.316, 3.96, 4.363
box("V5_Wagon_Body", wx0 + .02, wy0, .06, wx1, wy1, .532, blackboard); box("V5_Wagon_Top", wx0, wy0, .532, wx1, wy1, .552, rustic)
for i, (z0, z1) in enumerate(((.065, .265), (.27, .395), (.40, .528))):
    box(f"V5_Wagon_Drawer{i}", wx0, wy0 + .002, z0, wx0 + .02, wy1 - .002, z1, rustic); box(f"V5_Wagon_Handle{i}", wx0 - .025, wy0 + .13, z1 - .06, wx0, wy1 - .13, z1 - .048, black)
for i, (x, y) in enumerate(((wx0 + .06, wy0 + .05), (wx1 - .05, wy0 + .05), (wx0 + .06, wy1 - .05), (wx1 - .05, wy1 - .05))): rod(f"V5_Wagon_Wheel{i}", (x - .015, y, .03), (x + .015, y, .03), .03, black)

# ---- rug: IKEA LANGSTED grey, 170 x 240 x 1.3 cm
rug = bpy.data.materials.new("V5_Langsted_Grey"); rug.use_nodes = True; nt = rug.node_tree; B = nt.nodes["Principled BSDF"]; B.inputs["Roughness"].default_value = 1.0
tc = nt.nodes.new("ShaderNodeTexCoord"); nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 95; nz.inputs["Detail"].default_value = 3
cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position = .35; cr.color_ramp.elements[1].position = .68
cr.color_ramp.elements[0].color = (.075, .072, .066, 1); cr.color_ramp.elements[1].color = (.33, .32, .295, 1); bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .6; bp.inputs["Distance"].default_value = .006
nt.links.new(tc.outputs["Object"], nz.inputs["Vector"]); nt.links.new(nz.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], B.inputs["Base Color"]); nt.links.new(nz.outputs[0], bp.inputs["Height"]); nt.links.new(bp.outputs[0], B.inputs["Normal"])
box("V5_Rug_Langsted", 1.96, 2.98, 0, 3.66, 5.38, .013, rug, bevel=.004)

# ---- pine table 100 x 50 x 35 with a slatted black shelf; centred by day, slid 40 cm left at night
T0 = (2.52, 3.70); w, l, h = .50, 1.00, .363
box("V5_Table_Top", T0[0], T0[1], h - .028, T0[0] + w, T0[1] + l, h, pine, bevel=.006)
for i, (x, y) in enumerate(((.03, .04), (w - .03, .04), (.03, l - .04), (w - .03, l - .04))): box(f"V5_Table_Leg{i}", T0[0] + x - .013, T0[1] + y - .013, .013, T0[0] + x + .013, T0[1] + y + .013, h - .028, black)
for i in range(9): box(f"V5_Table_Slat{i}", T0[0] + .05 + i * .048, T0[1] + .04, .15, T0[0] + .066 + i * .048, T0[1] + l - .04, .16, black)
for i, y in enumerate((.04, l - .04)): box(f"V5_Table_Rail{i}", T0[0] + .03, T0[1] + y - .008, .142, T0[0] + w - .03, T0[1] + y + .008, .158, black)
th = group("V2_CoffeeBook", "V2_CoffeeMug"); a, b = bbox(th); shift(th, (T0[0] + .25 - (a.x + b.x) / 2, T0[1] + .62 - (a.y + b.y) / 2, h - a.z))
for o in th: o.name = "V5_Table_" + o.name

# ---- futon (night only) along the wall opposite the desk; lamp by the balcony; plant behind the chair
shift(group("Futon_Night_"), (2.67, 0, .013)); shift(group("V4_Vidja_"), (1.72 - 1.24, 5.27 - 5.12, 0))
m = group("V2_Monstera_"); a, b = bbox(m); shift(m, (.40 - (a.x + b.x) / 2, 5.08 - (a.y + b.y) / 2, 0))
cord = O["V2_Pendant_Cord"]; a, b = bbox([cord]); k = (b.z - a.z - .08) / (b.z - a.z)
cord.matrix_world = Matrix.Translation((0, 0, b.z)) @ Matrix.Diagonal((1, 1, k, 1)) @ Matrix.Translation((0, 0, -b.z)) @ cord.matrix_world
shift([O["V2_Pendant_Shade"], O["V2_L5_PendantLight"]], (0, 0, .08))

# ---- frosted glass, and a balcony door that really slides (Door_Open_*)
g = bpy.data.materials.new("V5_Frosted_Glass"); g.use_nodes = True; nt = g.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new
out = N("ShaderNodeOutputMaterial"); rf = N("ShaderNodeBsdfRefraction"); rf.inputs["Roughness"].default_value = .45; rf.inputs["IOR"].default_value = 1.12; tl = N("ShaderNodeBsdfTranslucent"); tl.inputs["Color"].default_value = (.90, .94, .95, 1)
m1 = N("ShaderNodeMixShader"); m1.inputs[0].default_value = .55; gl = N("ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value = .3; m2 = N("ShaderNodeMixShader"); m2.inputs[0].default_value = .05
lp = N("ShaderNodeLightPath"); mu = N("ShaderNodeMath"); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = .8; tr = N("ShaderNodeBsdfTransparent"); m3 = N("ShaderNodeMixShader")
L(rf.outputs[0], m1.inputs[1]); L(tl.outputs[0], m1.inputs[2]); L(m1.outputs[0], m2.inputs[1]); L(gl.outputs[0], m2.inputs[2]); L(lp.outputs["Is Shadow Ray"], mu.inputs[0]); L(mu.outputs[0], m3.inputs[0]); L(m2.outputs[0], m3.inputs[1]); L(tr.outputs[0], m3.inputs[2]); L(m3.outputs[0], out.inputs["Surface"])
# the glass itself is seen darker than the light it passes (a camera would do the same), with faint mottling
tx = N("ShaderNodeTexCoord"); no = N("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 5; no.inputs["Detail"].default_value = 2
rp = N("ShaderNodeValToRGB"); rp.color_ramp.elements[0].position = .3; rp.color_ramp.elements[1].position = .7; rp.color_ramp.elements[0].color = (.20, .23, .235, 1); rp.color_ramp.elements[1].color = (.30, .335, .335, 1)
mc = N("ShaderNodeMix"); mc.data_type = 'RGBA'; inv = N("ShaderNodeMath"); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1
A = next(i for i in mc.inputs if i.name == "A" and i.type == 'RGBA'); Bc = next(i for i in mc.inputs if i.name == "B" and i.type == 'RGBA'); Bc.default_value = (.95, .97, .97, 1); Rc = next(o for o in mc.outputs if o.type == 'RGBA')
L(tx.outputs["Object"], no.inputs["Vector"]); L(no.outputs[0], rp.inputs[0]); L(rp.outputs[0], A); L(lp.outputs["Is Camera Ray"], inv.inputs[1]); L(inv.outputs[0], mc.inputs[0]); L(Rc, rf.inputs["Color"]); L(Rc, tl.inputs["Color"])
for o in O:
    if o.type == 'MESH' and "glass" in o.name.lower() and o.name.startswith(("High_window", "Balcony_door", "Kitchen_window")): o.data.materials.clear(); o.data.materials.append(g)
sash = next(o for o in O if o.name.startswith("Balcony_door") and "frame" in o.name).active_material
g2 = g.copy(); g2.name = "V5_Frosted_Glass_Door"          # two panes overlap when open, so each is lighter
for n in g2.node_tree.nodes:
    if n.bl_idname == "ShaderNodeValToRGB": n.color_ramp.elements[0].color = (.62, .66, .66, 1); n.color_ramp.elements[1].color = (.78, .82, .81, 1)
def pane(tag, x0, x1, y):
    for n, r in (("L", (x0, x0 + .04, .04, 2.10)), ("R", (x1 - .04, x1, .04, 2.10)), ("B", (x0, x1, .04, .10)), ("T", (x0, x1, 2.05, 2.10)), ("M", (x0, x1, 1.0, 1.035))): box(f"Door_Open_{tag}_{n}", r[0], y - .012, r[2], r[1], y + .012, r[3], sash)
    box(f"Door_Open_{tag}_Glass", x0 + .04, y - .003, .10, x1 - .04, y + .003, 2.05, g2)
pane("Fixed", 1.06, 2.11, 5.675); pane("Slid", 1.12, 2.17, 5.645)        # right pane slid left, door fully open

def aim(name, loc, tgt, lens=None):
    c = O.get(name)
    if c is None: c = O.new(name, bpy.data.cameras.new(name)); bpy.data.collections["Cameras"].objects.link(c); c.data.clip_start = .05
    c.location = loc; c.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    if lens: c.data.lens = lens
aim("Cam_from_door", (1.82, 2.30, 1.55), (1.80, 5.6, .80), 15); aim("Cam_corner", (3.60, 2.45, 1.60), (.75, 4.75, .55), 17); aim("Cam_at_desk", (.36, 4.50, 1.22), (3.7, 4.0, .35), 17)
print("SIZES", {n: [tuple(round(v, 2) for v in q) for q in bbox(group(n))] for n in ("V5_Desk_T", "V5_Chair", "V5_Wagon", "V5_Table_L", "Futon_Night_M", "V4_Vidja_S", "V2_Monstera", "V2_Pendant_S")})
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "room_v5.blend"), compress=True)
