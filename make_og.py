#!/usr/bin/env python3
"""make_og.py — og.png (1200x630) composite for Heathen Vintage & Supply.
"indigo & chainstitch" identity: deep-indigo field, denim-hem band with dashed gold
stitching along the bottom, chainstitch-loop medallion top-right, cream serif wordmark
with thread-gold accent, rust rule. Facts only: Cascadia Daily News 2026-11-24 hours +
address; zero placeholder art (per build-pitfalls: og must be composite, not screenshot)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
INDIGO_DEEP = (14, 21, 38); INDIGO = (20, 29, 51); INDIGO_2 = (31, 44, 74)
DENIM = (44, 63, 102); DENIM_HI = (74, 110, 163)
CREAM = (244, 236, 220); DIM = (191, 174, 143); RUST = (158, 74, 38)
RUST_HI = (194, 107, 61); THREAD = (217, 145, 63); THREAD_HI = (229, 172, 99)

SERIF_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Iowan Old Style Bold.ttf",
    "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
    "/System/Library/Fonts/Times.ttc",
]
SERIF_ITALIC_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Iowan Old Style BoldItalic.ttf",
    "/System/Library/Fonts/Supplemental/Georgia Bold Italic.ttf",
    "/System/Library/Fonts/Supplemental/Times Bold Italic.ttf",
]
SANS_CANDIDATES = [
    "/System/Library/Fonts/SuperSans Rounded Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/System/Library/Fonts/Supplemental/Helvetica Bold.ttf",
]

def pick(paths):
    for p in paths:
        try:
            return ImageFont.truetype(p, 40)
        except OSError:
            continue
    return None

def SANS(size):
    for c in SANS_CANDIDATES:
        try:
            return ImageFont.truetype(c, size)
        except OSError:
            continue
    return ImageFont.load_default()

def SERIF(size, italic=False):
    for c in (SERIF_ITALIC_CANDIDATES if italic else SERIF_CANDIDATES):
        try:
            return ImageFont.truetype(c, size)
        except OSError:
            continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), INDIGO)
d = ImageDraw.Draw(img)

# vertical denim panel gradient across the field
for x in range(0, W, 18):
    band = (x // 18) % 3
    col = {0: INDIGO_DEEP, 1: INDIGO, 2: INDIGO_2}[band]
    d.rectangle([x, 0, x + 17, H], fill=col)

# denim-hem band bottom + dashed gold stitch lines (two rows)
hemi = 64
d.rectangle([0, H - hemi, W, H], fill=(22, 33, 60))
for yy in (H - hemi + 14, H - 16):
    for xx in range(0, W, 26):
        d.rectangle([xx, yy, xx + 13, yy + 2], fill=THREAD)

# chainstitch-loop medallion, top-right: three linked loop outlines + needle dot
cx, cy, r, gap = 964, 138, 62, 58
for i, col in enumerate([CREAM, CREAM, THREAD_HI]):
    x0 = cx - r + i * gap
    d.ellipse([x0, cy - r, x0 + 2 * r, cy + r], outline=col, width=4)
d.ellipse([cx - r - 12, cy - 5, cx - r + 3, cy + 8], fill=THREAD_HI)

# text
font = SERIF(92); italic = SERIF(56, italic=True); kicker = SANS(26); tag = SANS(31); foot = SANS(24)

def w_of(f, s):
    return f.getbbox(s)[2] - f.getbbox(s)[0]

kicker_txt = "NORTH BELLINGHAM · WHATCOM COUNTY, WASHINGTON"
d.text((72, 64), kicker_txt, font=kicker, fill=THREAD_HI)
w0 = w_of(kicker, kicker_txt)

y = 128
d.text((72, y), "Heathen", font=font, fill=CREAM)
w1 = w_of(font, "Heathen")
y2 = y + 108
d.text((72, y2), "Vintage & Supply", font=italic, fill=THREAD_HI)
w2 = w_of(italic, "Vintage & Supply")

# rust rule + tagline
ry = y2 + 100
d.rectangle([72, ry, 158, ry + 4], fill=RUST_HI)
d.text((172, ry - 12), "EST. NOV 1, 2026", font=kicker, fill=RUST_HI)

ty = ry + 28
d.text((72, ty), "Antiques · used denim · western & military wear", font=tag, fill=CREAM)
w3 = w_of(tag, "Antiques · used denim · western & military wear")
d.text((72, ty + 44), "handmade embroidered gifts · try the antique chainstitch machine", font=tag, fill=(238, 228, 207))
w4 = w_of(tag, "handmade embroidered gifts · try the antique chainstitch machine")

fy = H - hemi - 46
d.text((72, fy), "Wed–Fri noon–6 · Sat 10–8 · 1998 Midway Lane, Unit 130 · (360) 441-9638",
       font=foot, fill=DIM)
w5 = w_of(foot, "Wed–Fri noon–6 · Sat 10–8 · 1998 Midway Lane, Unit 130 · (360) 441-9638")

# medallion column starts at x=890 (needle tip); nothing in the text column may enter it
MED_L = cx - r - 12
assert w0 < MED_L - 72, f"kicker too wide: {w0}"
assert w1 < MED_L - 72, f"Heathen too wide: {w1}"
assert w2 < MED_L - 72, f"subline too wide: {w2}"
assert w3 < 1060, f"tagline too wide: {w3}"
assert w4 < 1060, f"tagline 2 too wide: {w4}"
assert w5 < 1060, f"footline too wide: {w5}"
assert ty + 92 < fy, "body collides with footline"
assert ry > cy + r, "rule/est label collides with medallion bottom"

out = __file__.replace("make_og.py", "public/og.png")
img.save(out, "PNG", optimize=True)
print("og.png", img.size, out)
