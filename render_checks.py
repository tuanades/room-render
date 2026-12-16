# Check renders of room.blend (does not save the file).
#   blender -b room.blend --python render_checks.py -- [shot ...]
# Shots: plan, day, night, site, sun15 (default: all). Output: renders/
# Options (plain words; Blender eats --cycles): cycles (Cycles with the cheap settings saved in the file), gpu (CUDA/OptiX for Cycles),
# hq (more samples, 1600 px), quick (half size, fewer samples). colab_render.ipynb passes cycles gpu.
import bpy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
OUTD = os.path.join(HERE, "renders"); os.makedirs(OUTD, exist_ok=True)
sc = bpy.context.scene
ctl = bpy.data.objects["SunTime_Controls"]
args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OPTS = {a.lstrip("-") for a in args if a.lstrip("-") in {"cycles", "gpu", "hq", "quick"}}
want = {a for a in args if a.lstrip("-") not in {"cycles", "gpu", "hq", "quick"}} or {"plan", "day", "night", "site", "sun15"}
SAMPLES = 64 if "hq" in OPTS else (8 if "quick" in OPTS else 16)
SCALE = 160 if "hq" in OPTS else (50 if "quick" in OPTS else 100)
if "cycles" in OPTS:
    sc.render.engine = 'CYCLES'
    if "hq" in OPTS: sc.cycles.samples = 256
    elif "quick" in OPTS: sc.cycles.samples = 16
    if "gpu" in OPTS:
        prefs = bpy.context.preferences.addons["cycles"].preferences
        for kind in ("OPTIX", "CUDA", "HIP", "METAL", "ONEAPI"):
            try:
                prefs.compute_device_type = kind; prefs.get_devices()
                if any(d.type == kind for d in prefs.devices): break
            except TypeError:
                continue
        for d in prefs.devices: d.use = d.type != 'CPU'
        sc.cycles.device = 'GPU'
        print("cycles devices:", [(d.name, d.type, d.use) for d in prefs.devices])

sc.eevee.taa_render_samples = SAMPLES
sc.render.resolution_percentage = SCALE

def set_time(hour, month=12, day=18):
    """Set the rig's hour. Headless Blender does not push chained custom-property drivers
    (Calc_* empties) through, so write the same formulas' results onto them here."""
    import math
    ctl["Hour"] = float(hour); ctl["Month"] = month; ctl["Day"] = day
    n = 30.44 * (month - 1) + day
    dec = 0.409105 * math.sin(6.283185 * (284 + n) / 365)
    eot = 9.87 * math.sin(12.56637 * (n - 81) / 364) - 7.53 * math.cos(6.283185 * (n - 81) / 364) - 1.5 * math.sin(6.283185 * (n - 81) / 364)
    ha = 0.2617994 * (hour + (18.8975 + eot) / 60 - 12)
    alt = math.asin(0.583797 * math.sin(dec) + 0.811899 * math.cos(dec) * math.cos(ha))
    az = math.atan2(math.sin(ha), math.cos(ha) * 0.583797 - math.tan(dec) * 0.811899) + 3.141593
    O = bpy.data.objects
    O["Calc_DayOfYear"]["n"] = n; O["Calc_Declination"]["dec"] = dec; O["Calc_Declination"]["eot"] = eot
    O["Calc_HourAngle"]["ha"] = ha; O["Calc_SunAltAz"]["alt"] = alt; O["Calc_SunAltAz"]["az"] = az
    for o in (ctl, O["Calc_DayOfYear"], O["Calc_Declination"], O["Calc_HourAngle"], O["Calc_SunAltAz"], O["Sun"]):
        o.update_tag()
    sc.frame_set(sc.frame_current)
    print(f"  time {hour}:00  sun alt {math.degrees(alt):.1f}  az {math.degrees(az):.1f}  exposure {sc.view_settings.exposure:.2f}")

def hide(names, state):
    for n in names:
        o = bpy.data.objects.get(n)
        if o: o.hide_render = state

UPPER = ["Ceiling", "Own_building_upper_floor", "Upstairs_balcony_slab", "Upstairs_balcony_fence", "UB_ceiling",
         "Kitchen_ceiling_fixture", "Entrance_fixture", "PaperPendant_GULLSUDARE_70", "PaperPendant_Cord",
         "PaperPendant_CeilingPlug"] + [o.name for o in bpy.data.objects if o.name.startswith(("Crown_", "Closet_tenbukuro"))]

def shot(cam, fn, res=(960, 720)):
    sc.camera = bpy.data.objects[cam]
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.filepath = os.path.join(OUTD, fn)
    bpy.ops.render.render(write_still=True)
    print("rendered", fn)

if "plan" in want:
    set_time(13)
    hide(UPPER, True)
    shot("Cam_plan_top", "check_plan_top.png", (720, 960))
    hide(UPPER, False)
if "day" in want:
    set_time(12)
    shot("Cam_from_door", "check_day_from_door.png")
    shot("Cam_from_sofa_to_desk", "check_day_sofa_to_desk.png")
    shot("Cam_kitchen", "check_day_kitchen.png")
if "sun15" in want:
    set_time(15)
    shot("Cam_from_balcony_corner", "check_1500_from_balcony_corner.png")
if "night" in want:
    set_time(21)
    shot("Cam_from_door", "check_night_from_door.png")
    shot("Cam_from_sofa_to_desk", "check_night_sofa_to_desk.png")
if "site" in want:
    set_time(12)
    shot("Cam_aerial", "check_site_noon.png")
