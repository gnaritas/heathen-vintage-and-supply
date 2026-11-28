#!/usr/bin/env python3
"""vision_battery.py — OpenRouter gemini-2.5-flash defect-hunt over the render-sweep shots.
Fallback for saturated vision_analyze router (visual-verify.md jalisgo recipe, proven 11-13+).
Threaded (4 workers), machine-verdict final line: VERDICT: CLEAN|MAP-BLANK|DEFECTS.
Writes shots/vision-results.json."""
import os, json, base64, re, sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(HERE, "shots")

# key from ~/.hermes/.env
KEY = None
for line in open(os.path.expanduser("~/.hermes/.env")):
    if line.strip().startswith("OPENROUTER_API_KEY="):
        KEY = line.strip().split("=", 1)[1].strip().strip('"').strip("'")
        break
assert KEY, "OPENROUTER_API_KEY not found in ~/.hermes/.env"

PAGES = [
    ("index", "desktop", 1280), ("what-we-carry", "desktop", 1280), ("vintage-denim", "desktop", 1280),
    ("western-military", "desktop", 1280), ("chainstitch-studio", "desktop", 1280), ("visit", "desktop", 1280),
    ("contact", "desktop", 1280), ("privacy", "desktop", 1280), ("notfound", "desktop", 1280),
    ("thanks", "desktop", 1280),
    ("index", "mobile", 390), ("what-we-carry", "mobile", 390), ("vintage-denim", "mobile", 390),
    ("western-military", "mobile", 390), ("chainstitch-studio", "mobile", 390), ("visit", "mobile", 390),
    ("contact", "mobile", 390), ("privacy", "mobile", 390), ("notfound", "mobile", 390), ("thanks", "mobile", 390),
]

Q = ("This is a full-page {vp} ({w}px wide) screenshot of a business website (vintage shop; deep-indigo + "
     "cream palette; intentional motifs: dashed gold 'stitch' divider lines, denim-stripe hero hem band, "
     "chain-loop logo glyph). List every real visual/layout defect: misaligned columns or cards, text "
     "overflowing or clipped, overlapping elements, uneven spacing/glued blocks, broken or missing graphics, "
     "garbled characters, broken nav/buttons/footer, stray emoji in headings, text unreadable against its "
     "background. Do NOT flag: blank or flat tiles inside the embedded Google Maps box (headless capture "
     "artifact); page background visible below the footer when the page is shorter than the viewport; "
     "dashed-border end-dash asymmetry; ordinary responsive line-wrapping; 1-2px nits. Answer with numbered "
     "defect lines (section + what is wrong) or 'none', then a final line exactly: VERDICT: CLEAN|MAP-BLANK|DEFECTS "
     "(use MAP-BLANK only if the sole anomaly is the map area being blank).")

def call(item, attempt=1):
    name, vp, w = item
    png = os.path.join(SHOTS, f"{name}_{vp}.png")
    b64 = base64.b64encode(open(png, "rb").read()).decode()
    body = {
        "model": "google/gemini-2.5-flash",
        "messages": [{"role": "user", "content": [
            {"type": "text", "text": Q.format(vp=vp, w=w)},
            {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64}"}},
        ]}],
        "max_tokens": 900, "temperature": 0.1,
    }
    req = urllib.request.Request(
        "https://openrouter.ai/api/v1/chat/completions",
        data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json",
                 "HTTP-Referer": "https://heathen-vintage-and-supply-demo.up.railway.app",
                 "X-Title": "render-sweep battery"})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            j = json.load(r)
        txt = j["choices"][0]["message"]["content"].strip()
        m = re.search(r"VERDICT:\s*(CLEAN|MAP-BLANK|DEFECTS)", txt)
        verdict = m.group(1) if m else "UNPARSED"
        return {"page": name, "vp": vp, "verdict": verdict, "notes": txt}
    except Exception as e:
        if attempt < 3:
            import time; time.sleep(3 * attempt)
            return call(item, attempt + 1)
        return {"page": name, "vp": vp, "verdict": "ERROR", "notes": str(e)[:300]}

def main():
    with ThreadPoolExecutor(max_workers=4) as ex:
        results = list(ex.map(call, PAGES))
    out = os.path.join(SHOTS, "vision-results.json")
    json.dump(results, open(out, "w"), indent=1)
    tally = {}
    for r in results:
        tally[r["verdict"]] = tally.get(r["verdict"], 0) + 1
        if r["verdict"] not in ("CLEAN",):
            print(f'--- {r["page"]}_{r["vp"]}: {r["verdict"]}')
            print(r["notes"][:700])
    print("TALLY", tally, "total", len(results))
    bad = [r for r in results if r["verdict"] not in ("CLEAN", "MAP-BLANK")]
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
