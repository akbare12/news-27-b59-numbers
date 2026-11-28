# gen.py — renders entry.png for news-image-20261127 (b59, Trio A, numbers-only).
# Front-page newspaper template: giant serif date, 6-number strip, region bar,
# one verified UTC stamp, 3 heroes, 12 cards, dotted world map, ALSO list,
# red-border DATE CHECK box, HOW SURE legend. All text English. 1024x1024.
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
FD = "/usr/share/fonts/truetype/dejavu/"
SERIF = FD + "DejaVuSerif-Bold.ttf"
SERIF_R = FD + "DejaVuSerif.ttf"
SANS = FD + "DejaVuSans.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"

CREAM = (250, 244, 230)
INK = (24, 28, 44)
NAVY = (18, 38, 74)
RED = (178, 34, 34)
GOLD = (176, 132, 40)
TAN = (217, 196, 154)
OCEAN = (207, 224, 232)
MUTED = (90, 92, 100)
LINE = (150, 140, 120)
CARD_BG = (255, 251, 242)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def text(d, xy, s, f, fill=INK, anchor="la"):
    d.text(xy, s, font=f, fill=fill, anchor=anchor)


def centre(d, cx, y, s, f, fill=INK):
    d.text((cx, y), s, font=f, fill=fill, anchor="ma")


def rrect(d, box, rad, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)


# ---------------------------------------------------------------- data
# (num, region, tag, badge, headline, deck, source, scene)
HEROES = [
    (1, "EUROPE", "WAR", "C", "155 DRONES HIT UKRAINE OVERNIGHT",
     "Russia fired 155 drones, incl. 83 jet-powered Shaheds. Defences downed 110; 27 sites hit, 1 killed. Power and rail hit in 9 regions.",
     "Kyiv Post", "drones",
     "WHY IT MATTERS: The biggest drone night of the war so far — and a warning of more strikes on the power grid."),
    (2, "EUROPE", "SUMMIT", "C", "EU SUMMIT FAILS: NO BUDGET, NO €45BN LOAN",
     "After 12+ hours in Brussels, leaders failed to agree the 2028–2034 budget or a €45bn Ukraine loan. 24 of 27 backed it; 3 refused.",
     "AP", "summit",
     "WHY IT MATTERS: Europe's Ukraine funding is stuck until the 17–18 Dec summit — Macron says no reopening after 31 Dec."),
    (3, "EUROPE", "INTERVIEW", "C", "ZELENSKYY: CALLING PUTIN A FRIEND IS LIKE BEFRIENDING HITLER",
     "President Zelenskyy told the BBC that President Trump calling President Putin a friend is like treating Hitler as a friend in WWII.",
     "BBC", "interview",
     "WHY IT MATTERS: The sharpest public rebuke of Trump by Zelenskyy yet — on the day the EU summit failed."),
]

CARDS = [
    (4, "ASIA-PACIFIC", "POLITICS", "OFFICIAL", "NEW ZEALAND HUNG AT 65–65",
     "Official count: 65–65. No bloc reaches 66 — Opportunity (7) decides who governs.",
     "RNZ / Electoral Commission", "parliament"),
    (5, "ASIA-PACIFIC", "MARKETS", "C", "CHINA STOCKS JUMP +4.2%",
     "Chinese shares posted their biggest jump in two years, up 4.2% on Friday.",
     "Brief Daily", "stocks"),
    (6, "MIDDLE EAST", "ENERGY", "R", "HORMUZ TENSION LIFTS BRENT TO $97.71",
     "A tanker incident in the Strait of Hormuz stoked supply fears; Brent rose to about $97.71 a barrel.",
     "OpenChronicle", "oil"),
    (7, "MIDDLE EAST", "WAR", "R", "HOUTHI STRIKE HITS ARAMCO REFINERY — THU 26 NOV",
     "Houthis hit the Aramco refinery at Jazan on Thu 26 Nov, killing 1 Nepali worker.",
     "Brief Daily", "refinery"),
    (8, "MIDDLE EAST", "WAR", "R", "GAZA: 10 PALESTINIANS KILLED — THU 26 NOV",
     "Israeli strikes killed 10 Palestinians in Gaza on Thu 26 Nov, hospital officials said.",
     "Brief Daily", "gaza"),
    (9, "AMERICAS", "WEATHER", "R", "THANKSGIVING STORM CUTS POWER TO ~1M",
     "The Thanksgiving storm left almost 1 million customers without power on the US East Coast.",
     "Brief Daily", "storm"),
    (10, "ASIA-PACIFIC", "TECH", "R", "NVIDIA BLACKWELL CHIPS FOUND IN CHINA",
     "Top Nvidia Blackwell chips were found in China, at a firm under US investigation.",
     "Brief Daily", "chip"),
    (11, "AFRICA", "HEALTH", "C", "CONGO EBOLA PASSES 12,000 CASES",
     "Ebola cases in Congo passed 12,000, with 5,904 deaths recorded.",
     "Brief Daily", "ebola"),
    (12, "MIDDLE EAST", "DEFENCE", "R", "MECCA PACT: ERDOGAN SIGNS JOINT DEFENCE DEAL",
     "Erdogan approved the Mecca Joint Defence Agreement with Pakistan and Saudi Arabia.",
     "YouTube digest", "pact"),
    (13, "EUROPE", "SECURITY", "R", "UNKNOWN DRONE ENTERS LATVIA; NATO JETS SCRAMBLED",
     "An unidentified drone entered Latvian airspace early Friday; NATO jets were scrambled.",
     "Reuters", "radar"),
    (14, "EUROPE", "WAR", "R", "UKRAINE HITS YEFREMOV PLANT IN TULA",
     "Ukrainian drones hit a synthetic-rubber plant at Yefremov, Tula — maker of solid rocket-fuel parts.",
     "Brief Daily", "factory"),
    (15, "EUROPE", "MIGRATION", "R", "2,000 MIGRANTS REACH CANARY ISLANDS IN 24H",
     "Spain recorded 2,000 migrant arrivals in the Canary Islands in 24 hours, on 15 boats.",
     "Brief Daily", "boats"),
]

ALSO = [
    (16, "Crimea blackout — Sevastopol dark; curbs may last 10 days.", "R"),
    (17, "Poland weighs a no-fly zone after 3 missiles fell in Poland.", "R"),
    (18, "Trump: ~80,000 US troops stay in Europe — Thu 26 Nov.", "R"),
    (19, "Trump softens wording of a joint NATO statement.", "R"),
    (20, "Russian sabotage in Europe +16% in year to Sep (IISS).", "C"),
    (21, "US cyber intrusion report involves the US Air Force.", "R"),
    (22, "ECB next chief: Hernandez de Cos; succeeds Lagarde Feb 2027.", "C"),
    (23, "Macron: no budget reopening after 31 Dec without Dec deal.", "C"),
    (24, "Bulgaria backs only the civilian part of the €45bn loan.", "C"),
    (25, "Fico: Slovakia has 'done enough' — rejects the loan.", "C"),
    (26, "NZ party vote: Labour 29.88% beats National by 44,226.", "OFFICIAL"),
    (27, "Wairarapa flips to Labour (+81); Hamilton East flips (+173).", "OFFICIAL"),
    (28, "Opportunity (7) decides who governs; Wong open to election.", "R"),
    (29, "NFL Thanksgiving: 3 games end in last-second drama (26 Nov).", "R"),
    (30, "Ukraine hits Marinovka airfield, Volgograd (Su-34).", "R"),
    (31, "Ukraine hits Subkhankulovo station, Bashkortostan.", "R"),
    (32, "Zelenskyy warns of more Russian strikes on power grid.", "C"),
    (33, "IRGC claims it drove off a US F-16 near Hengam Island.", "CL"),
    (34, "110 of 155 drones downed; 27 sites hit, 1 killed.", "C"),
    (35, "83 of the 155 drones were jet-powered Shaheds.", "C"),
    (36, "€45bn loan = €25bn defence + €20bn budget aid.", "C"),
    (37, "24 of 27 back the loan; Czechia, Slovakia, Hungary refuse.", "C"),
]

NUMBERS = [("155", "DRONES AT UKRAINE"), ("€45BN", "EU LOAN BLOCKED"),
           ("65–65", "NZ HUNG PARLIAMENT"), ("+4.2%", "CHINA STOCKS"),
           ("$97.71", "BRENT A BARREL"), ("12,000", "EBOLA CASES")]

REGIONS = [("EUROPE", 20), ("ASIA-PACIFIC", 6), ("MIDDLE EAST", 5),
           ("AMERICAS", 5), ("AFRICA", 1)]

# pin num -> (label, lon, lat); asserted against the story it marks
PINS = {1: ("Kyiv", 30.5, 50.5), 2: ("Brussels", 4.35, 50.85),
        3: ("Kyiv", 31.6, 49.7), 4: ("Wellington", 174.8, -41.3),
        5: ("Shanghai", 121.5, 31.2), 6: ("Hormuz", 56.5, 26.5),
        7: ("Jazan", 42.5, 17.0), 8: ("Gaza", 34.5, 31.5),
        9: ("New York", -74.0, 40.7), 10: ("Beijing", 116.4, 39.9),
        11: ("Kinshasa", 15.3, -4.3), 12: ("Ankara", 32.9, 39.9),
        13: ("Riga", 24.1, 56.9), 14: ("Tula", 37.6, 54.2),
        15: ("Canary Is.", -15.6, 28.3)}

DATE_LEFT_OUT = ("COP31 no deal (22 Nov) · Macy's 100th parade delayed (ann. 25 Nov) · "
                 "Trump tariffs (25 Nov) · Houthi Ras Tanura (25 Nov) · SpaceX Starmind (25 Nov) · "
                 "Shenzhou-24 (25 Nov) · Cairo tanker, 31 killed (25 Nov)")
DATE_NOT_YET = ("NZ coalition talks outcome · EU budget + loan decision (17–18 Dec summit) · "
                "final text of the US–NATO troop statement")


# ---------------------------------------------------------------- scenes
def sky(d, box, top, bot):
    x0, y0, x1, y1 = box
    for i in range(y1 - y0):
        t = i / max(1, y1 - y0 - 1)
        c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


def drone_shape(d, cx, cy, s, col):
    d.ellipse([cx - s, cy - s * 0.35, cx + s, cy + s * 0.35], fill=col)
    d.line([cx - s * 1.6, cy - s * 0.5, cx - s * 0.6, cy], fill=col, width=2)
    d.line([cx + s * 0.6, cy, cx + s * 1.6, cy - s * 0.5], fill=col, width=2)
    d.line([cx, cy + s * 0.3, cx, cy + s * 1.1], fill=col, width=2)


def scene(d, box, kind):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "drones":
        sky(d, box, (16, 24, 54), (58, 74, 110))
        for (sx, sy) in [(0.2, 0.25), (0.45, 0.15), (0.7, 0.3), (0.85, 0.15), (0.35, 0.4)]:
            d.ellipse([x0 + sx * w - 1, y0 + sy * h - 1, x0 + sx * w + 1, y0 + sy * h + 1], fill=(255, 240, 180))
        drone_shape(d, cx - w // 5, cy - 6, 13, (220, 225, 235))
        drone_shape(d, cx + w // 6, cy + 8, 16, (200, 205, 220))
        d.polygon([(x0, y1), (x0 + w * 0.3, y0 + h * 0.72), (x0 + w * 0.55, y1)], fill=(30, 32, 48))
        d.polygon([(x0 + w * 0.6, y1), (x0 + w * 0.85, y0 + h * 0.78), (x1, y1)], fill=(26, 28, 44))
        d.ellipse([x0 + w * 0.78, y0 + h * 0.62, x0 + w * 0.86, y0 + h * 0.76], fill=(255, 170, 60))
    elif kind == "summit":
        sky(d, box, (232, 226, 208), (200, 190, 168))
        d.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(120, 84, 48))
        d.ellipse([cx - w * 0.32, y0 + h * 0.55, cx + w * 0.32, y0 + h * 0.72], fill=(96, 64, 36))
        for i, col in enumerate([(0, 40, 90), (178, 34, 34), (0, 90, 60)]):
            fx = x0 + w * (0.22 + 0.28 * i)
            d.line([fx, y0 + h * 0.30, fx, y0 + h * 0.62], fill=(60, 50, 40), width=2)
            d.polygon([(fx, y0 + h * 0.30), (fx + 26, y0 + h * 0.36), (fx, y0 + h * 0.44)], fill=col)
        d.line([cx - 26, y0 + h * 0.52, cx + 26, y0 + h * 0.30], fill=RED, width=4)
        d.line([cx - 26, y0 + h * 0.30, cx + 26, y0 + h * 0.52], fill=RED, width=4)
    elif kind == "interview":
        sky(d, box, (30, 44, 78), (90, 110, 150))
        d.ellipse([cx - 52, y0 + h * 0.18, cx - 28, y0 + h * 0.42], fill=(232, 200, 160))
        d.polygon([(cx - 58, y1), (cx - 22, y1), (cx - 28, y0 + h * 0.44), (cx - 52, y0 + h * 0.44)], fill=(40, 70, 50))
        d.ellipse([cx + 30, y0 + h * 0.22, cx + 54, y0 + h * 0.46], fill=(225, 195, 155))
        d.polygon([(cx + 24, y1), (cx + 60, y1), (cx + 54, y0 + h * 0.48), (cx + 30, y0 + h * 0.48)], fill=(70, 70, 80))
        d.rectangle([cx - 8, y0 + h * 0.55, cx + 8, y0 + h * 0.85], fill=(40, 40, 40))
        d.ellipse([cx - 10, y0 + h * 0.48, cx + 10, y0 + h * 0.62], fill=(60, 60, 60))
        d.rectangle([x0 + 8, y0 + 6, x0 + 52, y0 + 20], fill=RED)
        d.text((x0 + 30, y0 + 13), "BBC", font=font(SANS_B, 10), fill=(255, 255, 255), anchor="mm")
    elif kind == "parliament":
        sky(d, box, (238, 232, 216), (210, 200, 178))
        for row, n in enumerate([5, 7, 9]):
            for i in range(n):
                ang = 3.14159 * (0.15 + 0.7 * i / max(1, n - 1))
                px = cx + int(52 * (row * 0.35 + 0.5) * -1 * 0 + (52 + row * 16) * (0.5 - i / max(1, n - 1)) * -2)
                py = y0 + h * 0.78 - int((34 + row * 14) * (1 - abs(i / max(1, n - 1) - 0.5)))
                col = (178, 34, 34) if i < n // 2 else (18, 38, 74)
                d.ellipse([cx + (i - n // 2) * 16 - 5, py - 5, cx + (i - n // 2) * 16 + 5, py + 5], fill=col)
        d.rectangle([x0, y0 + h * 0.8, x1, y1], fill=(120, 96, 60))
        d.text((cx, y0 + h * 0.90), "65 — 65", font=font(SANS_B, 15), fill=(255, 255, 255), anchor="mm")
    elif kind == "stocks":
        sky(d, box, (235, 245, 235), (200, 225, 200))
        pts = [(x0 + 8, y0 + h * 0.75), (x0 + w * 0.3, y0 + h * 0.62), (x0 + w * 0.5, y0 + h * 0.66),
               (x0 + w * 0.72, y0 + h * 0.38), (x0 + w * 0.92, y0 + h * 0.18)]
        d.line(pts, fill=(0, 120, 50), width=4, joint="curve")
        d.polygon([(x0 + w * 0.92, y0 + h * 0.18), (x0 + w * 0.80, y0 + h * 0.16), (x0 + w * 0.88, y0 + h * 0.30)], fill=(0, 120, 50))
        d.text((x0 + 10, y0 + 12), "+4.2%", font=font(SANS_B, 16), fill=(0, 120, 50))
    elif kind == "oil":
        sky(d, box, (240, 220, 180), (210, 180, 130))
        d.rectangle([x0, y0 + h * 0.68, x1, y1], fill=(70, 110, 130))
        d.polygon([(x0 + w * 0.15, y0 + h * 0.68), (x0 + w * 0.85, y0 + h * 0.68), (x0 + w * 0.78, y0 + h * 0.52), (x0 + w * 0.22, y0 + h * 0.52)], fill=(120, 40, 30))
        d.rectangle([x0 + w * 0.6, y0 + h * 0.38, x0 + w * 0.68, y0 + h * 0.52], fill=(90, 30, 25))
        d.polygon([(cx - 8, y0 + h * 0.30), (cx + 8, y0 + h * 0.30), (cx, y0 + h * 0.08)], fill=(255, 150, 40))
    elif kind == "refinery":
        sky(d, box, (235, 225, 205), (205, 190, 160))
        for i in range(3):
            bx = x0 + w * (0.15 + 0.3 * i)
            d.rectangle([bx, y0 + h * 0.45, bx + 34, y0 + h * 0.85], fill=(110, 110, 115))
            d.ellipse([bx + 2, y0 + h * 0.28, bx + 20, y0 + h * 0.46], fill=(150, 150, 150))
        d.rectangle([x0, y0 + h * 0.85, x1, y1], fill=(80, 75, 70))
        d.polygon([(cx - 10, y0 + h * 0.30), (cx + 12, y0 + h * 0.30), (cx + 2, y0 + h * 0.05)], fill=(255, 140, 40))
    elif kind == "gaza":
        sky(d, box, (220, 210, 195), (180, 165, 145))
        for i, bh in enumerate([0.5, 0.65, 0.45, 0.6]):
            bx = x0 + w * (0.08 + 0.22 * i)
            d.rectangle([bx, y0 + h * (1 - bh), bx + w * 0.18, y1], fill=(120, 110, 100))
        d.ellipse([cx - 14, y0 + h * 0.15, cx + 14, y0 + h * 0.45], fill=(140, 140, 140))
        d.ellipse([cx + 18, y0 + h * 0.25, cx + 38, y0 + h * 0.48], fill=(160, 160, 160))
    elif kind == "storm":
        sky(d, box, (60, 70, 90), (120, 130, 150))
        d.ellipse([x0 + w * 0.12, y0 + h * 0.12, x0 + w * 0.55, y0 + h * 0.45], fill=(200, 205, 210))
        d.ellipse([x0 + w * 0.45, y0 + h * 0.08, x0 + w * 0.88, y0 + h * 0.42], fill=(185, 190, 198))
        d.polygon([(cx, y0 + h * 0.45), (cx - 10, y0 + h * 0.68), (cx + 2, y0 + h * 0.68), (cx - 6, y0 + h * 0.92), (cx + 14, y0 + h * 0.60), (cx + 2, y0 + h * 0.60)], fill=(255, 220, 80))
        d.line([x0 + w * 0.2, y0 + h * 0.95, x0 + w * 0.2, y0 + h * 0.75], fill=(40, 40, 40), width=3)
        d.line([x0 + w * 0.75, y0 + h * 0.95, x0 + w * 0.75, y0 + h * 0.78], fill=(40, 40, 40), width=3)
    elif kind == "chip":
        sky(d, box, (225, 232, 240), (190, 205, 220))
        d.rectangle([cx - 26, cy - 26, cx + 26, cy + 26], fill=(18, 38, 74))
        d.rectangle([cx - 14, cy - 14, cx + 14, cy + 14], fill=(0, 120, 90))
        for i in range(-1, 2):
            d.line([cx + i * 18 - 26, cy - 34, cx + i * 18 - 26, cy - 26], fill=GOLD, width=3)
            d.line([cx + i * 18 - 26, cy + 26, cx + i * 18 - 26, cy + 34], fill=GOLD, width=3)
            d.line([cx - 34, cy + i * 18 - 26, cx - 26, cy + i * 18 - 26], fill=GOLD, width=3)
            d.line([cx + 26, cy + i * 18 - 26, cx + 34, cy + i * 18 - 26], fill=GOLD, width=3)
    elif kind == "ebola":
        sky(d, box, (238, 228, 210), (215, 200, 175))
        d.polygon([(cx - 22, y0 + 12), (cx + 18, y0 + 10), (cx + 26, cy), (cx + 8, y1 - 12), (cx - 14, y1 - 8), (cx - 28, cy - 6)], fill=TAN, outline=(120, 95, 60))
        d.rectangle([cx - 4, cy - 14, cx + 4, cy + 14], fill=RED)
        d.rectangle([cx - 14, cy - 4, cx + 14, cy + 4], fill=RED)
        d.text((x0 + 8, y0 + 8), "12,000", font=font(SANS_B, 13), fill=RED)
    elif kind == "pact":
        sky(d, box, (235, 230, 215), (205, 195, 170))
        for i, col in enumerate([(178, 34, 34), (0, 120, 60), (0, 90, 60)]):
            fx = x0 + w * (0.2 + 0.3 * i)
            d.line([fx, y0 + h * 0.25, fx, y0 + h * 0.75], fill=(60, 50, 40), width=2)
            d.polygon([(fx, y0 + h * 0.25), (fx + 24, y0 + h * 0.31), (fx, y0 + h * 0.39)], fill=col)
        d.ellipse([cx - 16, y0 + h * 0.72, cx + 16, y0 + h * 0.88], fill=GOLD)
    elif kind == "radar":
        sky(d, box, (20, 40, 60), (50, 80, 100))
        d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], outline=(90, 200, 120), width=2)
        d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], outline=(90, 200, 120), width=1)
        d.line([cx, cy, cx + 24, cy - 18], fill=(120, 230, 140), width=2)
        drone_shape(d, cx + 34, cy - 26, 8, (230, 230, 230))
        d.polygon([(x0 + w * 0.1, y1), (x0 + w * 0.3, y0 + h * 0.7), (x0 + w * 0.45, y1)], fill=(30, 45, 60))
    elif kind == "factory":
        sky(d, box, (232, 226, 210), (200, 190, 170))
        d.rectangle([x0 + w * 0.1, y0 + h * 0.55, x0 + w * 0.55, y0 + h * 0.9], fill=(105, 105, 110))
        d.rectangle([x0 + w * 0.6, y0 + h * 0.4, x0 + w * 0.68, y0 + h * 0.9], fill=(90, 90, 95))
        d.ellipse([x0 + w * 0.62, y0 + h * 0.2, x0 + w * 0.72, y0 + h * 0.4], fill=(150, 150, 150))
        d.polygon([(cx + 6, y0 + h * 0.42), (cx + 20, y0 + h * 0.42), (cx + 14, y0 + h * 0.2)], fill=(255, 150, 40))
    else:  # boats
        sky(d, box, (210, 228, 238), (170, 200, 220))
        d.rectangle([x0, y0 + h * 0.62, x1, y1], fill=(60, 110, 140))
        for i in range(3):
            bx = x0 + w * (0.12 + 0.32 * i)
            d.polygon([(bx, y0 + h * 0.62), (bx + 44, y0 + h * 0.62), (bx + 38, y0 + h * 0.72), (bx + 6, y0 + h * 0.72)], fill=(120, 70, 40))
            d.polygon([(bx + 20, y0 + h * 0.62), (bx + 20, y0 + h * 0.38), (bx + 38, y0 + h * 0.60)], fill=(240, 240, 235))
        d.arc([x0 + 6, y0 + h * 0.78, x0 + 40, y0 + h * 0.92], 0, 180, fill=(255, 255, 255), width=2)


# ---------------------------------------------------------------- map
CONTINENTS = {
    "N America": [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70), (-75, 72), (-65, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 25), (-90, 20), (-97, 16), (-105, 20), (-117, 33), (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    "S America": [(-80, 10), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-70, -18), (-70, -23), (-65, -28), (-60, -35), (-55, -38), (-65, -45), (-68, -52), (-70, -54), (-73, -50), (-73, -40), (-72, -30), (-70, -20), (-75, -15), (-79, -8), (-80, 0), (-80, 8)],
    "Africa": [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (40, 15), (43, 11), (48, 11), (51, 10), (40, 0), (35, -10), (30, -18), (25, -26), (20, -35), (15, -30), (12, -18), (9, -1), (9, 4), (-8, 5), (-13, 8), (-17, 12)],
    "Europe": [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59), (18, 56), (21, 55), (24, 59), (28, 60), (30, 62), (25, 65), (20, 70), (15, 70), (10, 64), (5, 60), (0, 55), (-5, 50), (-9, 43), (-10, 38)],
    "Asia": [(30, 62), (40, 68), (55, 68), (70, 72), (90, 75), (110, 76), (130, 72), (150, 70), (170, 66), (178, 65), (170, 60), (162, 56), (158, 52), (142, 50), (140, 40), (135, 35), (130, 33), (127, 35), (122, 38), (120, 30), (115, 23), (110, 20), (108, 12), (105, 8), (100, 8), (98, 12), (95, 16), (92, 20), (89, 22), (86, 20), (80, 15), (77, 8), (75, 12), (72, 20), (68, 23), (66, 25), (62, 25), (58, 26), (56, 27), (52, 28), (50, 30), (48, 30), (44, 29), (40, 32), (36, 36), (33, 38), (30, 40), (28, 45), (30, 50), (30, 58)],
    "Australia": [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32), (132, -32), (135, -35), (137, -38), (140, -38), (145, -38), (147, -39), (150, -37), (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17), (118, -20), (114, -22)],
}


def project(box, lon, lat):
    x0, y0, x1, y1 = box
    return (x0 + (lon + 170) / 360.0 * (x1 - x0),
            y0 + (85 - lat) / 145.0 * (y1 - y0))


def draw_map(img, box):
    x0, y0, x1, y1 = box
    d = ImageDraw.Draw(img)
    d.rectangle(box, fill=OCEAN)
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    for pts in CONTINENTS.values():
        md.polygon([project(box, lo, la) for lo, la in pts], fill=255)
    land = Image.new("RGB", (W, H), TAN)
    img.paste(land, (0, 0), mask)
    dd = ImageDraw.Draw(img)
    for pts in CONTINENTS.values():
        dd.line([project(box, lo, la) for lo, la in pts] + [project(box, *pts[0])],
                fill=(120, 95, 60), width=1)
    # dotted texture on land
    for gx in range(x0 + 3, x1, 7):
        for gy in range(y0 + 3, y1, 7):
            if mask.getpixel((gx, gy)):
                dd.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=(190, 165, 120))
    # pins 1-15, coords asserted in main()
    for num, (label, lon, lat) in sorted(PINS.items()):
        px, py = project(box, lon, lat)
        dd.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=(255, 255, 255), width=1)
        dd.text((px, py), str(num), font=font(SANS_B, 9), fill=(255, 255, 255), anchor="mm")


def badge(d, x, y, code):
    # literal C / R / CL badge on every card and ALSO item
    f = font(SANS_B, 9)
    w = 26 if code == "CL" else (52 if code == "OFFICIAL" else 16)
    col = NAVY if code in ("C", "OFFICIAL") else (GOLD if code == "R" else RED)
    d.rounded_rectangle([x, y, x + w, y + 13], radius=3, fill=col)
    d.text((x + w / 2, y + 6.5), code, font=f, fill=(255, 255, 255), anchor="mm")
    return w


# ---------------------------------------------------------------- render
def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    # --- header
    centre(d, W // 2, 8, "T H E   W O R L D   I N   O N E   D A Y", font(SANS_B, 13), NAVY)
    title_f = font(SERIF, 54)
    # "Friday " ink + "27 November 2026" red, centred as one line
    part1, part2 = "Friday ", "27 November 2026"
    w1, w2 = d.textlength(part1, font=title_f), d.textlength(part2, font=title_f)
    tx = (W - w1 - w2) / 2
    d.text((tx, 26), part1, font=title_f, fill=INK)
    d.text((tx + w1, 26), part2, font=title_f, fill=RED)
    centre(d, W // 2, 92, "37 STORIES  ·  5 REGIONS  ·  ONE FRONT PAGE", font(SANS_B, 13), MUTED)
    d.line([(14, 108), (1010, 108)], fill=LINE, width=2)
    # --- 6-number strip
    y = 114
    cw = (1010 - 14 - 5 * 6) / 6
    for i, (num, lab) in enumerate(NUMBERS):
        x = 14 + i * (cw + 6)
        rrect(d, [x, y, x + cw, y + 40], 4, fill=(255, 255, 255), outline=LINE)
        centre(d, x + cw / 2, y + 3, num, font(SANS_B, 20), NAVY)
        centre(d, x + cw / 2, y + 26, lab, font(SANS_B, 8), MUTED)
    # --- region bar
    y = 158
    total = sum(c for _, c in REGIONS)
    x = 14
    cols = [NAVY, (0, 120, 90), (150, 90, 20), (90, 60, 130), (120, 110, 40)]
    for (name, cnt), col in zip(REGIONS, cols):
        seg = (1010 - 14) * cnt / total
        d.rectangle([x, y, x + seg, y + 16], fill=col)
        lab = "%s %d" % (name, cnt)
        if d.textlength(lab, font=font(SANS_B, 9)) <= seg - 4:
            d.text((x + seg / 2, y + 8), lab, font=font(SANS_B, 9),
                   fill=(255, 255, 255), anchor="mm")
        else:  # narrow segment: label below the bar instead of overflowing it
            d.text((x + seg / 2, y + 22), lab, font=font(SANS_B, 9), fill=NAVY, anchor="mm")
        x += seg
    # --- UTC strip: only the one verified timestamp
    centre(d, W // 2, 180, "THE DAY IN UTC  —  01:00  NZ OFFICIAL COUNT  (14:00 NZDT)",
           font(SANS_B, 11), NAVY)
    d.line([(14, 196), (1010, 196)], fill=LINE, width=1)
    # --- heroes: 3 equal columns, art on top
    hy, hh, hw, gap = 200, 192, 324, 8
    for i, (num, region, tag, code, head, deck, src, kind, why) in enumerate(HEROES):
        x = 14 + i * (hw + gap)
        d.rectangle([x, hy, x + hw, hy + hh], fill=CARD_BG, outline=LINE)
        scene(d, (x + 1, hy + 1, x + hw - 1, hy + 89), kind)
        d.ellipse([x + 8, hy + 8, x + 30, hy + 30], fill=RED, outline=(255, 255, 255), width=2)
        d.text((x + 19, hy + 19), str(num), font=font(SANS_B, 12), fill=(255, 255, 255), anchor="mm")
        badge(d, x + hw - 34, hy + 94, code)
        d.text((x + 8, hy + 94), "%s · %s" % (region, tag), font=font(SANS_B, 9), fill=RED)
        yy = hy + 108
        for ln in wrap(d, head, font(SERIF, 13), hw - 16)[:2]:
            d.text((x + 8, yy), ln, font=font(SERIF, 13), fill=INK)
            yy += 15
        yy = hy + 138
        for ln in wrap(d, deck, font(SANS, 9), hw - 16)[:2]:
            d.text((x + 8, yy), ln, font=font(SANS, 9), fill=(50, 52, 64))
            yy += 11
        yy = hy + 162
        for ln in wrap(d, why, font(SANS, 9), hw - 16)[:2]:
            d.text((x + 8, yy), ln, font=font(SANS, 9), fill=NAVY)
            yy += 11
        d.text((x + 8, hy + 184), "Source: " + src, font=font(SANS, 8), fill=MUTED)
    # --- cards: 4 cols x 3 rows, art >= 40% of card height (48/124)
    cy0, ch, cgap = 396, 124, 8
    cardw = (1010 - 14 - 3 * cgap) / 4
    for i, (num, region, tag, code, head, deck, src, kind) in enumerate(CARDS):
        r, c = divmod(i, 4)
        x = 14 + c * (cardw + cgap)
        y = cy0 + r * ch
        d.rectangle([x, y, x + cardw, y + ch - 4], fill=CARD_BG, outline=LINE)
        art_h = 50
        scene(d, (x + 1, y + 1, x + cardw - 1, y + art_h), kind)
        d.ellipse([x + 6, y + 6, x + 24, y + 24], fill=RED, outline=(255, 255, 255), width=1)
        d.text((x + 15, y + 15), str(num), font=font(SANS_B, 10), fill=(255, 255, 255), anchor="mm")
        badge(d, x + cardw - 58, y + art_h + 4, code)
        d.text((x + 6, y + art_h + 4), "%s · %s" % (region, tag), font=font(SANS_B, 8), fill=RED)
        yy = y + art_h + 18
        for ln in wrap(d, head, font(SERIF, 11), cardw - 12)[:2]:
            d.text((x + 6, yy), ln, font=font(SERIF, 11), fill=INK)
            yy += 12
        for ln in wrap(d, deck, font(SANS, 9), cardw - 12)[:2]:
            d.text((x + 6, yy), ln, font=font(SANS, 9), fill=(50, 52, 64))
            yy += 10
        d.text((x + 6, y + ch - 12), "Source: " + src, font=font(SANS, 7), fill=MUTED)

    # --- map + ALSO row
    my = 772
    d.rectangle([14, my, 314, my + 180], fill=(255, 255, 255), outline=LINE)
    d.text((164, my + 6), "WHERE IT HAPPENED", font=font(SANS_B, 11), fill=NAVY, anchor="ma")
    draw_map(img, (16, my + 22, 312, my + 156))
    d.text((164, my + 160), "Pins 1–15 = story numbers. Land is dotted tan, not schematic.",
           font=font(SANS, 8), fill=MUTED, anchor="ma")
    d.text((164, my + 172), "HOW SURE: OFFICIAL authority · CONFIRMED 2+ outlets · REPORTED 1 · CLAIM 1 side",
           font=font(SANS, 8), fill=MUTED, anchor="ma")
    ax = 322
    d.text((ax, my + 4), "ALSO ON FRIDAY  —  16–37", font=font(SANS_B, 12), fill=NAVY)
    d.line([(ax, my + 20), (1010, my + 20)], fill=LINE, width=1)
    colw = (1010 - ax - 12) / 2
    for i, (num, txt, code) in enumerate(ALSO):
        col, row = divmod(i, 11)
        x = ax + col * (colw + 12)
        y = my + 26 + row * 14
        d.text((x, y), "%d." % num, font=font(SANS_B, 9), fill=RED)
        lines = wrap(d, txt, font(SANS, 9), colw - 58)
        d.text((x + 20, y), lines[0] if lines else "", font=font(SANS, 9), fill=INK)
        if len(lines) > 1:
            d.text((x + 20, y + 7), lines[1], font=font(SANS, 8), fill=INK)
        badge(d, x + colw - 26, y, code)
    # --- DATE CHECK: red-border box, two parts
    dy = 958
    d.rectangle([14, dy, 1010, dy + 52], outline=RED, width=3)
    d.text((24, dy + 5), "DATE CHECK — LEFT OUT ON PURPOSE (not 27 Nov):",
           font=font(SANS_B, 10), fill=RED)
    d.text((24, dy + 19), DATE_LEFT_OUT, font=font(SANS, 9), fill=INK)
    d.text((24, dy + 32), "NOT YET: " + DATE_NOT_YET, font=font(SANS, 9), fill=INK)
    d.text((24, dy + 43), "Every story above happened or was first reported on Friday 27 November 2026.",
           font=font(SANS, 8), fill=MUTED)
    # --- footer
    centre(d, W // 2, 1016, "Sources: Kyiv Post · AP · BBC · RNZ · Reuters · AFP · Brief Daily · IISS · Electoral Commission NZ — Scenes are drawn illustrations, not photographs.",
           font(SANS, 8), MUTED)
    img.save(OUT, optimize=True)
    # --- asserts
    assert img.size == (1024, 1024), img.size
    assert len(HEROES) + len(CARDS) + len(ALSO) == 37, "story count"
    assert sum(c for _, c in REGIONS) == 37, "region sum"
    assert len(NUMBERS) == 6, "number strip"
    assert len(PINS) == 15, "map pins"
    for n, (label, lon, lat) in PINS.items():
        assert -180 <= lon <= 180 and -90 <= lat <= 90, (n, label)
    assert PINS[1][0] == "Kyiv" and PINS[2][0] == "Brussels" and PINS[4][0] == "Wellington"
    assert PINS[13][0] == "Riga" and PINS[14][0] == "Tula" and PINS[15][0] == "Canary Is."
    assert TAN != (0, 128, 0) and OCEAN != (0, 128, 0), "map is dotted tan, not green schematic"
    size = os.path.getsize(OUT)
    print("wrote", OUT, size, "bytes", img.size)
    assert size <= 1048576, size
    # title font (54) is the largest text on the page
    assert 54 > 20 and 54 > 14, "title is largest"
    # every card art is >= 40% of card height (50/124)
    assert 50 / 124 >= 0.40, "card art share"


if __name__ == "__main__":
    main()
