# Plan v3: layout check, lighting, sleeping, storage and the 2.5-year list

> Builds on Gemini's v2 (layout and palette kept, rendering problems fixed). Read with [DESIGN_BRIEF.md](DESIGN_BRIEF.md).
> Brief: start fresh on furniture (nothing has to be kept), stay 2.5 years, mid-century style, rental rules.
> Light levels below were computed on the v2 model (`tools/lux_estimate.py`): ray-cast shadows from walls,
> furniture and closed curtains, plus an inter-reflection estimate. Treat them as ±30 %.

![Floor light maps: v2 vs plan](lux_heatmaps.png)

## 1. What's wrong with the v2 layout (measured)
| Problem | Measured | Rule of thumb | Fix |
|---|---|---|---|
| Sofa to coffee table | 22 cm | 35–45 cm | Round table 60 cm Ø, centred 45 cm off the sofa front |
| Way to the desk chair | blocked: monstera leaves 16 cm | ≥ 60 cm walkway | Move the big plant to the balcony corner behind the chair |
| Chair zone (desk edge to wall) | 75 cm | 75 cm minimum, 90–120 comfortable | Keep, but nothing else in that strip |
| Ficus | pokes through the wall, overlaps the sofa end, sits in the left closet door's swing | closet doors sweep about 60 cm into the room | Drop it; one big plant is enough in 12.8 m² |
| Under-aircon uplight | also in the closet door swing | | Move to the floor in front of the high-window wall, middle |
| Balcony door | desk covers the right pane, floor lamp covers 33 cm of the left; usable opening about 73 cm | | Credenza 120 instead of 140, desk 25 cm further from the balcony; floor lamp beside the sofa head, not in front of the glass |
| Sofa bed 195 × 95 | opens to about 1.4 m deep, so the table moves every night | | Daybed instead (section 3) |
| Lights | not on the dimmer rig; desk 965 lx (2× target); kitchen, hall and genkan 0 lx | desk 300–500 | Lamps below, wired to the `SunTime_Controls` dimmers |

## 2. Lighting
### 2.1 Layers and types (research summary)
| Layer | Job | Types | This room |
|---|---|---|---|
| Ambient | fills the room so you can move around | ceiling light, pendant, floor uplighter (torchiere), wall washer | washi pendant on a cord dimmer, wood-tier floor lamp bouncing off the ceiling, a low uplight on the high-window wall |
| Task | light where your hands and eyes work | arm desk lamp, reading spot, kitchen under-cabinet / 流し元灯, clip lamp | desk arm lamp, reading spot on the floor lamp, the existing strip above the kitchen window, a clip/bar lamp on the work cart |
| Accent | makes it feel good; draws the eye | table lamps, LED strips, plant uplights, picture lights | globe/washi table lamp on the credenza, plant uplight, shelf strip |
| Safety / night | find your way without switching the room on | motion-sensor foot lights, sensor bulbs | hall and genkan sensor lights, closet sensor bar |

- **How much:** planning heuristics put ambient at roughly 100–200 lm per m² ([Architonic](https://www.architonic.com/fr/s/how-to-calculate-the-right-lighting-for-each-room/20214526), [Lumens](https://the-edit.lumens.com/the-guides/the-fundamentals-of-light-layering)); the main room is 12.8 m², so about 1,300–2,600 lm of ambient. Japanese ceiling lights are rated by room size so that one central fitting gives about 75–150 lx on the floor ([Hitachi](https://kadenfan.hitachi.co.jp/lighting/contents/ceiling_qa/N-02.html)); for this 7.9-jo room that is the 8-jo class, around 4,000 lm. One 1,520 lm bulb in a paper pendant gives roughly half of that, which is why the plan layers lamps instead of relying on the pendant.
- **Ratios:** task areas 2–3× their surroundings, never more than about 10× anything else in view. Accent about 3× the ambient level at its target ([Lumens](https://the-edit.lumens.com/the-guides/the-fundamentals-of-light-layering)).
- **Colour:** 2200–2700 K for evening lamps, 3000 K for kitchen tasks. Colour rendering CRI (Ra) 90+ makes wood, rust and skin look right; flicker is a separate spec, check it ([Philips](https://usa.lighting.philips.com/consumer/led-lights/quality-of-light-led-lighting)).
- **Screen work:** avoid a bright screen against a dark background ([BenQ](https://www.benq.com/en-au/knowledge-center/knowledge/best-home-office-lighting-for-computer-work.html)). The desk faces into the room, so what you see behind the monitor is the high-window wall about 2.4 m away: light that wall (low uplight), rather than putting a bias strip on the monitor's back.
- **Dimming:** a cord dimmer (コード中間調光器) needs a bulb marked dimmable (調光器対応). Non-dimmable LED bulbs flicker or fail on one.
- **Kitchen strip:** a light above the window in front of you puts no head shadow on the counter, which is the best position. If it's an old fluorescent fitting, replacing the fitting needs an electrician; Panasonic recommends replacing the whole fitting rather than just the tube ([Panasonic](https://www2.panasonic.biz/jp/terasu/product/hayawaza/kitchen-light/)). Plug-in LED kitchen bars exist that need no wiring ([Yazawa via kakaku](https://search.kakaku.com/KLL10N0/)).

### 2.2 The lamps
| # | Lamp | Where | Bulb / output | Colour |
|---|---|---|---|---|
| 1 | Washi pendant, 60–70 cm | ceiling centre, over the coffee table | E26 dimmable, 1,520 lm, on a cord dimmer | 2700 K |
| 2 | Floor lamp with uplight shade + reading spot | beside the daybed head, not in front of the glass | shade 1,100 lm (E26), spot 300 lm (E17) | 2700 K |
| 3 | Desk arm lamp | desk, head about 50 cm above the top | 400 lm, wide shade | 2700–3000 K |
| 4 | Table lamp (globe or washi) | credenza, door end | 450 lm | 2400–2700 K |
| 5 | Warm LED strip behind the daybed bolsters, washing the wall up (the daybed fills the floor there) | high-window wall, along the daybed | 300 lm | 2700 K |
| 6 | Plant uplight | balcony corner behind the chair | 200 lm | 2700 K |
| 7 | Kitchen strip (existing) above the window | as is | aim for ~1,200 lm; see 2.4 | 3000 K |
| 8 | Kitchen ceiling (flat's own) | hall ceiling | ~800 lm | as fitted |
| 9 | Clip or rechargeable bar lamp | over the work cart | ~120 lm | 3000 K |
| 10 | Sensor bulb in the genkan fitting + motion foot light in the hall | | 400 lm / 60 lm | warm |
| 11 | Motion-sensor rechargeable bar | inside the closet, under the 天袋 board (magnetic or clipped, no adhesive on wallpaper) | 150 lm | 3000 K |

Switching: the dorm-style setup stays. One remote, smart plugs per group (workstation lamps 3+4+5+6, floor lamp 2, kitchen cart 9). Pendant and kitchen ceiling stay on wall switches; the pendant's cord dimmer sets its level.

### 2.3 Modes and measured levels (lux)
| Zone | Target | A evening at desk | B cooking | C sofa / relax | D everything |
|---|---|---|---|---|---|
| Desk | 300–500 | **451** | 22 | 38 | 470 |
| Daybed reading | 200–300 | 88 | 64 | **339** | 372 |
| Coffee table | 75–150 | 91 | 64 | 90 | 132 |
| Walkway door → room | 50–100 | 55 | 31 | 53 | 87 |
| Wall seen behind the monitor | 40–150 | 70 | 53 | 69 | 96 |
| Hob | 300–500 | 116 (glow) | **353** | off | 370 |
| Sink / prep | 300–500 | 113 (glow) | **364** | off | 383 |
| Work cart | 200–400 | 43 | **437** | off | 455 |
| Genkan | 50–100 | sensor | 56 | sensor | 70 |

Modes: A = pendant ~30 %, floor lamp shade, desk lamp, table lamp, wall uplight, plant uplight, kitchen strip at 40 % glow. B = floor lamp, table lamp, kitchen strip full, kitchen ceiling, cart lamp. C = pendant ~30 %, floor lamp shade + reading spot, table lamp, uplights. D = everything.

### 2.4 Dark spots that remain, and what to do
- **Kitchen strip output decides cooking light.** At ~1,200 lm the hob and sink get about 355–365 lx; if the existing strip is an older ~800 lm unit they drop to about 260–270 lx. Check its label (型番) at move-in. If it's dim: ask the management company about an LED fitting, or add a plug-in LED bar or a magnetic rechargeable bar on the steel backsplash beside the hob.
- **Closet front and the corner by the door** stay around 40–50 lx in evening modes. Fine for mood; the closet sensor bar covers looking for clothes.
- **Hall and genkan** are dark in A and C by design; the sensor lights handle walking through.
- **Under the high window** is the dimmest wall in v2; the low uplight (lamp 5) fixes it and is also the monitor background.

## 3. Sleeping: daybed, futon or sofa bed
| | Daybed (single slatted frame + mattress) | Futon on a slatted base | Sofa bed |
|---|---|---|---|
| Daily effort | none | fold and air every morning | convert twice a day, move the table |
| Mould risk on a ground floor | low (air under the slats) | medium; high if it stays on the floor | low |
| Comfort | best (real mattress) | firm; fine for some, not side sleepers | usually worst of the three |
| Footprint | 97 × 196 cm all the time | 100 × 200 at night, folds into the closet | 95 deep by day, ~140 at night |
| Resale after 2.5 years | frame easy, mattress not | cheap to replace | bulky |

Research: futons left on the floor trap moisture and grow mould; keeping bedding off the floor and airing it is what prevents it ([Village House](https://www.villagehouse.jp/blog/en/japanese-apartment-life/futon-vs-western-beds-which-is-best/), [GaijinPot](https://blog.gaijinpot.com/moisture-mold-japan-winters/)).

**Recommendation: a daybed.** A single slatted (すのこ) frame about 35–40 cm high along the high-window wall, head at the balcony end, with a 15–20 cm mattress, a fitted rust or oatmeal cover, and two long bolster cushions against the wall so it works as a sofa by day. It removes the nightly conversion and the table shuffle, keeps the mattress off a damp ground-floor slab, and leaves storage space underneath (flat boxes on casters). Put a moisture pad (除湿シート) under the mattress, and air or stand the mattress up once a week. If you prefer a futon: a folding slatted base plus a tri-fold mattress (三つ折り), folded into the closet during the day.

## 4. Storage and side surfaces
- **Credenza 120 × 35–40, about 60–75 high** (desk wall, door end): books, records, printer, the table lamp on top. Low furniture is the earthquake-safe choice in a small room.
- **Bedside side table with a shelf**, about 35–40 wide, 50 high: phone, book, glasses; the floor lamp stands next to it.
- **If you want a real bookshelf:** a narrow one, 60 wide, up to about 120 high, away from the bed and the door path, on gel pads with a ceiling tension pole if it's taller. Furniture falling or toppling caused about 46 % of indoor injuries in the 1995 Kobe earthquake ([Hiroshima Pref.](https://www.pref.hiroshima.lg.jp/soshiki/108/kagu-tentoubousi.html)); tension poles and gel mats work without holes ([chintai.net](https://www.chintai.net/news/166861/)).
- **Closet (123 × 53):** hanging pole for jackets and shirts; 2–3 drawer cases (up to 44–50 cm deep) under the short clothes; suitcases on the 天袋 or under the daybed.
- **Kitchen:** the work cart (110 × 40 × 85) along the closet's back wall; a slim gap rack (隙間ラック) only if the fridge leaves a gap.

## 5. Things to own for 2.5 years
Japanese "first apartment" checklists cover the basics; buy priority items first and the rest as needs show up ([Iris Ohyama](https://www.irisohyama.co.jp/plusoneday/electronics/367), [Nojima](https://www.nojima.co.jp/support/koneta/67137/), [at home 防災](https://www.athome.co.jp/contents/disasterprevention/preparegoods/listforsingle/)).

**Before or on day one**
| Item | Spec that fits this flat |
|---|---|
| Fridge | 2-door, **150–170 L** with a big freezer (≥ 45 L) for bulk meat; **≤ 52 cm wide** (the slot between the sink end and the genkan is about 56 cm, but the kitchen is only plan-scaled: measure it first); hinge on the right so the door opens towards the genkan side and you reach in from the kitchen; heat-resistant top (耐熱トップ) if the microwave sits on it |
| Washer | 5–6 kg, body ≤ 55 cm wide to sit on the 64 × 64 pan; check the tap clears the lid (tap at about 1.05 m) |
| Microwave | single-function flatbed, 17–18 L |
| Bedding | daybed frame + mattress (or futon set), pillow, sheets ×2, winter duvet |
| Curtains | balcony door: two panels about 100 W × 210 drop (measure), blackout grade 2 + lace; high window: blind or café curtain |
| Lighting | bulbs from section 2.2; cord dimmer for the pendant; smart plugs + remote |
| Cleaning and bath | stick vacuum or floor wiper, bath mat, mould spray, rubbish bins for the ward's sorting |
| Power and internet | surge-protected strips; find how the free internet arrives (LAN jack or Wi-Fi) before buying a router |

**First month**
| Item | Why |
|---|---|
| Dehumidifier, hybrid type (compressor + desiccant) | ground floor, frosted south door shaded by a building; also dries laundry indoors. The most useful appliance here |
| Circulator | moves aircon air, dries laundry, stops cold corners and mould |
| Thermo-hygrometer | keep humidity 40–60 % |
| Indoor drying rack or tension-pole hanger | the balcony gets little sun |
| Heated throw or electric under-blanket | cheap winter comfort; no kerosene heaters allowed |
| Kitchen basics | 2 pans, knife, cutting board, dish rack, storage tubs for bulk meat |
| Emergency kit | 3 days: water (about 9 L), food, headlamp, radio, 20,000 mAh power bank, whistle, first aid, cash |
| Anti-tip gear | gel pads / tension pole for anything over about 1 m |

**Later, if wanted:** humidifier for dry winters (only while the dehumidifier is off), a better desk chair, plants, the tiles board, a printer.

**Moving out after 2.5 years:** standard sizes and known brands resell easily on second-hand marketplaces; keep the fridge and washer manuals and boxes if there's space.

## 6. Layout v3 (for the next model pass)
- Daybed 97 × 196 against the high-window wall (x 0–0.97), head at the balcony end; a C-shaped side table slides over the daybed head (its base goes under the frame, so it doesn't block the balcony door).
- Round coffee table Ø 50 under the pendant, 45 cm off the daybed front; Ø 60 would leave only about 30 cm to the desk, which is the walkway to the balcony.
- Desk 120 × 60 as v2 but 25 cm further from the balcony; chair between desk and wall; big plant in the balcony corner behind the chair.
- Credenza 120 on the desk wall from the door corner; table lamp on it.
- Rug 160 × 230 as v2. Curtains wall to wall as v2. No ficus.
- Lights as section 2.2, each on its `SunTime_Controls` dimmer.

## Built (2026-12-16)
`build_v3.py` applies this layout and the lamps to Gemini's `room_v2.blend` and saves `room_v3.blend`; `render_v3.py` renders the four modes (Cycles; add `gpu` on Colab). Renders: [renders_v3/](renders_v3/).

| Mode | Render |
|---|---|
| A evening at desk | ![](renders_v3/A_evening_from_door.png) ![](renders_v3/A_evening_daybed_to_desk.png) |
| B cooking | ![](renders_v3/B_cooking_kitchen.png) |
| C relax | ![](renders_v3/C_relax_from_balcony_corner.png) |
| D noon, everything on | ![](renders_v3/D_noon_everything_on_from_door.png) |

## Sources
- [Architonic: how to calculate the right lighting](https://www.architonic.com/fr/s/how-to-calculate-the-right-lighting-for-each-room/20214526)
- [Lumens: the fundamentals of light layering](https://the-edit.lumens.com/the-guides/the-fundamentals-of-light-layering)
- [Hitachi: ceiling light room-size rating (75–150 lx)](https://kadenfan.hitachi.co.jp/lighting/contents/ceiling_qa/N-02.html)
- [Panasonic: residential lighting plan (JIS Z9125)](https://www2.panasonic.biz/jp/lighting/plam/manual/plan/home/)
- [Panasonic: kitchen lights need an electrician](https://www2.panasonic.biz/jp/terasu/product/hayawaza/kitchen-light/)
- [Plug-in kitchen light listing](https://search.kakaku.com/KLL10N0/)
- [Philips: quality of light, CRI](https://usa.lighting.philips.com/consumer/led-lights/quality-of-light-led-lighting)
- [BenQ: home office lighting for computer work](https://www.benq.com/en-au/knowledge-center/knowledge/best-home-office-lighting-for-computer-work.html)
- [Homes & Gardens: living room clearances](https://www.homesandgardens.com/interior-design/living-rooms/a-guide-to-living-room-clearances-measurements-and-spacing)
- [Homestyler: walkway widths](https://www.homestyler.com/article/ideas/walkway-width-guide-sofa-coffee-table-bed-and-door-clearances)
- [Village House: futon vs Western beds](https://www.villagehouse.jp/blog/en/japanese-apartment-life/futon-vs-western-beds-which-is-best/)
- [GaijinPot: moisture and mould in Japanese winters](https://blog.gaijinpot.com/moisture-mold-japan-winters/)
- [Hiroshima Prefecture: furniture anti-tip measures](https://www.pref.hiroshima.lg.jp/soshiki/108/kagu-tentoubousi.html)
- [chintai.net: earthquake measures in rentals](https://www.chintai.net/news/166861/)
- [Iris Ohyama: appliance list for living alone](https://www.irisohyama.co.jp/plusoneday/electronics/367)
- [Nojima: appliances for living alone](https://www.nojima.co.jp/support/koneta/67137/)
- [at home: emergency goods for living alone](https://www.athome.co.jp/contents/disasterprevention/preparegoods/listforsingle/)
