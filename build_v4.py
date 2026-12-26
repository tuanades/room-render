# Plan v4: futon instead of the daybed, 50 x 100 table instead of the round one, IKEA VIDJA tube lamp.
#   blender -b room_v3.blend --python build_v4.py      -> room_v4.blend
# The futon has two states: Futon_Night_* (laid out) and Futon_Day_* (folded). render_v4.py switches them.
import bpy, bmesh, math, os
from mathutils import Matrix, Vector
HERE = os.path.dirname(os.path.abspath(__file__))
O = bpy.data.objects; ctl = O["SunTime_Controls"]
col_f = bpy.data.collections["V2_Furniture"]; col_l = bpy.data.collections["V2_Lighting"]

def group(*p): return [o for o in O if o.name.startswith(p)]
def drop(objs):
    for o in objs: bpy.data.objects.remove(o, do_unlink=True)
def shift(objs, d):
    for o in objs: o.matrix_world = Matrix.Translation(Vector(d)) @ o.matrix_world
    bpy.context.view_layer.update()
def bbox(objs):
    q = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    return Vector([min(v[i] for v in q) for i in range(3)]), Vector([max(v[i] for v in q) for i in range(3)])

def box(name, x0, y0, z0, x1, y1, z1, mat, bevel=0.0, soft=0.0, col=col_f):
    me = bpy.data.meshes.new(name); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * (x1 - x0), v.co.y * (y1 - y0), v.co.z * (z1 - z0)))
    if soft: bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=14, use_grid_fill=True)
    bm.to_mesh(me); bm.free(); me.materials.append(mat)
    o = bpy.data.objects.new(name, me); o.location = ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2); col.objects.link(o)
    if bevel:
        m = o.modifiers.new("Bevel", 'BEVEL'); m.width = bevel; m.segments = 4
    if soft:
        t = bpy.data.textures.new(name + "_t", 'CLOUDS'); t.noise_scale = 0.22
        s = o.modifiers.new("Smooth", 'SUBSURF'); s.levels = s.render_levels = 1
        d = o.modifiers.new("Soft", 'DISPLACE'); d.texture = t; d.strength = soft; d.mid_level = 0.5; d.texture_coords = 'GLOBAL'
        for p in me.polygons: p.use_smooth = True
    return o

def plain(name, rgb, rough=0.9):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*rgb, 1); b.inputs["Roughness"].default_value = rough; return m

walnut = O["V2_Desk_Top"].active_material; black = O["V2_Desk_LegN_L"].active_material
rust = O["V3_Daybed_Mattress"].active_material
cotton = plain("V4_Futon_Cotton", (0.80, 0.76, 0.68)); steel = plain("V4_Lamp_White", (0.85, 0.85, 0.83), 0.4)

# ---- out: daybed, its side table and wall strip, the terracotta lamp, the round table
drop(group("V3_Daybed_", "V3_CTable_", "V3_WallStrip_Daybed", "V3_Reading_Spot", "V2_L1_", "V2_CoffeeTable_", "V2_Sofa_"))

# ---- futon, on the floor along the high-window wall, head at the balcony end
FX0, FX1, FY0, FY1 = 0.03, 1.03, 3.33, 5.36
box("Futon_Night_Mattress", FX0, FY0, 0.0, FX1, FY1, 0.09, cotton, soft=0.012)
box("Futon_Night_Duvet", FX0 - 0.0, FY0 - 0.04, 0.07, FX1 + 0.07, FY1 - 0.55, 0.17, rust, soft=0.035)
box("Futon_Night_DuvetFold", FX0 - 0.0, FY1 - 0.78, 0.13, FX1 + 0.07, FY1 - 0.52, 0.21, cotton, soft=0.02)
box("Futon_Night_Pillow", FX0 + 0.20, FY1 - 0.42, 0.09, FX1 - 0.18, FY1 - 0.06, 0.20, cotton, soft=0.02)
for i in range(3): box(f"Futon_Day_Fold{i}", FX0, 4.64, 0.09 * i, FX1, 5.34, 0.09 * (i + 1) - 0.004, cotton, soft=0.012)
box("Futon_Day_Duvet", FX0 + 0.05, 4.68, 0.27, FX1 - 0.05, 5.30, 0.42, rust, soft=0.03)
box("Futon_Day_Pillow", FX0 + 0.20, 4.80, 0.42, FX1 - 0.18, 5.16, 0.53, cotton, soft=0.02)

# the two cushions become floor cushions beside the table; the cream one goes
drop(group("V2_Pillow_Cream", "V2_Pillow_Ochre_Sm"))
p = O["V2_Pillow_Ochre"]; a, b = bbox([p])
p.matrix_world = Matrix.Translation(Vector((0.66, 3.75, 0.10))) @ Matrix.Rotation(math.radians(90), 4, 'Y') @ Matrix.Translation(-(a + b) / 2) @ p.matrix_world
p.name = "Futon_Day_FloorCushion"

# ---- rug clear of the futon; its far edge runs under the desk
shift(group("V2_Rug_"), (0.50, -0.10, 0))

# ---- table 50 x 100 x 36, long side towards the balcony
TX0, TX1, TY0, TY1, TZ = 1.30, 1.80, 3.40, 4.40, 0.36
box("V4_Table_Top", TX0, TY0, TZ - 0.03, TX1, TY1, TZ, walnut, bevel=0.008)
for i, (x, y) in enumerate(((TX0 + .05, TY0 + .06), (TX1 - .05, TY0 + .06), (TX0 + .05, TY1 - .06), (TX1 - .05, TY1 - .06))):
    box(f"V4_Table_Leg{i}", x - .018, y - .018, 0.0, x + .018, y + .018, TZ - 0.03, black, bevel=0.004)
things = group("V2_CoffeeBook", "V2_CoffeeMug"); a, b = bbox(things)
shift(things, (1.54 - (a.x + b.x) / 2, 4.02 - (a.y + b.y) / 2, TZ - a.z))

# ---- pendant 12 cm higher, so nobody walks into it beside the table
cord = O["V2_Pendant_Cord"]; a, b = bbox([cord]); k = (b.z - a.z - 0.12) / (b.z - a.z)
cord.matrix_world = Matrix.Translation((0, 0, b.z)) @ Matrix.Diagonal((1, 1, k, 1)) @ Matrix.Translation((0, 0, -b.z)) @ cord.matrix_world
shift([O["V2_Pendant_Shade"], O["V2_L5_PendantLight"]], (0, 0, 0.12))

# ---- IKEA VIDJA: 138 cm tall, 19 cm across, white fabric tube
LX, LY = 1.24, 5.12
def cyl(name, r, z0, z1, mat, cap=True):
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=r, depth=z1 - z0, location=(LX, LY, (z0 + z1) / 2), end_fill_type='NGON' if cap else 'NOTHING')
    o = bpy.context.active_object; o.name = name; o.data.materials.append(mat)
    for c in list(o.users_collection): c.objects.unlink(o)
    col_l.objects.link(o)
    for f in o.data.polygons: f.use_smooth = len(f.vertices) == 4
    return o
cyl("V4_Vidja_Base", 0.095, 0.0, 0.02, steel)
glow = bpy.data.materials.new("V4_Vidja_Fabric"); glow.use_nodes = True; nt = glow.node_tree; nt.nodes.clear()
out = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission"); df = nt.nodes.new("ShaderNodeBsdfDiffuse"); add = nt.nodes.new("ShaderNodeAddShader")
df.inputs["Color"].default_value = (0.8, 0.77, 0.70, 1)
# brighter bands where the bulbs sit behind the fabric
tc = nt.nodes.new("ShaderNodeTexCoord"); sx = nt.nodes.new("ShaderNodeSeparateXYZ"); ma = nt.nodes.new("ShaderNodeMath"); ma.operation = 'MULTIPLY'; ma.inputs[1].default_value = 2 * math.pi / 0.44
co = nt.nodes.new("ShaderNodeMath"); co.operation = 'COSINE'; mr = nt.nodes.new("ShaderNodeMapRange")
mr.inputs["From Min"].default_value = -1; mr.inputs["From Max"].default_value = 1; mr.inputs["To Min"].default_value = 0.55; mr.inputs["To Max"].default_value = 1.0
st = nt.nodes.new("ShaderNodeMath"); st.operation = 'MULTIPLY'; st.name = "Glow"; em.inputs["Color"].default_value = (1.0, 0.62, 0.30, 1)
L = nt.links.new
L(tc.outputs["Object"], sx.inputs[0]); L(sx.outputs["Z"], ma.inputs[0]); L(ma.outputs[0], co.inputs[0]); L(co.outputs[0], mr.inputs["Value"])
L(mr.outputs["Result"], st.inputs[0]); L(st.outputs[0], em.inputs["Strength"]); L(em.outputs[0], add.inputs[0]); L(df.outputs[0], add.inputs[1]); L(add.outputs[0], out.inputs["Surface"])
def var(dr, name, prop, idt='OBJECT', idb=ctl):
    v = dr.variables.new(); v.name = name; v.targets[0].id_type = idt; v.targets[0].id = idb; v.targets[0].data_path = f'["{prop}"]'
dr = st.inputs[1].driver_add("default_value").driver; dr.type = 'SCRIPTED'; var(dr, "v", "Desk_And_Accent_Lights"); dr.expression = "0.75*v"
sh = cyl("V4_Vidja_Shade", 0.095, 0.02, 1.38, glow, cap=False)
sh.visible_shadow = False; sh.visible_diffuse = False                      # the lights inside do the lighting
for i, z in enumerate((0.26, 0.70, 1.14)):
    ld = bpy.data.lights.new(f"V4_Vidja_Light{i}", 'POINT'); ld.shadow_soft_size = 0.09; ld.use_temperature = True; ld.temperature = 2700
    ld["lm"] = 300.0; ld["dimmer"] = "Desk_And_Accent_Lights"
    dr = ld.driver_add("energy").driver; dr.type = 'SCRIPTED'; var(dr, "lm", "lm", 'LIGHT', ld); var(dr, "v", "Desk_And_Accent_Lights"); dr.expression = "lm*0.0014641*v"
    o = bpy.data.objects.new(ld.name, ld); o.location = (LX, LY, z); col_l.objects.link(o)

def aim(name, loc, tgt):
    c = O[name]; c.location = loc; c.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
aim("Cam_from_balcony_corner", (2.98, 5.36, 1.62), (0.75, 3.1, 0.45))
aim("Cam_from_sofa_to_desk", (0.45, 4.75, 0.95), (3.6, 3.2, 0.75))
for o in group("Futon_Day_"): o.hide_render = True; o.hide_viewport = True

def rep(n, objs): a, b = bbox(objs); print("SIZE", n, [(round(a[i], 2), round(b[i], 2)) for i in range(3)]); return a, b
rep("futon", [O["Futon_Night_Mattress"]]); t = rep("table", group("V4_Table_")); d = rep("desk", group("V2_Desk_")); rep("vidja", [sh]); rep("rug", group("V2_Rug_")); rep("pendant", [O["V2_Pendant_Shade"]]); rep("cushion", [p])
print("GAP futon-table", round(t[0].x - FX1, 2), "table-desk", round(d[0].x - t[1].x, 2))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "room_v4.blend"), compress=True)
