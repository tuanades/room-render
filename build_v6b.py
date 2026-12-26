# v6 with the desk facing the room (chair against the high-window wall). blender -b room_v6.blend --python build_v6b.py
import bpy, math, os
from mathutils import Matrix, Vector
O = bpy.data.objects
g = [o for o in O if o.name.startswith(("V5_Desk_", "V2_Desk_", "V2_Keyboard", "V2_Laptop", "V2_Monitor", "V2_Mouse", "V2_L3_", "V5_Chair", "V5_Wagon", "TERTIAL_", "Mesh_167", "ShelfLamp_SPETS", "V6_Spetsboj"))]
R = Matrix.Translation((1.15, 4.50, 0)) @ Matrix.Rotation(math.pi / 2, 4, 'Z') @ Matrix.Translation((-0.74, -4.33, 0))
for o in g: o.matrix_world = R @ o.matrix_world
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(os.path.dirname(os.path.abspath(__file__)), "room_v6b.blend"), compress=True)
