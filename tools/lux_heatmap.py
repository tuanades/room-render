import json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lux_out"))
from PIL import Image, ImageDraw, ImageFont
S = 90; PADX = 40; TOP = 120; PANEL_W = int(3.73 * S); PANEL_H = int(5.60 * S); GAP = 60
BANDS = [(0, 50, "#84b9f3", "under 50 lx: too dark to walk safely"), (50, 100, "#519ced", "50–100: walkway / mood"),
         (100, 200, "#257de0", "100–200: general"), (200, 300, "#1b64be", "200–300: reading"), (300, 1e9, "#0f4a96", "300+: task (desk, cooking)")]
PANELS = [("lux_v2_as_saved.json", "Gemini v2 lights, as saved"), ("lux_plan_A_evening_desk.json", "Plan, mode A: evening at desk"),
          ("lux_plan_D_bright_clean.json", "Plan, mode D: everything on")]
FURN = [(0.04, 3.40, 0.99, 5.36, "sofa"), (1.21, 3.97, 1.96, 4.72, "table"), (2.38, 4.15, 2.98, 5.35, "desk"), (3.08, 4.47, 3.63, 5.03, "chair"),
        (3.35, 2.38, 3.71, 3.78, "credenza"), (0, 1.57, 1.23, 2.18, "closet"), (0, 0, 1.0, 0.55, "hob+sink"), (1.02, 0.02, 1.46, 0.50, "fridge"),
        (0.66, 1.13, 1.56, 1.49, "cart"), (0, 0.85, 0.64, 1.49, "washer"), (2.42, 0.48, 3.73, 2.10, "bath"), (3.03, 0, 3.73, 0.40, "PS")]
try:
    F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15); FB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 17)
    FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22); FS = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
except OSError:
    F = FB = FT = FS = ImageFont.load_default()
W = PADX * 2 + PANEL_W * 3 + GAP * 2; H = TOP + PANEL_H + 190
img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
d.text((PADX, 20), "Floor light level, evening (lux on the floor, 10 cm grid)", fill="#1f1f1f", font=FT)
d.text((PADX, 52), "Hatched = under 50 lx. Measured on the v2 model with shadows from walls, furniture and closed curtains, plus an inter-reflection estimate; ±30 %.", fill="#555555", font=F)
d.text((PADX, 74), "Balcony at the top, entrance at the bottom. Furniture outlines in grey (light under them is not blocked in this map).", fill="#555555", font=F)
def band(e):
    for lo, hi, c, _ in BANDS:
        if lo <= e < hi: return c, lo == 0
for k, (fn, title) in enumerate(PANELS):
    ox = PADX + k * (PANEL_W + GAP); oy = TOP
    g = json.load(open(fn))["grid"]
    def px(x, y): return ox + x * S, oy + (5.60 - y) * S
    d.text((ox, oy - 28), title, fill="#1f1f1f", font=FB)
    for x, y, e in g:
        x0, y1 = px(x - 0.05, y - 0.05); x1, y0 = px(x + 0.05, y + 0.05)
        if e <= 0.5: continue
        c, hatch = band(e)
        d.rectangle([x0, y0, x1 - 1, y1 - 1], fill=c)
        if hatch:
            d.line([x0, y1 - 1, x1 - 1, y0], fill="#1f1f1f", width=1)
    for x0, y0, x1, y1, n in FURN:
        a, b = px(x0, y1); c2, e2 = px(x1, y0)
        d.rectangle([a, b, c2, e2], outline="#6b6b6b", width=2)
        d.text((a + 3, b + 2), n, fill="#1f1f1f", font=FS)
    a, b = px(0, 5.60); c2, e2 = px(3.73, 0)
    d.rectangle([a, b, c2, e2], outline="#1f1f1f", width=3)
    d.line([px(0, 2.18), px(3.73, 2.18)], fill="#1f1f1f", width=2)
    d.text((ox, oy + PANEL_H + 8), "balcony ↑   entrance ↓", fill="#555555", font=FS)
ly = TOP + PANEL_H + 40
for i, (lo, hi, c, lab) in enumerate(BANDS):
    x = PADX + (i % 3) * 420; y = ly + (i // 3) * 30
    d.rounded_rectangle([x, y, x + 22, y + 22], radius=4, fill=c)
    if lo == 0: d.line([x, y + 22, x + 22, y], fill="#1f1f1f", width=1)
    d.text((x + 30, y + 2), lab, fill="#1f1f1f", font=F)
d.text((PADX, ly + 75), "v2 as saved: kitchen, hall and genkan have no lights on (0 lx); the desk gets 965 lx, about 2× the 300–500 target.", fill="#1f1f1f", font=F)
d.text((PADX, ly + 97), "Plan mode A: desk on target, pendant at ~30 %, kitchen strip on a 40 % glow; hall gets a motion night light.", fill="#1f1f1f", font=F)
img.save("lux_heatmaps.png"); print(img.size)
