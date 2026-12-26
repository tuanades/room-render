# Plan v6: same real items, laid out by the square-room rules: big pieces on the walls, centre open,
# the rug anchored by seating. blender -b room_v5.blend --python build_v6.py -> room_v6.blend
import bpy, bmesh, math, os
from mathutils import Matrix, Vector
HERE = os.path.dirname(os.path.abspath(__file__)); O = bpy.data.objects; ctl = O["SunTime_Controls"]
col_f = bpy.data.collections["V2_Furniture"]; col_l = bpy.data.collections["V2_Lighting"]
src = open(os.path.join(HERE, "build_v4.py")).read(); exec(src[src.index("def group("):src.index("walnut = O[")])
# desk turned side-on: short end on the high-window wall, you sit with your back to the balcony wall and see the door
g = group("V5_Desk_", "V2_Desk_", "V2_Keyboard", "V2_Laptop", "V2_Monitor", "V2_Mouse", "V2_L3_", "V5_Chair", "V5_Wagon")
R = Matrix.Translation((0.74, 4.33, 0)) @ Matrix.Rotation(-math.pi / 2, 4, 'Z') @ Matrix.Translation((-1.15, -4.50, 0))
for o in g: o.matrix_world = R @ o.matrix_world
shift(group("V5_Table_"), (-0.37, -0.10, 0)); shift(group("Futon_Night_"), (0, -0.17, 0))
shift(group("V4_Vidja_"), (3.56 - 1.72, 0.01, 0))
m = group("V2_Monstera_"); a, b = bbox(m); shift(m, (.42 - (a.x + b.x) / 2, 3.28 - (a.y + b.y) / 2, 0))
# by day the futon folds into a low floor sofa on the rug, bedding in a cover as the backrest
rust = O["Futon_Night_Duvet"].active_material; cream = O["Futon_Night_Pillow"].active_material
ochre = plain("V6_Ochre", (.50, .27, .05))
for i in range(3): box(f"Futon_Day_Fold{i}", 3.02, 3.62, .013 + .09 * i, 3.70, 4.64, .013 + .09 * (i + 1) - .003, rust, soft=.012)
box("Futon_Day_Back", 3.47, 3.64, .27, 3.71, 4.62, .64, rust, soft=.025)
for n, y, mt, rz in (("A", 3.86, ochre, 12), ("B", 4.36, cream, -10)):
    o = box(f"Futon_Day_Cushion{n}", 3.32, y - .21, .30, 3.46, y + .21, .70, mt, soft=.02); o.rotation_euler = (0, math.radians(14), math.radians(rz))
def aim(n, loc, t, lens):
    c = O[n]; c.location = loc; c.rotation_euler = (Vector(t) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = lens
aim("Cam_from_door", (1.70, 2.30, 1.50), (1.95, 5.6, .72), 14.5); aim("Cam_corner", (1.62, 5.30, 1.50), (2.55, 2.9, .45), 15); aim("Cam_at_desk", (.84, 5.02, 1.22), (2.3, 3.0, .30), 15)
# the owner's own lamps: IKEA TERTIAL clamped to the desk (task), SPETSBOJ at the wall end (glow). Replaces the black dome.
drop([o for o in group("V2_L3_") if o.type == 'MESH'] + ([O["V2_Monitor_LightBar"]] if O.get("V2_Monitor_LightBar") else []))
want = lambda n: n.startswith("TERTIAL_") or n in ("Mesh_167", "ShelfLamp_SPETSBOJ_250lm_2700K")
with bpy.data.libraries.load(os.path.join(HERE, "room.blend"), link=False) as (S, D): D.objects = [n for n in S.objects if want(n)]
new = [o for o in D.objects if o]
for o in new: col_l.objects.link(o)
bpy.context.view_layer.update()
for o in new: w = o.matrix_world.copy(); o["_w"] = [x for r in w for x in r]
for o in new:
    v = list(o["_w"]); o.parent = None; o.matrix_world = Matrix([v[i:i + 4] for i in range(0, 16, 4)]); del o["_w"]
for d in [o for o in O if o.name.startswith("SunTime_Controls") and o != ctl]: d.user_remap(ctl); bpy.data.objects.remove(d)
bpy.context.view_layer.update()
sp = [o for o in new if "SPETSBOJ" in o.name]; te = [o for o in new if "SPETSBOJ" not in o.name]
T = Matrix.Translation((1.40, 3.98, 0)) @ Matrix.Rotation(math.pi / 2, 4, 'Z') @ Matrix.Translation((-2.305, -2.505, 0))
for o in te: o.matrix_world = T @ o.matrix_world
bpy.context.view_layer.update(); a, b = bbox(sp); shift(sp, (.17 - (a.x + b.x) / 2, 4.13 - (a.y + b.y) / 2, .728 - a.z))
a, b = bbox([o for o in te if o.name.startswith("TERTIAL_Shade")]); L3 = O["V2_L3_DeskSpot"]; L3.parent = None
L3.matrix_world = Matrix.Translation(((a.x + b.x) / 2, (a.y + b.y) / 2, a.z + .06)) @ Vector((-.15, .12, -1)).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
ld = bpy.data.lights.new("V6_Spetsboj", 'POINT'); ld.use_temperature = True; ld.temperature = 2700; ld.shadow_soft_size = .05; ld["lm"] = 250.0
dr = ld.driver_add("energy").driver; dr.type = 'SCRIPTED'
for n, t, i, p in (("lm", 'LIGHT', ld, '["lm"]'), ("v", 'OBJECT', ctl, '["Desk_And_Accent_Lights"]')):
    q = dr.variables.new(); q.name = n; q.targets[0].id_type = t; q.targets[0].id = i; q.targets[0].data_path = p
dr.expression = "lm*0.0014641*v"; lo = bpy.data.objects.new("V6_Spetsboj", ld); lo.location = (.17, 4.13, .86); col_l.objects.link(lo)
for o in sp: o.visible_shadow = False
bb = {n: bbox(group(n)) for n in ("V5_Desk_T", "V5_Chair", "V5_Table_T", "V5_Table_V", "Futon_Night_M", "Futon_Day_F", "V5_Rug", "V2_Monstera", "TERTIAL_", "ShelfLamp_SPETS")}
print("SIZES", {k: [tuple(round(v, 2) for v in q) for q in w] for k, w in bb.items()})
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "room_v6.blend"), compress=True)
