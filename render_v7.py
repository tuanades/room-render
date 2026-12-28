# Render plan v7 in its lighting modes (Cycles, cheap settings saved in the file).
#   blender -b room_v7.blend --python render_v7.py -- [gpu] [hq]
import bpy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
MYARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
sys.argv = [sys.argv[0], "--", "none", "cycles"] + [a for a in MYARGS if a in ("gpu", "hq", "quick")]
exec(open(os.path.join(HERE, "render_checks.py")).read().split('if "plan" in want')[0])   # set_time, shot, hide, UPPER
OUTD = os.path.join(HERE, "renders_v7"); os.makedirs(OUTD, exist_ok=True)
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
SHOTS = [("M", 8.5, "Cam_from_door", "day_1_now_leaf_curtains.png", "day print"),
         ("M", 8.5, "Cam_from_door", "day_2_plain_curtains.png", "day"),
         ("M", 8.5, "Cam_corner", "day_3_low_shelf.png", "day shelf"),
         ("E", 21, "Cam_from_door", "evening_plain_shelf.png", "evening shelf"),
         ("E", 21, "Cam_at_desk", "evening_sofa_corner.png", "evening shelf"),
         ("M", 8.5, "Cam_from_door", "rug_1_yours_170x240.png", "day print"),
         ("M", 8.5, "Cam_from_door", "rug_2_bigger_200x300.png", "day print bigrug"),
         ("M", 8.5, "Cam_from_door", "futon_day.png", "day print"),
         ("E", 21, "Cam_from_door", "futon_night.png", "evening print futon")]
def state(st):
    for o in bpy.data.objects:
        n = o.name
        if n.startswith("V7_Shelf_"): o.hide_render = "shelf" not in st
        elif n.startswith("V7_FutonDay"): o.hide_render = "futon" in st
        elif n.startswith("V7_FutonNight"): o.hide_render = "futon" not in st
        elif n == "V7_BigRug": o.hide_render = "bigrug" not in st
        elif n.startswith("V5_Rug"): o.hide_render = "bigrug" in st
        elif n.startswith("V2_Curtain_Drape"): o.data.materials[0] = bpy.data.materials["V7_Leaf_Print" if "print" in st else "V2_Linen_Drape"]
        elif n.startswith("V2_HighWindow_"): o.hide_render = "evening" not in st
        elif n.startswith("Door_Open_"): o.hide_render = True
    ctl["_day_exposure"] = ctl["_night_exposure"] = 3.9 if "evening" in st else 5.5
only = [a for a in MYARGS if a.endswith(".png")]
for mode, hour, cam, fn, st in SHOTS:
    if only and fn not in only: continue
    state(st); set_mode(mode); set_time(hour); v3shot(cam, fn)
