#!/usr/bin/env python3
"""claim_probe2.py — second measurement pass, correct selectors (.site/.fnap/.footline),
targeting exactly the claims that pass 1 left unadjudicated."""
import json
from playwright.sync_api import sync_playwright

ORIGIN = "https://heathen-vintage-and-supply-demo.up.railway.app"
VIEWS = {"desktop": (1280, 800, False), "mobile": (390, 844, True)}

FOOT_ALIGN = """() => {
  const f = document.querySelector('footer.site'); if (!f) return null;
  const items = [];
  f.querySelectorAll('address > *, .fnap, .footline, p, span, a, b, .btn').forEach(el => {
    const rg = document.createRange();
    // measure rendered text rects of this element's own direct text
    const r = el.getBoundingClientRect();
    if (!el.textContent.trim() || r.height === 0) return;
    rg.selectNodeContents(el);
    let l = Infinity, rr = -Infinity, clipped = false;
    for (const rect of Array.from(rg.getClientRects())) {
      if (rect.width === 0) continue;
      l = Math.min(l, rect.left); rr = Math.max(rr, rect.right);
    }
    if (l === Infinity) return;
    items.push({sel: el.tagName.toLowerCase() + (typeof el.className === 'string' && el.className ? '.' + el.className.trim().split(/\\s+/).join('.') : ''),
                left: +l.toFixed(1), right: +rr.toFixed(1), top: +r.top.toFixed(1),
                clippedHidden: (el.closest('[style*="overflow"]') || []).length ? 'inline-overflow' : (/(hidden|clip)/.test(getComputedStyle(el.closest('.fnap,footer.site') || el).overflowX) ? el.scrollWidth > el.clientWidth + 1 : false),
                txt: el.textContent.trim().slice(0, 36)});
  });
  const ffoot = f.querySelector('.footline'); const ffn = f.querySelector('.fnap');
  return {items: items.slice(0, 14),
          footline_left: ffoot ? +ffoot.getBoundingClientRect().left.toFixed(1) : null,
          fnap_left: ffn ? +ffn.getBoundingClientRect().left.toFixed(1) : null,
          footline_full: ffoot ? ffoot.textContent.trim().slice(-40) : null,
          overflow: ffoot ? {sw: ffoot.scrollWidth, cw: ffoot.clientWidth, parentOverflowX: getComputedStyle(ffoot.parentElement).overflowX} : null};
}"""

NAP_ALIGN = """() => {
  const out = [];
  document.querySelectorAll('.mapcell, .adopt, address').forEach(box => {
    box.querySelectorAll('b').forEach(b => {
      const rb = document.createRange(); rb.selectNodeContents(b);
      const br = Array.from(rb.getClientRects())[0]; if (!br) return;
      const host = b.closest('li,p,div,dt,dd'); 
      const n = host && host.querySelector('span,dd,a,p'); 
      const r = host ? host.getBoundingClientRect() : null;
      out.push({label: b.textContent.trim().slice(0, 14), label_left: +br.left.toFixed(1),
                label_right: +br.right.toFixed(1), host_left: r ? +r.left.toFixed(1) : null,
                label_bottom: +br.bottom.toFixed(1), host: host ? host.tagName.toLowerCase() : null});
    });
  });
  return out.slice(0, 12);
}"""

VISIT_ALIGN = """() => {
  const q = s => { const el = document.querySelector(s); return el ? +el.getBoundingClientRect().left.toFixed(1) : null; };
  const fine = Array.from(document.querySelectorAll('.fine')).map(el => ({left: +el.getBoundingClientRect().left.toFixed(1), txt: el.textContent.trim().slice(0, 30)}));
  const th = document.querySelector('.hours th');
  const mapb = document.querySelector('.nap-list b, address b');
  const tableLeft = th ? +th.getBoundingClientRect().left.toFixed(1) : null;
  const napb = mapb ? +mapb.getBoundingClientRect().left.toFixed(1) : null;
  return {fines: fine, hours_th_left: tableLeft, nap_b_left: napb};
}"""

HERO_LEFT = """() => {
  const wrap = document.querySelector('.hero .wrap'); if (!wrap) return null;
  const h1 = wrap.querySelector('h1'); const meta = wrap.querySelector('.meta');
  const rg = document.createRange(); rg.selectNodeContents(h1);
  const hr = Array.from(rg.getClientRects())[0];
  const mr = meta ? meta.getBoundingClientRect() : null;
  const badge = meta && meta.querySelector('.open');
  return {h1_left: +hr.left.toFixed(1), h1_top: +hr.top.toFixed(1),
          meta_left: mr ? +mr.left.toFixed(1) : null, meta_top: mr ? +mr.top.toFixed(1) : null,
          badge_left: badge ? +badge.getBoundingClientRect().left.toFixed(1) : null};
}"""

GLANCE = """() => {
  const dts = Array.from(document.querySelectorAll('.facts dt, .facts dd, .facts b, .facts span'));
  const rows = new Map();
  document.querySelectorAll('.facts').forEach(f => {
    Array.from(f.children).forEach(ch => {
      const r = ch.getBoundingClientRect();
      rows.set(ch.textContent.trim().slice(0, 18), {left: +r.left.toFixed(1), right: +r.right.toFixed(1), top: +r.top.toFixed(1)});
    });
  });
  const why = Array.from(document.querySelectorAll('.why .card')).map(c => {
    const h4 = c.querySelector('h4'), h3 = c.querySelector('h3'), a = c.querySelector('a.btn, a.line');
    return {h4_top: h4 ? +h4.getBoundingClientRect().top.toFixed(1) : null,
            h3_top: h3 ? +h3.getBoundingClientRect().top.toFixed(1) : null,
            link_left: a ? +a.getBoundingClientRect().left.toFixed(1) : null,
            link_top: a ? +a.getBoundingClientRect().top.toFixed(1) : null};
  });
  const racks = Array.from(document.querySelectorAll('.facts')).map(f => Array.from(f.children).map(ch => ({l: +ch.getBoundingClientRect().left.toFixed(1), t: +ch.getBoundingClientRect().top.toFixed(1)})));
  return {facts_boxes: dts.length ? document.querySelectorAll('.facts').length : 0, why, racks};
}"""

BOXCHECK = """() => {
  const out = {};
  const tw = document.querySelector('.twine');
  if (tw) { const cs = getComputedStyle(tw);
    out.twine = {top: cs.borderTopWidth + ' ' + cs.borderTopColor, left: cs.borderLeftWidth + ' ' + cs.borderLeftColor,
                 bottom: cs.borderBottomWidth + ' ' + cs.borderBottomColor, right: cs.borderRightWidth + ' ' + cs.borderRightColor}; }
  document.querySelectorAll('.panel, .card').forEach(el => {
    const cs = getComputedStyle(el);
    if (cs.borderRadius !== '0px' && cs.borderRadius !== '2px' && cs.borderRadius !== '4px') out['RAGGED:' + el.className] = cs.borderRadius;
  });
  const li = document.querySelectorAll('.panel .facts li, ul.facts li');
  const over = [];
  li.forEach(l => { const p = l.querySelector('span,p,.tx'); if (!p) return;
    const lr = l.getBoundingClientRect(), pr = p.getBoundingClientRect();
    if (pr.right > lr.right + 0.6 || l.scrollWidth > l.clientWidth + 1) over.push({txt: p.textContent.trim().slice(0, 30), pr_right: +pr.right.toFixed(1), lr_right: +lr.right.toFixed(1), sw: l.scrollWidth, cw: l.clientWidth}); });
  out.facts_li_overflow = over;
  const em = document.querySelector('.thanks a[href^="mailto"]');
  if (em) { const r = em.getBoundingClientRect(); const panel = em.closest('.panel,.thanks,section'); const pr = panel ? panel.getBoundingClientRect() : null;
    out.thanks_email = {right: +r.right.toFixed(1), vw: document.documentElement.clientWidth, panel_right: pr ? +pr.right.toFixed(1) : null, txt: em.textContent.trim()}; }
  return out;
}"""

def main():
    out = {}
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True, channel="chrome")
        for vp, (w, h, mob) in VIEWS.items():
            for pth in ["/", "/visit", "/contact", "/western-military", "/chainstitch-studio", "/vintage-denim", "/thanks"]:
                ctx = b.new_context(viewport={"width": w, "height": h}, is_mobile=mob, device_scale_factor=1)
                pg = ctx.new_page()
                pg.goto(ORIGIN + pth, wait_until="load", timeout=60000)
                pg.wait_for_timeout(800)
                key = f"{pth}@{vp}"
                e = {"foot": pg.evaluate(FOOT_ALIGN), "nap": pg.evaluate(NAP_ALIGN), "box": pg.evaluate(BOXCHECK)}
                if pth == "/": e["hero"], e["glance"] = pg.evaluate(HERO_LEFT), pg.evaluate(GLANCE)
                if pth == "/visit": e["visit_align"] = pg.evaluate(VISIT_ALIGN)
                out[key] = e
                ctx.close()
        b.close()
    print(json.dumps(out, indent=0))

if __name__ == "__main__":
    main()
