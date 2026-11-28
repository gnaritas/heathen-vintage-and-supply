#!/usr/bin/env python3
"""claim_probe6.py — feature-card .fnum / svg.mark / .more rects; glance row gap math."""
import json
from playwright.sync_api import sync_playwright

ORIGIN = "https://heathen-vintage-and-supply-demo.up.railway.app"

JS = """() => {
  const cards = Array.from(document.querySelectorAll('a.feature'));
  const out = cards.map(c => {
    const g = s => { const el = c.querySelector(s); if (!el) return null; const r = el.getBoundingClientRect(); return {l: +r.left.toFixed(1), rgt: +r.right.toFixed(1), t: +r.top.toFixed(1), b: +r.bottom.toFixed(1)}; };
    return {card: g(':scope'), mark: g('svg.mark'), num: g('.fnum'), h3: g('h3'), p: g('p'), more: g('.more')};
  });
  const more_css = (() => { const el = document.querySelector('.feature .more'); if (!el) return null; const cs = getComputedStyle(el); return {mt: cs.marginTop, pos: cs.position, align: cs.textAlign}; })();
  const glance = Array.from(document.querySelectorAll('.facts-card .facts li')).map(li => { const r = li.getBoundingClientRect(); return {t: +r.top.toFixed(1), b: +r.bottom.toFixed(1)}; });
  const nap = [];
  document.querySelectorAll('.nap-list li').forEach(li => {
    const b = li.querySelector('b'); if (!b) return;
    const rb = document.createRange(); rb.selectNodeContents(b);
    const br = Array.from(rb.getClientRects())[0]; if (!br) return;
    const rg = document.createRange(); rg.selectNodeContents(li);
    const rects = Array.from(rg.getClientRects()).filter(r => r.width > 0 && r.left > br.right - 1);
    let vb = null;
    for (const r of rects) { if (Math.abs(r.top - br.top) < 8) vb = vb === null ? r.bottom : Math.max(vb, r.bottom); }
    nap.push({label: b.textContent.trim().slice(0, 12), label_bottom: +br.bottom.toFixed(1), value_first_bottom: vb === null ? null: +vb.toFixed(1)});
  });
  return {cards: out, more_css, glance, nap};
}"""

out = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True, channel="chrome")
    for vp, (w, h, mob) in {"desktop": (1280, 800, False), "mobile": (390, 844, True)}.items():
        ctx = b.new_context(viewport={"width": w, "height": h}, is_mobile=mob, device_scale_factor=1)
        pg = ctx.new_page()
        pg.goto(ORIGIN + "/", wait_until="load", timeout=60000)
        pg.wait_for_timeout(700)
        out[vp] = pg.evaluate(JS)
        ctx.close()
    b.close()

for vp, d in out.items():
    print('=== ', vp)
    for c in d['cards']:
        print(' card:', json.dumps(c['card']), 'mark:', json.dumps(c['mark']), 'num:', json.dumps(c['num']), 'more:', json.dumps(c['more']))
    print(' more_css:', json.dumps(d['more_css']))
    gl = d['glance']
    gaps = [round(gl[i+1]['t'] - gl[i]['b'], 1) for i in range(len(gl) - 1)]
    print(' glance box gaps (bottom->next top):', gaps, 'heights:', [round(x['b'] - x['t'], 1) for x in gl])
