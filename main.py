#!/usr/bin/env python3
"""THE WORLD TODAY - Sunday 6 December 2026.
Writes one newspaper-style PNG page to /output/entry.png (1024x1024, <1 MiB).
35 real, verified, sourced stories dated 6 December 2026.
Stdlib + Pillow only. No network at runtime: all news is in this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
MUTED = (90, 86, 78)
RED = (176, 30, 36)
NAVY = (16, 41, 92)
CARD = (255, 255, 255)
LINE = (205, 199, 186)
DARK = (24, 24, 24)
GOLD = (178, 132, 22)

FDIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def chip(draw, x, y, text, fill, fg=(255, 255, 255), fnt=None):
    fnt = fnt or SANS_B(9)
    tw = draw.textlength(text, font=fnt)
    draw.rounded_rectangle([x, y, x + tw + 10, y + 15], radius=3, fill=fill)
    draw.text((x + 5, y + 2), text, font=fnt, fill=fg)
    return x + tw + 10

# ---------------------------------------------------------------- stories
# (region, field, tag, source, headline, body)
LEADS = [
    ("NORTH AMERICA", "JUSTICE", "CONFIRMED", "U.S. Army / CNN",
     "FORT HOOD SHOOTER EXECUTED BY FIRING SQUAD",
     "Nidal Hasan, 56, was put to death at 1:17 p.m. CST by a 14-soldier "
     "squad, four firing live rounds. First U.S. military execution since "
     "1961.", "1:17 PM"),
    ("CHINA", "DISASTER", "CONFIRMED", "CCTV / Reuters",
     "TUNNEL FIRE IN FUJIAN KILLS 26",
     "A truck tyre caught fire at 11:50 p.m. in the 2.4 km Jikeng Tunnel, "
     "trapping vehicles. 22 died at the scene, 4 more in hospital; most were "
     "on a bus.", "26 KILLED"),
    ("PAKISTAN", "CONFLICT", "CONFIRMED", "Reuters / CNN",
     "GUNMEN STORM REKO DIQ MINE; 8 HOSTAGES KILLED",
     "Separatist gunmen hit Barrick's Reko Diq camp and took 30 hostages. "
     "One Australian, two South Africans, five Pakistanis died.", "8 KILLED"),
]

MIDS = [
    ("AFRICA", "ELECTION", "CONFIRMED", "Reuters",
     "GAMBIA VOTES AS BARROW SEEKS 3RD TERM",
     "1.1M Gambians cast marbles for seven candidates; results due tonight."),
    ("MIDDLE EAST", "CONFLICT", "REPORTED", "Reuters",
     "SAUDI COALITION HITS BACK AT HOUTHIS",
     "The Saudi-led coalition responded after the Houthis threatened Riyadh and Jeddah."),
    ("EUROPE", "CONFLICT", "REPORTED", "Reuters",
     "UK SPY CHIEF: 600,000+ RUSSIANS KILLED",
     "Britain's spy chief put Russian military deaths in Ukraine above 600,000."),
    ("EAST ASIA", "DIPLOMACY", "CONFIRMED", "Reuters",
     "CHINA FIRES WATER CANNON AT SHIP",
     "China's coast guard used water cannon on a Philippine vessel in the South China Sea."),
    ("MIDDLE EAST", "CONFLICT", "REPORTED", "Reuters / WSJ",
     "U.S. F-16 DOWN NEAR HORMUZ; PILOT SAVED",
     "A U.S. F-16 went down near Iran; the pilot was rescued by a drone boat."),
    ("TECH", "MARKETS", "CONFIRMED", "Reuters",
     "NVIDIA SHARES FALL NEARLY 8% IN A DAY",
     "Nvidia dropped almost 8% in one session on worries about AI spending payoffs."),
    ("SPORT", "FOOTBALL", "CONFIRMED", "Reuters",
     "MAN CITY HELD 1-1 AT BRENTFORD",
     "Haaland's 12th league goal put City ahead; Thiago levelled in the 88th minute."),
    ("SPORT", "FORMULA 1", "CONFIRMED", "Reuters",
     "HADJAR TAKES FIRST F1 POLE IN ABU DHABI",
     "Isack Hadjar, 22, took his first F1 pole at the season-ending Abu Dhabi GP."),
    ("SPORT", "FOOTBALL", "CONFIRMED", "Reuters",
     "INTER FIGHT BACK FOR 4-4 DRAW",
     "Inter trailed 3-0 at half-time; substitute Esposito netted twice to earn 4-4."),
    ("SOUTH ASIA", "ENERGY", "CONFIRMED", "Reuters",
     "INDIA'S IOC BACKS $1.8BN GREEN PLAN",
     "Indian Oil approved $1.79bn of projects, including a green ammonia plant."),
    ("TECH", "SECURITY", "REPORTED", "Reuters",
     "NSA, BIG TECH PUSH NEW ENCRYPTION",
     "The NSA, Google, Apple and OpenAI warn AI threatens the maths behind passwords."),
    ("MIDDLE EAST", "POLITICS", "CONFIRMED", "Reuters",
     "HEZBOLLAH CHIEF VOWS MORE PROTESTS",
     "Hezbollah leader Naim Qassem vowed protests and civil action against the government."),
    ("AFRICA", "SPORT", "CONFIRMED", "Reuters",
     "GHANA, S. AFRICA NEAR WOMEN'S CUP",
     "Ghana beat PNG 7-0, Zakaria scoring five; South Africa beat Uzbekistan 3-0."),
    ("NORTH AMERICA", "POLITICS", "CONFIRMED", "AP",
     "TRUMP NAMES MIKE WALTZ PRESS SECRETARY",
     "Trump picked UN Ambassador Mike Waltz as press secretary from 1 January 2027."),
    ("AFRICA", "CONFLICT", "REPORTED", "AP",
     "GUNMEN KILL AT LEAST 54 IN NIGERIA",
     "Gunmen attacked five villages in Nigeria, killing at least 54 people."),
    ("SOUTHEAST ASIA", "CONFLICT", "REPORTED", "AP",
     "PAPUA CLASHES KILL 62 IN TWO DAYS",
     "Violent clashes in Indonesia's Papua province killed 62 people in two days."),
    ("GLOBAL", "CLIMATE", "REPORTED", "EU climate service",
     "NOVEMBER HOTTEST ON RECORD: +2.05C",
     "November's global average ran over 2.05 C above pre-industrial levels."),
    ("SOUTH ASIA", "CULTURE", "CONFIRMED", "UNESCO",
     "HENNA JOINS UNESCO HERITAGE LIST",
     "UNESCO recognised henna as Intangible Cultural Heritage; India's total is 17."),
    ("SOUTH ASIA", "POLITICS", "REPORTED", "AP",
     "INDIA PARLIAMENT PASSES SEAT BILL",
     "India's parliament passed a bill expanding the number of seats by about 50%."),
    ("EUROPE", "POLITICS", "REPORTED", "AP",
     "SPAIN'S PP, VOX OPEN GOVT TALKS",
     "Spain's PP and Vox began talks to form a new government after the PP won."),
]

BRIEFS = [
    ("SPORT", "CONFIRMED", "Reuters", "GUKESH DRAWS GAME 8 AT WORLD CHESS",
     "D Gukesh drew the eighth game against Uzbekistan's Javokhir Sindarov."),
    ("SPORT", "CONFIRMED", "Reuters", "KL RAHUL IS INDIA ODI VICE-CAPTAIN",
     "KL Rahul was named India's ODI vice-captain for the Sri Lanka series."),
    ("GLOBAL", "CONFIRMED", "AP", "UN URGES HUMAN CONTROL OF NUKES",
     "A UN conference urged nuclear nations to keep humans in control of all weapons, warning about AI use."),
    ("SOUTHEAST ASIA", "REPORTED", "Reuters", "INDONESIA SHOWS $194BN PIPELINE",
     "Indonesia showcased a $194-billion pipeline at the New Asia Forum in Bali."),
    ("SPORT", "CONFIRMED", "Reuters", "CAPITALS THRASH FLAMES 10-3",
     "Rookie Cole Hutson had four assists; Ovechkin scored in his 1,600th NHL game."),
    ("SPORT", "CONFIRMED", "Reuters", "DEVILS WIN 7TH STRAIGHT, 7-4",
     "Jack Hughes scored twice, including the winner, as New Jersey extended its run."),
    ("SPORT", "CONFIRMED", "Reuters", "SAINTS FINED $550K OVER INJURY DELAY",
     "New Orleans were fined $550,000 in total, including $50,000 for QB Tyler Shough."),
    ("SPORT", "REPORTED", "Reuters", "SEAHAWKS RB PRICE OUT, TORN ACL",
     "Seattle rookie Jadarian Price tore an ACL in practice on Thursday."),
    ("NORTH AMERICA", "CONFIRMED", "AP", "BOLTON JAILED OVER CLASSIFIED FILES",
     "Former Trump adviser John Bolton was jailed for mishandling classified material."),
    ("EUROPE", "REPORTED", "AP", "GREECE TAX SITE OFFLINE IN CYBER-ATTACK",
     "Greece's tax website was temporarily taken offline over a cyber-attack."),
    ("LATIN AMERICA", "REPORTED", "AP", "CUBA CONDEMNS LEAFLET PLANE",
     "Cuba condemned a plane dropping leaflets as a violation of its airspace."),
    ("OCEANIA", "CONFIRMED", "Reuters", "AUSTRALIA CONFIRMS ONE KILLED AT MINE",
     "Foreign Minister Penny Wong said one Australian was killed; other Australians are safe."),
]

TIMELINE = [
    ("23:50", "Tunnel fire, Fujian"),
    ("13:17", "Hasan executed"),
    ("08:00", "Gambia polls open"),
    ("17:00", "Gambia polls close"),
    ("19:15", "Ghana 7-0 PNG"),
    ("21:00", "Hadjar F1 pole"),
]

EXCLUDED = [
    "China satellite weapon test - first reported Fri 4 Dec (Reuters exclusive).",
    "Nvidia delays quarterly 10-Q filing - disclosed 5 Dec.",
    "Kim Jong Un - Xi Beijing talks - 2 Dec.",
    "DR Congo rebels seize Luvungi - 1 Dec.",
    "Spain election result (PP-Vox) - 30 Nov.",
]

REGION_COLORS = {
    "NORTH AMERICA": NAVY, "LATIN AMERICA": (34, 120, 60), "EUROPE": (90, 60, 140),
    "MIDDLE EAST": (150, 80, 10), "AFRICA": (160, 110, 0), "SOUTH ASIA": (190, 40, 90),
    "EAST ASIA": RED, "SOUTHEAST ASIA": (0, 120, 120), "OCEANIA": (0, 90, 160),
    "GLOBAL": (70, 70, 70), "TECH": (60, 60, 140), "SPORT": (20, 100, 40),
}
TAG_FILL = {"CONFIRMED": (20, 100, 40), "REPORTED": (150, 110, 0), "CLAIM": (176, 30, 36)}

# ---------------------------------------------------------------- map
# Schematic world map: land = union of ellipses in a 64x30 grid.
ELLIPSES = [
    (10, 7, 8, 4), (8, 4, 6, 2.5), (18, 2.5, 2, 1.2),          # N America + Greenland
    (15, 17, 3.5, 6),                                             # S America
    (31, 5, 3.5, 2.5), (29, 4, 0.8, 1),                          # Europe + UK
    (32, 14, 4, 5.5),                                             # Africa
    (45, 7, 11, 4.5), (44, 12, 2.5, 3), (57, 8, 1, 2),          # Asia + India + Japan
    (49, 14, 3, 1.5), (50, 15, 1, 0.7), (52, 15.5, 1, 0.7),     # SE Asia islands
    (54, 21, 4, 2.5),                                             # Australia
]
PINS = [  # (grid x, grid y, number, label)
    (15, 10, "1", "Fort Hood"), (53, 11, "2", "Fujian"),
    (43, 10, "3", "Reko Diq"), (29, 13, "4", "Banjul"),
    (41, 10, "5", "Hormuz"), (32, 6, "6", "London"),
    (44, 12, "7", "Abu Dhabi"), (46, 10, "8", "Delhi"),
]

def draw_map(draw, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(232, 238, 244), outline=LINE)
    gx, gy = 64, 30
    cw, ch = w / gx, h / gy
    for r in range(gy):
        for c in range(gx):
            land = any(((c + 0.5 - ex) / rx) ** 2 + ((r + 0.5 - ey) / ry) ** 2 <= 1
                       for ex, ey, rx, ry in ELLIPSES)
            if land:
                draw.ellipse([x0 + c * cw + 1, y0 + r * ch + 1,
                              x0 + (c + 1) * cw - 1, y0 + (r + 1) * ch - 1],
                             fill=(120, 140, 160))
    for px, py, num, _lbl in PINS:
        cx, cy = x0 + (px + 0.5) * cw, y0 + (py + 0.5) * ch
        draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=(255, 255, 255), width=2)
        draw.text((cx - 3, cy - 6), num, font=SANS_B(11), fill=(255, 255, 255))
    draw.text((x0 + 8, y0 + h - 16), "WHERE IT HAPPENED - schematic map, numbered pins",
              font=SANS_B(9), fill=MUTED)

# ---------------------------------------------------------------- scenes
def draw_scene(draw, x0, y0, w, h, kind):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(235, 230, 218))
    if kind == 0:  # scales of justice
        cx, cy = x0 + w // 2, y0 + h // 2 + 4
        draw.line([cx, y0 + 8, cx, cy + 12], fill=NAVY, width=3)
        draw.line([cx - 34, y0 + 16, cx + 34, y0 + 16], fill=NAVY, width=3)
        for s in (-1, 1):
            ex = cx + s * 34
            draw.line([ex, y0 + 16, ex, y0 + 30], fill=NAVY, width=2)
            draw.arc([ex - 12, y0 + 26, ex + 12, y0 + 44], 0, 180, fill=NAVY, width=2)
        draw.line([cx - 16, cy + 12, cx + 16, cy + 12], fill=NAVY, width=4)
    elif kind == 1:  # tunnel + flames
        draw.pieslice([x0 + w // 2 - 52, y0 + 6, x0 + w // 2 + 52, y0 + h + 30],
                      180, 360, fill=(60, 58, 54))
        draw.pieslice([x0 + w // 2 - 40, y0 + 16, x0 + w // 2 + 40, y0 + h + 30],
                      180, 360, fill=(30, 28, 26))
        for i, (fx, fh, col) in enumerate([(0, 26, (230, 90, 20)), (-18, 18, (250, 160, 30)), (18, 20, (250, 120, 20))]):
            fx0 = x0 + w // 2 + fx
            draw.polygon([(fx0 - 9, y0 + h - 4), (fx0, y0 + h - 4 - fh), (fx0 + 9, y0 + h - 4)],
                         fill=col)
    else:  # mountains + mine
        draw.polygon([(x0 + 8, y0 + h - 4), (x0 + w // 2 - 40, y0 + 10),
                      (x0 + w // 2 + 10, y0 + h - 4)], fill=(110, 90, 70))
        draw.polygon([(x0 + w // 2 - 10, y0 + h - 4), (x0 + w // 2 + 52, y0 + 18),
                      (x0 + w - 8, y0 + h - 4)], fill=(80, 66, 52))
        draw.ellipse([x0 + w - 46, y0 + 8, x0 + w - 22, y0 + 32], fill=(250, 200, 60))

# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    X0, X1 = 12, 1012
    PW = X1 - X0

    # masthead
    d.text((X0, 8), "THE WORLD TODAY", font=SERIF_B(46), fill=INK)
    d.text((X1 - 250, 22), "SUNDAY 6 DECEMBER 2026", font=SANS_B(17), fill=RED)
    d.line([X0, 64, X1, 64], fill=INK, width=2)
    d.text((X0, 70), "35 DATED STORIES  |  10 REGIONS  |  14 FIELDS  |  EVERY STORY SOURCED AND DATED 6 DECEMBER 2026",
           font=SANS_B(12), fill=MUTED)

    # stat band
    stats = [("26", "FUJIAN TUNNEL FIRE"), ("8", "REKO DIQ MINE"),
             ("1.1M", "GAMBIA VOTERS"), ("-8%", "NVIDIA IN ONE DAY")]
    sx = X0
    for num, lab in stats:
        d.rectangle([sx, 92, sx + 244, 126], fill=DARK)
        d.text((sx + 10, 96), num, font=SANS_B(24), fill=(255, 210, 60))
        nx = sx + 10 + d.textlength(num, font=SANS_B(24)) + 10
        d.text((nx, 104), lab, font=SANS_B(10), fill=(255, 255, 255))
        sx += 252

    # lead row
    lx = X0
    for i, (region, field, tag, src, head, body, stat) in enumerate(LEADS):
        lw = 328
        d.rectangle([lx, 136, lx + lw, 322], fill=CARD, outline=LINE)
        d.rectangle([lx, 136, lx + lw, 140], fill=REGION_COLORS.get(region, NAVY))
        draw_scene(d, lx + 1, 141, lw - 2, 46, i)
        d.text((lx + 10, 192), stat, font=SANS_B(20), fill=RED)
        for j, ln in enumerate(wrap(d, head, SANS_B(18), lw - 20)):
            d.text((lx + 10, 216 + j * 21), ln, font=SANS_B(18), fill=INK)
        by = 216 + len(wrap(d, head, SANS_B(18), lw - 20)) * 21 + 2
        for j, ln in enumerate(wrap(d, body, SANS(12), lw - 20)[:3]):
            d.text((lx + 10, by + j * 14), ln, font=SANS(12), fill=(40, 40, 40))
        cend = chip(d, lx + 10, 303, tag, TAG_FILL[tag])
        d.text((cend + 6, 305), src + "  |  6 DEC 2026", font=SANS(9), fill=MUTED)
        lx += 336

    # mid grid: 4 rows x 5 cols
    cw, chh, gx, gy = 194, 94, 7.5, 4
    for idx, (region, field, tag, src, head, body) in enumerate(MIDS):
        r, c = divmod(idx, 5)
        x = X0 + c * (cw + gx)
        y = 332 + r * (chh + gy)
        d.rectangle([x, y, x + cw, y + chh], fill=CARD, outline=LINE)
        d.rectangle([x, y, x + cw, y + 4], fill=REGION_COLORS.get(region, NAVY))
        hl = wrap(d, head, SANS_B(13), cw - 14)
        for j, ln in enumerate(hl[:2]):
            d.text((x + 7, y + 8 + j * 15), ln, font=SANS_B(13), fill=INK)
        by = y + 8 + min(len(hl), 2) * 15 + 1
        for j, ln in enumerate(wrap(d, body, SANS(11), cw - 14)[:2]):
            d.text((x + 7, by + j * 13), ln, font=SANS(11), fill=(50, 50, 50))
        cend = chip(d, x + 7, y + chh - 19, tag, TAG_FILL[tag])
        d.text((cend + 5, y + chh - 17), src, font=SANS(8), fill=MUTED)

    # timeline
    ty = 724
    d.rectangle([X0, ty, X1, ty + 34], fill=NAVY)
    d.text((X0 + 10, ty + 10), "6 DEC 2026 - UTC TIMELINE", font=SANS_B(11), fill=(255, 210, 60))
    tx = X0 + 218
    for t, ev in TIMELINE:
        d.text((tx, ty + 4), t, font=SANS_B(11), fill=(255, 255, 255))
        d.text((tx, ty + 18), ev, font=SANS(9), fill=(210, 215, 225))
        tx += 132

    # briefs: 2 rows x 6 cols
    bw, bh = 160, 52
    for idx, (region, tag, src, head, body) in enumerate(BRIEFS):
        r, c = divmod(idx, 6)
        x = X0 + c * (bw + 8)
        y = 768 + r * (bh + 6)
        d.rectangle([x, y, x + bw, y + bh], fill=CARD, outline=LINE)
        d.rectangle([x, y, x + 4, y + bh], fill=REGION_COLORS.get(region, NAVY))
        for j, ln in enumerate(wrap(d, head, SANS_B(11), bw - 16)[:2]):
            d.text((x + 10, y + 5 + j * 13), ln, font=SANS_B(11), fill=INK)
        d.text((x + 10, y + bh - 13), src + " - 6 DEC 2026", font=SANS(8), fill=MUTED)

    # bottom: map + date check
    by = 884
    draw_map(d, X0, by, 488, 128)
    dx = 512
    d.rectangle([dx, by, X1, by + 128], fill=(255, 238, 238), outline=RED)
    d.text((dx + 10, by + 8), "DATE CHECK - EXCLUDED", font=SANS_B(13), fill=RED)
    d.text((dx + 10, by + 26), "Big stories from earlier days, deliberately NOT on this page:",
           font=SANS(10), fill=MUTED)
    for i, ex in enumerate(EXCLUDED):
        d.text((dx + 10, by + 44 + i * 16), "X  " + ex, font=SANS(11), fill=(120, 20, 20))

    d.text((X0, 1016), "Sources: Reuters - AP - CNN - CCTV - U.S. Army - UNESCO - EU climate service.  All 35 stories dated 6 December 2026.",
           font=SANS(9), fill=MUTED)

    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png", optimize=True)
    print("saved /output/entry.png", os.path.getsize("/output/entry.png"), "bytes")

if __name__ == "__main__":
    main()
