#!/usr/bin/env python3
"""claim_probe4.py — final adjudication pass, exact classes."""
import json
from playwright.sync_api import sync_playwright

ORIGIN = "https://heathen-vintage-and-supply-demo.up.railway.app"
VIEWS = {"desktop": (1280, 800, False), "mobile": (390, 844, True)}

INDEX = """() => {
  const out = {};
  const h1 = document.querySelector('.hero h1');
  const hm = document.querySelector('.hero-meta');
  const rg = document.createRange();
  rg.selectNodeContents(h1); const hr = Array.from(rg.getClientRects())[0];
  const r2 = hm ? hm.getBoundingClientRect() : null;
  out.hero_meta = {h1_left: +hr.left.toFixed(1), hm_left: r2 ? +r2.left.toFixed(1) : null,
                   hm_text_left: (() => { if (!hm) return null; const r = document.createRange(); r.selectNodeContents(hm); const rc = Array.from(r.getClientRects()).filter(x=>x.width>0); return rc.length ? +Math.min(...rc.map(x=>x.left)).toFixed(1) : null; })()};
  const feats = Array.from(document.querySelectorAll('a.feature'));
  out.features = feats.map(f => {
    const cs = getComputedStyle(f, '::before');
    const svg = f.querySelector('svg'), h3 = f.querySelector('h3'), ln = f.querySelector('span a, .btn, a.line, p a');
    const sr = svg ? svg.getBoundingClientRect() : null; const h3r = h3 ? h3.getBoundingClientRect() : null;
    const lnr = ln ? ln.getBoundingClientRect() : null;
    return {before_content: cs.content, before_pos: cs.position, before_top: cs.top,
            svg_top: sr ? +sr.top.toFixed(1) : null, h3_top: h3r ? +h3r.top.toFixed(1) : null,
            link_top: lnr ? +lnr.top.toFixed(1) : null, link_txt: ln ? ln.textContent.trim().slice(0, 20) : null};
  });
  const fc = document.querySelector('.facts-card .facts');
  if (fc) out.glance_rows = Array.from(fc.children).map(li => {
    const b = li.querySelector('b'); const br = b.getBoundingClientRect(); const lr = li.getBoundingClientRect();
    return {label: b.textContent.trim().slice(0, 12), b_left: +br.left.toFixed(1), b_right: +br.right.toFixed(1),
            val_left: b.nextSibling && b.nextSibling.nodeType === 3 ? null : null, li_left: +lr.left.toFixed(1), li_top: +lr.top.toFixed(1)};
  });
  const grids = Array.from(document.querySelectorAll('.dish-grid'));
  out.dish_columns = grids.map(g => {
    const lis = Array.from(g.querySelectorAll('.dish')).map(li => { const r = li.getBoundingClientRect(); return {t: +r.top.toFixed(1), b: +r.bottom.toFixed(1), l: +r.left.toFixed(1)}; });
    return lis;
  });
  const nav = document.querySelector('header nav'); const links = Array.from(document.querySelectorAll('header nav a'));
  const rows = [];
  links.forEach(a => { const r = a.getBoundingClientRect(); rows.push({txt: a.textContent.trim().slice(0, 16), t: +r.top.toFixed(1), cy: +((r.top + r.bottom) / 2).toFixed(1), l: +r.left.toFixed(1)}); });
  out.nav_rows = rows;
  const bands = Array.from(document.querySelectorAll('.quote-band, section'));
  return out;
}"""

NAP2 = """() => {
  const out = [];
  document.querySelectorAll('.nap-list li, address.fnap li, .fnap li').forEach(li => {
    const b = li.querySelector('b'); if (!b) return;
    const rb = document.createRange(); rb.selectNodeContents(b);
    const br = Array.from(rb.getClientRects())[0]; if (!br) return;
    const rg = document.createRange(); rg.selectNodeContents(li);
    const rects = Array.from(rg.getClientRects()).filter(r => r.width > 0);
    const val = rects.filter(r => r.left > br.right - 1);
    out.push({label: b.textContent.trim().slice(0, 12), b_left: +br.left.toFixed(1), b_bottom: +br.bottom.toFixed(1),
              val_first_left: val.length ? +Math.min(...val.map(r => r.left)).toFixed(1) : null,
              val_first_bottom: val.length ? +Math.max(...val.filter(r => Math.abs(r.top - br.top) < 6).map(r => r.bottom)) .toFixed?.(1) ?? null : null});
  });
  return out;
}"""

def main():
    out = {}
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True, channel="chrome")
        for vp, (w, h, mob) in VIEWS.items():
            for pth in ["/", "/visit"]:
                ctx = b.new_context(viewport={"width": w, "height": h}, is_mobile=mob, device_scale_factor=1)
                pg = ctx.new_page()
                pg.goto(ORIGIN + pth, wait_until="load", timeout=60000)
                pg.wait_for_timeout(800)
                e = {}
                if pth == "/": e["index"] = pg.evaluate(INDEX)
                else: e["nap"] = pg.evaluate(NAP2)
                out[f"{pth}@{vp}"] = e
                ctx.close()
        b.close()
    print(json.dumps(out, indent=0))

if __name__ == "__main__":
    main()
