#!/usr/bin/env python3
"""claim_probe5.py — feature-card internal alignment + contact form note/button x."""
import json
from playwright.sync_api import sync_playwright

ORIGIN = "https://heathen-vintage-and-supply-demo.up.railway.app"

IDX_JS = """() => {
  const cards = Array.from(document.querySelectorAll('a.feature'));
  const out = cards.map(c => {
    const kids = Array.from(c.querySelectorAll(':scope > *')).map(el => {
      const r = el.getBoundingClientRect();
      return {tag: el.tagName.toLowerCase(), cls: String(el.className).slice(0, 20), t: +r.top.toFixed(1), b: +r.bottom.toFixed(1), txt: el.textContent.trim().slice(0, 22)};
    });
    return {card_b: +c.getBoundingClientRect().bottom.toFixed(1), kids};
  });
  return {cards, has01: /\\b01\\b/.test(document.body.textContent)};
}"""

CONTACT_JS = """() => {
  const form = document.querySelector('form'); if (!form) return null;
  const rows = Array.from(form.querySelectorAll(':scope > *')).map(el => { const r = el.getBoundingClientRect(); return {tag: el.tagName.toLowerCase(), cls: String(el.className).slice(0, 16), l: +r.left.toFixed(1), rgt: +r.right.toFixed(1), t: +r.top.toFixed(1), w: +r.width.toFixed(1)}; });
  const sect = form.closest('section') || form.parentElement;
  const after = Array.from(sect.querySelectorAll('p, .fine, small')).map(el => { const r = el.getBoundingClientRect(); return {txt: el.textContent.trim().slice(0, 44), l: +r.left.toFixed(1), t: +r.top.toFixed(1)}; });
  return {rows, after};
}"""

out = {}
with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True, channel="chrome")
    for vp, (w, h, mob) in {"desktop": (1280, 800, False), "mobile": (390, 844, True)}.items():
        for pth, js in [("/", IDX_JS), ("/contact", CONTACT_JS)]:
            ctx = b.new_context(viewport={"width": w, "height": h}, is_mobile=mob, device_scale_factor=1)
            pg = ctx.new_page()
            pg.goto(ORIGIN + pth, wait_until="load", timeout=60000)
            pg.wait_for_timeout(700)
            out[f"{pth}@{vp}"] = pg.evaluate(js)
            ctx.close()
    b.close()
print(json.dumps(out, indent=0))
