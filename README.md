# Room render: 1K flat, Blender 5.2

**Read [DESIGN_BRIEF.md](DESIGN_BRIEF.md) first** for the style, layout rules, furniture and lighting knowledge, then **[PLAN_v3.md](PLAN_v3.md)**: the measured layout problems in v2, the lighting plan with light levels per mode, daybed vs futon, storage, and what to own for 2.5 years.

A small Japanese 1K flat (main room 3.73 × 3.42 m, ceiling 2.50 m) with furniture, lamps, a sun/time rig and nearby buildings for shading. Open [colab_render.ipynb in Colab](https://colab.research.google.com/github/tuanades/room-render/blob/main/colab_render.ipynb), set Runtime → T4 GPU, and Run all.

## Files
| File | What |
|---|---|
| `room.blend` | The scene (Blender 5.2). Cycles cheap settings are saved in it; Eevee also works |
| `render_checks.py` | Sets the time of day and renders the check views: `blender -b room.blend --python render_checks.py -- plan day sun15 night site cycles gpu` |
| `colab_render.ipynb` | Colab: installs Blender 5.2.6, downloads the sky HDRI, renders on the GPU, shows and zips the images |
| `room_v3.blend`, `build_v3.py`, `render_v3.py`, `renders_v3/` | Plan v3 in 3D: daybed layout and the planned lamps on dimmers, built from Gemini's v2 (`blender -b room_v2.blend --python build_v3.py`), rendered per lighting mode (`blender -b room_v3.blend --python render_v3.py -- gpu`) |
| `tools/lux_estimate.py`, `tools/lux_heatmap.py` | Light levels per zone and floor heatmaps for the scene's lights and the planned lamps (run on the v2 file: `blender -b room_v2.blend --python tools/lux_estimate.py`) |
| `PINTEREST.md`, `pin_refs.py` | How to find and download Pinterest reference pictures without logging in (tested), and a helper that saves them to the git-ignored `refs/` |
| `hdri/` | Filled by the notebook (Poly Haven `kloofendal_48d_partly_cloudy_puresky_2k.exr`, CC0) |

## Scene layout
- Frame: x across the room (0 = wall with the high window, 3.73 = desk wall), +y towards the balcony, z up from the main room floor. Kitchen, hall and bath are at y 0–2.18, main room at y 2.18–5.60.
- Collections: `Flat_Shell`, `Flat_Openings`, `Flat_Fixtures` (the flat itself), `Flat_Furniture` (placeholder tall shelf and low table), the furniture collections (sofa bed, desk setup, floor lamp, kitchen…), `Kitchen_Appliances`, `Lighting`, `Cameras`, `Surroundings` (20 neighbouring blocks with real heights; the names end in their height).
- Cameras: `Cam_from_door`, `Cam_from_sofa_to_desk`, `Cam_from_balcony_corner`, `Cam_kitchen`, `Cam_plan_top` (ortho), `Cam_aerial`.

## Lighting rig
- `SunTime_Controls` (custom properties): `Hour`, `Month`, `Day`, dimmers `Ceiling_Light`, `Desk_And_Accent_Lights`, `Desk_Lamp`, `Kitchen_Light`, `Kitchen_Ceiling`, `Entrance_Light` (0–1), `Exposure` (added to the automatic one), `_day_exposure` (+1.5) and `_night_exposure` (+0.6), `North_Offset_deg`.
- The sun's direction and strength come from drivers via the `Calc_*` empties. Headless Blender does not refresh that driver chain, so `render_checks.py`'s `set_time()` computes it and writes it in; use that function (or the same maths) when changing the hour from a script.
- Each lamp's light has `["lm"]` (lumens) and `["dimmer"]`; energy = lm × 0.0014641 × dimmer.
- The balcony faces south (`North_Offset_deg` = 174.4; the rig itself treats +X as north, hence the extra 90° inside the driver). A building about 1 m south of the balcony blocks direct sun in December, so daytime views show soft sky light only. To test another orientation, change `North_Offset_deg`.

## Materials
Procedural wood (floor planks, trim, walnut furniture) and concrete; frosted wire glass that passes 80 % of shadow rays; lamp glow surfaces show to the camera only, so in Cycles the real light objects do the lighting.

## Ideas to try
- Restyle furniture to mid-century: walnut, matte black metal, rust / mustard / cream, warm low light, washi paper lamps. Avoid chrome wire racks, white plastic and ornate patterns.
- Curtains for the balcony door (about 2.1 × 2.1 m opening), a bigger rug, plants.
