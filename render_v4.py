# Render plan v4 (futon) in its lighting modes (Cycles, cheap settings saved in the file).
#   blender -b room_v4.blend --python render_v4.py -- [gpu] [hq]
import bpy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
MYARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
sys.argv = [sys.argv[0], "--", "none", "cycles"] + [a for a in MYARGS if a in ("gpu", "hq", "quick")]
exec(open(os.path.join(HERE, "render_checks.py")).read().split('if "plan" in want')[0])   # set_time, shot, hide, UPPER
OUTD = os.path.join(HERE, "renders_v4"); os.makedirs(OUTD, exist_ok=True)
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
SHOTS = [("A", 21, "Cam_from_door", "A_evening_futon_out.png", "night"),
         ("D", 12, "Cam_from_door", "D_noon_futon_folded.png", "day"),
         ("C", 21, "Cam_from_balcony_corner", "C_relax_futon_out.png", "night"),
         ("A", 21, "Cam_from_sofa_to_desk", "A_evening_futon_to_desk.png", "night")]
def futon(state):
    for o in bpy.data.objects:
        if o.name.startswith("Futon_"): o.hide_render = not o.name.startswith("Futon_Day_" if state == "day" else "Futon_Night_")
only = [a for a in MYARGS if a in MODES or a.endswith(".png")]
for mode, hour, cam, fn, state in SHOTS:
    if only and fn not in only and mode not in only: continue
    futon(state); set_mode(mode); set_time(hour); v3shot(cam, fn)
