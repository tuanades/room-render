# Render plan v5 in its lighting modes (Cycles, cheap settings saved in the file).
#   blender -b room_v5.blend --python render_v5.py -- [gpu] [hq]
import bpy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
MYARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
sys.argv = [sys.argv[0], "--", "none", "cycles"] + [a for a in MYARGS if a in ("gpu", "hq", "quick")]
exec(open(os.path.join(HERE, "render_checks.py")).read().split('if "plan" in want')[0])   # set_time, shot, hide, UPPER
OUTD = os.path.join(HERE, "renders_v5"); os.makedirs(OUTD, exist_ok=True)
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
MODES["OFF"] = {k: 0 for k in MODES["A"]}
SHOTS = [("OFF", 8.5, "Cam_from_door", "morning_curtains_closed.png", "closed"),
         ("OFF", 8.5, "Cam_from_door", "morning_door_open.png", "open"),
         ("OFF", 8.5, "Cam_corner", "morning_desk_corner.png", "open"),
         ("OFF", 8.5, "Cam_at_desk", "morning_from_your_chair.png", "open"),
         ("A", 21, "Cam_from_door", "night_futon_out.png", "night")]
EXPO = {"closed": 6.6, "open": 5.4, "night": 2.0}
def state(st):
    for o in bpy.data.objects:
        n = o.name
        if n.startswith("Futon_"): o.hide_render = st != "night"
        elif n.startswith("V2_Curtain_Sheer"): o.hide_render = st == "open"
        elif n.startswith("V2_HighWindow_"): o.hide_render = st != "night"
        elif n.startswith("Door_Open_"): o.hide_render = st != "open"
        elif n.startswith("Balcony_door") and ("glass" in n or "meeting" in n): o.hide_render = st == "open"
        elif n.startswith("V5_Table_"):
            if "x0" not in o: o["x0"] = o.location.x
            o.location.x = o["x0"] - (0.42 if st == "night" else 0)
    ctl["_day_exposure"] = ctl["_night_exposure"] = EXPO[st]
only = [a for a in MYARGS if a.endswith(".png")]
for mode, hour, cam, fn, st in SHOTS:
    if only and fn not in only: continue
    state(st); set_mode(mode); set_time(hour); v3shot(cam, fn)
