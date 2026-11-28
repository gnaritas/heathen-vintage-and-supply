#!/usr/bin/env python3
"""claim_probe3.py — last measurement pass on the residual claims, real class names."""
import json
from playwright.sync_api import sync_playwright

ORIGIN = "https://heathen-vintage-and-supply-demo.up.railway.app"
VIEWS = {"desktop": (1280, 800, False), "mobile": (390, 844, True)}

VISIT = """() => {
  const L = s => { const el = document.querySelector(s); return el ? +el.getBoundingClientRect().left.toFixed(1) : null; };
  const out = {mapcell_left: L('.mapcell'), nap_b_left: L('.nap-list b'), mapnote_left: L('.mapnote'),
               hours_th_left: L('.hours th'), hours_td_left: L('.hours td'), hours_note_left: null};
  document.querySelectorAll('.hours ~ *, .sec > *').forEach(el => {
    if (el.textContent.trim().startsWith('Hours as published')) out.hours_note_left = +el.getBoundingClientRect().left.toFixed(1);
  });
  document.querySelectorAll('.mapcell *').forEach(el => {
    if (el.textContent.trim().startsWith('New stock posts')) out.stock_note_left = +el.getBoundingClientRect().left.toFixed(1);
  });
  const th = document.querySelector('.hours th'); const tds = document.querySelectorAll('.hours tr:first-child td');
  out.hours_edges = Array.from(tds).map(td => { const r = td.getBoundingClientRect(); return [ +r.left.toFixed(1), +r.right.toFixed(1), td.textContent.trim().slice(0, 14), getComputedStyle(td).textAlign ]; });
  const thw = document.querySelector('.hours tr:first-child th');
  if (thw) { const r = thw.getBoundingClientRect(); out.hours_head_col = [ +r.left.toFixed(1), +r.right.toFixed(1) ]; }
  return out;
}"""

STITCH = """() => {
  const card = document.querySelector('.note-card'); if (!card) return null;
  const cs = getComputedStyle(card);
  return {top: cs.borderTopWidth + ' ' + cs.borderTopColor, left: cs.borderLeftWidth + ' ' + cs.borderLeftColor,
          bottom: cs.borderBottomWidth + ' ' + cs.borderBottomColor, right: cs.borderRightWidth + ' ' + cs.borderRightColor,
          radius: cs.borderRadius, border_style: cs.borderTopStyle};
}"""

RADII = """() => {
  const bad = [];
  document.querySelectorAll('.card, .panel, .facts-card, .feature-grid > *, .dish, .mapcell, .note-card').forEach(el => {
    const r = getComputedStyle(el).borderRadius;
    if (r && r !== '0px' && new Set(r.split('/').map(s=>s.trim())).size > 1) bad.push({cls: String(el.className).slice(0, 30), radius: r});
  });
  return bad;
}"""

INDEX = """() => {
  const out = {};
  // glance card
  const fc = document.querySelector('.facts-card');
  if (fc) {
    const pairs = [];
    for (let i = 0; i < fc.children.length - 1; i += 2) {
      const a = fc.children[i].getBoundingClientRect(), b = fc.children[i+1].getBoundingClientRect();
      pairs.push({label: fc.children[i].textContent.trim().slice(0, 14), dt_right: +a.right.toFixed(1), dd_left: +b.left.toFixed(1), gap: +(b.left - a.right).toFixed(1), row_top: +a.top.toFixed(1)});
    }
    const btn = fc.querySelector('.btn');
    out.glance = {pairs, dt_left: +fc.children[0].getBoundingClientRect().left.toFixed(1),
                  btn_left: btn ? +btn.getBoundingClientRect().left.toFixed(1) : null,
                  card_left: +fc.getBoundingClientRect().left.toFixed(1), card_pad_left: getComputedStyle(fc).paddingLeft,
                  cols: getComputedStyle(fc).gridTemplateColumns};
  }
  // feature cards (three corners)
  const fg = document.querySelector('.feature-grid');
  if (fg) {
    out.why = Array.from(fg.children).map(c => {
      const h4 = c.querySelector('h4'), h3 = c.querySelector('h3'), a = c.querySelector('a');
      const cr = c.getBoundingClientRect();
      return {card_top: +cr.top.toFixed(1), card_left: +cr.left.toFixed(1),
              h4_top: h4 ? +h4.getBoundingClientRect().top.toFixed(1) : null,
              h3_top: h3 ? +h3.getBoundingClientRect().top.toFixed(1) : null,
              a_top: a ? +a.getBoundingClientRect().top.toFixed(1) : null,
              a_left: a ? +a.getBoundingClientRect().left.toFixed(1) : null,
              a_txt: a ? a.textContent.trim().slice(0, 18) : null};
    });
  }
  // racks divider alignment between columns
  const facts = Array.from(document.querySelectorAll('.sec .facts, .wrap .facts')).filter(f => !f.closest('.facts-card'));
  out.racks = facts.map(f => { const r = f.getBoundingClientRect(); const lis = Array.from(f.querySelectorAll('li')).map(li => { const lr = li.getBoundingClientRect(); return {l: +lr.left.toFixed(1), r: +lr.right.toFixed(1), b: +lr.bottom.toFixed(1)}; }); return {box_l: +r.left.toFixed(1), box_r: +r.right.toFixed(1), lis}; });
  // hero meta
  const meta = document.querySelector('.hero .meta'); const h1 = document.querySelector('.hero h1');
  if (meta && h1) {
    const badge = meta.querySelector('.open'); const rg = document.createRange();
    rg.selectNodeContents(meta); const rects = Array.from(rg.getClientRects()).filter(r => r.width > 0);
    out.hero = {h1_left: +h1.getBoundingClientRect().left.toFixed(1), badge_left: badge ? +badge.getBoundingClientRect().left.toFixed(1) : null,
                meta_text_left: rects.length ? +Math.min(...rects.map(r => r.left)).toFixed(1) : null,
                lede_left: (() => { const l = document.querySelector('.hero .lead'); return l ? +l.getBoundingClientRect().left.toFixed(1) : null; })()};
  }
  return out;
}"""

THANKS = """() => {
  const a = document.querySelector('a[href^="mailto"]'); if (!a) return null;
  const r = a.getBoundingClientRect(); const host = a.closest('p,div'); const hr = host ? host.getBoundingClientRect() : null;
  return {right: +r.right.toFixed(1), vw: document.documentElement.clientWidth, host_right: hr ? +hr.right.toFixed(1) : null};
}"""

def main():
    out = {}
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True, channel="chrome")
        for vp, (w, h, mob) in VIEWS.items():
            for pth in ["/", "/visit", "/chainstitch-studio", "/vintage-denim", "/thanks", "/notfound"]:
                ctx = b.new_context(viewport={"width": w, "height": h}, is_mobile=mob, device_scale_factor=1)
                pg = ctx.new_page()
                pg.goto(ORIGIN + pth, wait_until="load", timeout=60000)
                pg.wait_for_timeout(800)
                e = {"radii_ragged": pg.evaluate(RADII)}
                if pth == "/": e["index"] = pg.evaluate(INDEX)
                if pth == "/visit": e["visit"] = pg.evaluate(VISIT)
                if pth == "/chainstitch-studio": e["stitch"] = pg.evaluate(STITCH)
                if pth == "/thanks":
                    try: e["thanks"] = pg.evaluate(THANKS)
                    except Exception as ex: e["thanks"] = "ERR " + str(ex)[:120]
                out[f"{pth}@{vp}"] = e
                ctx.close()
        b.close()
    print(json.dumps(out, indent=0))

if __name__ == "__main__":
    main()
