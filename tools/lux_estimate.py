"""Light-level estimate for room.blend: direct light with ray-cast shadows plus an inter-reflection
estimate, for the lights in the scene and for the planned lamps in BASE / MODES (PLAN_v3.md section 2).
  blender -b room_v2.blend --python tools/lux_estimate.py   -> tools/lux_out/lux_*.json
Zone points and planned lamp positions are for the v2 layout (Gemini's room_v2.blend); move them if the layout changes.
"""
import bpy, math, json, sys
from mathutils import Vector
import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lux_out") + os.sep
os.makedirs(OUT, exist_ok=True)
sc = bpy.context.scene; dg = bpy.context.evaluated_depsgraph_get()
SKIP = ("V2_L", "V2_Pendant", "PaperPendant", "V2_Daylight")
LM_PER_W = 683.0

def visible(src, dst, ignore):
    d = dst - src; L = d.length; d.normalize(); p = src.copy(); travelled = 0.0
    for _ in range(12):
        hit, loc, n, i, ob, m = sc.ray_cast(dg, p, d, distance=L - travelled - 0.01)
        if not hit: return True
        t = (loc - src).length
        if ob.name.startswith(SKIP) or t < ignore or "glass" in ob.name.lower():
            p = loc + d * 0.003; travelled = (p - src).length; continue
        return False
    return True

def E_at(pt, normal, lights):
    tot = 0.0
    for L in lights:
        pos = Vector(L["pos"]); v = pt - pos; d2 = v.length_squared; dist = math.sqrt(d2); u = v / dist
        cos_r = max(0.0, -u.dot(normal))
        if cos_r <= 0: continue
        typ = L["type"]; flux = L["lm"]
        if typ == "point": I = flux / (4 * math.pi)
        elif typ == "spot":
            axis = Vector(L["dir"]).normalized(); ang = math.acos(max(-1, min(1, u.dot(axis))))
            half = math.radians(L["half"])
            if ang > half: continue
            I = flux / (2 * math.pi * (1 - math.cos(half)))
            soft = max(0.0, min(1.0, (half - ang) / (half * 0.25 + 1e-6))); I *= soft
        elif typ == "area":   # lambertian, emits along dir
            axis = Vector(L["dir"]).normalized(); ce = u.dot(axis)
            if ce <= 0: continue
            I = flux / math.pi * ce
        if not visible(pos, pt + normal * 0.002, L.get("ignore", 0.3)): continue
        tot += I * cos_r / d2
    return tot

def lights_from_scene():
    out = []
    for o in bpy.data.objects:
        if o.type != 'LIGHT' or o.hide_render or o.data.energy <= 0 or o.data.type == 'SUN': continue
        d = o.data; flux = d.energy * LM_PER_W
        fw = (o.matrix_world.to_3x3() @ Vector((0, 0, -1))).normalized()
        if d.type == 'POINT': out.append(dict(name=o.name, type="point", pos=tuple(o.location), lm=flux, ignore=0.3))
        elif d.type == 'SPOT': out.append(dict(name=o.name, type="point", pos=tuple(o.location), lm=flux, ignore=0.3, spot_half=math.degrees(d.spot_size / 2), dir=tuple(fw)))
        elif d.type == 'AREA': out.append(dict(name=o.name, type="area", pos=tuple(o.location), lm=flux, dir=tuple(fw), ignore=0.1))
    # Blender spots: same intensity as a point of equal power, cut to the cone
    for L in out:
        if "spot_half" in L:
            L.update(type="spot", half=L.pop("spot_half")); L["lm"] = L["lm"] * (1 - math.cos(math.radians(L["half"]))) / 2
    return out

ZONES = {  # name: (point, normal, target range)
    "Desk keyboard":        ((2.82, 4.75, 0.77), (0, 0, 1), (300, 500)),
    "Sofa reading (lap)":   ((0.55, 4.70, 0.60), (0, 0, 1), (200, 300)),
    "Coffee table":         ((1.45, 4.60, 0.40), (0, 0, 1), (75, 150)),
    "Credenza top":         ((3.55, 3.10, 0.90), (0, 0, 1), (50, 150)),
    "Walkway door→room":    ((1.80, 2.80, 0.02), (0, 0, 1), (50, 100)),
    "Closet front floor":   ((0.60, 2.40, 0.02), (0, 0, 1), (50, 100)),
    "Wall behind monitor view (high-window wall)": ((0.02, 4.60, 1.10), (1, 0, 0), (40, 150)),
    "Kitchen hob":          ((0.23, 0.30, 0.90), (0, 0, 1), (300, 500)),
    "Kitchen sink/prep":    ((0.72, 0.30, 0.86), (0, 0, 1), (300, 500)),
    "Work cart top":        ((0.90, 1.30, 0.87), (0, 0, 1), (200, 400)),
    "Hall floor":           ((1.80, 1.20, 0.02), (0, 0, 1), (50, 100)),
    "Genkan (shoes)":       ((2.20, 0.20, -0.08), (0, 0, 1), (50, 100)),
    "Inside closet":        ((0.60, 1.85, 1.00), (0, 1, 0), (50, 150)),
}
AREAS = {"main": ((0, 3.73), (2.18, 5.60), 61.0), "kitchen": ((0, 2.34), (0, 2.18), 32.0)}
RHO = 0.45
def indirect(lights, area):
    (x0, x1), (y0, y1), A = AREAS[area]
    flux = sum(L["lm"] for L in lights if x0 <= L["pos"][0] <= x1 and y0 <= L["pos"][1] <= y1)
    return flux * RHO / (A * (1 - RHO))

def evaluate(lights, tag):
    ind = {k: indirect(lights, k) for k in AREAS}
    res = {}
    for z, (p, n, rng) in ZONES.items():
        area = "main" if p[1] >= 2.18 else "kitchen"
        e = E_at(Vector(p), Vector(n), lights) + ind[area] * (0.6 if n[2] == 0 else 1.0)
        res[z] = (round(e), rng)
    grid = []
    for area in ("main", "kitchen"):
        (x0, x1), (y0, y1), _ = AREAS[area]
        ny = int((y1 - y0) / 0.1); nx = int((x1 - x0) / 0.1)
        for j in range(ny):
            for i in range(nx):
                x = x0 + 0.05 + i * 0.1; y = y0 + 0.05 + j * 0.1
                e = E_at(Vector((x, y, 0.02)), Vector((0, 0, 1)), lights) + ind[area]
                grid.append((round(x, 2), round(y, 2), round(e, 1)))
    json.dump(dict(zones=res, grid=grid, indirect=ind, lights=[(L["name"], round(L["lm"])) for L in lights]),
              open(OUT + f"lux_{tag}.json", "w"), ensure_ascii=False)
    print("==", tag, "indirect", {k: round(v) for k, v in ind.items()})
    for z, (e, r) in res.items(): print(f"   {z:46s} {e:5d} lx  target {r[0]}-{r[1]}  {'LOW' if e < r[0] else ('HIGH' if e > r[1] * 1.6 else 'ok')}")

# 1. Gemini's v2 lights as saved
v2 = lights_from_scene()
print("v2 lights:", [(L["name"], round(L["lm"])) for L in v2])
evaluate(v2, "v2_as_saved")

# 2. Proposed plan, per mode
def P(name, typ, pos, lm, **k): return dict(name=name, type=typ, pos=pos, lm=lm, **k)
BASE = dict(
  pendant   = P("Washi pendant 1520 lm", "point", (1.87, 3.89, 2.05), 1520, ignore=0.45),
  uplight   = P("Floor lamp, uplight shade 1100 lm", "point", (1.16, 5.22, 1.55), 1100, ignore=0.3),
  readspot  = P("Reading spot 300 lm", "spot", (1.05, 5.05, 1.20), 300, dir=(-0.55, -0.25, -0.8), half=35, ignore=0.15),
  desklamp  = P("Desk arm lamp 400 lm", "spot", (2.62, 4.85, 1.25), 400, dir=(0.3, -0.1, -1.0), half=60, ignore=0.15),
  credenza  = P("Credenza table lamp 450 lm", "point", (3.52, 2.66, 1.00), 450, ignore=0.25),
  wallwash  = P("Low uplight behind monitor view 300 lm", "spot", (0.25, 4.20, 0.10), 300, dir=(-0.35, 0, 1), half=40, ignore=0.1),
  plantup   = P("Plant uplight 200 lm", "spot", (3.45, 5.30, 0.05), 200, dir=(0, 0, 1), half=30, ignore=0.1),
  kitstrip  = P("Kitchen window strip, LED ~1200 lm", "area", (0.50, 0.08, 2.02), 1200, dir=(0, 0.35, -1), ignore=0.1),
  kitceil   = P("Kitchen ceiling light 800 lm", "area", (1.15, 1.05, 2.45), 800, dir=(0, 0, -1), ignore=0.1),
  cartlamp  = P("Clip/bar lamp over work cart 120 lm", "spot", (0.95, 1.40, 1.35), 120, dir=(0, -0.2, -1), half=50, ignore=0.1),
  hallsens  = P("Motion night light hall 60 lm", "point", (1.85, 1.95, 0.25), 60, ignore=0.05),
  entrance  = P("Entrance light 400 lm", "point", (2.27, 0.22, 2.38), 400, ignore=0.1),
  closetbar = P("Closet motion bar 150 lm", "area", (0.60, 2.05, 1.78), 150, dir=(0, 0, -1), ignore=0.05),
)
BASE["pendant_dim"] = dict(BASE["pendant"], name="Washi pendant on a cord dimmer, ~30 % (450 lm)", lm=450)
BASE["kitstrip_glow"] = dict(BASE["kitstrip"], name="Kitchen strip on a 40 % dimmer (glow)", lm=480)
BASE["kitstrip_800"] = dict(BASE["kitstrip"], name="Existing strip if only ~800 lm", lm=800)
MODES = {
  "A_evening_desk": ["pendant_dim", "uplight", "desklamp", "credenza", "wallwash", "plantup", "kitstrip_glow", "hallsens"],
  "B_cooking":      ["uplight", "credenza", "kitstrip", "kitceil", "cartlamp", "hallsens"],
  "C_sofa_relax":   ["pendant_dim", "uplight", "readspot", "credenza", "wallwash", "plantup", "hallsens"],
  "D_bright_clean": [k for k in BASE if k not in ("kitstrip_glow", "kitstrip_800", "pendant_dim")],
  "B_cooking_if_strip_is_800lm": ["uplight", "credenza", "kitstrip_800", "kitceil", "cartlamp", "hallsens"],
}
for m, keys in MODES.items(): evaluate([BASE[k] for k in keys], "plan_" + m)
