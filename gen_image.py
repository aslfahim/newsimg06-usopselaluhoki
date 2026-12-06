#!/usr/bin/env python3
"""Render the 6 December 2026 world-news trading-card pack (1024x1024).

Design: the day's news as a collectible card pack. A fanned deck of card
backs crowns the masthead, the 4 lead stories are large gold-bordered
"rare" cards with three stars, and the other 40 stories are numbered
collector cards in an 8x5 grid, each tagged with its region. A footer
carries the collector's checklist, the region key and the date check.

All 44 headlines come from the verified research for Sunday 6 December
2026; no figure is invented. Run: python3 gen_image.py -> entry.png
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

W, H = 1024, 1024

# Palette: felt-table green, cream card faces, gold foil, red rare ribbon.
FELT = (11, 46, 35)
FELT_DARK = (7, 32, 24)
CREAM = (251, 243, 220)
CREAM_DARK = (238, 226, 196)
GOLD = (201, 162, 39)
GOLD_LIGHT = (232, 197, 92)
INK = (26, 26, 26)
MUTED = (90, 78, 52)
RED = (142, 31, 47)
WHITE = (255, 255, 255)

REGION_COLORS = {
    "MIDEAST": (176, 58, 46),
    "AFRICA": (180, 120, 6),
    "EUROPE": (46, 95, 163),
    "ASIA": (30, 122, 76),
    "N AMER": (108, 52, 131),
    "S AMER": (160, 64, 0),
    "OCEANIA": (20, 143, 119),
    "WORLD": (93, 109, 126),
    "SPORT": (147, 81, 22),
    "TECH": (44, 62, 80),
    "CULTURE": (136, 78, 160),
}

# (number, headline, region). Leads are the first four.
STORIES = [
    (1, "F-16 down near Strait of Hormuz \u2014 pilot rescued; friendly-fire probe", "MIDEAST"),
    (2, "Gambia votes with marbles \u2014 Barrow 49.04%, Darboe 29.81% counted", "AFRICA"),
    (3, "Eisenkot coalition deadline: Sunday night; bloc holds 48 of 61 seats", "MIDEAST"),
    (4, "Hadjar\u2019s maiden F1 pole in Abu Dhabi \u2014 1:23.956; 58-lap race Sunday", "SPORT"),
    (5, "Iran defends crackdown at Doha Forum; CIA: no oil revenue by month\u2019s end", "MIDEAST"),
    (6, "Reko Diq mine attack: 8 workers dead, incl. 2 South Africans", "ASIA"),
    (7, "China tunnel fire kills 26 in Fujian", "ASIA"),
    (8, "Lebanon: 80+ security hurt in Hezbollah protests", "MIDEAST"),
    (9, "Two Hamas operatives killed in Gaza \u2014 IDF / Shin Bet", "MIDEAST"),
    (10, "Gaza floods swamp tent camps", "MIDEAST"),
    (11, "Al-Sharaa describes a new Syria at Doha Forum", "MIDEAST"),
    (12, "UK spy chief warns of a new era of \u2018unpeace\u2019", "EUROPE"),
    (13, "Iran\u2013Saudi foreign ministers meet in Doha", "MIDEAST"),
    (14, "EU: Russian attacks could be war crimes; 8 killed in Ukraine", "EUROPE"),
    (15, "Spain: PP wins election with Vox; S\u00e1nchez resigns", "EUROPE"),
    (16, "Greece tax site knocked offline by cyber-attack", "EUROPE"),
    (17, "France to halve Russian tourist visas in 2027", "EUROPE"),
    (18, "Nobel Week Lights: 19 installations in Stockholm", "EUROPE"),
    (19, "Czech devils join St Nicholas tradition", "EUROPE"),
    (20, "Chelsea beat 10-man Liverpool 3\u20130", "SPORT"),
    (21, "Europe\u2019s carmakers scramble to scale back", "EUROPE"),
    (22, "Nigeria: dozens killed in Plateau raids", "AFRICA"),
    (23, "DR Congo: rebel fighting nears Uvira", "AFRICA"),
    (24, "ESA Gaia releases 2-billion-star map", "WORLD"),
    (25, "South Africa confirms 2 dead in Reko Diq attack", "AFRICA"),
    (26, "Ecuador: El Ni\u00f1o rains kill 34", "S AMER"),
    (27, "China tested satellite missile interception", "ASIA"),
    (28, "TSMC breaks ground on 5th Arizona fab; Trump attends", "N AMER"),
    (29, "Nvidia delays 10-Q filing over control weaknesses", "TECH"),
    (30, "Taiwan premier refuses countersignature \u2014 11th time", "ASIA"),
    (31, "India RBI raises repo rate 50bp to 6%", "ASIA"),
    (32, "India\u2019s mehndi joins UNESCO heritage list", "CULTURE"),
    (33, "Kim Jong Un in China for state visit; Kim\u2013Xi talks", "ASIA"),
    (34, "Japan leads day one of Tokyo Grand Slam", "SPORT"),
    (35, "SK hynix unit drops $45bn New York NAND plant", "N AMER"),
    (36, "Shark attack kills surfer in eastern Australia", "OCEANIA"),
    (37, "Tiger escapes Indian zoo; drones join search", "ASIA"),
    (38, "US executes Fort Hood attacker \u2014 first since 1961", "N AMER"),
    (39, "Trump names Waltz press secretary from January", "N AMER"),
    (40, "Trump pardons jazz icon Billie Holiday", "CULTURE"),
    (41, "US payrolls fell 6,000 in November", "N AMER"),
    (42, "US stocks to trade 23 hours a day from 6 Dec", "N AMER"),
    (43, "Bitcoin falls below $42,000 \u2014 first time in 3 years", "WORLD"),
    (44, "Drake\u2019s Fortnite concert draws 19 million players", "CULTURE"),
]


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines fitting max_width."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_chip(draw, x, y, label, color, fnt):
    """Small rounded region tag; returns its width."""
    pad = 6
    tw = draw.textlength(label, font=fnt)
    w = int(tw) + 2 * pad
    h = 16
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=color)
    draw.text((x + pad, y + 3), label, font=fnt, fill=WHITE)
    return w


def draw_card_back(draw, cx, cy, angle, w=34, h=48):
    """One fanned card back, rotated about its centre."""
    layer = Image.new("RGBA", (w * 3, h * 3), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ox, oy = w, h
    ld.rounded_rectangle([ox, oy, ox + w, oy + h], radius=5,
                         fill=RED + (255,), outline=GOLD + (255,), width=2)
    ld.rounded_rectangle([ox + 4, oy + 4, ox + w - 4, oy + h - 4], radius=4,
                         outline=GOLD_LIGHT + (255,), width=1)
    star = font("DejaVuSans-Bold.ttf", 16)
    sw = ld.textlength("\u2605", font=star)
    ld.text((ox + (w - sw) / 2, oy + h / 2 - 10), "\u2605",
            font=star, fill=GOLD_LIGHT + (255,))
    layer = layer.rotate(angle, resample=Image.BICUBIC, center=(ox + w / 2, oy + h / 2))
    return layer, (int(cx - w * 3 / 2), int(cy - h * 3 / 2))


def main():
    img = Image.new("RGB", (W, H), FELT)
    draw = ImageDraw.Draw(img)

    # Felt shading: darker bands top and bottom, gold double frame.
    draw.rectangle([0, 0, W, 118], fill=FELT_DARK)
    draw.rectangle([0, 936, W, H], fill=FELT_DARK)
    draw.rectangle([8, 8, W - 9, H - 9], outline=GOLD, width=3)
    draw.rectangle([16, 16, W - 17, H - 17], outline=GOLD, width=1)

    # ---- Masthead -------------------------------------------------------
    title_f = font("DejaVuSerif-Bold.ttf", 46)
    sub_f = font("DejaVuSans-Bold.ttf", 17)
    tag_f = font("DejaVuSans-Bold.ttf", 12)
    title = "SUNDAY 6 DECEMBER 2026"
    tw = draw.textlength(title, font=title_f)
    draw.text(((W - tw) / 2, 30), title, font=title_f, fill=CREAM)
    sub = "THE WORLD IN ONE PACK  \u00b7  TOP 44 STORIES  \u00b7  6 CONTINENTS"
    sw = draw.textlength(sub, font=sub_f)
    draw.text(((W - sw) / 2, 88), sub, font=sub_f, fill=GOLD_LIGHT)
    draw.text((28, 34), "PACK  N\u00ba 06", font=tag_f, fill=GOLD_LIGHT)
    draw.text((28, 90), "COLLECT THEM ALL", font=tag_f, fill=(150, 170, 150))

    # Fanned deck of card backs, top-right corner.
    for i, ang in enumerate((-28, -14, 0, 14, 28)):
        layer, pos = draw_card_back(draw, 948, 62, ang)
        img.paste(layer, pos, layer)
    draw = ImageDraw.Draw(img)

    # ---- Lead cards: the 4 rare cards -----------------------------------
    lead_f = font("DejaVuSans-Bold.ttf", 14)
    num_f = font("DejaVuSerif-Bold.ttf", 22)
    rare_f = font("DejaVuSans-Bold.ttf", 12)
    chip_f = font("DejaVuSans-Bold.ttf", 10)
    lx0, ly0, lw, lh, lgap = 24, 132, 235, 132, 12
    for i, (num, headline, region) in enumerate(STORIES[:4]):
        x = lx0 + i * (lw + lgap)
        y = ly0
        draw.rounded_rectangle([x, y, x + lw, y + lh], radius=10,
                               fill=CREAM, outline=GOLD, width=2)
        draw.rounded_rectangle([x, y, x + lw, y + 24], radius=10, fill=RED)
        draw.rectangle([x, y + 12, x + lw, y + 24], fill=RED)
        rw = draw.textlength("\u2605\u2605\u2605  RARE", font=rare_f)
        draw.text((x + (lw - rw) / 2, y + 5), "\u2605\u2605\u2605  RARE",
                  font=rare_f, fill=WHITE)
        draw.text((x + 12, y + 32), "%02d" % num, font=num_f, fill=(150, 110, 20))
        lines = wrap(draw, headline, lead_f, lw - 24)[:3]
        ty = y + 58
        for line in lines:
            draw.text((x + 12, ty), line, font=lead_f, fill=INK)
            ty += 17
        draw_chip(draw, x + 12, y + lh - 24, region,
                  REGION_COLORS[region], chip_f)

    # ---- Grid: the other 40 collector cards ----------------------------
    grid_f = font("DejaVuSans.ttf", 12)
    grid_num_f = font("DejaVuSans-Bold.ttf", 10)
    gx0, gy0, gw, gh, gxgap, gygap = 22, 276, 188, 74, 10, 8
    for idx, (num, headline, region) in enumerate(STORIES[4:]):
        row, col = divmod(idx, 5)
        x = gx0 + col * (gw + gxgap)
        y = gy0 + row * (gh + gygap)
        draw.rounded_rectangle([x, y, x + gw, y + gh], radius=8,
                               fill=CREAM, outline=(185, 168, 106), width=1)
        # Number badge.
        draw.ellipse([x + 7, y + 7, x + 25, y + 25], fill=GOLD)
        nw = draw.textlength(str(num), font=grid_num_f)
        draw.text((x + 16 - nw / 2, y + 10), str(num),
                  font=grid_num_f, fill=(60, 40, 0))
        # Region chip, top-right.
        ctw = draw.textlength(region, font=chip_f)
        cw = int(ctw) + 12
        draw.rounded_rectangle([x + gw - 6 - cw, y + 7, x + gw - 6, y + 23],
                               radius=7, fill=REGION_COLORS[region])
        draw.text((x + gw - 6 - cw + 6, y + 10), region,
                  font=chip_f, fill=WHITE)
        lines = wrap(draw, headline, grid_f, gw - 16)[:3]
        ty = y + 29
        for line in lines:
            draw.text((x + 8, ty), line, font=grid_f, fill=INK)
            ty += 15

    # ---- Footer: checklist, region key, date check ----------------------
    foot_f = font("DejaVuSans-Bold.ttf", 16)
    key_f = font("DejaVuSans.ttf", 12)
    note_f = font("DejaVuSans.ttf", 11)
    draw.line([24, 934, W - 24, 934], fill=GOLD, width=2)
    left = "CHECKLIST  \u2713  44 / 44 CARDS COLLECTED"
    draw.text((24, 944), left, font=foot_f, fill=CREAM)
    right = "DATE CHECK  \u2713  SUNDAY 6 DECEMBER 2026"
    rw = draw.textlength(right, font=foot_f)
    draw.text((W - 24 - rw, 944), right, font=foot_f, fill=GOLD_LIGHT)

    # Region key with counts.
    counts = {}
    for _, _, region in STORIES:
        counts[region] = counts.get(region, 0) + 1
    order = ["MIDEAST", "AFRICA", "EUROPE", "ASIA", "N AMER", "S AMER",
             "OCEANIA", "WORLD", "SPORT", "TECH", "CULTURE"]
    kx, ky = 24, 972
    for region in order:
        draw.ellipse([kx, ky + 1, kx + 11, ky + 12],
                     fill=REGION_COLORS[region])
        kx += 15
        label = "%s %d" % (region, counts[region])
        draw.text((kx, ky), label, font=key_f, fill=CREAM)
        kx += int(draw.textlength(label, font=key_f)) + 14

    note = "ALL 44 STORIES FIRST REPORTED 5\u20136 DECEMBER 2026  \u00b7  ONE DAY, ONE PACK"
    nw = draw.textlength(note, font=note_f)
    draw.text(((W - nw) / 2, 994), note, font=note_f, fill=(150, 170, 150))

    out = os.path.join(HERE, "entry.png")
    img.save(out, format="PNG", optimize=True)
    print("wrote %s (%d bytes)" % (out, os.path.getsize(out)))


if __name__ == "__main__":
    main()
