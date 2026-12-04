#!/usr/bin/env python3
"""THE DAILY ATLAS - 3 December 2026. Fresh V2 renderer, Pillow only."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231); INK = (26, 26, 46); NAVY = (22, 40, 63)
RED = (179, 53, 43); WHITE = (255, 253, 246); GREY = (92, 92, 102)
LIGHT = (232, 222, 198); SKY = (174, 205, 224); ORANGE = (232, 119, 34)
GREEN = (46, 125, 82); GOLD = (240, 196, 69); PINK = (246, 217, 212)
TEAL = (22, 110, 110); BROWN = (146, 96, 54)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    try: return ImageFont.truetype(FD + name, size)
    except Exception: return ImageFont.load_default()
def serif(b, s): return F("DejaVuSerif-Bold.ttf" if b else "DejaVuSerif.ttf", s)
def sans(b, s): return F("DejaVuSans-Bold.ttf" if b else "DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")

def tw(txt, f):
    b = d.textbbox((0, 0), txt, font=f); return b[2] - b[0]
def text(x, y, txt, f, fill=INK, anchor=None):
    d.text((x, y), txt, font=f, fill=fill, anchor=anchor)
def wrap(txt, f, maxw):
    out, cur = [], ""
    for w_ in txt.split():
        t = (cur + " " + w_).strip()
        if tw(t, f) <= maxw or not cur: cur = t
        else: out.append(cur); cur = w_
    if cur: out.append(cur)
    return out
def block(x, y, txt, f, maxw, lh, fill=INK, maxlines=3):
    for i, ln in enumerate(wrap(txt, f, maxw)[:maxlines]):
        text(x, y + i * lh, ln, f, fill)
    return y + min(len(wrap(txt, f, maxw)), maxlines) * lh
def trunc(txt, f, maxw):
    if tw(txt, f) <= maxw: return txt
    while txt and tw(txt + "...", f) > maxw: txt = txt[:-1]
    return txt.strip() + "..."
def rect(x, y, x2, y2, fill, outline=None, width=1):
    d.rectangle([x, y, x2, y2], fill=fill, outline=outline, width=width)
def circ(cx, cy, r, fill, outline=None, width=1):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=outline, width=width)
def line(points, fill, width=2): d.line(points, fill=fill, width=width, joint="curve")
def poly(points, fill): d.polygon(points, fill=fill)

# ---------------- MASTHEAD ----------------
rect(0, 0, W, 106, NAVY)
text(16, 7, "THE DAILY ATLAS  ·  ALL TIMES UTC", sans(True, 10), (255, 220, 130))
text(W - 16, 7, "29 SOURCED STORIES  ·  13 DRAWN SCENES", sans(True, 10), (200, 215, 235), anchor="ra")
text(16, 26, "Thursday 3 December 2026", serif(True, 44), WHITE)
text(16, 80, "Kyiv mall strike  ·  November breaches 2°C  ·  Kim ends China visit  ·  224 feared dead off Mauritania",
     sans(True, 11), (235, 225, 200))
rect(0, 106, W, 110, RED)

# ---------------- NUMBERS STRIP ----------------
nums = [("25", "killed across Ukraine"), ("+2.05°C", "November heat"),
        ("224", "feared dead off Mauritania"), ("3,915", "Nepal missing declared dead"),
        ("550→850", "India parliament seats"), ("181,000", "US jobless claims · lowest since 1969")]
text(16, 116, "THURSDAY IN NUMBERS", sans(True, 9), RED)
nx = 16
for i, (big, lab) in enumerate(nums):
    bw = 162 if i < 5 else 172
    if i: line([(nx - 5, 136), (nx - 5, 158)], (190, 180, 155), 1)
    text(nx, 130, big, serif(True, 21), NAVY)
    block(nx, 154, lab, sans(False, 7), bw - 8, 9, GREY, 2)
    nx += bw + 2
line([(14, 172), (W - 14, 172)], INK, 2)

# ---------------- CARD DATA ----------------
WHY = {1: "WHY IT MATTERS: Third straight day of daytime strikes, right after an all-clear.",
       2: "WHY IT MATTERS: One month is not the Paris average — but the margin keeps shrinking.",
       3: "WHY IT MATTERS: State legislatures must still ratify the bill for India's voters."}
# n,kicker,headline,dek,chip,source,status
CARDS = [
 (1,"UKRAINE · WAR","Russian drone strikes Kyiv shopping mall, killing four","A daytime drone hit Obolon's Oasis mall minutes after an all-clear; officials say 30+ were hurt in Kyiv.","4 KILLED","The Guardian · Kyiv Independent","CONFIRMED"),
 (2,"GLOBAL · CLIMATE","November crosses 2°C heat mark for first time","Preliminary Copernicus data puts November 2.05°C above pre-industrial levels — a first for any month."," +2.05°C","AFP · The Guardian","CONFIRMED"),
 (3,"INDIA · PARLIAMENT","India's upper house backs bill to enlarge parliament","Lawmakers voted 177–65 to allow the lower house to grow to 850 seats before 2029 elections.","550 → 850","The Hindu · DD News","CONFIRMED"),
 (4,"CHINA · N. KOREA","Kim Jong Un wraps three-day China visit","Tours Tianjin port and a smart factory before boarding his armoured train home; first trip billed a 'state visit'.","VISIT ENDS","AP · Korea Herald","CONFIRMED"),
 (5,"US · ECONOMY","US jobless claims fall to lowest since 1969","Weekly filings dropped to 181,000, showing a surprisingly tight labor market despite layoff headlines.","SINCE 1969","US Labor · Business Times","OFFICIAL"),
 (6,"AFRICA · MIGRATION","Up to 224 feared dead off Mauritania","A boat from Senegal carrying some 395 people ran aground; 171 survived. Toll disputed.","224 FEARED","AFP","REPORTED"),
 (7,"NEPAL · DISASTER","Nepal lists 3,915 flood missing as dead","Officials formally classify 3,292 Nepalis and 623 foreigners from August's glacier flood as dead.","3,915 DEAD","CNN · AP","CONFIRMED"),
 (8,"GAZA · HUMANITARIAN","Winter storm floods 67 Gaza tent camps","Heavy rain swamped displaced shelters, affecting 4,902 families across the strip.","4,902 FAMILIES","Anadolu · Save the Children","REPORTED"),
 (9,"SPACE · SCIENCE","NASA Europa Clipper completes Earth flyby","Passed ~3,200 km over Africa at 20:14 UTC, calibrating nine instruments toward Jupiter.","20:14 UTC","NASA · Wash. Post","OFFICIAL"),
 (10,"EUROPE · DIPLOMACY","EU ministers agree to curb Russian visas","Eight-step plan cuts non-essential Russian travel across Europe to a minimum.","8 STEPS","EU Council · Kyiv Ind.","OFFICIAL"),
 (11,"US · TECH","US Senate questions Nvidia chief on chips","Huang vows probe into China chip diversion, warns blunt bans aid rivals.","CHINA CHIPS","US Senate · Wash. Post","CONFIRMED"),
 (12,"AFRICA · HUMANITARIAN","Rebels force 1,700+ to flee eastern DR Congo","At least 1,725 crossed from South Kivu into Burundi in 72 hours, IRC says.","1,725 FLED","IRC · ICRC","REPORTED"),
 (13,"AUSTRALIA · DISASTER","M5.3 quake shakes Queensland coast","Shallow offshore tremor off Mackay rattled 1,100 km of coast; no tsunami threat.","M5.3 QUAKE","Geosci. Aust. · New Daily","OFFICIAL"),
]
# fix chip 2 leading space
CARDS[1] = CARDS[1][:4] + ("+2.05°C",) + CARDS[1][5:]

def scene(n, x, y, w, h):
    """Specific flat editorial scene inside rect (x,y,w,h)."""
    x2, y2 = x + w, y + h
    if n == 1:  # mall, drone, explosion, fire truck
        rect(x, y, x2, y2, (205, 220, 232))
        rect(x + 18, y + h * 0.34, x2 - 52, y2 - 8, (226, 228, 230), INK, 1)
        for i in range(5): rect(x + 28 + i * 26, y + h * 0.44, x + 44 + i * 26, y + h * 0.60, SKY, NAVY, 1)
        poly([(x + w * 0.62, y + 8), (x + w * 0.74, y + 16), (x + w * 0.62, y + 24), (x + w * 0.56, y + 16)], INK)
        line([(x + w * 0.56, y + 18), (x + w * 0.40, y + h * 0.48)], RED, 2)
        for dx, dy, r in [(0, 0, 13), (10, -5, 9), (-10, -4, 8)]:
            circ(x + w * 0.42 + dx, y2 - 16 + dy, r, ORANGE); circ(x + w * 0.42 + dx, y2 - 16 + dy, r // 2, GOLD)
        rect(x + 6, y2 - 18, x + 38, y2 - 6, RED, INK, 1); circ(x + 13, y2 - 5, 3, INK); circ(x + 31, y2 - 5, 3, INK)
    elif n == 2:  # rising bars + thermometer
        rect(x, y, x2, y2, NAVY)
        for i, bh in enumerate([0.25, 0.35, 0.45, 0.55, 0.68, 0.82, 0.97]):
            bx = x + 14 + i * (w * 0.62 / 7)
            rect(bx, y2 - 8 - bh * (h - 18), bx + w * 0.062, y2 - 8, ORANGE if i > 3 else GOLD)
        tx = x2 - 34; rect(tx, y + 8, tx + 10, y2 - 16, WHITE, INK, 1); rect(tx + 1, y + h * 0.35, tx + 9, y2 - 17, RED)
        circ(tx + 5, y2 - 11, 9, RED, INK, 1)
    elif n == 3:  # parliament dome + seat arc
        rect(x, y, x2, y2, (250, 235, 200))
        circ(x + w * 0.30, y + h * 0.52, h * 0.30, (216, 164, 94), INK, 1)
        rect(x + w * 0.10, y + h * 0.52, x + w * 0.50, y2 - 6, (238, 220, 175), INK, 1)
        rect(x + w * 0.285, y + 6, x + w * 0.315, y + h * 0.24, INK); poly([(x + w * 0.315, y + 7), (x + w * 0.37, y + 11), (x + w * 0.315, y + 15)], RED)
        import math
        for ring, cnt in [(26, 9), (36, 12), (46, 15)]:
            for i in range(cnt):
                a = math.pi * (0.08 + 0.84 * i / max(cnt - 1, 1))
                circ(x + w * 0.72 + ring * math.cos(a) * 1.25, y2 - 8 - ring * math.sin(a) * 0.72, 2, NAVY)
    elif n == 4:  # armoured train, flags, mountain
        rect(x, y, x2, y2, (198, 224, 205))
        poly([(x, y2 - 14), (x + w * 0.35, y + 8), (x + w * 0.62, y2 - 14)], (150, 170, 155))
        poly([(x + w * 0.35, y + 8), (x + w * 0.42, y + 18), (x + w * 0.28, y + 18)], WHITE)
        rect(x + 10, y2 - 30, x2 - 30, y2 - 12, (38, 92, 58), INK, 1)
        for i in range(6): rect(x + 18 + i * ((w - 60) / 6), y2 - 26, x + 30 + i * ((w - 60) / 6), y2 - 18, GOLD, INK, 1)
        circ(x + 24, y2 - 9, 4, INK); circ(x + 52, y2 - 9, 4, INK); circ(x2 - 48, y2 - 9, 4, INK)
        rect(x2 - 62, y + 7, x2 - 40, y + 19, RED, INK, 1); circ(x2 - 51, y + 13, 3, GOLD)
        rect(x2 - 36, y + 7, x2 - 14, y + 19, WHITE, INK, 1); circ(x2 - 25, y + 13, 4, RED)
    elif n == 5:  # falling bars + dashed trend
        rect(x, y, x2, y2, (228, 240, 226))
        pts = []
        for i, bh in enumerate([0.85, 0.72, 0.60, 0.47, 0.34, 0.22]):
            bx = x + 14 + i * (w - 28) / 6
            rect(bx, y2 - 8 - bh * (h - 16), bx + (w - 28) / 9, y2 - 8, GREEN)
            pts.append((bx + 4, y2 - 12 - bh * (h - 16)))
        for a, b in zip(pts, pts[1:]): line([a, b], RED, 2)
    elif n == 6:  # sea, tilted boat, sun
        rect(x, y, x2, y2, SKY); circ(x2 - 22, y + 13, 8, GOLD, ORANGE, 1)
        poly([(x, y + h * 0.55), (x + w * 0.3, y + h * 0.48), (x + w * 0.6, y + h * 0.56), (x2, y + h * 0.50), (x2, y2), (x, y2)], (64, 120, 165))
        for i in range(4): line([(x + 8 + i * 34, y + h * 0.72), (x + 26 + i * 34, y + h * 0.72)], WHITE, 2)
        poly([(x + w * 0.34, y + h * 0.42), (x + w * 0.62, y + h * 0.50), (x + w * 0.56, y + h * 0.60), (x + w * 0.38, y + h * 0.54)], BROWN)
        line([(x + w * 0.48, y + h * 0.44), (x + w * 0.48, y + h * 0.26)], INK, 2)
    elif n == 7:  # snowy peaks + brown flood river
        rect(x, y, x2, y2, (210, 226, 238))
        for px, pw in [(0.05, 0.42), (0.38, 0.5), (0.68, 0.36)]:
            poly([(x + w * px, y2 - 14), (x + w * (px + pw / 2), y + 6), (x + w * (px + pw), y2 - 14)], (120, 140, 165))
            poly([(x + w * (px + pw / 2) - 9, y + 15), (x + w * (px + pw / 2), y + 6), (x + w * (px + pw / 2) + 9, y + 15), (x + w * (px + pw / 2), y + 20)], WHITE)
        poly([(x, y2), (x + w * 0.3, y2 - 16), (x + w * 0.55, y2 - 6), (x2, y2 - 15), (x2, y2)], BROWN)
    elif n == 8:  # tents, puddles, rain cloud
        rect(x, y, x2, y2, (196, 208, 216))
        d.ellipse([x + w * 0.30, y + 2, x + w * 0.72, y + h * 0.42], fill=(105, 118, 132))
        for i in range(5): line([(x + w * (0.36 + i * 0.08), y + h * 0.40), (x + w * (0.33 + i * 0.08), y + h * 0.56)], (70, 110, 160), 2)
        for tx in [0.06, 0.36, 0.66]:
            poly([(x + w * tx, y2 - 14), (x + w * (tx + 0.13), y + h * 0.52), (x + w * (tx + 0.26), y2 - 14)], (238, 232, 215))
            poly([(x + w * (tx + 0.09), y2 - 14), (x + w * (tx + 0.13), y + h * 0.68), (x + w * (tx + 0.17), y2 - 14)], NAVY)
        d.ellipse([x + 8, y2 - 10, x2 - 8, y2 - 2], fill=(90, 140, 180))
    elif n == 9:  # satellite over earth curve, stars
        rect(x, y, x2, y2, (12, 20, 44))
        for sx, sy in [(0.1, 0.2), (0.3, 0.12), (0.55, 0.22), (0.8, 0.14), (0.92, 0.35), (0.18, 0.42)]:
            circ(x + w * sx, y + h * sy, 1, WHITE)
        d.ellipse([x - w * 0.2, y + h * 0.62, x + w * 1.2, y + h * 1.55], fill=(64, 130, 190), outline=WHITE, width=2)
        rect(x + w * 0.42, y + h * 0.26, x + w * 0.58, y + h * 0.48, GOLD, WHITE, 1)
        rect(x + w * 0.16, y + h * 0.20, x + w * 0.40, y + h * 0.54, (50, 90, 170), WHITE, 1)
        rect(x + w * 0.60, y + h * 0.20, x + w * 0.84, y + h * 0.54, (50, 90, 170), WHITE, 1)
    elif n == 10:  # EU stars circle + no sign on passport
        rect(x, y, x2, y2, (30, 62, 130))
        import math
        for i in range(12):
            a = 2 * math.pi * i / 12
            cx, cy = x + w * 0.30 + 20 * math.cos(a), y + h / 2 + 15 * math.sin(a)
            poly([(cx, cy - 4), (cx + 1.5, cy - 1), (cx + 4, cy - 1), (cx + 2, cy + 1), (cx + 3, cy + 4), (cx, cy + 2), (cx - 3, cy + 4), (cx - 2, cy + 1), (cx - 4, cy - 1), (cx - 1.5, cy - 1)], GOLD)
        rect(x + w * 0.60, y + 8, x + w * 0.82, y2 - 8, (240, 238, 230), INK, 1)
        circ(x + w * 0.71, y + h / 2, 13, None, RED, 4); line([(x + w * 0.71 - 9, y + h / 2 + 9), (x + w * 0.71 + 9, y + h / 2 - 9)], RED, 4)
    elif n == 11:  # capitol + chip
        rect(x, y, x2, y2, (214, 226, 238))
        circ(x + w * 0.26, y + h * 0.52, h * 0.26, WHITE, INK, 1); rect(x + 6, y + h * 0.52, x + w * 0.52, y2 - 5, WHITE, INK, 1)
        rect(x + w * 0.245, y + 5, x + w * 0.275, y + h * 0.28, INK)
        gx, gy = x + w * 0.62, y + h * 0.22; gw, gh = w * 0.28, h * 0.56
        rect(gx, gy, gx + gw, gy + gh, GREEN, INK, 1); rect(gx + 6, gy + 6, gx + gw - 6, gy + gh - 6, (30, 90, 55), GOLD, 1)
        for i in range(3):
            line([(gx - 5, gy + 6 + i * 8), (gx, gy + 6 + i * 8)], GOLD, 2); line([(gx + gw, gy + 6 + i * 8), (gx + gw + 5, gy + 6 + i * 8)], GOLD, 2)
    elif n == 12:  # savanna, walking silhouettes, pyramid far
        rect(x, y, x2, y2, (246, 214, 150)); circ(x + 20, y + 11, 7, ORANGE)
        poly([(x + w * 0.68, y2 - 12), (x + w * 0.84, y + 12), (x2, y2 - 12)], (205, 175, 120))
        rect(x, y2 - 12, x2, y2, (196, 150, 92))
        for i, px in enumerate([0.16, 0.30, 0.44]):
            cx = x + w * px; cy = y + h * 0.52
            circ(cx, cy, 3, INK); line([(cx, cy + 3), (cx, cy + 11)], INK, 2)
            line([(cx, cy + 11), (cx - 4, cy + 18)], INK, 2); line([(cx, cy + 11), (cx + 4, cy + 18)], INK, 2)
    elif n == 13:  # house + seismograph trace
        rect(x, y, x2, y2, (222, 236, 240))
        poly([(x + 14, y + h * 0.48), (x + 42, y + 12), (x + 70, y + h * 0.48)], RED)
        rect(x + 22, y + h * 0.48, x + 62, y2 - 6, WHITE, INK, 1); rect(x + 36, y + h * 0.60, x + 48, y2 - 6, NAVY)
        pts = [(x + w * 0.52, y + h * 0.52), (x + w * 0.60, y + h * 0.52), (x + w * 0.64, y + h * 0.22),
               (x + w * 0.69, y + h * 0.82), (x + w * 0.74, y + h * 0.38), (x + w * 0.79, y + h * 0.52), (x2 - 8, y + h * 0.52)]
        line(pts, RED, 3); line([(x + w * 0.52, y + h * 0.52), (x2 - 8, y + h * 0.52)], (170, 180, 185), 1)

STATUS_FILL = {"CONFIRMED": NAVY, "OFFICIAL": TEAL, "REPORTED": (196, 110, 20)}

def card(c, x, y, w, h, big):
    n, kick, head, dek, chip, src, status = c
    rect(x, y, x + w, y + h, WHITE, INK, 1)
    sh = 66 if big else 42
    scene(n, x + 1, y + 1, w - 2, sh)
    d.rectangle([x + 1, y + 1, x + w - 1, y + sh], outline=INK, width=1)
    circ(x + 15, y + 15, 11, NAVY, WHITE, 2); text(x + 15, y + 15, str(n), sans(True, 10 if n < 10 else 9), WHITE, anchor="mm")
    cf = sans(True, 8); cw = tw(chip, cf) + 12
    rect(x + w - cw - 4, y + sh - 19, x + w - 4, y + sh - 3, RED); text(x + w - cw + 2, y + sh - 11, chip, cf, WHITE, anchor="lm")
    yy = y + sh + 5
    text(x + 7, yy, kick, sans(True, 7), RED); yy += 11
    hf = serif(True, 13 if big else 10)
    yy = block(x + 7, yy, head, hf, w - 14, 16 if big else 12, INK, 2 if big else 3)
    yy += 1
    yy = block(x + 7, yy, dek, sans(False, 8 if big else 7), w - 14, 10 if big else 9, (55, 55, 65), 3 if big else 3)
    if big and n in WHY:
        wy = y + h - 40
        rect(x + 6, wy, x + w - 6, wy + 20, (253, 240, 201))
        block(x + 9, wy + 3, WHY[n], sans(True, 6), w - 18, 8, NAVY, 2)
    sy = y + h - 15
    text(x + 7, sy, trunc(src, sans(False, 7), w - 92), sans(False, 7), GREY)
    sf = sans(True, 7); sw = tw(status, sf) + 10
    rect(x + w - sw - 5, sy - 2, x + w - 5, sy + 11, STATUS_FILL[status]); text(x + w - sw, sy + 4, status, sf, WHITE, anchor="lm")

MX, GAP = 14, 8
top_w = (W - 2 * MX - 2 * GAP) // 3
for i in range(3): card(CARDS[i], MX + i * (top_w + GAP), 176, top_w, 196, True)
sm_w = (W - 2 * MX - 4 * GAP) // 5
for i in range(5): card(CARDS[3 + i], MX + i * (sm_w + GAP), 376, sm_w, 158, False)
for i in range(5): card(CARDS[8 + i], MX + i * (sm_w + GAP), 538, sm_w, 158, False)

# ---------------- BOTTOM: MAP + ALSO ----------------
BY = 700
rect(MX, BY, MX + 336, BY + 196, WHITE, INK, 1)
rect(MX, BY, MX + 336, BY + 20, NAVY); text(MX + 8, BY + 4, "THE DAY ON THE MAP", sans(True, 9), WHITE)
text(MX + 328, BY + 4, "PINS 1–13", sans(True, 8), (255, 220, 130), anchor="ra")
# map area
rect(MX + 6, BY + 26, MX + 330, BY + 168, (214, 230, 240))
land = (168, 188, 150)
# Americas
poly([(MX+28,BY+58),(MX+78,BY+44),(MX+96,BY+62),(MX+82,BY+88),(MX+62,BY+86),(MX+38,BY+76)], land)
poly([(MX+72,BY+92),(MX+94,BY+96),(MX+92,BY+126),(MX+76,BY+142),(MX+66,BY+112)], land)
# Africa
poly([(MX+142,BY+66),(MX+182,BY+60),(MX+196,BY+84),(MX+184,BY+122),(MX+158,BY+128),(MX+142,BY+100)], land)
# Eurasia
poly([(MX+140,BY+36),(MX+210,BY+28),(MX+272,BY+34),(MX+286,BY+56),(MX+250,BY+66),(MX+214,BY+58),(MX+176,BY+64),(MX+146,BY+54)], land)
poly([(MX+206,BY+62),(MX+232,BY+64),(MX+238,BY+84),(MX+220,BY+92),(MX+208,BY+78)], land)  # India
poly([(MX+246,BY+64),(MX+264,BY+70),(MX+258,BY+88),(MX+244,BY+80)], land)  # SE Asia
# Australia
poly([(MX+252,BY+112),(MX+292,BY+106),(MX+302,BY+124),(MX+282,BY+140),(MX+254,BY+132)], land)
pins = {1:(192,46),2:(118,38),3:(222,78),4:(270,48),5:(46,58),6:(146,80),7:(238,64),8:(180,68),9:(106,102),10:(154,42),11:(66,70),12:(170,106),13:(292,124)}
for n,(px,py) in pins.items():
    circ(MX + px, BY + py, 8, RED, WHITE, 1)
    text(MX + px, BY + py, str(n), sans(True, 7 if n < 10 else 6), WHITE, anchor="mm")
text(MX + 8, BY + 174, "Pins match stories 1–13. Pin 2 is global; pin 9 marks the Atlantic flyby.", sans(False, 7), GREY)
text(MX + 8, BY + 186, "THE DAY IN UTC: 20:14 Europa Clipper flyby · claims at 181k (US Labor)", sans(True, 7), NAVY)

ALSO = [
 ("CLIMATE","WMO forecasts strongest El Niño since 1950","WMO"),("BRAZIL","Congress enacts sweeping security amendment","WASH. POST"),
 ("SAUDI","Houthi missile debris hits Riyadh tower, 4 hurt","AL-MONITOR"),("DENMARK","Joins France's nuclear deterrence pact","REUTERS"),
 ("HAITI","Joint force retakes Carrefour power plant","WASH. POST"),("US POLICY","Trump signs bipartisan energy permitting law","GUARDIAN"),
 ("ARGENTINA","BHP & Lundin approve $8.7B copper-gold mine","BHP"),("OIL","Brent crude falls 2.5% to $92.94 on US supply","RIGZONE"),
 ("MARKETS","Wall St closes mixed; Nasdaq +0.3%, Dow −0.2%","NASDAQ"),("JAPAN","Yen breaches 161 per dollar; US–Japan hold FX talks","TREASURY"),
 ("ISRAEL","Six MPs back Eisenkot bid to oust Netanyahu","ANADOLU"),("LEBANON","Hezbollah supporters clash with army in Beirut","GUARDIAN"),
 ("IRAN","Guards allege Hormuz mine; US sees no proof","CBS"),("MALAYSIA","High Court acquits ex-PM Muhyiddin of sedition","THE STAR"),
 ("ETHIOPIA","Parliament ratifies executive presidency overhaul","WASH. POST"),("CHESS","World Championship Game 8 drawn; Sindarov leads 5–3","FIDE"),
]
AX = MX + 344; AW = W - MX - AX
rect(AX, BY, AX + AW, BY + 196, WHITE, INK, 1)
rect(AX, BY, AX + AW, BY + 20, NAVY); text(AX + 8, BY + 4, "ALSO ON THURSDAY 3 DECEMBER", sans(True, 9), WHITE)
text(AX + AW - 8, BY + 4, "16 MORE · ALL SOURCED", sans(True, 8), (255, 220, 130), anchor="ra")
colw = (AW - 18) // 2
for idx, (cat, title, src) in enumerate(ALSO):
    col, row = idx // 8, idx % 8
    cx = AX + 8 + col * (colw + 4); cy = BY + 28 + row * 21
    if row: line([(cx, cy - 4), (cx + colw, cy - 4)], (225, 218, 198), 1)
    text(cx, cy, cat, sans(True, 6), RED)
    catw = tw(cat, sans(True, 6)) + 5
    sf = sans(False, 6); srcw = tw(src, sf) + 4
    text(cx + colw, cy + 1, src, sf, GREY, anchor="ra")
    text(cx + catw, cy, trunc(title, sans(False, 7), colw - catw - srcw), sans(False, 7), INK)

# ---------------- EXCLUDED + FOOTER ----------------
EY = 902
rect(MX, EY, W - MX, EY + 38, PINK, RED, 1)
text(MX + 8, EY + 4, "NOT 3 DECEMBER — LEFT OUT ON PURPOSE:", sans(True, 8), RED)
block(MX + 8, EY + 17, "Warren Buffett died 1 Dec · Michael Caine died 1 Dec · Kim met Xi in Beijing 2 Dec · Estonia seals Russia border 1 Dec · UAE quits Sudan Quad 2 Dec · Epstein files bill passed US Senate 2 Dec",
      sans(False, 8), W - 2 * MX - 16, 10, INK, 2)
line([(MX, 950), (W - MX, 950)], INK, 1)
text(MX, 956, "All 29 stories occurred or broke on Thursday 3 December 2026 (any time zone). Illustrations are drawn editorial artwork.", sans(False, 8), INK)
text(MX, 970, "Status key:", sans(True, 8), NAVY)
text(MX + 62, 970, "CONFIRMED 2+ outlets  ·  OFFICIAL agency/data  ·  REPORTED single source", sans(False, 8), GREY)
text(W - MX, 986, "THE DAILY ATLAS — drawn with Python + Pillow", sans(False, 7), GREY, anchor="ra")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img2 = img.quantize(colors=256, method=Image.Quantize.MEDIANCUT)
img2.save(out, optimize=True)
print("saved", out, os.path.getsize(out))
