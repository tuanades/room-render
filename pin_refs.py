"""Collect Pinterest reference images without logging in, via Pinterest's public embed-widget
endpoints (the same ones its official embed buttons use).

  python pin_refs.py board yms6464/living-room-inspo          # up to 50 pins of a public board
  python pin_refs.py pins 496873771405222707 https://www.pinterest.com/pin/1234/
  python pin_refs.py board user/board --size originals --max 20

Saves images to refs/ (git-ignored: they are other people's photos, so never commit them to this
public repo) and writes refs/refs.csv: id, description, dominant colour, source link, image URL.
Be polite: one request at a time with a pause; personal reference only.
"""
import csv, json, os, re, sys, time, urllib.request

API = "https://widgets.pinterest.com/v3/pidgets"
UA = {"User-Agent": "Mozilla/5.0 (room-render reference collector)"}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "refs")

def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return r.read()

def pin_id(s):
    m = re.search(r"(\d{6,})/?$", s.strip().rstrip("/") + "/") or re.search(r"/pin/(?:[^/]*--)?(\d{6,})", s)
    return m.group(1) if m else None

def image_url(p, size):
    imgs = p.get("images") or {}
    if not imgs: return None
    url = imgs.get("564x", list(imgs.values())[-1])["url"]
    return re.sub(r"/\d+x/", f"/{size}/", url) if size else url

def main(argv):
    if len(argv) < 2 or argv[0] not in ("board", "pins"): print(__doc__); return
    size = argv[argv.index("--size") + 1] if "--size" in argv else "736x"     # 236x 564x 736x originals
    mx = int(argv[argv.index("--max") + 1]) if "--max" in argv else 50
    args = [a for i, a in enumerate(argv[1:], 1) if not a.startswith("--") and argv[i - 1] not in ("--size", "--max")]
    if argv[0] == "board":
        board = args[0].split("pinterest.")[-1].split("/", 1)[-1].strip("/") if "pinterest." in args[0] else args[0].strip("/")
        pins = json.loads(get(f"{API}/boards/{board}/pins/"))["data"]["pins"]
    else:
        ids = [i for i in map(pin_id, args) if i]
        pins = []
        for k in range(0, len(ids), 10):
            pins += json.loads(get(f"{API}/pins/info/?pin_ids={','.join(ids[k:k + 10])}"))["data"]
            time.sleep(1)
    os.makedirs(OUT, exist_ok=True)
    rows = []
    for p in pins[:mx]:
        url = image_url(p, size)
        if not url: continue
        fn = os.path.join(OUT, f"{p['id']}{os.path.splitext(url)[1]}")
        try:
            if not os.path.exists(fn): open(fn, "wb").write(get(url)); time.sleep(0.5)
        except Exception:                      # some pins have no 'originals'; fall back to 736x
            url = image_url(p, "736x"); open(fn, "wb").write(get(url))
        rows.append([p["id"], (p.get("description") or "").strip()[:200], p.get("dominant_color", ""),
                     p.get("link") or "", url])
    with open(os.path.join(OUT, "refs.csv"), "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(rows)
    print(f"saved {len(rows)} images to {OUT}")

if __name__ == "__main__":
    main(sys.argv[1:])
