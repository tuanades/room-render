# Plan v7: the room as it really is now, tidied. blender -b room_v6b.blend --python build_v7.py -> room_v7.blend
import bpy, bmesh, math, os
from mathutils import Matrix, Vector
HERE = os.path.dirname(os.path.abspath(__file__)); O = bpy.data.objects
col_f = bpy.data.collections["V2_Furniture"]; col_l = bpy.data.collections["V2_Lighting"]
src = open(os.path.join(HERE, "build_v4.py")).read(); exec(src[src.index("def group("):src.index("walnut = O[")])
M = bpy.data.materials
# desk against the small-window wall, you face the window
g = group("V5_Desk_", "V2_Desk_", "V2_Keyboard", "V2_Laptop", "V2_Monitor", "V2_Mouse", "V2_L3_", "V5_Chair", "V5_Wagon", "TERTIAL_", "Mesh_167", "ShelfLamp_SPETS", "V6_Spetsboj")
R = Matrix.Translation((.40, 4.52, 0)) @ Matrix.Rotation(math.pi, 4, 'Z') @ Matrix.Translation((-1.15, -4.50, 0))
for o in g: o.matrix_world = R @ o.matrix_world
bpy.context.view_layer.update()
shift(group("V5_Wagon"), (0, -.74, 0)); shift(group("V5_Chair"), (.32, .16, 0))
for o in group("V5_Chair_Star"): o.data.materials[0] = M["Chrome"]
drop(group("V2_Monstera_", "Futon_", "ShelfLamp_SPETS"))
shift(group("V5_Table_"), (.38, -.80, 0)); shift(group("V5_Rug"), (-.03, -.19, 0)); shift(group("V4_Vidja_"), (0, 2.38 - 5.285, 0))
def tube(name, r, x, y, z0, z1, mat, col=col_f, caps=True):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=caps, segments=48, radius1=r, radius2=r, depth=z1 - z0); bm.to_mesh(me); bm.free(); me.materials.append(mat)
    for p in me.polygons: p.use_smooth = len(p.vertices) == 4
    o = bpy.data.objects.new(name, me); o.location = (x, y, (z0 + z1) / 2); col.objects.link(o); return o
green = plain("V7_Green_Lamp", (.012, .13, .06), .35); lx, ly = .20, 5.08
tube("V7_Green_Lamp_Base", .042, lx, ly, .73, .83, green); s = tube("V7_Green_Lamp_Shade", .065, lx, ly, .82, .98, green, caps=False)
O["V6_Spetsboj"].matrix_world = Matrix.Translation((lx, ly, .93))
# folding futon 100 x 190 x 12: by day two panels stacked and one up against the wall, at night flat, straight out from the wall
grey = plain("V7_Futon_Grey", (.20, .21, .21)); taupe = plain("V7_Cushion_Taupe", (.40, .29, .22)); beige = plain("V7_Floor_Cushion", (.55, .49, .40))
for i in range(2): box(f"V7_FutonDay_Seat{i}", 2.95, 4.27, .013 + .12 * i, 3.585, 5.27, .131 + .12 * i, grey, bevel=.012)
box("V7_FutonDay_Back", 3.59, 4.27, .10, 3.71, 5.27, .735, grey, bevel=.012)
c = box("V7_FutonDay_Cushion", 3.41, 4.42, .26, 3.56, 4.98, .70, taupe, soft=.02); c.rotation_euler = (0, math.radians(12), 0)
for i in range(3): box(f"V7_FutonNight_Panel{i}", 1.80 + .634 * i, 4.27, .013, 1.80 + .634 * (i + 1) - .004, 5.27, .133, grey, bevel=.012)
blue = plain("V7_Duvet_Blue", (.17, .25, .34)); navy = plain("V7_Pillow_Navy", (.05, .055, .10))
box("V7_FutonNight_Duvet", 1.79, 4.25, .10, 3.15, 5.29, .20, blue, soft=.04); box("V7_FutonNight_Pillow", 3.27, 4.47, .125, 3.66, 5.07, .24, navy, soft=.02)
tube("V7_Floor_Cushion", .20, 3.36, 3.25, .013, .06, beige)
# try-out: low walnut shelf in the free 1 m between closet and desk
wal = M["V2_Oiled_Walnut"]; blk = M["V2_Matte_Black_Steel"]; X0, X1, Y0, Y1 = .02, .32, 2.95, 3.70
for i, z in enumerate((.08, .40, .72)): box(f"V7_Shelf_Board{i}", X0, Y0, z, X1, Y1, z + .025, wal, bevel=.003)
for i, (x, y) in enumerate(((X0, Y0), (X1 - .02, Y0), (X0, Y1 - .02), (X1 - .02, Y1 - .02))): box(f"V7_Shelf_Leg{i}", x, y, 0, x + .02, y + .02, .76, blk)
y = Y0 + .05
for i, (w, h, n) in enumerate(((.03, .22, "V2_book_rust"), (.025, .20, "V2_book_cream"), (.035, .24, "V2_Charcoal_Felt"), (.03, .21, "V6_Ochre"), (.025, .23, "V2_book_cream"))):
    box(f"V7_Shelf_Book{i}", .08, y, .425, .27, y + w, .425 + h, M[n], bevel=.002); y += w + .003
bas = plain("V7_Basket", (.33, .20, .09))
for i in range(2): box(f"V7_Shelf_Basket{i}", .05, 3.0 + .34 * i, .106, .30, 3.30 + .34 * i, .32, bas, bevel=.02)
tube("V7_Shelf_Pot", .05, .17, 3.52, .745, .84, M["V2_Ceramic_Charcoal"])
big = O["V5_Rug_Langsted"].copy(); big.data = big.data.copy(); big.name = "V7_BigRug"; col_f.objects.link(big)   # 200 x 300 try-out
bpy.context.view_layer.update(); a, b = bbox([big])
big.matrix_world = Matrix.Translation((2.68, 3.92, 0)) @ Matrix.Diagonal((2.0 / (b.x - a.x), 3.0 / (b.y - a.y), 1, 1)) @ Matrix.Translation((-(a.x + b.x) / 2, -(a.y + b.y) / 2, 0)) @ big.matrix_world
# current leaf print, as a copy of the plain linen
pr = M["V2_Linen_Drape"].copy(); pr.name = "V7_Leaf_Print"; pr.use_fake_user = True; t = pr.node_tree
co = t.nodes.new("ShaderNodeNewGeometry"); mp = t.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (8, 8, 4.5); mp.inputs["Rotation"].default_value = (0, .6, 0)
vo = t.nodes.new("ShaderNodeTexVoronoi"); lt = t.nodes.new("ShaderNodeMath"); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = .30
t.links.new(co.outputs["Position"], mp.inputs["Vector"]); t.links.new(mp.outputs[0], vo.inputs["Vector"]); t.links.new(vo.outputs["Distance"], lt.inputs[0])
for n in list(t.nodes):
    if not n.bl_idname.startswith("ShaderNodeBsdf"): continue
    k = n.inputs.get("Base Color") or n.inputs.get("Color")
    if not k: continue
    mx = t.nodes.new("ShaderNodeMixRGB"); mx.inputs[1].default_value = k.default_value; mx.inputs[2].default_value = (.06, .13, .02, 1)
    if k.is_linked: t.links.new(k.links[0].from_socket, mx.inputs[1])
    t.links.new(lt.outputs[0], mx.inputs[0]); t.links.new(mx.outputs[0], k)
def tone(name, hue, sat, val):   # nudge a wood towards the real one
    t = M[name].node_tree; k = next(n for n in t.nodes if n.bl_idname == "ShaderNodeBsdfPrincipled").inputs["Base Color"]
    h = t.nodes.new("ShaderNodeHueSaturation"); h.inputs["Hue"].default_value = hue; h.inputs["Saturation"].default_value = sat; h.inputs["Value"].default_value = val
    h.inputs["Color"].default_value = k.default_value
    if k.is_linked: t.links.new(k.links[0].from_socket, h.inputs["Color"])
    t.links.new(h.outputs[0], k)
tone("V5_Pine", .525, .85, 1.0); tone("Floor_Flat_WarmFlooring", .515, .75, .75); tone("V5_Langsted_Grey", .5, .3, .8)
def aim(n, loc, at, lens):
    c = O[n]; c.location = loc; c.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = lens
aim("Cam_from_door", (1.80, 2.26, 1.55), (1.95, 5.6, .62), 14.5); aim("Cam_corner", (3.45, 5.25, 1.55), (.55, 3.35, .62), 16); aim("Cam_at_desk", (.95, 5.15, 1.60), (3.3, 3.55, .30), 16)
bpy.context.view_layer.update()
for n in ("V5_Desk_T", "V5_Chair", "V5_Wagon", "V5_Table_T", "V5_Rug", "V7_FutonDay", "V7_FutonNight_P", "V7_Shelf", "V4_Vidja", "TERTIAL_", "V2_Monitor_Body", "V2_Laptop"):
    a, b = bbox(group(n)); print("SIZE", n, [tuple(round(v, 2) for v in q) for q in (a, b)])
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "room_v7.blend"), compress=True)
