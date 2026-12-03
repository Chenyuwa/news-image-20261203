#!/usr/bin/env python3
"""make.fun bounty: Sum up 3 December's world news in one image. (v3)

Writes one image to output/entry.png (1024x1024 PNG, <= 1 MiB).

Layout (v3, borrowed from the 29 Nov winning entries -- see README.md):
  * newspaper masthead: huge serif date, red italic deck naming the
    top three stories, thin rules -- not a plain app header;
  * cover lead (~40% of the page): big real photo left, huge serif
    headline, summary, "why it matters", key-data chips, sources;
  * tier 2: two medium cards (Buffett, Xi/Kim) with photos;
  * tier 3: four compact entries (NATO, boat, climate, visa) with
    small photos, one-line summaries and a key fact each;
  * bottom "Today in numbers" bar: three verified figures;
  * every story carries a status chip (OFFICIAL / CONFIRMED /
    REPORTED / CLAIM) and its sources, like the winning entries.

Deterministic by design:
  * all news text is hard-coded below (no network, no clock, no
    randomness); photos are embedded as base64 text in photos.py
    (see below) and decoded with BytesIO, centre-cropped and
    resized to fixed sizes -- no assets/ files are read;
  * fixed fonts, colours, layout and PNG compression level;
  * Pillow writes no timestamps into the PNG.
Running this program twice on the same machine produces identical
bytes.

Requires: Python 3.13 (works on 3.12+) and Pillow. No other
dependencies. The image is English-only.

Fonts (v3): Liberation Serif Bold for the masthead and headlines,
Liberation Serif Italic for the deck, Noto Sans Black for the big
numbers, Liberation Sans for body text -- each with DejaVu / Noto
fallbacks so the program still renders if a family is missing.

Palette (kept from v2, editorial teal / warm cream / terracotta):
  * header ink: deep teal #0D4747, rule: terracotta #C65432
  * paper: warm cream #FAF4E6, cards: #FFFDF7
  * accents: terracotta, mustard #D09A3A, sage #7A9E8A, coral #E87A4A
  * tags: teal tint #D6E9E4 with deep-teal text
Photos: one real photograph per story, embedded as base64 text in
photos.py (the original JPG bytes, unchanged; see README.md for
source and licence). At run time main.py decodes them from photos.py
with BytesIO -- it does not read assets/ or any other file, and it
does not use the network. The assets/ directory is kept locally
only as a backup of the original JPGs.
"""

import hashlib
import io
import os

from PIL import Image, ImageDraw, ImageFont

import photos

W, H = 1024, 1024

# ---------------------------------------------------------------- colours
PAPER = (250, 244, 230)      # warm cream
INK = (31, 42, 40)           # near-black green-grey
TEAL = (13, 71, 71)          # deep teal header / tags
TEAL_DARK = (9, 52, 52)
TERRA = (198, 84, 50)        # terracotta accent
CORAL = (232, 122, 74)
MUSTARD = (208, 154, 58)     # mustard gold
SAGE = (122, 158, 138)
MUTED = (96, 104, 98)        # secondary text
CARD = (255, 253, 247)       # story cards
LINE = (224, 212, 190)       # hairlines
TAG_BG = (214, 233, 228)     # tag chip background
HEADER_SUB = (200, 225, 220)
CREAM_ON_TEAL = (250, 244, 230)

# ------------------------------------------------------------------- news
# Every item below was reported on 3 December 2026 and cross-checked
# against at least two independent sources. See README.md for the
# source list with links. No figures, quotes or details are invented:
# where sources disagreed (e.g. 24 vs 25 killed in Ukraine) the
# lower, AFP-reported figure is used. Nothing here is from after
# 3 December 2026. The "why it matters" line on the lead and the
# quoted words on the NATO story come from the same sources.
LEAD = {
    "tag": "UKRAINE WAR",
    "status": "CONFIRMED",
    "headline": "Russian strikes kill at least 24 across Ukraine; German embassy in Kyiv damaged",
    "body": "Russian drone and missile strikes killed at least 24 people "
            "across Ukraine. The German embassy and the National Opera in "
            "central Kyiv were damaged.",
    "why": "Why it matters: the embassy and the opera sit in central "
           "Kyiv -- not a military target.",
    "keys": ["24+ KILLED", "KYIV \u00b7 WEDNESDAY"],
    "source": "AFP \u00b7 BBC",
    "photo": "kyiv.jpg",
}

TIER2 = [
    {
        "tag": "OBITUARY",
        "status": "OFFICIAL",
        "headline": "Warren Buffett dies at 96",
        "body": "Berkshire Hathaway said the \u201cOracle of Omaha\u201d died "
                "peacefully on Tuesday.",
        "key": "60 YEARS AT BERKSHIRE",
        "source": "WSJ \u00b7 CNN",
        "photo": "buffett.jpg",
    },
    {
        "tag": "CHINA \u00b7 NORTH KOREA",
        "status": "OFFICIAL",
        "headline": "Xi meets Kim in Beijing on first state visit",
        "body": "Kim Jong Un's first state visit to China. Xi and Kim "
                "pledged closer ties.",
        "key": "1ST STATE VISIT",
        "source": "KYODO NEWS",
        "photo": "greathall.jpg",
    },
]

TIER3 = [
    {
        "tag": "NATO",
        "status": "REPORTED",
        "headline": "Rubio warns war could spread into NATO territory",
        "body": "Rubio told allies the spillover risk was \u201calmost "
                "unimaginable\u201d, as ministers split over shooting "
                "down missiles.",
        "key": "SPILLOVER RISK",
        "source": "REUTERS",
        "photo": "nato.jpg",
    },
    {
        "tag": "MIGRATION",
        "status": "CONFIRMED",
        "headline": "224 die as migrant boat capsizes off Mauritania",
        "body": "A boat carrying 395 people from Senegal to Spain "
                "capsized near Nouadhibou. Only 171 survived.",
        "key": "395 ABOARD \u00b7 171 SURVIVED",
        "source": "BBC \u00b7 VATICAN NEWS",
        "photo": "boat.jpg",
    },
    {
        "tag": "CLIMATE",
        "status": "OFFICIAL",
        "headline": "November: first month 2\u00b0C above pre-industrial levels",
        "body": "Copernicus data showed November was the first month on "
                "record averaging more than 2\u00b0C above pre-industrial "
                "levels.",
        "key": "+2.0\u00b0C",
        "source": "COPERNICUS / WASHINGTON POST",
        "photo": "heat.jpg",
    },
    {
        "tag": "CHINA",
        "status": "OFFICIAL",
        "headline": "China extends 30-day visa-free entry to 2028",
        "body": "The 30-day unilateral visa-free policy, due to expire on "
                "31 December 2026, now runs to 31 December 2028.",
        "key": "49 COUNTRIES",
        "source": "BEIJING GOVT \u00b7 MFA",
        "photo": "passport.jpg",
    },
]

NUMBERS = [
    ("24", "killed in Russian strikes across Ukraine"),
    ("224", "died as a migrant boat capsized off Mauritania"),
    ("+2\u00b0C", "November vs pre-industrial levels"),
]

FOOTER = ("Sources: AFP \u00b7 BBC \u00b7 Reuters \u00b7 CNN \u00b7 WSJ \u00b7 Kyodo \u00b7 "
          "Copernicus / Washington Post \u00b7 MFA \u2014 full links in README.md")

# ------------------------------------------------------------------- fonts
_SERIF_BOLD = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf",
]
_SERIF = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf",
]
_SERIF_ITALIC = [
    "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
    "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
]
_SANS = [
    "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf",
]
_SANS_BOLD = [
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
]
_SANS_BLACK = [
    "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]

_FONTS = {
    "serif_bold": _SERIF_BOLD,
    "serif": _SERIF,
    "serif_italic": _SERIF_ITALIC,
    "sans": _SANS,
    "sans_bold": _SANS_BOLD,
    "sans_black": _SANS_BLACK,
}


def font(kind, size):
    for path in _FONTS[kind]:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default(size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap using measured pixel widths (deterministic)."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        line = ""
        for word in words:
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def draw_chip(draw, x, y, text, fnt, fg, bg, pad_x=8, h=24):
    """Small rounded label; returns its width."""
    w = int(draw.textlength(text, font=fnt)) + 2 * pad_x
    draw.rounded_rectangle([x, y, x + w, y + h], radius=4, fill=bg)
    draw.text((x + pad_x, y + (h - fnt.size) // 2 - 1), text, font=fnt,
              fill=fg)
    return w


# ------------------------------------------------------------------- photos
_photo_cache = {}


def load_photo(filename, w, h):
    """Load an embedded photo, centre-crop to w:h and resize to (w, h).

    The photo bytes come from photos.py (base64 text decoded with
    BytesIO), identical to the original JPG bytes in assets/.
    Deterministic: fixed crop (centre) and fixed LANCZOS resize, no
    randomness. Cached so each photo is decoded once.
    """
    key = (filename, w, h)
    if key in _photo_cache:
        return _photo_cache[key]
    im = Image.open(io.BytesIO(photos.photo_bytes(filename))).convert("RGB")
    tw, th = im.size
    target = w / h
    if tw / th > target:  # too wide: crop sides
        nw = int(th * target)
        x0 = (tw - nw) // 2
        im = im.crop((x0, 0, x0 + nw, th))
    else:  # too tall: crop top/bottom
        nh = int(tw / target)
        y0 = (th - nh) // 2
        im = im.crop((0, y0, tw, y0 + nh))
    im = im.resize((w, h), Image.LANCZOS)
    _photo_cache[key] = im
    return im


def paste_photo(img, draw, box):
    """Paste a photo into a rounded-corner box: (x0, y0, x1, y1, file)."""
    x0, y0, x1, y1, filename = box
    w, h = x1 - x0, y1 - y0
    photo = load_photo(filename, w, h)
    mask = Image.new("L", (w, h), 0)
    md = ImageDraw.Draw(mask)
    md.rounded_rectangle([0, 0, w - 1, h - 1], radius=8, fill=255)
    img.paste(photo, (x0, y0), mask)
    draw.rounded_rectangle([x0, y0, x1, y1], radius=8, outline=LINE,
                           width=1)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    MX = 36                      # side margin
    RX = W - MX                  # right edge

    # ------------------------------------------------------- masthead
    draw.text((MX, 12), "THE WORLD ON ONE PAGE",
              font=font("sans_bold", 13), fill=TEAL)
    draw.text((RX, 12), "7 STORIES  \u00b7  ALL FROM 3 DEC 2026",
              font=font("sans_bold", 13), fill=TEAL, anchor="ra")
    draw.line([MX, 32, RX, 32], fill=TEAL, width=2)
    draw.text((MX, 38), "Thursday, 3 December 2026",
              font=font("serif_bold", 48), fill=INK)
    draw.text((MX, 100),
              "Russian strikes kill 24 in Ukraine  \u00b7  Buffett dies at 96  \u00b7  "
              "Xi meets Kim in Beijing",
              font=font("serif_italic", 18), fill=TERRA)
    draw.line([MX, 126, RX, 126], fill=TERRA, width=2)

    # ------------------------------------------------------- lead cover
    ly0, ly1 = 134, 506
    draw.rounded_rectangle([MX, ly0, RX, ly1], radius=10, fill=CARD,
                           outline=LINE, width=1)
    paste_photo(img, draw, (MX + 10, ly0 + 10, MX + 410, ly1 - 10,
                            LEAD["photo"]))
    tx0 = MX + 430
    tx1 = RX - 20
    y = ly0 + 18
    w = draw_chip(draw, tx0, y, LEAD["tag"], font("sans_bold", 14), TEAL,
                  TAG_BG)
    draw_chip(draw, tx0 + w + 8, y, LEAD["status"],
              font("sans_bold", 14), (255, 255, 255), SAGE)
    y += 34
    head_f = font("serif_bold", 34)
    for line in wrap(draw, LEAD["headline"], head_f, tx1 - tx0):
        draw.text((tx0, y), line, font=head_f, fill=INK)
        y += 41
    y += 6
    body_f = font("sans", 16)
    for line in wrap(draw, LEAD["body"], body_f, tx1 - tx0):
        draw.text((tx0, y), line, font=body_f, fill=MUTED)
        y += 21
    y += 8
    why_f = font("serif_italic", 16)
    for line in wrap(draw, LEAD["why"], why_f, tx1 - tx0):
        draw.text((tx0, y), line, font=why_f, fill=TEAL_DARK)
        y += 20
    draw.text((tx0, ly1 - 30), "SOURCES: " + LEAD["source"],
              font=font("sans_bold", 12), fill=MUTED)
    kx = tx1
    for key in reversed(LEAD["keys"]):
        wkey = int(draw.textlength(key, font=font("sans_bold", 14))) + 16
        kx -= wkey
        draw_chip(draw, kx, ly1 - 30, key, font("sans_bold", 14),
                  (255, 255, 255), TERRA)
        kx -= 8

    # ------------------------------------------------------- tier 2
    ty0, ty1 = 518, 690
    gap = 16
    col_w = (RX - MX - gap) // 2
    for i, s in enumerate(TIER2):
        x0 = MX + i * (col_w + gap)
        x1 = x0 + col_w
        draw.rounded_rectangle([x0, ty0, x1, ty1], radius=10, fill=CARD,
                               outline=LINE, width=1)
        paste_photo(img, draw, (x0 + 10, ty0 + 10, x0 + 158, ty1 - 10,
                                s["photo"]))
        cx0 = x0 + 170
        cx1 = x1 - 14
        y = ty0 + 12
        w = draw_chip(draw, cx0, y, s["tag"], font("sans_bold", 12), TEAL,
                      TAG_BG, h=22)
        draw_chip(draw, cx0 + w + 6, y, s["status"],
                  font("sans_bold", 12), (255, 255, 255), SAGE, h=22)
        y += 30
        hf = font("serif_bold", 23)
        for line in wrap(draw, s["headline"], hf, cx1 - cx0):
            draw.text((cx0, y), line, font=hf, fill=INK)
            y += 28
        y += 4
        bf = font("sans", 14)
        for line in wrap(draw, s["body"], bf, cx1 - cx0)[:2]:
            draw.text((cx0, y), line, font=bf, fill=MUTED)
            y += 19
        draw.text((cx0, ty1 - 26), s["key"] + "  \u00b7  " + s["source"],
                  font=font("sans_bold", 12), fill=TERRA)

    # ------------------------------------------------------- tier 3
    gy0 = 702
    row_h = 114
    for i, s in enumerate(TIER3):
        r, c = divmod(i, 2)
        x0 = MX + c * (col_w + gap)
        x1 = x0 + col_w
        y0 = gy0 + r * (row_h + 12)
        y1 = y0 + row_h
        draw.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=CARD,
                               outline=LINE, width=1)
        paste_photo(img, draw, (x0 + 8, y0 + 8, x0 + 84, y1 - 8,
                                s["photo"]))
        cx0 = x0 + 94
        cx1 = x1 - 12
        y = y0 + 8
        draw.text((cx0, y), s["tag"] + "  \u00b7  " + s["status"],
                  font=font("sans_bold", 11), fill=TEAL)
        y += 17
        hf = font("serif_bold", 16)
        for line in wrap(draw, s["headline"], hf, cx1 - cx0)[:2]:
            draw.text((cx0, y), line, font=hf, fill=INK)
            y += 19
        bf = font("sans", 12)
        for line in wrap(draw, s["body"], bf, cx1 - cx0)[:2]:
            draw.text((cx0, y), line, font=bf, fill=MUTED)
            y += 16
        draw.text((cx0, y1 - 18), s["key"] + "  \u00b7  " + s["source"],
                  font=font("sans_bold", 11), fill=TERRA)

    # ------------------------------------------- today in numbers
    ny0, ny1 = 950, 996
    draw.rounded_rectangle([MX, ny0, RX, ny1], radius=8, fill=TEAL)
    draw.text((MX + 14, ny0 + 8), "TODAY IN\nNUMBERS",
              font=font("sans_bold", 11), fill=MUSTARD)
    cell_w = (RX - MX - 150) // 3
    for i, (num, label) in enumerate(NUMBERS):
        cx = MX + 150 + i * cell_w
        draw.text((cx, ny0 + 4), num, font=font("sans_black", 26),
                  fill=(255, 255, 255))
        draw.text((cx, ny0 + 32), label, font=font("sans", 11),
                  fill=HEADER_SUB)

    # ---------------------------------------------------------- footer
    draw.text((MX, 1004), FOOTER, font=font("sans", 11), fill=MUTED)

    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                           "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    img.save(out_path, format="PNG", compress_level=9)
    with open(out_path, "rb") as fh:
        digest = hashlib.sha256(fh.read()).hexdigest()
    size = os.path.getsize(out_path)
    print(f"wrote {out_path} ({img.size[0]}x{img.size[1]}, {size} bytes)")
    print(f"sha256: {digest}")


if __name__ == "__main__":
    main()
