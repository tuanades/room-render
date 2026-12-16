# Finding reference pictures on Pinterest without logging in

Tested 2026-12-16 from a server with no Pinterest account. Pinterest's own search page and pin pages
are JavaScript shells without a login, so don't scrape them. Use these instead.

## 1. Find pins: use web search, not Pinterest search
Search with Google (Gemini's built-in search) and limit it to pins:

```
site:pinterest.com/pin mid century studio apartment walnut
site:pinterest.com/pin japanese 1K apartment small desk setup warm light
site:pinterest.com/pin washi paper pendant living room
site:pinterest.com/pin rust mustard corduroy sofa
site:pinterest.com/ideas mid century walnut        (topic pages, good for more keywords)
```

Collect the pin URLs (`https://www.pinterest.com/pin/<id>/`, sometimes `.../pin/<slug>--<id>/`) and
any board URLs (`https://www.pinterest.com/<user>/<board>/`) that look on-style.

## 2. Get images and details: the public embed-widget endpoints
These are the endpoints Pinterest's official embed buttons call. No login, plain JSON:

| What | URL |
|---|---|
| Up to 10 pins by ID | `https://widgets.pinterest.com/v3/pidgets/pins/info/?pin_ids=ID1,ID2` |
| A public board (latest 50 pins) | `https://widgets.pinterest.com/v3/pidgets/boards/<user>/<board>/pins/` |

Each pin gives `images` (`236x`, `564x` URLs on `i.pinimg.com`), `description`, `dominant_color`,
`link` (the original source page, often a blog or shop with sizes and prices) and its `board`.
For bigger images swap the size folder in the URL: `/564x/` → `/736x/` or `/originals/`
(originals don't exist for every pin; fall back to 736x).
The oEmbed endpoint (`/oembed.json`) returned 403 in testing, so don't rely on it.

## 3. The helper script
```
python pin_refs.py board <user>/<board> [--max 50] [--size 736x|originals]
python pin_refs.py pins <pin URL or ID> ...
```
Saves the images to `refs/` and appends `refs/refs.csv` (id, description, dominant colour, source link,
image URL). In Colab: `!cd /content/room && python pin_refs.py board user/board`, then look at the images.

## 4. Using them for this room
- Read DESIGN_BRIEF.md first and keep only pins that fit it: walnut, matte black metal, rust, mustard,
  cream, washi lamps, warm low light. Skip chrome wire racks, white plastic, ornate patterns.
- `dominant_color` is handy for checking a palette; the source `link` often has real sizes. Compare
  sizes with the room (main room 3.73 × 3.42 m).
- Turn a reference into the model (materials, a shelf design, curtain colour), not into a copy.

## Rules
- `refs/` is git-ignored. Never commit Pinterest images to this public repo: they belong to their
  owners. Commit links (the CSV) at most.
- Personal reference only. Go slowly (the script pauses between requests), no bulk crawling.
- Don't pretend to be a search-engine bot, rotate IPs, solve captchas or use someone's login to get
  more. If an endpoint stops working, fall back to opening pins in a normal browser.
