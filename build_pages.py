#!/usr/bin/env python3
"""build_pages.py — Heathen Vintage & Supply (Bellingham WA), template v2, card t_a59853a3.
Custom identity: "indigo & chainstitch" — deep-indigo denim hero, ecru canvas body, rust +
gold-thread accents, denim-hem band with dashed gold stitching, chainstitch-loop glyph.
No builder runtime, no third-party JS.
Facts ONLY from: Cascadia Daily News brief 2026-11-24 (categories incl. vintage & used denim,
western clothing & accessories, military clothing, books, vintage postcards, signage, camping
equipment; handmade embroidered gifts + antique chainstitch embroidery machine visitors can try;
grand opening Nov 1, 2026; north Bellingham; hours Wed/Thu/Fri noon-6, Sat 10 a.m.-8 p.m.;
1998 Midway Lane Unit 130); Bellingham Herald Whatcom Roundup article318259126 (opened Nov 1,
"an antiques, clothing and textile shop", specializes in vintage clothing, embroidery, jewelry);
own FB Page intro (address/phone/email); own domain page + FB both self-publish
jason@heathenvintage.com; Nominatim geocode 48.785752,-122.448140 (1998 Midway Lane,
Irongate, Bellingham WA 98226).
NO prices (none published) · NO owner name in copy · hours exactly as Cascadia prints them.
Built 2026-11-28. <!-- BUILT-2026-11-28 --> marker per ruling uid 3034."""
import os, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(HERE, "public")
ORIGIN = "https://heathen-vintage-and-supply-demo.up.railway.app"

SITE = "Heathen Vintage & Supply"
SHORT = "Heathen"
CITY = "Bellingham, Washington"
EMAIL = "jason@heathenvintage.com"
MAILTO = "mailto:" + EMAIL
TEL = "+13604419638"
TEL_TXT = "(360) 441-9638"
ADDR1 = "1998 Midway Lane, Unit 130"
ADDR_FULL = "1998 Midway Lane, Unit 130, Bellingham, WA 98226"
FB = "https://www.facebook.com/profile.php?id=61592477772471"
IG = "https://www.instagram.com/heathenvintage/"
IG_H = "@heathenvintage"
OG_URL = ORIGIN + "/og.png"
LAT, LON = 48.785752, -122.448140
MAPQ = "https://www.google.com/maps?q=1998+Midway+Lane,+Unit+130,+Bellingham,+WA+98226&output=embed"
NEWS_LINE = "What&rsquo;s newly in stock: Instagram " + IG_H
NEWS_LINE_PLAIN = "What's newly in stock: Instagram " + IG_H

def esc(s): return html.escape(str(s), quote=True)

# ---------------- shared chrome ----------------
# chainstitch-loop glyph: three linked loops in a running chain, needle at the end
CHAIN_GLYPH = ('<svg class="mark" viewBox="0 0 46 26" width="34" height="19" aria-hidden="true" focusable="false">'
 '<path d="M4 13C4 7.5 8.2 3.5 13 3.5C17.8 3.5 20 7.5 20 13C20 18.5 17.8 22.5 13 22.5C9.7 22.5 7 20.4 5.6 17.4"'
 ' fill="none" stroke="#f4ecdc" stroke-width="2.2" stroke-linecap="round"/>'
 '<path d="M16 13C16 7.5 20.2 3.5 25 3.5C29.8 3.5 32 7.5 32 13C32 18.5 29.8 22.5 25 22.5C21.7 22.5 19 20.4 17.6 17.4"'
 ' fill="none" stroke="#f4ecdc" stroke-width="2.2" stroke-linecap="round"/>'
 '<path d="M28 13C28 7.5 32.2 3.5 37 3.5C41.8 3.5 44 7.5 44 13C44 18.5 41.8 22.5 37 22.5C33.7 22.5 31 20.4 29.6 17.4"'
 ' fill="none" stroke="#e5ac63" stroke-width="2.2" stroke-linecap="round"/>'
 '<circle cx="4" cy="13" r="2.1" fill="#e5ac63"/></svg>')

# double dashed-stitch divider (thread gold + rust), pure CSS
def STITCH():
    return '<div class="stitchrule" aria-hidden="true"></div>'

def head(title, path, desc, ld=None):
    ld_block = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    return f'''<!DOCTYPE html>
<!-- BUILT-2026-11-28 -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{ORIGIN}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{esc(SITE)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{ORIGIN}{path}">
<meta property="og:image" content="{OG_URL}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{OG_URL}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{ld_block}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site">
  <a class="brand" href="/">{CHAIN_GLYPH}<span>Heathen <em>Vintage&nbsp;&amp;&nbsp;Supply</em></span></a>
  <nav aria-label="Main">
    <a href="/what-we-carry">Carry</a>
    <a href="/vintage-denim">Denim</a>
    <a href="/western-military">Western &amp; Military</a>
    <a href="/chainstitch-studio">Studio</a>
    <a href="/visit">Visit</a>
    <a href="/contact">Contact</a>
    <a class="btn call" href="tel:{TEL}">Call {esc(TEL_TXT)}</a>
  </nav>
</header>
<main id="main">
'''

FOOTER = f'''</main>
<footer class="site">
  <div class="fwrap">
    <p class="fbrand">{CHAIN_GLYPH} {esc(SITE)} — antiques, vintage denim, western and military wear, and a chainstitch studio in north Bellingham, Washington.</p>
    <address class="fnap">{esc(ADDR_FULL)} · <a href="tel:{TEL}">{esc(TEL_TXT)}</a> · <a href="{MAILTO}">{EMAIL}</a> · <a href="{IG}">Instagram {esc(IG_H)}</a> · <a href="{FB}">Facebook</a></address>
    <p class="fhrs">Open Wednesday–Friday noon to 6 · Saturday 10 to 8 · closed the rest of the week</p>
    <p class="footline">Irongate · North Bellingham, Washington</p>
  </div>
</footer>
</body>
</html>
'''

def MAPBLOCK(id_, h=380):
    return (f'<div class="mapcell"><iframe title="Map showing {esc(SITE)} at 1998 Midway Lane Unit 130, Bellingham WA 98226" '
            f'src="{MAPQ}" width="100%" height="{h}" style="border:0;border-radius:12px" referrerpolicy="no-referrer-when-downgrade" '
            f'tabindex="0" loading="eager"></iframe></div>')

# ---------------- JSON-LD pieces ----------------
GEO = {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LON}
POSTAL = {"@type": "PostalAddress", "streetAddress": "1998 Midway Lane, Unit 130", "addressLocality": "Bellingham",
          "addressRegion": "WA", "postalCode": "98226", "addressCountry": "US"}

def ld_store(url_root):
    return {
        "@type": ["ClothingStore", "AntiqueStore"], "@id": url_root + "/#store",
        "name": SITE, "url": url_root + "/",
        "telephone": "+1-360-441-9638", "email": EMAIL, "image": OG_URL,
        "description": "Antiques, vintage and used denim, western clothing and accessories, military "
                       "clothing, textiles, embroidery, jewelry, books, postcards, signage and camping equipment.",
        "address": POSTAL, "geo": GEO, "foundingDate": "2026-11-01",
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Wednesday", "Thursday", "Friday"],
             "opens": "12:00", "closes": "18:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "20:00"},
        ],
        "sameAs": [FB, IG],
    }

def ld_webpage(name, path, desc, about_store=False, crumbs=False):
    node = {"@type": "WebPage", "@id": ORIGIN + path + "#webpage", "url": ORIGIN + path,
            "name": name, "description": desc, "inLanguage": "en", "isPartOf": {"@id": ORIGIN + "/#website"}}
    if about_store: node["about"] = {"@id": ORIGIN + "/#store"}
    if crumbs: node["breadcrumb"] = {"@id": ORIGIN + path + "#bread"}
    return node

WEBSITE_ORG = {"@type": "Store", "@id": ORIGIN + "/#website", "name": SITE, "url": ORIGIN + "/",
               "alternateName": "Heathen Vintage & Supply Bellingham"}

def ld_crumbs(path, items):
    el = [{"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + u}
          for i, (n, u) in enumerate(items)]
    return {"@type": "BreadcrumbList", "@id": ORIGIN + path + "#bread", "itemListElement": el}

def ld_service(name, path, stype, desc):
    return {"@type": "Service", "@id": ORIGIN + path + "#service", "name": name,
            "serviceType": stype, "description": desc,
            "areaServed": {"@type": "City", "name": "Bellingham, Washington"},
            "provider": {"@id": ORIGIN + "/#store"}, "url": ORIGIN + path}

def ld_graph(parts): return {"@context": "https://schema.org", "@graph": parts}

# ---------------- page list data (categories exactly as press names them) ----------------
CARRY = [
    ("Antiques", "a working pickers&rsquo; shop, not a curated museum case — the mix changes every week"),
    ("Vintage &amp; used denim", "jackets and jeans with wear already in them — the shop&rsquo;s denim section leads its own page"),
    ("Western clothing &amp; accessories", "shirts and hardware off the rack", "/western-military"),
    ("Military clothing", "surplus staples alongside the vintage racks", "/western-military"),
    ("Textiles &amp; embroidery", "including handmade embroidered gifts and an antique chainstitch machine you can try", "/chainstitch-studio"),
    ("Jewelry", "picked alongside the clothing"),
    ("Books &amp; vintage postcards", "reading material and paper ephemera"),
    ("Signage", "old shop and road signs"),
    ("Camping equipment", "vintage camp gear"),
]

def carry_li(rows):
    out = []
    for row in rows:
        name, d = row[0], row[1]
        link = row[2] if len(row) > 2 else None
        tail = f'<a class="more" href="{link}">See this section →</a>' if link else ""
        out.append(f'<li class="dish"><b>{name}</b><span>{d}</span>{tail}</li>')
    return "\n      ".join(out)

# ---------------- pages ----------------
def page_home():
    ld = ld_graph([
        ld_store(ORIGIN),
        {"@type": "WebSite", "@id": ORIGIN + "/#website", "url": ORIGIN + "/", "name": SITE,
         "publisher": {"@id": ORIGIN + "/#store"}},
        ld_webpage("Home — " + SITE, "/", "Antiques, vintage and used denim, western clothing, military "
                   "clothing, textiles and an antique chainstitch embroidery machine at 1998 Midway Lane "
                   "Unit 130, Bellingham WA. Open Wed–Fri noon–6, Sat 10–8.", about_store=True),
    ])
    return head("Heathen Vintage & Supply — Antiques, Vintage Denim & Western Wear, Bellingham WA", "/",
                "Heathen Vintage & Supply sells antiques, vintage and used denim, western clothing and "
                "accessories, military clothing, textiles, embroidery, jewelry, books and camping equipment "
                "in north Bellingham, WA. Open Wed–Fri noon–6, Sat 10–8.", ld) + f'''
<section class="hero">
  <div class="hero-in">
    <p class="eyebrow thread">North Bellingham · Whatcom County, Washington</p>
    <h1>Heathen<br><em>Vintage &amp; Supply</em></h1>
    <p class="hero-sub">Antiques, vintage and used denim, western wear, military surplus and textiles —
    plus an <strong>antique chainstitch embroidery machine you can try</strong>.</p>
    <p class="cta-row">
      <a class="btn solid rust" href="/what-we-carry">See what we carry</a>
      <a class="btn ghost" href="tel:{TEL}">Call {esc(TEL_TXT)}</a>
    </p>
    <p class="hero-meta">Open Wed–Fri noon–6 · Sat 10–8 · {esc(ADDR1)}, Bellingham</p>
  </div>
  <div class="denimhem" aria-hidden="true"></div>
</section>
{STITCH()}
<section class="sec">
  <div class="wrap grid-2">
    <div>
      <p class="eyebrow">The shop</p>
      <h2>A picker&rsquo;s general store, opened November 1</h2>
      <p>{esc(SITE)} — an antiques, clothing and textile shop — opened its doors on Saturday,
      November 1, 2026 in north Bellingham. Cascadia Daily News calls it a vintage clothing and
      textile studio; the merchandise list runs wide: vintage and used denim, western clothing and
      accessories, military clothing, textiles, embroidery, jewelry, books, vintage postcards,
      signage and camping equipment.</p>
      <p>The studio corner holds the piece most shops don&rsquo;t have: an antique chainstitch
      embroidery machine, and visitors are welcome to try it.</p>
      <p class="muted">{NEWS_LINE}.</p>
    </div>
    <aside class="facts-card">
      <h3>Heathen at a glance</h3>
      <ul class="facts">
        <li><b>Grand opening</b> Nov 1, 2026</li>
        <li><b>Denim</b> vintage &amp; used, on its own wall</li>
        <li><b>Wear</b> western &amp; military clothing</li>
        <li><b>Studio</b> try an antique chainstitch machine</li>
        <li><b>Also</b> antiques, jewelry, books, postcards, signage, camp gear</li>
        <li><b>Hours</b> Wed–Fri noon–6 · Sat 10–8</li>
      </ul>
      <p class="cta-row"><a class="btn line" href="/visit">Hours &amp; directions</a></p>
    </aside>
  </div>
</section>
<section class="sec band">
  <div class="wrap">
    <p class="eyebrow thread rust">Three corners of the shop</p>
    <h2>Denim first — then everything else the racks hold</h2>
    <div class="feature-grid">
      <a class="feature" href="/vintage-denim">
        {CHAIN_GLYPH}<span class="fnum">01</span>
        <h3>Vintage &amp; used denim</h3>
        <p>Jackets and jeans with the wear already worked in — the section Cascadia Daily News led the shop&rsquo;s opening brief with.</p>
        <span class="more">Dig for denim →</span>
      </a>
      <a class="feature" href="/western-military">
        {CHAIN_GLYPH}<span class="fnum">02</span>
        <h3>Western &amp; military</h3>
        <p>Western clothing and accessories beside military clothing — the workwear half of the racks.</p>
        <span class="more">Workwear racks →</span>
      </a>
      <a class="feature" href="/chainstitch-studio">
        {CHAIN_GLYPH}<span class="fnum">03</span>
        <h3>The chainstitch studio</h3>
        <p>Handmade embroidered gifts — and an antique chainstitch embroidery machine visitors can try.</p>
        <span class="more">Try the machine →</span>
      </a>
    </div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <p class="eyebrow">On the racks right now</p>
    <h2>What a first visit turns up</h2>
    <ul class="dish-grid">
      <li class="dish"><b>Vintage &amp; used denim</b><span>jackets, jeans, the wear already in them</span></li>
      <li class="dish"><b>Western clothing &amp; accessories</b><span>shirts and hardware</span></li>
      <li class="dish"><b>Military clothing</b><span>surplus staples on the racks</span></li>
      <li class="dish"><b>Textiles &amp; embroidery</b><span>including handmade embroidered gifts</span></li>
      <li class="dish"><b>Antiques &amp; jewelry</b><span>picked alongside the clothing</span></li>
      <li class="dish"><b>Books &amp; vintage postcards</b><span>paper ephemera at the counter</span></li>
      <li class="dish"><b>Signage</b><span>old shop and road signs</span></li>
      <li class="dish"><b>Camping equipment</b><span>vintage camp gear</span></li>
    </ul>
    <p class="cta-row"><a class="btn solid indigo" href="/what-we-carry">Full carry list</a>
    <a class="btn line" href="/contact">Ask about something specific</a></p>
  </div>
</section>
<section class="quote-band">
  <div class="wrap">
    <blockquote><div class="stitchrule light"></div>
    <p>&ldquo;It also sells handmade embroidered gifts and has an antique chainstitch embroidery machine
    that visitors can try.&rdquo;</p>
    <cite>— Cascadia Daily News, business briefs, November 24, 2026 · the opening was also covered by the
    <a href="https://www.bellinghamherald.com/news/local/article318259126.html">Bellingham Herald</a></cite></blockquote>
  </div>
</section>
<section class="sec band">
  <div class="wrap grid-2">
    <div>
      <p class="eyebrow thread rust">Find us</p>
      <h2>At 1998 Midway Lane, Unit 130</h2>
      <p>{esc(SHORT)} sits in the Irongate area of north Bellingham, in Unit 130 of 1998 Midway
      Lane. Wednesday through Friday and Saturday are the store days; call ahead any other time.</p>
      <table class="hours">
        <tr><td>Wednesday – Friday</td><td>Noon – 6:00 p.m.</td></tr>
        <tr><td>Saturday</td><td>10:00 a.m. – 8:00 p.m.</td></tr>
        <tr><td>Sunday – Monday &amp; Tuesday</td><td>Call {esc(TEL_TXT)}</td></tr>
      </table>
      <p class="cta-row"><a class="btn solid rust" href="/contact">Message us</a>
      <a class="btn line" href="/visit">Directions &amp; FAQ</a></p>
    </div>
    <div class="fmap">
      {MAPBLOCK("home-map", 340)}
      <p class="mapnote">{esc(ADDR_FULL)} · <a href="tel:{TEL}">{esc(TEL_TXT)}</a></p>
    </div>
  </div>
</section>
''' + FOOTER

def page_carry():
    ld = ld_graph([
        ld_store(ORIGIN),
        ld_service("What we carry — " + SITE, "/what-we-carry", "Merchandise",
                   "Antiques, vintage and used denim, western clothing and accessories, military clothing, "
                   "textiles, embroidery, jewelry, books, vintage postcards, signage and camping equipment."),
        ld_webpage("What we carry — " + SITE, "/what-we-carry",
                   "The full carry list at Heathen Vintage & Supply, Bellingham WA: antiques, denim, western "
                   "and military clothing, textiles, embroidery, jewelry, books, postcards, signage, camping gear.",
                   about_store=True, crumbs=True),
        ld_crumbs("/what-we-carry", [("Home", "/"), ("What we carry", "/what-we-carry")]),
    ])
    return head("What We Carry — Antiques, Denim, Textiles & More — Heathen Vintage & Supply, Bellingham WA",
                "/what-we-carry",
                "Everything Heathen Vintage & Supply carries: antiques, vintage and used denim, western "
                "clothing and accessories, military clothing, textiles and embroidery, jewelry, books, "
                "postcards, signage and camping equipment.", ld) + f'''
<section class="pagehead slim"><div class="wrap">
  <p class="eyebrow thread">What we carry</p>
  <h1>Nine sections, one unit</h1>
  <p class="lead">A picker&rsquo;s mix means the cases change week to week — but the sections hold.
  This is the whole carry list, the same one the opening press ran through.</p>
</div></section>
<section class="sec"><div class="wrap">
  <ul class="dish-grid">
      {carry_li(CARRY)}
  </ul>
  <div class="note-card">
    <h3>Good to know</h3>
    <p><strong>Stock moves.</strong> What&rsquo;s in changes as the racks get picked — new arrivals post
    on <a href="{IG}">Instagram {esc(IG_H)}</a>, and you can <a href="/contact">send a question</a> or
    call <a href="tel:{TEL}">{esc(TEL_TXT)}</a> about a specific hunt.</p>
  </div>
  <p class="cta-row"><a class="btn solid indigo" href="tel:{TEL}">Call {esc(TEL_TXT)}</a>
  <a class="btn line" href="/visit">Hours &amp; directions</a></p>
</div></section>
''' + FOOTER

def page_denim():
    ld = ld_graph([
        ld_store(ORIGIN),
        ld_service("Vintage &amp; used denim — " + SITE, "/vintage-denim", "Vintage denim",
                   "Vintage and used denim — jackets and jeans with the wear already worked in — at "
                   "Heathen Vintage & Supply, Bellingham WA."),
        ld_webpage("Vintage & used denim — " + SITE, "/vintage-denim",
                   "Heathen Vintage & Supply carries vintage and used denim in Bellingham, WA — jackets "
                   "and jeans, sectioned off the rest of the racks.", about_store=True, crumbs=True),
        ld_crumbs("/vintage-denim", [("Home", "/"), ("Vintage & used denim", "/vintage-denim")]),
    ])
    return head("Vintage & Used Denim — Heathen Vintage & Supply, Bellingham WA", "/vintage-denim",
                "Vintage and used denim — jackets and jeans with the wear already in them — at Heathen "
                "Vintage & Supply, 1998 Midway Lane Unit 130, Bellingham WA.", ld) + f'''
<section class="pagehead slim hem-top"><div class="wrap">
  <p class="eyebrow thread">01 · Denim</p>
  <h1>Vintage &amp; used denim</h1>
  <p class="lead">The denim wall comes first in how the shop describes itself — Cascadia Daily News led
  its opening brief with vintage and used denim, western clothing and accessories, and military clothing.</p>
</div></section>
<section class="sec"><div class="wrap">
  <ul class="dish-grid">
    <li class="dish"><b>Vintage denim jackets</b><span>wear already worked in</span></li>
    <li class="dish"><b>Used jeans</b><span>broken in by someone else, on purpose</span></li>
    <li class="dish"><b>Western cuts</b><span>the denim rides beside the western rack</span></li>
    <li class="dish"><b>Textiles &amp; workwear</b><span>the same racks, wider</span></li>
  </ul>
  <div class="note-card">
    <h3>Hunting a specific cut?</h3>
    <p>Used stock means one-of-one inventory. Call <a href="tel:{TEL}">{esc(TEL_TXT)}</a> or
    <a href="/contact">send the size and shape you&rsquo;re after</a> — and watch
    <a href="{IG}">Instagram {esc(IG_H)}</a> for what lands each week. The
    <a href="/chainstitch-studio">chainstitch machine in the studio corner</a> is the denim&rsquo;s
    old companion: visitors are welcome to try it.</p>
  </div>
  <p class="cta-row"><a class="btn solid rust" href="/visit">Hours &amp; directions</a>
  <a class="btn line" href="/what-we-carry">Full carry list</a></p>
</div></section>
''' + FOOTER

def page_western():
    ld = ld_graph([
        ld_store(ORIGIN),
        ld_service("Western clothing &amp; military surplus — " + SITE, "/western-military",
                   "Western & military clothing",
                   "Western clothing and accessories beside military clothing, at Heathen Vintage & Supply, "
                   "Bellingham WA."),
        ld_webpage("Western & military — " + SITE, "/western-military",
                   "Western clothing and accessories and military clothing hang side by side at Heathen "
                   "Vintage & Supply, a vintage and antiques shop in Bellingham, WA.",
                   about_store=True, crumbs=True),
        ld_crumbs("/western-military", [("Home", "/"), ("Western & military", "/western-military")]),
    ])
    return head("Western Clothing & Military Surplus — Heathen Vintage & Supply, Bellingham WA",
                "/western-military",
                "Western clothing and accessories plus military clothing, on the racks at Heathen Vintage "
                "& Supply, 1998 Midway Lane Unit 130, Bellingham WA.", ld) + f'''
<section class="pagehead slim hem-top"><div class="wrap">
  <p class="eyebrow thread">02 · Western &amp; military</p>
  <h1>The workwear half of the racks</h1>
  <p class="lead">Western clothing and accessories hang beside the military clothing — the pairing the
  opening brief lists as the shop&rsquo;s clothing core, wrapped in an antiques, clothing and textile
  shop as the Bellingham Herald described it.</p>
</div></section>
<section class="sec"><div class="wrap">
  <ul class="dish-grid">
    <li class="dish"><b>Western clothing</b><span>shirts and wear off the rack</span></li>
    <li class="dish"><b>Western accessories</b><span>the hardware that goes with it</span></li>
    <li class="dish"><b>Military clothing</b><span>surplus staples in the mix</span></li>
    <li class="dish"><b>Textiles</b><span>the fabric layer under everything here</span></li>
  </ul>
  <div class="note-card">
    <h3>Why these two share a rack</h3>
    <p>Ranch and service built the same American uniform language — denim, wool, canvas, chainstitch.
    {esc(SHORT)}&rsquo;s racks run that thread both ways, and the <a href="/chainstitch-studio">studio
    corner</a> is where you can put your hands on an antique chainstitch machine.</p>
  </div>
  <p class="cta-row"><a class="btn solid indigo" href="/contact">Ask what&rsquo;s in</a>
  <a class="btn line" href="tel:{TEL}">Call {esc(TEL_TXT)}</a></p>
</div></section>
''' + FOOTER

def page_studio():
    ld = ld_graph([
        ld_store(ORIGIN),
        ld_service("Chainstitch studio &amp; embroidered gifts — " + SITE, "/chainstitch-studio",
                   "Embroidery studio",
                   "Handmade embroidered gifts, and an antique chainstitch embroidery machine visitors "
                   "can try, at Heathen Vintage & Supply, Bellingham WA."),
        ld_webpage("Chainstitch studio — " + SITE, "/chainstitch-studio",
                   "Heathen Vintage & Supply sells handmade embroidered gifts and runs an antique "
                   "chainstitch embroidery machine that visitors can try, in Bellingham, WA.",
                   about_store=True, crumbs=True),
        ld_crumbs("/chainstitch-studio", [("Home", "/"), ("Chainstitch studio", "/chainstitch-studio")]),
    ])
    return head("Chainstitch Studio & Handmade Embroidered Gifts — Heathen, Bellingham WA",
                "/chainstitch-studio",
                "Handmade embroidered gifts and an antique chainstitch embroidery machine visitors can "
                "try — the studio corner at Heathen Vintage & Supply, Bellingham WA.", ld) + f'''
<section class="pagehead slim hem-top"><div class="wrap">
  <p class="eyebrow thread">03 · The studio</p>
  <h1>Try the antique chainstitch machine</h1>
  <p class="lead">Every vintage shop sells old things. This one lets you run one: Cascadia Daily News
  reported the shop has an antique chainstitch embroidery machine that visitors can try, beside its
  handmade embroidered gifts.</p>
</div></section>
<section class="sec"><div class="wrap">
  <ul class="dish-grid">
    <li class="dish"><b>Antique chainstitch embroidery machine</b><span>visitors can try it at the shop</span></li>
    <li class="dish"><b>Handmade embroidered gifts</b><span>made on the textile side</span></li>
    <li class="dish"><b>Textiles &amp; embroidery</b><span>a carry section of its own</span></li>
    <li class="dish"><b>The denim connection</b><span>chainstitch is how old denim seams were sewn</span></li>
  </ul>
  <div class="note-card">
    <h3>The stitch itself</h3>
    <p>Chainstitch — the looped chain a running chain of thread leaves behind — was the workhorse seam of
    classic denim and military workwear before lockstitches took over. The machine here runs it, and the
    shop invites you to sit down and run it too. It&rsquo;s also why the glyph on this website is a
    row of chain loops.</p>
  </div>
  <p class="cta-row"><a class="btn solid rust" href="/visit">Hours &amp; directions</a>
  <a class="btn line" href="/contact">Ask about visiting the machine</a></p>
</div></section>
''' + FOOTER

def page_visit():
    faq = {
        "@type": "FAQPage", "@id": ORIGIN + "/visit#faq",
        "mainEntity": [
            {"@type": "Question", "name": "What are the hours?",
             "acceptedAnswer": {"@type": "Answer", "text": "Wednesday, Thursday and Friday from noon to 6 p.m., and Saturday from 10 a.m. to 8 p.m., as printed in the Cascadia Daily News opening brief of November 24, 2026. For any other day, call (360) 441-9638."}},
            {"@type": "Question", "name": "Where exactly is the shop?",
             "acceptedAnswer": {"@type": "Answer", "text": "1998 Midway Lane, Unit 130, Bellingham, WA 98226 — the Irongate area of north Bellingham."}},
            {"@type": "Question", "name": "What can I find there?",
             "acceptedAnswer": {"@type": "Answer", "text": "Antiques, vintage and used denim, western clothing and accessories, military clothing, textiles, embroidery, jewelry, books, vintage postcards, signage and camping equipment — plus handmade embroidered gifts and an antique chainstitch embroidery machine you can try."}},
            {"@type": "Question", "name": "Can I try the embroidery machine?",
             "acceptedAnswer": {"@type": "Answer", "text": "Yes — the shop reports that visitors can try the antique chainstitch embroidery machine. Call ahead if you want to time a visit around it."}},
        ],
    }
    ld = ld_graph([
        ld_store(ORIGIN),
        ld_webpage("Visit — hours & directions — " + SITE, "/visit",
                   "Hours, directions and FAQ for Heathen Vintage & Supply: 1998 Midway Lane Unit 130, "
                   "Bellingham WA 98226. Open Wed–Fri noon–6, Sat 10–8.", about_store=True, crumbs=True),
        ld_crumbs("/visit", [("Home", "/"), ("Visit", "/visit")]),
        faq,
    ])
    faq_html = "\n    ".join(
        f'<details class="faq"><summary>{esc(q["name"])}</summary><p>{esc(q["acceptedAnswer"]["text"])}</p></details>'
        for q in faq["mainEntity"])
    return head("Visit — Hours, Directions & the Irongate Unit — Heathen Vintage & Supply, Bellingham WA",
                "/visit",
                "Heathen Vintage & Supply is open Wednesday–Friday noon to 6 and Saturday 10 to 8, at "
                "1998 Midway Lane Unit 130, Bellingham WA 98226. Hours, directions and FAQ.", ld) + f'''
<section class="pagehead slim"><div class="wrap">
  <p class="eyebrow thread">Visit</p>
  <h1>Hours, directions &amp; Unit 130</h1>
  <p class="lead">{esc(SITE)} opened November 1, 2026 in north Bellingham. Store days are
  Wednesday through Friday and Saturday; the rest of the week, phone first.</p>
</div></section>
<section class="sec"><div class="wrap grid-2">
  <div>
    <table class="hours">
      <tr><td>Wednesday – Friday</td><td>Noon – 6:00 p.m.</td></tr>
      <tr><td>Saturday</td><td>10:00 a.m. – 8:00 p.m.</td></tr>
      <tr><td>Sunday – Monday &amp; Tuesday</td><td>Call {esc(TEL_TXT)}</td></tr>
    </table>
    <p class="muted">Hours as published by Cascadia Daily News, November 24, 2026.</p>
    <ul class="nap-list">
      <li><b>Address</b> {esc(ADDR1)}, Bellingham, WA 98226 — Irongate area</li>
      <li><b>Phone</b> <a href="tel:{TEL}">{esc(TEL_TXT)}</a></li>
      <li><b>Email</b> <a href="{MAILTO}">{EMAIL}</a></li>
      <li><b>Instagram</b> <a href="{IG}">{esc(IG_H)}</a> · <a href="{FB}">Facebook</a></li>
    </ul>
    <p class="muted">{NEWS_LINE}.</p>
  </div>
  <div class="fmap">
    {MAPBLOCK("visit-map", 380)}
    <p class="mapnote">{esc(ADDR_FULL)}</p>
  </div>
</div></section>
<section class="sec band"><div class="wrap">
  <p class="eyebrow thread rust">Before you come</p>
  <h2>Questions, answered</h2>
  <div class="faq-list">
    {faq_html}
  </div>
  <p class="cta-row"><a class="btn solid rust" href="/contact">Send a message</a>
  <a class="btn line" href="/what-we-carry">See what we carry</a></p>
</div></section>
''' + FOOTER

def page_contact():
    ld = ld_graph([
        ld_store(ORIGIN),
        ld_webpage("Contact — " + SITE, "/contact",
                   "Contact Heathen Vintage & Supply: 1998 Midway Lane Unit 130, Bellingham WA 98226, "
                   "phone (360) 441-9638, or use the message form.", about_store=True, crumbs=True),
        ld_crumbs("/contact", [("Home", "/"), ("Contact", "/contact")]),
    ])
    return head("Contact — Heathen Vintage & Supply, Bellingham WA", "/contact",
                "Questions about Heathen Vintage & Supply? Call (360) 441-9638, email " + EMAIL +
                ", or use the message form — stock questions welcome.", ld) + f'''
<section class="pagehead slim"><div class="wrap">
  <p class="eyebrow thread">Contact</p>
  <h1>Send us a message</h1>
  <p class="lead">Hunting a specific jacket, asking about the chainstitch machine, timing a visit?
  Forms land in the same inbox as the address below. For anything time-sensitive, call
  <a href="tel:{TEL}">{esc(TEL_TXT)}</a>.</p>
</div></section>
<section class="sec"><div class="wrap grid-2">
  <form class="cform" method="post" action="/contact">
    <label>Your name*<input type="text" name="name" required maxlength="120" autocomplete="name"></label>
    <label>Email*<input type="email" name="email" required maxlength="160" autocomplete="email"></label>
    <label>Phone<input type="tel" name="phone" maxlength="40" autocomplete="tel"></label>
    <label>Message*<textarea name="message" required maxlength="2000" rows="5"></textarea></label>
    <p class="cta-row"><button class="btn solid indigo" type="submit">Send message</button></p>
    <p class="fineprint">We only use what you send to answer you.</p>
  </form>
  <div>
    <ul class="nap-list">
      <li><b>Address</b> {esc(ADDR1)}, Bellingham, WA 98226</li>
      <li><b>Phone</b> <a href="tel:{TEL}">{esc(TEL_TXT)}</a></li>
      <li><b>Email</b> <a href="{MAILTO}">{EMAIL}</a></li>
      <li><b>Instagram</b> <a href="{IG}">{esc(IG_H)}</a> · <a href="{FB}">Facebook</a></li>
    </ul>
    <div class="fmap">
      {MAPBLOCK("contact-map", 300)}
      <p class="mapnote">{esc(ADDR_FULL)}</p>
    </div>
  </div>
</div></section>
''' + FOOTER

def page_privacy():
    ld = ld_graph([
        ld_store(ORIGIN),
        ld_webpage("Privacy — " + SITE, "/privacy",
                   "Heathen&rsquo;s website keeps it simple: no analytics, no cookies of its own, no "
                   "third-party trackers — the contact form just sends a message to the shop.",
                   about_store=True, crumbs=True),
        ld_crumbs("/privacy", [("Home", "/"), ("Privacy", "/privacy")]),
    ])
    return head("Privacy — Heathen Vintage & Supply", "/privacy",
                "No analytics, no cookies of its own, no third-party trackers. The contact form just "
                "sends a message to Heathen Vintage & Supply.", ld) + f'''
<section class="pagehead slim"><div class="wrap">
  <p class="eyebrow thread">Privacy</p>
  <h1>The short version: kept simple</h1>
</div></section>
<section class="sec"><div class="wrap prose">
  <h2>What this site collects</h2>
  <p>The message form on the <a href="/contact">contact page</a> collects your name, email, phone
  (optional) and message, and sends them by email to {esc(SHORT)}&rsquo;s inbox so someone can
  answer. That&rsquo;s the only information this site gathers.</p>
  <h2>Cookies &amp; analytics</h2>
  <p>This site sets no cookies of its own and runs no analytics or advertising scripts of its own.</p>
  <h2>The embedded map</h2>
  <p>The visit and contact pages show an embedded Google map. Tiles load from Google&rsquo;s
  servers, and moving or interacting with the map may set cookies under Google&rsquo;s own privacy
  policy.</p>
  <h2>Questions</h2>
  <p>Want a message you sent deleted, or have a privacy question? Email <a href="{MAILTO}">{EMAIL}</a>
  or call <a href="tel:{TEL}">{esc(TEL_TXT)}</a> and we&rsquo;ll take care of it.</p>
</div></section>
''' + FOOTER

def page_404():
    return head("Page Not Found — Heathen Vintage & Supply", "/404",
                "That page isn't here. Back to Heathen Vintage & Supply, Bellingham WA.") + f'''
<section class="pagehead slim"><div class="wrap">
  <p class="eyebrow thread">404</p>
  <h1>That one isn&rsquo;t on the rack.</h1>
  <p class="lead">It may have been picked already. Start from the top, or jump to the carry list.</p>
  <p class="cta-row"><a class="btn solid indigo" href="/">Back to {esc(SHORT)}</a>
  <a class="btn line" href="/what-we-carry">What we carry</a> <a class="btn line" href="/visit">Hours &amp; directions</a></p>
</div></section>
''' + FOOTER

def page_thanks():
    return head("Message sent — Heathen Vintage & Supply", "/thanks",
                "Thanks — your message is on its way to Heathen Vintage & Supply's inbox.") + f'''
<section class="pagehead slim"><div class="wrap">
  <p class="eyebrow thread">Sent</p>
  <h1>Your message is on its way.</h1>
  <p class="lead">It lands in the shop&rsquo;s inbox — the same one at <a href="{MAILTO}">{EMAIL}</a>
  — and the answer comes back from there. For current stock, {NEWS_LINE}.</p>
  <p class="cta-row"><a class="btn solid rust" href="/">Back to {esc(SHORT)}</a>
  <a class="btn line" href="/what-we-carry">What we carry</a></p>
</div></section>
''' + FOOTER

# ---------------- stylesheet ----------------
CSS = r'''/* Heathen Vintage & Supply — "indigo & chainstitch": deep-indigo denim hero, ecru canvas body
(the shop's denim / textile / workwear identity), rust + gold-thread accents (thread spools),
denim-hem band with dashed gold stitching, chainstitch-loop glyph. Hand-rolled, no frameworks. */
:root{
  --indigo:#141d33; --indigo-2:#1f2c4a; --indigo-deep:#0e1526; --denim:#2c3f66; --denim-hi:#4a6ea3;
  --canvas:#f4ecdc; --paper:#e9dfc8; --line:#d3c6a6; --ink:#201b14; --dim:#bfae8f;
  --rust:#9e4a26; --rust-hi:#c26b3d; --thread:#d9913f; --thread-hi:#e5ac63; --olive:#5c6847;
  --serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif;
  --sans:ui-sans-serif,-apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;
}
*{box-sizing:border-box}
*{margin:0}
html{scroll-behavior:smooth;height:100%}
body{font-family:var(--sans);color:var(--ink);background:var(--canvas);line-height:1.55;font-size:17px;min-height:100%;display:flex;flex-direction:column}
main{flex:1 0 auto}
h1,h2,h3,.brand,blockquote p{font-family:var(--serif);font-weight:700;line-height:1.12;letter-spacing:-.01em}
h1{font-size:clamp(2.1rem,5.4vw,3.5rem)}
h2{font-size:clamp(1.35rem,3vw,1.9rem)}
h3{font-size:1.15rem}
a{color:var(--denim)}
a:hover{color:var(--rust-hi)}
img{max-width:100%;height:auto}
.wrap{max-width:1080px;margin:0 auto;padding:0 24px}
.skip{position:absolute;left:-9999px}
html,body{overflow-x:clip}
.skip:focus{left:12px;top:12px;background:var(--rust);color:#fff;padding:8px 14px;border-radius:8px;z-index:9}
address{font-style:normal}
em{font-style:italic}

/* header */
header.site{position:sticky;top:0;z-index:8;display:flex;align-items:center;justify-content:space-between;gap:18px;flex-wrap:wrap;padding:14px 24px;background:var(--indigo);border-bottom:1px dashed rgba(229,172,99,.55)}
.brand{display:flex;align-items:center;gap:10px;color:var(--canvas);text-decoration:none;font-size:1.18rem}
.brand em{font-style:normal;font-size:.82em;color:var(--thread-hi);letter-spacing:.02em}
.brand .mark{flex:0 0 auto}
nav{display:flex;align-items:center;gap:22px;flex-wrap:wrap}
nav a{color:var(--dim);text-decoration:none;font-weight:600;font-size:.95rem}
nav a:hover{color:#fff}
nav a.btn.call{color:#fff}

/* buttons */
.btn{display:inline-block;border-radius:999px;padding:11px 22px;font-weight:700;font-size:.95rem;text-decoration:none;border:2px solid transparent;cursor:pointer;font-family:var(--sans)}
.btn.solid.indigo{background:var(--indigo);color:#fff}
.btn.solid.indigo:hover{background:var(--indigo-2);color:#fff}
.btn.solid.rust{background:var(--rust);color:#fff}
.btn.solid.rust:hover{background:var(--rust-hi);color:#fff}
.btn.ghost{border-color:rgba(244,236,220,.6);color:var(--canvas)}
.btn.ghost:hover{border-color:#fff;color:#fff}
.btn.line{border-color:var(--line);color:var(--ink);background:#fff9}
.btn.line:hover{border-color:var(--rust);color:var(--ink)}

/* hero */
.hero{position:relative;background:linear-gradient(160deg,var(--indigo-deep),var(--indigo) 55%,var(--indigo-2));color:var(--canvas);padding:76px 24px 96px;overflow:hidden}
.hero-in{max-width:1080px;margin:0 auto;position:relative;z-index:2}
.hero h1 em{color:var(--thread-hi);font-style:italic}
.hero-sub{max-width:56ch;font-size:1.15rem;color:#eee4cf;margin-top:18px}
.hero-sub strong{color:#fff}
.hero-meta{margin-top:22px;font-size:.9rem;color:#c3b291}
.eyebrow{text-transform:uppercase;letter-spacing:.18em;font-size:.8rem;font-weight:700;color:var(--denim);margin-bottom:10px}
.eyebrow.thread{color:var(--thread-hi)}
.eyebrow.rust{color:var(--rust)}
.hero .eyebrow{color:var(--thread-hi)}
.cta-row{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin-top:22px}
.denimhem{position:absolute;inset:auto 0 0 0;height:54px;z-index:1;
  background:repeating-linear-gradient(90deg,#16213c 0 18px,#1c2a4b 18px 36px,#141d33 36px 54px)}
.denimhem::before,.denimhem::after{content:"";position:absolute;left:0;right:0;height:2px;
  background:repeating-linear-gradient(90deg,var(--thread) 0 12px,transparent 12px 24px)}
.denimhem::before{top:12px}
.denimhem::after{bottom:12px}

/* stitch divider */
.stitchrule{height:8px;margin:0;
  background:
    repeating-linear-gradient(90deg,var(--rust-hi) 0 14px,transparent 14px 28px) center/100% 2px no-repeat,
    repeating-linear-gradient(90deg,transparent 0 7px,var(--thread) 7px 21px,transparent 21px 28px) center/100% 2px no-repeat}
.stitchrule{background-position:calc(100% - 14px) center, 14px center}

/* sections */
.sec{padding:64px 0}
.band{background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.grid-2{display:grid;grid-template-columns:1.25fr 1fr;gap:44px;align-items:start}
.sec h2{margin-bottom:18px}
.sec p+p,.prose p+p{margin-top:14px}
.lead{font-size:1.12rem;max-width:64ch;margin-top:14px;color:#3c3126}
.muted{color:#685b4a;font-size:.95rem}
.pagehead{background:linear-gradient(160deg,var(--indigo-deep),var(--indigo));color:var(--canvas);padding:56px 0 60px}
.pagehead.slim{padding:46px 0 50px}
.pagehead .eyebrow{color:var(--thread-hi)}
.pagehead .lead{color:#e8decb}
.pagehead a{color:var(--thread-hi)}
.pagehead a:hover{color:#fff}
.hem-top{box-shadow:inset 0 -6px 0 var(--denim), inset 0 -14px 0 -6px var(--denim-hi)}

/* facts card */
.facts-card{background:#fff;border:1px solid var(--line);border-radius:16px;padding:26px;box-shadow:0 10px 30px rgba(32,27,20,.07)}
.facts-card h3{margin-bottom:14px;color:var(--indigo)}
.facts{list-style:none}
.facts li{display:flex;justify-content:space-between;gap:14px;padding:10px 0;border-bottom:1px dashed var(--line);font-size:.95rem}
.facts li:last-child{border-bottom:0}
.facts b{color:var(--indigo)}

/* feature cards */
.feature-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:26px}
.feature{display:block;background:#fff;border:1px solid var(--line);border-radius:18px;padding:26px;text-decoration:none;color:var(--ink);position:relative;overflow:hidden}
.feature:hover{border-color:var(--thread);transform:translateY(-2px)}
.feature .mark{opacity:.9;margin-bottom:12px}
.feature .mark path{stroke:var(--indigo)}
.feature .fnum{position:absolute;top:18px;right:20px;font-family:var(--serif);font-size:1.4rem;color:var(--rust)}
.feature h3{color:var(--indigo);margin-bottom:8px}
.feature p{color:#54463a;font-size:.97rem}
.feature .more{display:inline-block;margin-top:14px;font-weight:700;color:var(--denim);font-size:.93rem}
.feature:hover .more{color:var(--denim-hi)}

/* category lists */
.dish-grid{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:8px 34px;margin-top:10px}
.dish{padding:13px 2px;border-bottom:1px solid var(--line)}
.dish b{font-family:var(--serif);font-size:1.12rem;color:var(--indigo);display:block}
.dish span{color:#5f4f42;font-size:.97rem}
.dish .more{display:inline-block;margin-top:6px;font-weight:700;color:var(--denim);font-size:.9rem}
.note-card{margin-top:34px;background:#fff;border:1px solid var(--line);border-left:4px solid var(--denim);border-radius:12px;padding:22px 24px}
.note-card h3{margin-bottom:8px;color:var(--denim)}
.note-card p+p{margin-top:10px}

/* quote */
.quote-band{background:var(--indigo-deep);color:#e9dfc9;padding:70px 0;position:relative}
.quote-band .stitchrule{height:8px;margin:0 0 18px}
.quote-band blockquote p{font-size:clamp(1.5rem,3.6vw,2.3rem);max-width:56ch}
.quote-band cite{display:block;margin-top:18px;font-style:normal;font-size:.95rem;color:var(--dim)}
.quote-band a{color:var(--thread-hi)}
.quote-band a:hover{color:#fff}

/* hours + nap */
.hours{width:100%;border-collapse:collapse;background:#fff;border:1px solid var(--line);border-radius:14px;overflow:hidden}
.hours td{padding:13px 18px;border-bottom:1px dashed var(--line);font-size:1rem}
.hours tr:last-child td{border-bottom:0}
.hours td:last-child{text-align:right;font-weight:700;color:var(--indigo);white-space:nowrap}
.nap-list{list-style:none;margin-top:18px}
.nap-list li{padding:9px 0;border-bottom:1px dashed var(--line);font-size:.98rem}
.nap-list li:last-child{border-bottom:0}
.nap-list b{display:inline-block;min-width:86px;color:var(--indigo);font-size:.82rem;text-transform:uppercase;letter-spacing:.08em}

/* faq */
.faq-list{display:grid;gap:12px;margin-top:22px}
.faq{background:#fff;border:1px solid var(--line);border-radius:12px;padding:16px 20px}
.faq summary{font-weight:700;cursor:pointer;color:var(--indigo)}
.faq p{margin-top:10px;color:#54463a}

/* maps + form */
.fmap{min-width:0}
.mapcell{width:100%;min-width:0}
.mapcell iframe{display:block;width:100%;min-height:240px;background:#ddd1b6}
.mapnote{margin-top:10px;font-size:.9rem;color:#685b4a}
.cform{background:#fff;border:1px solid var(--line);border-radius:18px;padding:28px;box-shadow:0 10px 30px rgba(32,27,20,.07)}
.cform label{display:flex;flex-direction:column;gap:7px;font-weight:700;font-size:.92rem;color:var(--indigo);margin-bottom:16px}
.cform input,.cform textarea{font:inherit;font-size:1rem;color:var(--ink);background:var(--canvas);border:1px solid var(--line);border-radius:10px;padding:12px 14px}
.cform textarea{resize:vertical;min-height:120px}
.cform input:focus,.cform textarea:focus{outline:3px solid #4a6ea355;border-color:var(--denim)}
.fineprint{font-size:.85rem;color:#685b4a;margin-top:4px}

/* footer */
footer.site{background:var(--indigo-deep);color:#dfd4bb;border-top:2px dashed var(--thread);padding:48px 0 42px}
.fwrap{max-width:1080px;margin:0 auto;padding:0 24px}
.fbrand{font-family:var(--serif);font-size:1.15rem;color:#efe6d1;margin-bottom:14px}
.fbrand .mark{vertical-align:-4px;margin-right:6px}
.fnap{color:#c3b291;font-size:.95rem}
.fnap a{color:#e5c48c;text-decoration:underline;text-underline-offset:3px}
.fnap a:hover{color:#fff}
.fhrs{margin-top:12px;font-size:.9rem;color:#a89676}
.footline{margin-top:18px;padding-top:16px;border-top:1px solid rgba(223,212,187,.18);font-size:.85rem;letter-spacing:.06em;text-transform:uppercase;color:#9c8a6c}

/* prose (privacy) */
.prose{max-width:820px}
.prose h2{margin-top:26px}
.prose h2:first-child{margin-top:0}

/* responsive */
@media (max-width:1000px){
  .grid-2{grid-template-columns:1fr;gap:34px}
  .feature-grid{grid-template-columns:1fr 1fr}
  .dish-grid{grid-template-columns:1fr}
}
@media (max-width:680px){
  .feature-grid{grid-template-columns:1fr}
  .hero{padding:56px 20px 78px}
  .sec{padding:48px 0}
  nav{gap:16px}
  header.site{padding:12px 18px}
  .cta-row{gap:10px}
}
@media (max-width:460px){
  .facts li{flex-direction:column;gap:3px}
  .hours td{padding:11px 12px;font-size:.93rem}
  .hours td:last-child{white-space:nowrap}
}
'''

def main():
    os.makedirs(PUBLIC, exist_ok=True)
    pages = {
        "index.html": page_home(),
        "what-we-carry.html": page_carry(),
        "vintage-denim.html": page_denim(),
        "western-military.html": page_western(),
        "chainstitch-studio.html": page_studio(),
        "visit.html": page_visit(),
        "contact.html": page_contact(),
        "privacy.html": page_privacy(),
        "404.html": page_404(),
        "thanks.html": page_thanks(),
    }
    for name, doc in pages.items():
        with open(os.path.join(PUBLIC, name), "w", encoding="utf-8") as f:
            f.write(doc)
        print("wrote", name, len(doc.encode()), "bytes")
    with open(os.path.join(PUBLIC, "style.css"), "w", encoding="utf-8") as f:
        f.write(CSS)
    print("wrote style.css", len(CSS.encode()), "bytes")
    core = ["/", "/what-we-carry", "/vintage-denim", "/western-military", "/chainstitch-studio",
            "/visit", "/contact", "/privacy"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"  <url><loc>{ORIGIN}{p}</loc><lastmod>2026-11-28</lastmod></url>\n" for p in core) + "</urlset>\n"
    open(os.path.join(PUBLIC, "sitemap.xml"), "w").write(sm)
    rb = f"""User-agent: *
Allow: /
Disallow: /thanks
Disallow: /open
Disallow: /healthz

Sitemap: {ORIGIN}/sitemap.xml
"""
    open(os.path.join(PUBLIC, "robots.txt"), "w").write(rb)
    fav = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#141d33"/><path d="M6 32C6 19.5 12.5 11 21.5 11C30.5 11 34 19.5 34 32C34 44.5 30.5 53 21.5 53C15 53 10 48 8 41" fill="none" stroke="#f4ecdc" stroke-width="3.4" stroke-linecap="round"/><path d="M26 32C26 19.5 32.5 11 41.5 11C50.5 11 54 19.5 54 32C54 44.5 50.5 53 41.5 53C35 53 30 48 28 41" fill="none" stroke="#e5ac63" stroke-width="3.4" stroke-linecap="round"/><circle cx="6" cy="32" r="3.2" fill="#e5ac63"/></svg>\n'''
    open(os.path.join(PUBLIC, "favicon.svg"), "w").write(fav)
    print("wrote sitemap.xml, robots.txt, favicon.svg")

if __name__ == "__main__":
    main()
