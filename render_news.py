#!/usr/bin/env python3
"""Render the front page for 'Today's News in One Image' — Sunday 6 Dec 2026.

Build-time only. Draws a flat-vector newspaper front page (1024x1024) with
Pillow from the verified stories below, and writes assets/entry.png.
The entry program (main.py) only copies that baked PNG at run time.

Stories verified 6 Dec 2026 (UTC) from Reuters / Al Jazeera / Kyodo / AP:
  LEAD  Israel says it killed Hamas military chief Nafez Sabih in an overnight
        Gaza strike, announced Sunday 6 Dec (Reuters, Al Jazeera, Xinhua).
  1     Gambia count: Barrow leads early tally, 03:00 GMT 6 Dec
        (The Alkamba Times / Reuters).
  2     Eisenkot faces Sunday-night deadline to form an Israeli government
        (Reuters, 6 Dec).
  3     Bank of Japan to raise its rate to 1.5% next week, Kyodo reports
        Sunday (Reuters, 6 Dec).
  4     Surfer killed in shark attack off Narooma, New South Wales, Sunday
        morning (Reuters, 6 Dec).
  5     US stocks go 23 hours a day from 9 p.m. ET tonight (Nasdaq / Reuters).
  6     F1 season ends today in Abu Dhabi; Hadjar on maiden pole (Reuters).
  BG    Saturday 5 Dec, labelled background only: Bitcoin slide
        $58,900 -> $50,800 -> $41,400; US military executes Nidal Hasan
        by firing squad, first in 65 years.

Render pipeline (all geometry in pixels, origin top-left):
  masthead (title, rules, dateline) -> lead story (headline and body left,
  night-skyline illustration right) -> 2 rows x 3 cards (mini-illustration,
  headline, body, source line) -> "yesterday, for context" strip -> footer.
  Layout numbers live in the LAYOUT block below as named constants, not as
  inline literals, so a spacing change touches one constant.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "entry.png")

PAPER = (246, 241, 231)
INK = (25, 23, 19)
RED = (163, 22, 33)
CARD = (255, 253, 248)
BORDER = (200, 190, 168)
MUTED = (90, 84, 72)
NAVY = (22, 35, 61)
NAVY2 = (14, 24, 46)
GOLD = (232, 190, 90)

# ---------------------------------------------------------------- layout (px)
# Every vertical spacing on the page is one of these; changing a gap means
# editing a single constant. Values are the ones the 6 Dec front page shipped with.
MASTHEAD_TOP = 20       # y of the masthead title
TITLE_TO_RULE = 72      # title block down to the first rule
RULE_PAIR_GAP = 6       # gap between the red and black masthead rules
DATELINE_TOP_GAP = 12   # rule down to the dateline
DATELINE_TO_RULE = 26   # dateline down to the rule under it
LEAD_TOP_GAP = 14       # rule under dateline down to the lead block
CARDS_TOP_GAP = 12      # lead block down to the first card row
CARD_ROW_GAP = 12       # gap between the two card rows
BG_STRIP_GAP = 8        # second card row down to the background strip
FOOTER_BOTTOM = 26      # footer text baseline above the bottom edge
FOOTER_RULE_GAP = 8     # rule above the footer text

FD = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FD, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FD, "DejaVuSerif.ttf")
SANS = os.path.join(FD, "DejaVuSans.ttf")
SANS_B = os.path.join(FD, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, fnt, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def rule(d, x0, y, x1, color=INK, w=2):
    d.line([(x0, y), (x1, y)], fill=color, width=w)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")
MX = 28  # side margin
CW = W - 2 * MX  # 968 content width

# ---------------------------------------------------------------- masthead
y = MASTHEAD_TOP
d.text((MX, y), "THE ONE-PAGE NEWS", font=font(SERIF_B, 56), fill=INK)
tw = d.textlength("THE ONE-PAGE NEWS", font=font(SERIF_B, 56))
d.text((W - MX - d.textlength("No. 340", font=font(SANS_B, 15)), y + 8),
       "No. 340", font=font(SANS_B, 15), fill=MUTED)
y += TITLE_TO_RULE
rule(d, MX, y, W - MX, RED, 4)
y += RULE_PAIR_GAP
rule(d, MX, y, W - MX, INK, 2)
y += DATELINE_TOP_GAP
dateline = "SUNDAY 6 DECEMBER 2026  ·  THE WORLD IN ONE PAGE  ·  EVERY STORY DATED AND SOURCED"
d.text(((W - d.textlength(dateline, font=font(SANS_B, 15))) / 2, y),
       dateline, font=font(SANS_B, 15), fill=INK)
y += DATELINE_TO_RULE
rule(d, MX, y, W - MX, INK, 2)

# ---------------------------------------------------------------- lead story
LY = y + LEAD_TOP_GAP  # ~150
LEAD_H = 300
ILL_X = 640
ILL_W = W - MX - ILL_X  # 356
ILL_H = LEAD_H - 8
# illustration: night skyline over Gaza City
d.rectangle([ILL_X, LY, ILL_X + ILL_W, LY + ILL_H], fill=NAVY)
# stars
for (sx, sy, r) in [(660, 168, 2), (700, 180, 1), (760, 165, 2), (820, 175, 1),
                    (880, 162, 2), (940, 185, 1), (720, 200, 1), (850, 200, 2),
                    (680, 215, 1), (960, 210, 2), (790, 190, 1), (910, 225, 1)]:
    d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(240, 235, 210))
# crescent moon
d.ellipse([ILL_X + 300, LY + 18, ILL_X + 332, LY + 50], fill=(238, 226, 190))
d.ellipse([ILL_X + 310, LY + 14, ILL_X + 340, LY + 46], fill=NAVY)
# searchlight beams
d.polygon([(ILL_X + 30, LY + ILL_H), (ILL_X + 150, LY + 30), (ILL_X + 168, LY + 30),
           (ILL_X + 70, LY + ILL_H)], fill=(240, 235, 200, 26))
d.polygon([(ILL_X + 320, LY + ILL_H), (ILL_X + 230, LY + 50), (ILL_X + 246, LY + 50),
           (ILL_X + 340, LY + ILL_H)], fill=(240, 235, 200, 22))
# skyline silhouettes with lit windows
import random
random.seed(6)
bx = ILL_X
while bx < ILL_X + ILL_W - 30:
    bw = random.randint(34, 62)
    bh = random.randint(90, 190)
    by = LY + ILL_H - bh
    d.rectangle([bx, by, bx + bw, LY + ILL_H], fill=NAVY2)
    for wy in range(by + 12, LY + ILL_H - 12, 22):
        for wx in range(bx + 8, bx + bw - 8, 16):
            if random.random() < 0.35:
                d.rectangle([wx, wy, wx + 6, wy + 8], fill=GOLD)
    bx += bw + 4
# jet silhouette (small, high)
jx, jy = ILL_X + 130, LY + 46
d.polygon([(jx, jy), (jx + 46, jy + 5), (jx + 46, jy + 9), (jx, jy + 9)], fill=(8, 12, 24))
d.polygon([(jx + 16, jy + 1), (jx + 26, jy - 10), (jx + 31, jy + 1)], fill=(8, 12, 24))
d.polygon([(jx + 34, jy + 8), (jx + 42, jy + 17), (jx + 38, jy + 8)], fill=(8, 12, 24))
d.text((ILL_X + 8, LY + 8), "GAZA CITY — OVERNIGHT",
       font=font(SANS_B, 12), fill=(220, 215, 195))

# lead text, left of illustration
tx = MX
ty = LY + 2
d.text((tx, ty), "LEAD STORY  —  GAZA", font=font(SANS_B, 14), fill=RED)
ty += 24
headline = "Israel says it killed Hamas military chief in overnight Gaza strike"
hl = wrap(d, headline, font(SERIF_B, 36), ILL_X - MX - 24)
ty = draw_lines(d, hl, tx, ty, font(SERIF_B, 36), INK, 43)
ty += 8
body = ("The Israeli military said on Sunday it had killed Nafez Sabih, head of "
        "Hamas's armed wing. Prime Minister Benjamin Netanyahu and Defence "
        "Minister Israel Katz called Sabih the fifth commander of the military "
        "wing killed since the Gaza war began in October 2023. Officials at "
        "al-Shifa hospital said four people were killed and nine wounded.")
bl = wrap(d, body, font(SANS, 15), ILL_X - MX - 24)
ty = draw_lines(d, bl, tx, ty, font(SANS, 15), INK, 21)
ty += 8
d.text((tx, ty), "SOURCE: REUTERS · AL JAZEERA · XINHUA  —  6 DECEMBER 2026",
       font=font(SANS_B, 13), fill=RED)

# ---------------------------------------------------------------- cards
CY = LY + LEAD_H + CARDS_TOP_GAP
rule(d, MX, CY - 6, W - MX, INK, 2)
CARD_W = (CW - 2 * 14) // 3  # 313
CARD_H = 218
GAP = 14

CARDS = [
    ("GAMBIA", (24, 96, 88), "Barrow leads early Gambia count",
     "With 18.87% of results in by 03:00 GMT, President Adama Barrow led on "
     "49.04%, ahead of Ousainou Darboe on 29.81%. The official result is "
     "expected today.",
     "ALKAMBA TIMES", "ballot"),
    ("ISRAEL", (58, 84, 130), "Eisenkot faces Sunday-night deadline",
     "Ex-military chief Gadi Eisenkot must tell President Isaac Herzog by "
     "Sunday night that he has formed a government — or seek a 14-day "
     "extension.",
     "REUTERS", "clock"),
    ("JAPAN", (146, 96, 44), "Bank of Japan to lift rate to 1.5%",
     "The Bank of Japan has told the government it plans to raise its policy "
     "rate to 1.5% from 1.25% at its December 17–18 meeting, Kyodo reported "
     "on Sunday.",
     "REUTERS / KYODO", "chart"),
    ("AUSTRALIA", (28, 110, 140), "Surfer killed in shark attack off Narooma",
     "A man in his 20s died on Sunday morning after a shark mauled him while "
     "surfing at Handkerchief Beach, Narooma, NSW. Nearby beaches are closed.",
     "REUTERS", "wave"),
    ("MARKETS", (34, 110, 66), "Wall Street goes 23 hours a day — tonight",
     "From 9 p.m. ET on Sunday, Nasdaq and NYSE Arca will trade US stocks 23 "
     "hours a day, five days a week — the first overnight session in US history.",
     "REUTERS", "candle"),
    ("SPORT", (150, 40, 40), "F1 season ends today in Abu Dhabi",
     "Isack Hadjar starts from his first Formula 1 pole for today's "
     "season-ending Abu Dhabi Grand Prix, ahead of Max Verstappen, in the "
     "last race of the year.",
     "REUTERS", "flag"),
]


def mini_illustration(kind, x, y, w, h, base):
    d.rectangle([x, y, x + w, y + h], fill=base)
    if kind == "ballot":  # ballot drum + marbles (Gambia votes with marbles)
        # drum: cylinder body with rim
        d.rectangle([x + 30, y + 12, x + 78, y + h - 6], fill=(250, 246, 235))
        d.ellipse([x + 30, y + 6, x + 78, y + 20], fill=(200, 60, 50))
        d.ellipse([x + 38, y + 9, x + 70, y + 17], fill=(120, 30, 30))
        d.rectangle([x + 30, y + 26, x + 78, y + 32], fill=(220, 210, 190))
        for (mx, my, c) in [(x + 110, y + 16, (90, 160, 220)), (x + 132, y + 30, (230, 200, 80)),
                            (x + 114, y + 38, (200, 70, 70)), (x + 146, y + 14, (120, 200, 120))]:
            d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=c)
        d.ellipse([x + 250, y + 12, x + 272, y + 34], fill=(250, 246, 235))
        d.ellipse([x + 262, y + 26, x + 284, y + 48], fill=(230, 200, 80))
    elif kind == "clock":  # deadline clock + parliament building
        cx, cy = x + 44, y + h // 2
        d.ellipse([cx - 19, cy - 19, cx + 19, cy + 19], fill=(250, 246, 235))
        d.ellipse([cx - 19, cy - 19, cx + 19, cy + 19], outline=(30, 30, 40), width=2)
        d.line([(cx, cy), (cx, cy - 12)], fill=(30, 30, 40), width=3)
        d.line([(cx, cy), (cx + 10, cy + 4)], fill=(30, 30, 40), width=3)
        # parliament: pediment + columns + base
        bx0 = x + 108
        d.polygon([(bx0 - 6, y + 16), (bx0 + 78, y + 16), (bx0 + 36, y + 4)], fill=(250, 246, 235))
        for i in range(3):
            px = bx0 + 6 + i * 24
            d.rectangle([px, y + 18, px + 12, y + h - 12], fill=(250, 246, 235))
        d.rectangle([bx0 - 6, y + h - 12, bx0 + 78, y + h - 6], fill=(250, 246, 235))
    elif kind == "chart":  # rising bars + yen
        for i, bh in enumerate([12, 20, 16, 28, 38]):
            px = x + 24 + i * 34
            d.rectangle([px, y + h - 8 - bh, px + 20, y + h - 8], fill=(250, 246, 235))
        d.line([(x + 20, y + h - 16), (x + 210, y + 10)], fill=(163, 22, 33), width=3)
        d.polygon([(x + 210, y + 10), (x + 196, y + 10), (x + 210, y + 24)], fill=(163, 22, 33))
        d.text((x + 236, y + 8), "¥", font=font(SANS_B, 26), fill=(250, 246, 235))
    elif kind == "wave":  # wave + shark fin
        for k in range(3):
            yy = y + 18 + k * 12
            d.arc([x + 16, yy - 10, x + 120, yy + 22], 180, 360, fill=(250, 246, 235), width=3)
        d.polygon([(x + 150, y + h - 8), (x + 178, y + 8), (x + 206, y + h - 8)], fill=(30, 30, 40))
        d.arc([x + 210, y + 26, x + 300, y + 52], 180, 360, fill=(250, 246, 235), width=3)
    elif kind == "candle":  # candlesticks + clock
        for i, (o, c) in enumerate([(30, 22), (22, 34), (34, 26), (26, 40)]):
            px = x + 30 + i * 44
            d.line([(px + 8, y + 8), (px + 8, y + h - 8)], fill=(250, 246, 235), width=2)
            top = y + 12 + (40 - max(o, c))
            d.rectangle([px, top, px + 16, top + abs(o - c) + 6],
                        fill=(250, 246, 235) if c > o else (163, 22, 33))
        d.ellipse([x + 236, y + 12, x + 272, y + 48], fill=(250, 246, 235))
        d.line([(x + 254, y + 30), (x + 254, y + 20)], fill=(30, 30, 40), width=2)
        d.line([(x + 254, y + 30), (x + 262, y + 33)], fill=(30, 30, 40), width=2)
    elif kind == "flag":  # chequered flag on pole + track curve
        d.line([(x + 24, y + 6), (x + 24, y + h - 6)], fill=(250, 246, 235), width=3)
        for r in range(3):
            for c in range(4):
                if (r + c) % 2 == 0:
                    d.rectangle([x + 28 + c * 14, y + 6 + r * 14, x + 42 + c * 14, y + 20 + r * 14],
                                fill=(250, 246, 235))
        d.arc([x + 130, y + 2, x + 300, y + h + 28], 270, 90, fill=(250, 246, 235), width=4)
        d.ellipse([x + 160, y + 12, x + 174, y + 26], fill=(232, 190, 90))


def draw_card(cx, cy, kicker, base, headline, body, source, kind):
    d.rectangle([cx, cy, cx + CARD_W, cy + CARD_H], fill=CARD)
    d.rectangle([cx, cy, cx + CARD_W, cy + CARD_H], outline=BORDER, width=1)
    mini_illustration(kind, cx + 1, cy + 1, CARD_W - 2, 48, base)
    y = cy + 48 + 7
    d.text((cx + 12, y), kicker, font=font(SANS_B, 12), fill=RED)
    y += 17
    hl = wrap(d, headline, font(SERIF_B, 20), CARD_W - 24)
    y = draw_lines(d, hl[:2], cx + 12, y, font(SERIF_B, 20), INK, 24)
    y += 4
    bl = wrap(d, body, font(SANS, 13), CARD_W - 24)
    src_y = cy + CARD_H - 22
    max_lines = max(1, (src_y - 4 - y) // 17)
    draw_lines(d, bl[:max_lines], cx + 12, y, font(SANS, 13), INK, 17)
    d.text((cx + 12, src_y),
           "SOURCE: %s  ·  6 DEC 2026" % source, font=font(SANS_B, 11), fill=RED)


for row in range(2):
    for col in range(3):
        i = row * 3 + col
        kicker, base, headline, body, source, kind = CARDS[i]
        draw_card(MX + col * (CARD_W + GAP), CY + row * (CARD_H + CARD_ROW_GAP),
                  kicker, base, headline, body, source, kind)

# ---------------------------------------------------------------- background strip
BY = CY + 2 * CARD_H + CARD_ROW_GAP + BG_STRIP_GAP
rule(d, MX, BY, W - MX, INK, 2)
by = BY + 10
d.text((MX, by), "YESTERDAY, FOR CONTEXT — SATURDAY 5 DECEMBER",
       font=font(SANS_B, 12), fill=RED)
by += 20
bg = ("Bitcoin slid from $58,900 to $41,400 in a day, dipping below $42,000 for "
      "the first time in three years.  ·  The US military executed Fort Hood "
      "gunman Nidal Hasan by firing squad, its first execution in 65 years.")
bl = wrap(d, bg, font(SANS, 13), CW)
by = draw_lines(d, bl, MX, by, font(SANS, 13), MUTED, 17)

# ---------------------------------------------------------------- footer
FY = H - FOOTER_BOTTOM
rule(d, MX, FY - FOOTER_RULE_GAP, W - MX, BORDER, 1)
d.text((MX, FY), "All stories reported 6 December 2026 (UTC) unless labelled. Sources named on each card.",
       font=font(SANS, 11), fill=MUTED)
d.text((W - MX - d.textlength("THE ONE-PAGE NEWS", font=font(SANS_B, 11)), FY),
       "THE ONE-PAGE NEWS", font=font(SANS_B, 11), fill=MUTED)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
