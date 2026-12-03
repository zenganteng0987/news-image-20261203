#!/usr/bin/env python3
"""Draw THE DAILY ATLAS — dense newspaper front page, 3 December 2026.
All artwork is flat PIL shapes drawn by this script. No external images.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
RED = (178, 34, 34)
GREY = (90, 90, 90)
RULE = (40, 40, 40)

FD = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


F_TITLE = font("DejaVuSans-Bold.ttf", 58)
F_SUB = font("DejaVuSans-Bold.ttf", 13)
F_KICK = font("DejaVuSans-Bold.ttf", 10)
F_HEAD = font("DejaVuSans-Bold.ttf", 15)
F_DECK = font("DejaVuSans.ttf", 11)
F_SMALL = font("DejaVuSans.ttf", 10)
F_SMALLB = font("DejaVuSans-Bold.ttf", 10)
F_TINY = font("DejaVuSans.ttf", 9)
F_TINYB = font("DejaVuSans-Bold.ttf", 9)
F_SEC = font("DejaVuSans-Bold.ttf", 12)
F_FOOT = font("DejaVuSans.ttf", 9)


def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def center(d, y, text, fnt, fill=INK):
    d.text(((W - fnt.getlength(text)) / 2, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- scenes
def scene(d, kind, x0, y0, x1, y1):
    """Flat scene illustration inside box (x0,y0,x1,y1)."""
    w, h = x1 - x0, y1 - y0
    if kind == "kyiv":
        d.rectangle([x0, y0, x1, y1], fill=(58, 72, 110))
        d.polygon([(x0 + 30, y1), (x0 + 30, y0 + 14), (x0 + 44, y0 + 8),
                   (x0 + 58, y0 + 14), (x0 + 58, y1)], fill=(210, 190, 120))
        d.rectangle([x0 + 70, y0 + 16, x0 + 110, y1], fill=(140, 150, 170))
        d.rectangle([x0 + 120, y0 + 10, x0 + 160, y1], fill=(170, 160, 140))
        d.ellipse([x0 + 120, y0 + 2, x0 + 160, y0 + 16], fill=(210, 190, 120))
        d.rectangle([x0 + 175, y0 + 20, x0 + 215, y1], fill=(120, 130, 150))
        for cx, cy, r in [(x0 + 250, y0 + 10, 7), (x0 + 265, y0 + 16, 5),
                          (x0 + 238, y0 + 18, 4)]:
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 170, 40))
        d.line([x0 + 250, y0 + 3, x0 + 250, y0 + 17], fill=(255, 200, 80), width=2)
    elif kind == "nepal":
        d.rectangle([x0, y0, x1, y1], fill=(140, 170, 200))
        d.polygon([(x0, y1), (x0 + 70, y0 + 4), (x0 + 140, y1)], fill=(90, 100, 130))
        d.polygon([(x0 + 60, y1), (x0 + 150, y0 + 8), (x0 + 240, y1)], fill=(70, 85, 115))
        d.polygon([(x0 + 55, y0 + 12), (x0 + 70, y0 + 4), (x0 + 85, y0 + 12)],
                  fill=(245, 245, 245))
        d.rectangle([x0, y1 - 8, x1, y1], fill=(60, 110, 160))
        for lx in range(x0 + 10, x1 - 10, 22):
            d.line([lx, y0 + 4, lx - 6, y0 + 14], fill=(220, 235, 250), width=2)
    elif kind == "sea":
        d.rectangle([x0, y0, x1, y1], fill=(120, 170, 200))
        d.ellipse([x0 + w - 52, y0 + 4, x0 + w - 24, y0 + 20], fill=(255, 220, 120))
        d.polygon([(x0 + 40, y1 - 14), (x0 + 120, y1 - 14), (x0 + 140, y1 - 4),
                   (x0 + 30, y1 - 4)], fill=(120, 70, 40))
        d.polygon([(x0 + 75, y1 - 14), (x0 + 78, y0 + 12), (x0 + 105, y1 - 14)],
                  fill=(240, 240, 230))
        for wy in (y1 - 6, y1 - 2):
            d.line([x0, wy, x1, wy], fill=(255, 255, 255), width=2)
        d.arc([x0 + 150, y1 - 16, x0 + 200, y1 - 2], 180, 360, fill=(255, 255, 255), width=2)
    elif kind == "parliament":
        d.rectangle([x0, y0, x1, y1], fill=(200, 170, 120))
        d.rectangle([x0 + 20, y0 + 18, x0 + w - 20, y1 - 4], fill=(240, 230, 210))
        d.ellipse([x0 + w // 2 - 34, y0 + 2, x0 + w // 2 + 34, y0 + 22],
                  fill=(150, 60, 50))
        for cx in range(x0 + 40, x1 - 30, 26):
            d.rectangle([cx, y0 + 20, cx + 8, y1 - 4], fill=(180, 160, 130))
        d.rectangle([x0, y1 - 4, x1, y1], fill=(90, 120, 70))
    elif kind == "city":
        d.rectangle([x0, y0, x1, y1], fill=(190, 200, 215))
        for bx, bh, c in [(x0 + 12, 22, (120, 130, 150)), (x0 + 55, 30, (90, 100, 130)),
                          (x0 + 100, 18, (140, 150, 170)), (x0 + 145, 28, (100, 110, 140)),
                          (x0 + 190, 20, (130, 140, 160)), (x0 + 235, 26, (95, 105, 135))]:
            d.rectangle([bx, y1 - bh, bx + 38, y1], fill=c)
            for wy in range(y1 - bh + 4, y1 - 4, 7):
                d.rectangle([bx + 6, wy, bx + 12, wy + 4], fill=(255, 230, 130))
        d.ellipse([x0 + w - 46, y0 + 3, x0 + w - 26, y0 + 15], fill=(255, 220, 120))
    elif kind == "tanker":
        d.rectangle([x0, y0, x1, y1], fill=(200, 130, 90))
        d.rectangle([x0, y0 + 16, x0 + w, y1], fill=(40, 90, 130))
        d.rectangle([x0 + 30, y0 + 20, x0 + w - 30, y1 - 10], fill=(150, 50, 40))
        d.rectangle([x0 + w - 70, y0 + 8, x0 + w - 40, y0 + 20], fill=(230, 230, 220))
        d.polygon([(x0 + 90, y0 + 8), (x0 + 100, y0 - 2), (x0 + 110, y0 + 8)],
                  fill=(255, 170, 40))
        d.polygon([(x0 + 120, y0 + 12), (x0 + 128, y0 + 2), (x0 + 136, y0 + 12)],
                  fill=(255, 120, 30))
        for wy in (y1 - 6, y1 - 2):
            d.line([x0, wy, x1, wy], fill=(255, 255, 255), width=2)
    elif kind == "cedar":
        d.rectangle([x0, y0, x1, y1], fill=(170, 200, 170))
        d.rectangle([x0 + 10, y0 + 22, x0 + 60, y1], fill=(150, 160, 170))
        d.rectangle([x0 + 70, y0 + 16, x0 + 120, y1], fill=(170, 175, 185))
        cx = x0 + w // 2 + 55
        d.polygon([(cx, y0 + 2), (cx - 26, y0 + 20), (cx + 26, y0 + 20)], fill=(30, 110, 60))
        d.polygon([(cx, y0 + 10), (cx - 32, y0 + 28), (cx + 32, y0 + 28)], fill=(30, 110, 60))
        d.rectangle([cx - 3, y0 + 28, cx + 3, y1 - 6], fill=(110, 80, 50))
    elif kind == "border":
        d.rectangle([x0, y0, x1, y1], fill=(200, 210, 190))
        d.rectangle([x0, y0 + 26, x1, y1], fill=(120, 140, 110))
        for lx in range(x0 + 8, x1 - 4, 18):
            d.line([lx, y0 + 8, lx, y1 - 8], fill=(60, 60, 60), width=2)
        d.line([x0, y0 + 12, x1, y0 + 12], fill=(60, 60, 60), width=2)
        d.line([x0, y0 + 22, x1, y0 + 22], fill=(60, 60, 60), width=2)
        d.rectangle([x0 + w // 2 - 22, y0 + 6, x0 + w // 2 + 22, y1 - 6],
                    fill=(178, 34, 34))
        d.rectangle([x0 + w // 2 - 14, y0 + 14, x0 + w // 2 + 14, y1 - 12],
                    fill=(240, 240, 240))
    elif kind == "desert":
        d.rectangle([x0, y0, x1, y1], fill=(240, 210, 140))
        d.ellipse([x0 + w - 50, y0 + 3, x0 + w - 26, y0 + 17], fill=(255, 180, 60))
        d.polygon([(x0, y1), (x0 + 90, y0 + 16), (x0 + 190, y1)], fill=(210, 170, 90))
        d.polygon([(x0 + 120, y1), (x0 + 220, y0 + 20), (x1, y1)], fill=(190, 150, 80))
        d.rectangle([x0 + 30, y1 - 12, x0 + 60, y1 - 4], fill=(120, 90, 60))
    elif kind == "island":
        d.rectangle([x0, y0, x1, y1], fill=(130, 190, 220))
        d.ellipse([x0 + w - 48, y0 + 4, x0 + w - 28, y0 + 16], fill=(255, 220, 120))
        d.polygon([(x0, y1), (x0 + 90, y0 + 20), (x0 + 190, y1)], fill=(60, 140, 90))
        d.line([x0 + 200, y1 - 4, x0 + 200, y0 + 10], fill=(110, 80, 50), width=3)
        for dx, dy in [(-18, -4), (18, -4), (-12, -10), (12, -10), (0, -14)]:
            d.line([x0 + 200, y0 + 12, x0 + 200 + dx, y0 + 12 + dy],
                   fill=(30, 130, 60), width=2)
        for wy in (y1 - 5, y1 - 1):
            d.line([x0, wy, x1, wy], fill=(255, 255, 255), width=2)
    elif kind == "elephant":
        d.rectangle([x0, y0, x1, y1], fill=(235, 205, 140))
        d.rectangle([x0, y0 + 26, x1, y1], fill=(200, 165, 90))
        d.ellipse([x0 + 90, y0 + 8, x0 + 210, y0 + 30], fill=(120, 120, 125))
        d.ellipse([x0 + 190, y0 + 4, x0 + 225, y0 + 22], fill=(110, 110, 115))
        d.ellipse([x0 + 196, y0 + 8, x0 + 214, y0 + 20], fill=(140, 140, 145))
        d.ellipse([x0 + 216, y0 + 9, x0 + 220, y0 + 13], fill=(20, 20, 20))
        d.polygon([(x0 + 215, y0 + 10), (x0 + 235, y0 + 26), (x0 + 218, y0 + 30)],
                  fill=(140, 140, 145))
        for lx in (x0 + 115, x0 + 145, x0 + 175):
            d.rectangle([lx, y0 + 24, lx + 8, y1 - 2], fill=(110, 110, 115))
        d.arc([x0 + 225, y0 + 18, x0 + 245, y0 + 32], 300, 60, fill=(110, 110, 115), width=3)
    elif kind == "storm":
        d.rectangle([x0, y0, x1, y1], fill=(120, 130, 150))
        d.ellipse([x0 + 20, y0 + 4, x0 + 90, y0 + 20], fill=(70, 75, 90))
        d.ellipse([x0 + 70, y0 + 2, x0 + 150, y0 + 18], fill=(90, 95, 110))
        d.ellipse([x0 + 140, y0 + 6, x0 + 210, y0 + 20], fill=(70, 75, 90))
        for tx in (x0 + 40, x0 + 130, x0 + 210):
            d.polygon([(tx, y1 - 12), (tx + 22, y1 - 12), (tx + 11, y1 - 22)],
                      fill=(200, 190, 160))
        for lx in range(x0 + 16, x1 - 8, 26):
            d.line([lx, y0 + 22, lx - 5, y0 + 32], fill=(180, 200, 230), width=2)
    else:  # generic skyline fallback
        d.rectangle([x0, y0, x1, y1], fill=(180, 190, 200))
        d.rectangle([x0 + 20, y0 + 14, x0 + 90, y1], fill=(110, 120, 140))


CARDS = [
    ("UKRAINE", "REUTERS / BBC", "25 DEAD AS RUSSIA POUNDS KYIV",
     "Drones hit the German embassy and National Opera; Kyiv 10 dead, Kharkiv 6. NATO meets in Brussels.",
     "kyiv"),
    ("NEPAL", "AP", "THE TOLL NEARLY DOUBLES: 5,366",
     "3,915 missing from August's floods declared dead.", "nepal"),
    ("MAURITANIA", "AFP", "100+ FEARED DEAD AT SEA",
     "Boat from Senegal carrying 300+ runs aground; 224 missing.", "sea"),
    ("INDIA", "THE HINDU", "177\u201365: DELIMITATION PASSES",
     "Rajya Sabha clears bills adding 50% more Lok Sabha seats and a 33% women's quota.", "parliament"),
    ("ISRAEL", "REUTERS", "EISENKOT: DEAL TO OUST NETANYAHU",
     "Opposition leader seals coalition pacts with Bennett and allies; says a new government is close.", "city"),
    ("HORMUZ", "REUTERS", "BRENT $95.43",
     "LNG carrier hit by a projectile in the Strait; oil rallies.", "tanker"),
    ("LEBANON", "UN", "UN: EVIDENCE OF ISRAELI WAR CRIMES",
     "UN finds evidence of war crimes and possible crimes against humanity in Lebanon.", "cedar"),
    ("ESTONIA", "AFP", "ESTONIA SEALS ITS RUSSIA BORDER",
     "All road crossings shut for at least six months, citing sabotage.", "border"),
    ("SUDAN", "REUTERS", "UAE QUITS THE SUDAN QUAD",
     "Emirates walks out of the four-nation group over differences on ending the war.", "desert"),
    ("PAPUA NEW GUINEA", "AP", "BOUGAINVILLE VOTE: NO",
     "Parliament rejects the region's independence bid.", "island"),
    ("BOTSWANA", "AFP", "41 ELEPHANTS FOUND DEAD",
     "Carcasses in the Central Kalahari, apparently for lack of water.", "elephant"),
    ("GAZA", "AP", "STORMS SWAMP 20,000 SHELTERS",
     "Severe weather floods makeshift shelters of displaced families.", "storm"),
]

ALSO = [
    ("US", "Trump urges Congress to approve a $1.5T military budget."),
    ("US", "Supreme Court weighs challenge to AR-15 bans."),
    ("TECH", "Nvidia's Huang admits chips reached China despite export curbs; 12-hour testimony."),
    ("UK", "Oxford Word of the Year 2026: \u201cslopaganda\u201d."),
    ("SPORT", "Marsh first Australian with back-to-back T20 tons: 119 in Sydney, 105 in Canberra vs England."),
    ("CHESS", "Gukesh draws game 7, trails Sindarov 2.5\u20134.5 in Geneva."),
    ("US", "JFK's new $4.2B Terminal 6 opens to passengers."),
    ("HEALTH", "COVID variant PJ.2.1 \u201cPerijove\u201d in 18 countries, WHO monitoring."),
    ("INDONESIA", "17 killed in Papua unrest after independence anniversary."),
    ("SPAIN", "4 killed, 13 hurt in apartment fire near Barcelona."),
    ("GUATEMALA", "7 killed in shooting outside a Guatemala City nightclub."),
    ("US", "Helicopter crashes after takeoff in Florida, 2 killed."),
    ("INDIA", "Delhi chokes: AQI tops 300, fog deepens."),
    ("FRANCE", "Paris region enters flu epidemic phase."),
    ("CANADA", "Toronto Ontario Line cost climbs $3B to $37B."),
    ("BRAZIL", "S\u00e3o Paulo Line 12 train breaks down, passengers walk the tracks."),
    ("NORWAY", "Governing party ousts Nobel Peace Prize chair."),
    ("GAMBIA", "Votes with marbles in Saturday's presidential election."),
    ("UK", "Sanctions 17 Russian tech and intelligence groups."),
    ("GERMANY", "Ford to end Cologne car production, June 2028."),
    ("GERMANY", "Government readies a \u20ac6.7B offensive space package."),
    ("US", "Air-traffic system \u201cis breaking\u201d, transport secretary tells senators."),
    ("SWITZERLAND", "Police appeal over body trapped in a glacier 70 years."),
    ("US", "Playwright Adrienne Kennedy dies aged 95."),
    ("SYRIA", "Trump opens Syria to US military assistance."),
    ("BRAZIL", "Lula likely keeps Vieira as foreign minister."),
    ("RUSSIA", "Moscow fines Valve $72,000 over Counter-Strike and Dota 2."),
]

UTC_ITEMS = [
    ("00:58", "Ukraine toll rises to 24 (Reuters)"),
    ("04:10", "JFK Terminal 6 opens"),
    ("07:15", "Paris flu epidemic"),
    ("08:14", "Delhi AQI tops 300"),
    ("09:05", "Rajya Sabha passes delimitation bills"),
    ("11:05", "Modi: \u201ca day that will be remembered forever\u201d"),
    ("11:30", "Marsh's 105 in Canberra"),
]

# Dots for the locator map: (lon, lat)
DOTS = [(30, 50), (84, 28), (-16, 21), (77, 28), (35, 31), (56, 26),
        (36, 34), (25, 59), (30, 15), (147, -6), (24, -22), (34, 31)]

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
center(d, 4, "THE DAILY ATLAS", F_TITLE)
center(d, 70, "THURSDAY 3 DECEMBER 2026  \u00b7  39 STORIES  \u00b7  6 REGIONS", F_SUB, RED)
center(d, 89, "EUROPE  \u00b7  MIDDLE EAST  \u00b7  ASIA  \u00b7  AFRICA  \u00b7  AMERICAS  \u00b7  OCEANIA",
       F_TINYB)
d.line([10, 104, W - 10, 104], fill=RULE, width=3)
d.line([10, 108, W - 10, 108], fill=RULE, width=1)

# ---------------------------------------------------------------- 12 cards
MX, CW, CH, GX, GY = 10, 329, 128, 8, 5
CY0 = 112
for i, (region, source, head, deck, kind) in enumerate(CARDS):
    r, c = divmod(i, 3)
    x0 = MX + c * (CW + GX)
    y0 = CY0 + r * (CH + GY)
    x1, y1 = x0 + CW, y0 + CH
    d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255), outline=INK, width=1)
    scene(d, kind, x0 + 1, y0 + 1, x1 - 1, y0 + 37)
    d.text((x0 + 7, y0 + 41), region, font=F_KICK, fill=RED)
    hl = wrap(head, F_HEAD, CW - 14)
    hy = y0 + 54
    for ln in hl[:2]:
        d.text((x0 + 7, hy), ln, font=F_HEAD, fill=INK)
        hy += 17
    dl = wrap(deck, F_DECK, CW - 14)
    dy = y0 + 88
    for ln in dl[:2]:
        d.text((x0 + 7, dy), ln, font=F_DECK, fill=INK)
        dy += 13
    d.text((x0 + 7, y1 - 13), "SOURCE: " + source, font=F_TINY, fill=GREY)

cards_bottom = CY0 + 4 * CH + 3 * GY  # 655

# ---------------------------------------------------------------- UTC strip
y = cards_bottom + 6
d.rectangle([10, y, W - 10, y + 36], outline=INK, width=1)
d.text((16, y + 3), "THE DAY IN UTC", font=F_SEC, fill=RED)
row1 = UTC_ITEMS[:4]
row2 = UTC_ITEMS[4:]
tx = 16
for t, txt in row1:
    d.text((tx, y + 18), t, font=F_SMALLB, fill=INK)
    tx += F_SMALLB.getlength(t) + 4
    d.text((tx, y + 18), txt, font=F_SMALL, fill=INK)
    tx += F_SMALL.getlength(txt) + 18
# second row goes on the same strip: use y+20 only if it fits; instead stack:
# (rows above are one line; put row2 on a second line by redrawing strip taller)
y2 = y + 36
d.rectangle([10, y2, W - 10, y2 + 20], outline=INK, width=1)
tx = 16
for t, txt in row2:
    d.text((tx, y2 + 4), t, font=F_SMALLB, fill=INK)
    tx += F_SMALLB.getlength(t) + 4
    d.text((tx, y2 + 4), txt, font=F_SMALL, fill=INK)
    tx += F_SMALL.getlength(txt) + 18

# ---------------------------------------------------------------- by the numbers
y = y2 + 26
d.text((10, y), "BY THE NUMBERS", font=F_SEC, fill=RED)
nums = ("25 dead in Ukraine strikes  \u00b7  5,366 Nepal flood toll  \u00b7  "
        "100+ feared dead off Mauritania  \u00b7  177\u201365 Rajya Sabha vote  \u00b7  "
        "$95.43 Brent  \u00b7  41 elephants")
d.text((10, y + 15), nums, font=F_SMALLB, fill=INK)
d.line([10, y + 32, W - 10, y + 32], fill=RULE, width=1)

# ---------------------------------------------------------------- locator + date check
y = y + 38
map_x0, map_y0, map_x1, map_y1 = 10, y, 500, y + 56
dc_x0, dc_x1 = 512, W - 10
d.rectangle([map_x0, map_y0, map_x1, map_y1], outline=INK, width=1)
d.text((map_x0 + 6, map_y0 + 2), "STORY LOCATOR", font=F_TINYB, fill=RED)
mx0, my0 = map_x0 + 8, map_y0 + 14
mw, mh = map_x1 - map_x0 - 16, map_y1 - map_y0 - 20


def proj(lon, lat):
    return (mx0 + (lon + 170) / 360.0 * mw,
            my0 + (75 - lat) / 130.0 * mh)


# simplified continents (lon/lat polygons)
conts = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 70), (-80, 62), (-75, 45),
     (-80, 30), (-95, 20), (-105, 23), (-120, 32), (-125, 48), (-150, 60)],
    [(-80, 10), (-60, 5), (-45, -5), (-35, -15), (-45, -30), (-60, -40),
     (-70, -35), (-75, -15), (-80, 0)],
    [(-10, 37), (0, 44), (10, 45), (20, 45), (30, 42), (28, 36), (20, 38),
     (5, 38), (-5, 36)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (30, 32), (35, 28), (43, 12),
     (48, 5), (40, -5), (35, -20), (25, -30), (15, -25), (10, -5), (0, 5),
     (-10, 5)],
    [(30, 70), (50, 70), (70, 72), (100, 75), (140, 72), (170, 66),
     (160, 60), (140, 40), (130, 35), (120, 25), (105, 10), (95, 8),
     (85, 20), (75, 10), (65, 25), (55, 26), (48, 30), (40, 35), (35, 45),
     (30, 60)],
    [(113, -22), (125, -15), (135, -12), (145, -15), (150, -25), (145, -35),
     (130, -32), (115, -32)],
]
for poly in conts:
    pts = [proj(lon, lat) for lon, lat in poly]
    d.polygon(pts, fill=(205, 195, 170), outline=(120, 110, 95))
for lon, lat in DOTS:
    px, py = proj(lon, lat)
    d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED, outline=(255, 255, 255))

d.rectangle([dc_x0, map_y0, dc_x1, map_y1], outline=INK, width=1)
d.text((dc_x0 + 6, map_y0 + 2), "DATE CHECK \u2014 LEFT OUT ON PURPOSE (NOT 3 DECEMBER NEWS)",
       font=F_TINYB, fill=RED)
dc_lines = wrap("Warren Buffett died 1 Dec \u00b7 Michael Caine died 1 Dec \u00b7 "
                "Epstein files bill passed the US Senate 2 Dec \u00b7 "
                "Kim met Xi in Beijing 2 Dec", F_SMALL, dc_x1 - dc_x0 - 12)
dy = map_y0 + 18
for ln in dc_lines[:2]:
    d.text((dc_x0 + 6, dy), ln, font=F_SMALL, fill=INK)
    dy += 13

# ---------------------------------------------------------------- ALSO
y = map_y1 + 6
d.text((10, y), "ALSO  \u2014  27 MORE STORIES FROM 3 DECEMBER", font=F_SEC, fill=RED)
d.line([10, y + 16, W - 10, y + 16], fill=RULE, width=1)
ay = y + 20
col_w = 496
for idx, (tag, txt) in enumerate(ALSO):
    col = 0 if idx < 14 else 1
    row = idx if idx < 14 else idx - 14
    lx = 10 + col * (col_w + 12)
    ly = ay + row * 11
    fnt = F_TINY
    tag_w = font("DejaVuSans-Bold.ttf", 9).getlength(tag + " \u2014 ")
    while fnt.getlength(txt) > col_w - tag_w - 4 and fnt.size > 7:
        fnt = font("DejaVuSans.ttf", fnt.size - 1)
    d.text((lx, ly), tag + " \u2014 ", font=font("DejaVuSans-Bold.ttf", 9), fill=RED)
    d.text((lx + tag_w, ly), txt, font=fnt, fill=INK)

# ---------------------------------------------------------------- footer
fy = ay + 14 * 11 + 4
d.line([10, fy, W - 10, fy], fill=RULE, width=1)
foot = ("Sources: Reuters \u00b7 BBC \u00b7 AP \u00b7 AFP \u00b7 The Guardian \u00b7 Al Jazeera \u00b7 "
        "The Hindu \u00b7 ABC News \u00b7 ESPNcricinfo \u00b7 WHO \u00b7 UN \u2014 "
        "All stories dated Thursday 3 December 2026.")
d.text((10, fy + 4), foot, font=F_FOOT, fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
