#!/usr/bin/env python3
"""claim_adjudicate.py — rect/computed-style measurement of every vision defect claim class,
both viewports, live demo. Claims only survive if a number backs them."""
import json
from playwright.sync_api import sync_playwright

ORIGIN = "https://heathen-vintage-and-supply-demo.up.railway.app"
PAGES = ["/", "/what-we-carry", "/vintage-denim", "/western-military", "/chainstitch-studio",
         "/visit", "/contact", "/privacy", "/notfound", "/thanks"]
VIEWS = {"desktop": (1280, 800, False), "mobile": (390, 844, True)}

OVERFLOW_PROBE = """() => {
  const vw = document.documentElement.clientWidth;
  const out = {vw, offenders: [], clipped: [], worst: 0};
  const ign = el => el.closest('.deco,.wm,header.deco,svg') || el.matches('.skip,html,body');
  document.querySelectorAll('*').forEach(el => {
    if (ign(el)) return;
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) return;
    if (r.right > vw + 0.6 || r.left < -0.6) {
      out.offenders.push({sel: el.tagName.toLowerCase() + (el.id ? '#'+el.id : '') + (el.className && typeof el.className === 'string' ? '.'+el.className.trim().split(/\\s+/).join('.') : ''),
        left: +r.left.toFixed(1), right: +r.right.toFixed(1), pos: getComputedStyle(el).position,
        txt: (el.textContent || '').trim().slice(0, 40)});
      out.worst = Math.max(out.worst, Math.max(r.right - vw, -r.left - 0));
    }
    const cs = getComputedStyle(el);
    if (/(hidden|clip)/.test(cs.overflowX) && el.scrollWidth > el.clientWidth + 1 && el.textContent.trim().length) {
      out.clipped.push({sel: el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.'+el.className.trim().split(/\\s+/).join('.') : ''),
        sw: el.scrollWidth, cw: el.clientWidth, txt: el.textContent.trim().slice(0, 40)});
    }
  });
  out.offenders = out.offenders.slice(0, 8);
  out.clipped = out.clipped.slice(0, 6);
  return out;
}"""

TEXT_RIGHT_PROBE = """() => {
  // deepest text nodes' rendered right edge (words are flush-right by design in .foot)
  const vw = document.documentElement.clientWidth;
  let maxr = 0, samples = [];
  document.querySelectorAll('.foot p, .foot a, .foot span, .foot address').forEach(el => {
    const rg = document.createRange();
    for (const n of el.childNodes) {
      if (n.nodeType === 3 && n.textContent.trim()) {
        rg.selectNodeContents(n);
        for (const r of Array.from(rg.getClientRects())) {
          if (r.width > 0) { maxr = Math.max(maxr, r.right);
            samples.push({txt: n.textContent.trim().slice(-30), right: +r.right.toFixed(1)}); }
        }
      }
    }
  });
  samples = samples.filter(s => s.right > vw - 6).slice(-6);
  return {vw, maxTextRight: +maxr.toFixed(1), near_right: samples};
}"""

NAP_PROBE = """() => {
  const out = [];
  document.querySelectorAll('.nap-list p, address a, .fnap a').forEach(el => {
    const b = el.querySelector('b'); if (!b) return;
    const rb = document.createRange(); rb.selectNodeContents(b);
    const br = Array.from(rb.getClientRects())[0]; if (!br) return;
    const val = b.nextSibling;
    if (val && val.nodeType === 3 && val.textContent.trim()) {
      const rv = document.createRange(); rv.selectNodeContents(val);
      const vr = Array.from(rv.getClientRects())[0]; if (!vr) return;
      out.push({label: b.textContent.trim().slice(0, 12), label_bottom: +br.bottom.toFixed(1), value_bottom: +vr.bottom.toFixed(1), delta: +(vr.bottom - br.bottom).toFixed(1), label_left: +br.left.toFixed(1), value_left: +vr.left.toFixed(1)});
    }
  });
  return out;
}"""

BRAND_PROBE = """() => {
  const brand = document.querySelector('.brand'); if (!brand) return null;
  const svg = brand.querySelector('svg'); const span = brand.querySelector('span');
  if (!svg || !span) return null;
  const sr = svg.getBoundingClientRect();
  const rg = document.createRange(); rg.selectNodeContents(span);
  const tr = Array.from(rg.getClientRects())[0];
  return {svg_cy: +((sr.top + sr.bottom) / 2).toFixed(1), text_cy: +((tr.top + tr.bottom) / 2).toFixed(1),
          delta: +(((sr.top + sr.bottom) - (tr.top + tr.bottom)) / 2).toFixed(1),
          svg_top: +sr.top.toFixed(1), text_top: +tr.top.toFixed(1)};
}"""

NAV_GAP_PROBE = """() => {
  const links = Array.from(document.querySelectorAll('header nav > a'));
  const rects = links.map(a => a.getBoundingClientRect());
  const gaps = [];
  for (let i = 1; i < rects.length; i++) {
    const cyd = Math.abs((rects[i].top + rects[i].bottom) / 2 - (rects[i-1].top + rects[i-1].bottom) / 2);
    gaps.push({pair: links[i-1].textContent.trim().slice(0, 14) + ' -> ' + links[i].textContent.trim().slice(0, 14),
               gap: +(rects[i].left - rects[i-1].right).toFixed(1), cy_delta: +cyd.toFixed(1),
               row: rects[i].top > rects[i-1].bottom ? 'wrapped' : 'same'});
  }
  return gaps;
}"""

HERO_PROBE = """() => {
  const wrap = document.querySelector('.hero .wrap'); if (!wrap) return null;
  const h1 = wrap.querySelector('h1'); const meta = wrap.querySelector('.meta');
  const rg = document.createRange();
  rg.selectNodeContents(h1); const hr = Array.from(rg.getClientRects())[0];
  const out = {h1_left: hr ? +hr.left.toFixed(1) : null};
  if (meta) {
    const badge = meta.querySelector('.open');
    out.meta_badge_left = +badge.getBoundingClientRect().left.toFixed(1);
    rg.selectNodeContents(meta.lastChild.nodeType === 3 ? meta.lastChild : meta);
    const mr = Array.from(rg.getClientRects())[0];
    if (mr) out.meta_text_left = +mr.left.toFixed(1);
    out.meta_top = +meta.getBoundingClientRect().top.toFixed(1);
  }
  out.wrap_left = +wrap.getBoundingClientRect().left.toFixed(1);
  return out;
}"""

FORM_PROBE = """() => {
  const form = document.querySelector('form.adopt'); if (!form) return null;
  const g = el => { const r = el.getBoundingClientRect(); return {x: +r.left.toFixed(1), y: +r.top.toFixed(1), w: +r.width.toFixed(1)}; };
  return {h2: g(form.parentElement.querySelector('h2')), button: g(form.querySelector('button')), note: g(form.querySelector('.note'))};
}"""

FOOT_TEXT_PROBE = """() => {
  const fn = document.querySelector('.fnote'); if (!fn) return null;
  const rg = document.createRange(); rg.selectNodeContents(fn);
  const rects = Array.from(rg.getClientRects());
  const last = rects[rects.length - 1];
  return {present: fn.textContent.includes('Bellingham, Washington.'), lines: rects.length,
          last_right: last ? +last.right.toFixed(1) : null, last_text: last ? (fn.textContent.match(/.{0,30}$/) || [''])[0] : '',
          sw: fn.scrollWidth, cw: fn.clientWidth};
}"""

def main():
    results = {}
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True, channel="chrome")
        for vp, (w, h, mob) in VIEWS.items():
            for pth in PAGES:
                ctx = b.new_context(viewport={"width": w, "height": h}, is_mobile=mob, device_scale_factor=1)
                pg = ctx.new_page()
                pg.goto(ORIGIN + pth, wait_until="load", timeout=60000)
                pg.wait_for_timeout(900)
                key = f"{pth}@{vp}"
                entry = {
                    "overflow": pg.evaluate(OVERFLOW_PROBE),
                    "brand": pg.evaluate(BRAND_PROBE) if "brand" else None,
                    "foot_text": pg.evaluate(FOOT_TEXT_PROBE),
                    "text_right": pg.evaluate(TEXT_RIGHT_PROBE),
                }
                if pth in ("/visit", "/contact"):
                    entry["nap"] = pg.evaluate(NAP_PROBE)
                if pth == "/":
                    entry["nav_gaps"] = pg.evaluate(NAV_GAP_PROBE)
                    entry["hero"] = pg.evaluate(HERO_PROBE)
                if pth == "/contact":
                    entry["form"] = pg.evaluate(FORM_PROBE)
                results[key] = entry
                ctx.close()
        b.close()
    print(json.dumps(results, indent=0))

if __name__ == "__main__":
    main()
