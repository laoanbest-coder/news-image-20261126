"""Render the news-image-20261126 front page.

Draws a 1024x1024 broadsheet, THE WORLD - THURSDAY 26 NOVEMBER 2026,
from the 35 verified stories in v1-plan.md and the 13 prepared art banners
in art/ (single-line base64 JPEGs). Pure Pillow, offline, deterministic:
no randomness, no timestamps, no network. Writes repo/entry.png.
"""
import base64
import io
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ART = HERE / "art"
OUT = HERE / "entry.png"

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (26, 26, 26)
MUTED = (110, 100, 88)
RED = (163, 22, 33)
REGION = {
    "Europe": (31, 78, 121),
    "Americas": (122, 63, 0),
    "Asia": (138, 31, 45),
    "Africa": (120, 84, 20),
    "Middle East": (90, 40, 110),
    "Oceania": (0, 110, 110),
}

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF_B = str(FONT_DIR / "DejaVuSerif-Bold.ttf")
SERIF = str(FONT_DIR / "DejaVuSerif.ttf")
SANS_B = str(FONT_DIR / "DejaVuSans-Bold.ttf")
SANS = str(FONT_DIR / "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            # a single word wider than the box: hard-split it
            while draw.textlength(word, font=fnt) > max_w and len(word) > 1:
                cut = len(word) - 1
                while cut > 1 and draw.textlength(word[:cut], font=fnt) > max_w:
                    cut -= 1
                lines.append(word[:cut])
                word = word[cut:]
            cur = word
    if cur:
        lines.append(cur)
    return lines


def load_art(stem):
    raw = base64.b64decode((ART / f"{stem}.b64").read_text(encoding="ascii"))
    return Image.open(io.BytesIO(raw)).convert("RGB")


def crop_to(im, w, h):
    sw, sh = im.size
    target = w / h
    have = sw / sh
    if have > target:
        nw = int(sh * target)
        x0 = (sw - nw) // 2
        im = im.crop((x0, 0, x0 + nw, sh))
    else:
        nh = int(sw / target)
        y0 = (sh - nh) // 2
        im = im.crop((0, y0, sw, y0 + nh))
    return im.resize((w, h), Image.LANCZOS)


# ---------------------------------------------------------------- stories
# (headline, deck, kicker, region, art stem) for the 12 grid stories.
GRID = [
    ("Europe rebounds as tariffs prove milder than feared",
     "STOXX +1.83%, DAX +2.14%; US shut.",
     "EUROPE \u2022 MARKETS", "Europe", "markets"),
    ("Zelensky warns of new mass attack on Kyiv",
     "Missiles kill 3, hurt 7; 110+ drones.",
     "EUROPE \u2022 KYIV", "Europe", "kyiv"),
    ("Ebola passes 12,000 cases in Congo",
     "12,021 cases, 5,904 dead; record pace.",
     "AFRICA \u2022 EBOLA", "Africa", "ebola"),
    ("Spain's Hernandez de Cos picked to lead the ECB",
     "Lagarde's successor takes over in Feb.",
     "EUROPE \u2022 ECB", "Europe", "ecb"),
    ("Switzerland reports its first AI-agent cyberattacks",
     "Five attacks, four succeeded.",
     "EUROPE \u2022 CYBER", "Europe", "cyber"),
    ("Bank of Korea lifts rates to 3.25%",
     "Chip boom and inflation drive the rise.",
     "ASIA \u2022 KOREA", "Asia", "korea"),
    ("Serbia calls a presidential vote for 27 December",
     "Student win reshapes the country.",
     "EUROPE \u2022 SERBIA", "Europe", "serbia"),
    ("Venezuela courts Europe with $2bn oil pledge",
     "Eni, Repsol pledge $2bn; pact starts.",
     "AMERICAS \u2022 VENEZUELA", "Americas", "venezuela"),
    ("Tanker capsizes off Ibiza; blast near tanker off Dubai",
     "One dead as the Med Emre goes down.",
     "SHIPPING", "Europe", "ibiza"),
    ("Nine killed in Gaza as strikes hit a third night",
     "Deputy minister among the dead.",
     "MIDDLE EAST \u2022 GAZA", "Middle East", "gaza"),
    ("GAO: US arsenals will take years to rebuild",
     "Stocks drained by the Iran war: GAO.",
     "AMERICAS \u2022 PENTAGON", "Americas", "pentagon"),
    ("UK net migration falls to 77,000",
     "Lowest since 1997, bar Covid.",
     "EUROPE \u2022 MIGRATION", "Europe", "uk-migration"),
]

# (kicker, text) for the ALSO strip, in reading order down column 1 then 2.
ALSO = [
    ("ODESA", "Russia hits two grain ships carrying 100,000+ tonnes"),
    ("BOGOR", "Mine flood toll rises to 13 dead, 13 missing"),
    ("BANGKOK", "Refinery blast hurts nine, three seriously"),
    ("MANILA", "Philippines commissions three coastguard vessels"),
    ("TAIPEI", "Taiwan jails ex-navy sergeant for spying for China"),
    ("NEW DELHI", "India pledges $1.62bn for Nepal flood recovery"),
    ("SYDNEY", "Probe opens after Qantas jet aborts landing"),
    ("WELLINGTON", "NZ urged not to copy Australia's online-safety law"),
    ("BRUSSELS", "EU leaders split over \u20ac2tn budget and Ukraine aid"),
    ("BRUSSELS", "EU unveils its Quantum Act proposal"),
    ("WASHINGTON", "Envoy: biggest Russia\u2013Ukraine swap \u2018shortly\u2019"),
    ("WASHINGTON", "Trump says he asked Putin to pull back"),
    ("WASHINGTON", "US clears potential F-16 sale to Ukraine"),
    ("KYIV", "Ukraine wins $450m World Bank package backed by Japan"),
    ("NEW YORK", "LaGuardia alert after suspected MANPADS sighting"),
    ("LONDON", "US pulls bombers from UK base after security arrests"),
    ("NEW YORK", "Todoist breach exposes records of ~6% of users"),
    ("AFRICA", "Cheaper twice-yearly HIV jab now reaching Africa"),
    ("BUNIA", "UN troops step up patrols in Ebola-hit Ituri"),
    ("BAGHDAD", "Iraq shuts Kurdish-run border crossings"),
    ("JERUSALEM", "New settlement road near Bethlehem; 11 detained"),
    ("WASHINGTON", "Thanksgiving travel nears record; Black Friday +9.2%"),
]


# ---------------------------------------------------------------- drawing
def draw_masthead(d):
    f_small = font(SANS, 11)
    d.text((24, 14), "No. 261126", font=f_small, fill=MUTED)
    right = "THURSDAY EDITION"
    d.text((1000 - d.textlength(right, font=f_small), 14), right,
           font=f_small, fill=MUTED)
    f_title = font(SERIF_B, 66)
    title = "THE WORLD"
    d.text(((W - d.textlength(title, font=f_title)) / 2, 26), title,
           font=f_title, fill=INK)
    d.rectangle([24, 96, 1000, 99], fill=INK)
    d.rectangle([24, 103, 1000, 104], fill=INK)
    f_date = font(SANS_B, 19)
    date = "THURSDAY  \u2022  26 NOVEMBER 2026"
    d.text(((W - d.textlength(date, font=f_date)) / 2, 112), date,
           font=f_date, fill=INK)
    d.rectangle([24, 136, 1000, 137], fill=INK)


def draw_hero(img, d):
    art = crop_to(load_art("hero-kuwait"), 620, 302)
    img.paste(art, (24, 148))
    d.rectangle([24, 148, 644, 450], outline=INK, width=1)
    x = 662
    f_kick = font(SANS_B, 13)
    d.text((x, 152), "KUWAIT \u2014 MIDDLE EAST", font=f_kick, fill=RED)
    f_head = font(SERIF_B, 30)
    lines = wrap(d, "Drones kill two Italians at Kuwait air-defence station",
                 f_head, 338)
    y = 178
    for ln in lines:
        d.text((x, y), ln, font=f_head, fill=INK)
        y += 37
    y += 6
    f_deck = font(SANS, 14)
    deck = ("Rome and Kuwait City blame Iran for the strike on a Skyguard "
            "radar site; Tehran denies any role and calls it a false flag.")
    for ln in wrap(d, deck, f_deck, 338):
        d.text((x, y), ln, font=f_deck, fill=INK)
        y += 19
    y += 10
    f_stat = font(SANS_B, 12)
    d.text((x, y), "TWO KILLED, TWO WOUNDED", font=f_stat, fill=RED)
    y += 22
    f_note = font(SANS, 12)
    note = ("The two dead were Rheinmetall Italia technicians working on "
            "air-defence antennas.")
    for ln in wrap(d, note, f_note, 338):
        d.text((x, y), ln, font=f_note, fill=MUTED)
        y += 16
    if y > 450:
        print(f"WARNING: hero text overflows to y={y}")
    d.rectangle([24, 462, 1000, 463], fill=INK)


def draw_grid(img, d):
    f_kick = font(SANS_B, 11)
    f_head = font(SERIF_B, 15)
    f_deck = font(SANS, 12)
    col_x = [24, 354, 684]
    col_w = 316
    row_y = [476, 554, 632, 710]
    for i, (head, deck, kick, region, stem) in enumerate(GRID):
        cx = col_x[i % 3]
        cy = row_y[i // 3]
        thumb = crop_to(load_art(stem), 60, 46)
        img.paste(thumb, (cx, cy + 2))
        tx = cx + 70
        tw = col_w - 70
        d.text((tx, cy), kick, font=f_kick, fill=REGION[region])
        lines = wrap(d, head, f_head, tw)
        y = cy + 15
        for ln in lines[:2]:
            d.text((tx, y), ln, font=f_head, fill=INK)
            y += 18
        if len(lines) > 2:
            print(f"WARNING: headline overflows 2 lines: {head}")
        deck_lines = wrap(d, deck, f_deck, tw)
        if len(deck_lines) > 1:
            print(f"WARNING: deck overflows 1 line: {deck}")
        for ln in deck_lines[:1]:
            d.text((tx, y), ln, font=f_deck, fill=MUTED)
            y += 15
        if y > cy + 72:
            print(f"WARNING: grid cell {i} overflows to y={y} (row {cy})")
    d.rectangle([24, 786, 1000, 787], fill=INK)


def draw_also(d):
    f_head = font(SANS_B, 15)
    d.text((24, 796), "ALSO IN THE WORLD", font=f_head, fill=INK)
    f_note = font(SANS, 11)
    note = "All events reported Thursday 26 November 2026"
    d.text((1000 - d.textlength(note, font=f_note), 798), note,
           font=f_note, fill=MUTED)
    d.rectangle([24, 818, 1000, 819], fill=INK)
    f_kick = font(SANS_B, 12)
    f_text = font(SANS, 12)
    col_x = [24, 512]
    col_w = 476
    for i, (kick, text) in enumerate(ALSO):
        cx = col_x[i // 11]
        cy = 830 + (i % 11) * 18
        d.text((cx, cy), kick, font=f_kick, fill=INK)
        kw = d.textlength(kick, font=f_kick)
        line = f" \u2014 {text}"
        if d.textlength(line, font=f_text) > col_w - kw:
            print(f"WARNING: ALSO line too long: {kick} {text}")
        d.text((cx + kw, cy), line, font=f_text, fill=INK)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_hero(img, d)
    draw_grid(img, d)
    draw_also(d)
    img.save(OUT, "PNG", optimize=True, compress_level=9)
    return OUT


if __name__ == "__main__":
    path = render()
    print(f"wrote {path} ({path.stat().st_size} bytes)")
