# Plan v8: shell corrected to tape measurements (3.55 closet side, 3.05 balcony side, 2.93 deep, ceiling 2.15, left wall slanted).
# blender -b room_v7.blend --python build_v8.py -> room_v8.blend
import bpy, bmesh, math, os
from mathutils import Matrix, Vector
HERE = os.path.dirname(os.path.abspath(__file__)); O = bpy.data.objects; M = bpy.data.materials
col_f = bpy.data.collections["V2_Furniture"]; col_l = bpy.data.collections["V2_Lighting"]
src = open(os.path.join(HERE, "build_v4.py")).read(); exec(src[src.index("def group("):src.index("walnut = O[")])
YN, D0, D1, HC = 2.18, 3.42, 2.93, 2.15
def warp(p):
    t = min(max((p.y - YN) / D0, 0), 1); w = 3.55 + (3.05 - 3.55) * t
    y = p.y if p.y < YN else YN + (p.y - YN) * D1 / D0 if t < 1 else YN + D1 + (p.y - YN - D0)
    return Vector((3.73 - (3.73 - p.x) * w / 3.73, y, p.z * HC / 2.5 if 0 < p.z <= 2.5 else p.z - (2.5 - HC) if p.z > 2.5 else p.z))
drop(group("V2_Pendant_", "V7_Shelf_"))
keep = ("V5_", "V7_", "V4_", "V6_", "TERTIAL_", "Mesh_167", "V2_Desk_", "V2_Keyboard", "V2_Laptop", "V2_Mouse", "V2_Monitor", "Neighbour_", "Ground")
for o in [o for o in O if o.type == 'MESH' and not o.name.startswith(keep)]:
    if o.data.users > 1: o.data = o.data.copy()
    w = o.matrix_world.copy(); wi = w.inverted_safe(); bm = bmesh.new(); bm.from_mesh(o.data); bm.transform(w)
    ys = [v.co.y for v in bm.verts]
    if ys and min(ys) < YN - 1e-4 and max(ys) > YN + 1e-4:
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, YN, 0), plane_no=(0, 1, 0))
    for v in bm.verts: v.co = warp(v.co)
    bm.transform(wi); bm.to_mesh(o.data); bm.free()
bpy.context.view_layer.update()
# desk, lamps and wagon along the slanted window wall
ang = math.atan2(.50, D1); d = Vector((math.sin(ang), math.cos(ang), 0)); n = Vector((d.y, -d.x, 0)); cen = Vector((.68, YN + D1, 0)) - d * .85 + n * .37
desk = group("V5_Desk_", "V2_Desk_", "V2_Keyboard", "V2_Laptop", "V2_Monitor", "V2_Mouse", "V2_L3_", "V5_Wagon", "TERTIAL_", "Mesh_167", "V7_Green", "V6_Spetsboj")
ch = group("V5_Chair"); shift(ch, (.62 - 1.05, 0, 0))
R = Matrix.Translation(cen) @ Matrix.Rotation(-ang, 4, 'Z') @ Matrix.Translation((-.40, -4.52, 0))
for o in desk + ch: o.matrix_world = R @ o.matrix_world
shift(group("V7_Futon"), (0, -.30, 0)); shift(group("V5_Table_"), (0, -.02, 0)); shift(group("V5_Rug"), (0, -.26, 0)); shift(group("V4_Vidja_"), (0, -.03, 0))
b = O["V7_BigRug"]; b.name = "V8_SmallRug"; q, r = bbox([b])
b.matrix_world = Matrix.Translation((2.95, 3.88, 0)) @ Matrix.Diagonal((1.33 / (r.x - q.x), 1.95 / (r.y - q.y), 1, 1)) @ Matrix.Translation((-(q.x + r.x) / 2, -(q.y + r.y) / 2, 0)) @ b.matrix_world
# flat ceiling light in place of the hanging one
me = bpy.data.meshes.new("V8_Ceiling_Light"); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=48, radius1=.21, radius2=.23, depth=.08); bm.to_mesh(me); bm.free()
me.materials.append(M["V2_Washi_Pendant"]); c = bpy.data.objects.new("V8_Ceiling_Light", me); c.location = (2.05, 3.65, HC - .04); col_l.objects.link(c); c.visible_shadow = False
O["V2_L5_PendantLight"].matrix_world = Matrix.Translation((2.05, 3.65, HC - .15))
def aim(k, loc, at, lens):
    c = O[k]; c.location = loc; c.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = lens
aim("Cam_from_door", (1.95, 2.25, 1.50), (2.12, 5.1, .62), 14)
bpy.context.view_layer.update()
def rep(k, *p):
    a, b = bbox(group(*p)); print("SIZE", k, [tuple(round(v, 2) for v in q) for q in (a, b)])
for k, p in {"desk": ("V5_Desk_Top",), "chair": ("V5_Chair",), "wagon": ("V5_Wagon",), "table": ("V5_Table_T",), "rug": ("V5_Rug",), "smallrug": ("V8_Small",), "futon day": ("V7_FutonDay",), "futon night": ("V7_FutonNight_P",), "lamp": ("V4_Vidja",), "balcony door": ("Balcony_door_frame",), "high window": ("High_window_frame",), "hall door": ("Door_to_hall",), "curtain": ("V2_Curtain_Drape",), "ceiling": ("Ceiling",), "aircon": ("Aircon",)}.items(): rep(k, *p)
print("FLOOR m2", round((3.55 + 3.05) / 2 * D1, 2))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "room_v8.blend"), compress=True)
