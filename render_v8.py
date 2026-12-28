# Render plan v8 in its lighting modes (Cycles, cheap settings saved in the file).
#   blender -b room_v8.blend --python render_v8.py -- [gpu] [hq]
import bpy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
MYARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
sys.argv = [sys.argv[0], "--", "none", "cycles"] + [a for a in MYARGS if a in ("gpu", "hq", "quick")]
exec(open(os.path.join(HERE, "render_checks.py")).read().split('if "plan" in want')[0])   # set_time, shot, hide, UPPER
OUTD = os.path.join(HERE, "renders_v8"); os.makedirs(OUTD, exist_ok=True)
MODES = {
    "A": dict(Ceiling_Light=0.3, Desk_Lamp=1, Desk_And_Accent_Lights=1, Reading_Spot=0, Kitchen_Light=0.4, Kitchen_Ceiling=0, Entrance_Light=0),
    "B": dict(Ceiling_Light=0, Desk_Lamp=0, Desk_And_Accent_Lights=1, Reading_Spot=0, Kitchen_Light=1, Kitchen_Ceiling=1, Entrance_Light=1),
    "C": dict(Ceiling_Light=0.3, Desk_Lamp=0, Desk_And_Accent_Lights=1, Reading_Spot=1, Kitchen_Light=0, Kitchen_Ceiling=0, Entrance_Light=0),
    "D": dict(Ceiling_Light=1, Desk_Lamp=1, Desk_And_Accent_Lights=1, Reading_Spot=1, Kitchen_Light=1, Kitchen_Ceiling=1, Entrance_Light=1),
}
def set_mode(m):
    for k, v in MODES[m].items(): ctl[k] = float(v)
    ctl.update_tag()
def v3shot(cam, fn, res=(960, 720)):
    sc.render.filepath = os.path.join(OUTD, fn)
    sc.camera = bpy.data.objects[cam]; sc.render.resolution_x, sc.render.resolution_y = res
    bpy.ops.render.render(write_still=True); print("rendered", fn, flush=True)
MODES["M"] = dict(Ceiling_Light=0.06, Desk_Lamp=0, Desk_And_Accent_Lights=0.8, Reading_Spot=0, Kitchen_Light=0, Kitchen_Ceiling=0, Entrance_Light=0)
MODES["E"] = dict(MODES["A"], Ceiling_Light=0, Kitchen_Light=0)
from mathutils import Vector
def cctv(k, loc, at, lens):   # high corner views
    c = bpy.data.objects[k]; c.location = loc; c.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); c.data.lens = lens; c.data.clip_start = .02
cctv("Cam_corner", (1.02, 2.24, 2.03), (2.42, 4.05, .30), 17)
cctv("Cam_at_desk", (3.64, 2.27, 2.03), (1.75, 4.05, .30), 19)
SHOTS = [("M", 8.5, "Cam_corner", "cctv_closet_corner_day.png", "day print"),
         ("M", 8.5, "Cam_at_desk", "cctv_lamp_corner_day.png", "day print"),
         ("E", 21, "Cam_at_desk", "cctv_lamp_corner_night.png", "evening print futon"),
         ("M", 8.5, "Cam_from_door", "real_size_day.png", "day print"),
         ("M", 8.5, "Cam_from_door", "real_size_small_rug.png", "day print smallrug"),
         ("E", 21, "Cam_from_door", "real_size_night_futon.png", "evening print futon")]
def state(st):
    for o in bpy.data.objects:
        n = o.name
        if n.startswith("V7_Shelf_"): o.hide_render = "shelf" not in st
        elif n.startswith("V7_FutonDay"): o.hide_render = "futon" in st
        elif n.startswith("V7_FutonNight"): o.hide_render = "futon" not in st
        elif n == "V8_SmallRug": o.hide_render = "smallrug" not in st
        elif n.startswith("V5_Rug"): o.hide_render = "smallrug" in st
        elif n.startswith("V2_Curtain_Drape"): o.data.materials[0] = bpy.data.materials["V7_Leaf_Print" if "print" in st else "V2_Linen_Drape"]
        elif n.startswith("V2_HighWindow_"): o.hide_render = "evening" not in st
        elif n.startswith("Door_Open_"): o.hide_render = True
    ctl["_day_exposure"] = ctl["_night_exposure"] = 3.9 if "evening" in st else 5.5
only = [a for a in MYARGS if a.endswith(".png")]
for mode, hour, cam, fn, st in SHOTS:
    if only and fn not in only: continue
    state(st); set_mode(mode); set_time(hour); v3shot(cam, fn)
