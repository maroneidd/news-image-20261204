#!/usr/bin/env python3
"""Draw the news-image-20261204 entry: one day of world news, Friday 4 December 2026.

Layout (1024x1024, the competition.yaml gate: whole PNG, <=1 MiB, <=1024x1024):
  header band with title + date, then a 2-col x 3-row grid of story cards,
  then a sources footer. Deterministic: no timestamps, no randomness, so two
  runs of the entrypoint write identical bytes to /output/entry.png.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 24
GUTTER = 16
HEADER_H = 84
FOOTER_H = 36

BG = (238, 240, 242)
NAVY = (15, 42, 67)
NAVY_LIGHT = (27, 58, 88)
CARD = (255, 255, 255)
INK = (20, 28, 36)
MUTED = (96, 108, 120)
LINE = (214, 219, 224)
RED = (192, 57, 43)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


F_TITLE = font("DejaVuSans-Bold.ttf", 44)
F_SUB = font("DejaVuSans.ttf", 21)
F_TAG = font("DejaVuSans-Bold.ttf", 15)
F_HEAD = font("DejaVuSans-Bold.ttf", 25)
F_BODY = font("DejaVuSans.ttf", 19)
F_SRC = font("DejaVuSans.ttf", 14)
F_FOOT = font("DejaVuSans.ttf", 15)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def rounded(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def draw_header(draw):
    draw.rectangle([0, 0, W, HEADER_H + MARGIN], fill=NAVY)
    draw.rectangle([0, HEADER_H + MARGIN - 6, W, HEADER_H + MARGIN], fill=RED)
    draw.text((MARGIN + 4, 18), "THE WORLD IN ONE DAY", font=F_TITLE, fill=(255, 255, 255))
    draw.text((MARGIN + 4, 66), "Friday 4 December 2026  ·  six stories, one day",
              font=F_SUB, fill=(196, 210, 224))


def draw_footer(draw):
    y = H - FOOTER_H
    draw.text((MARGIN + 4, y + 8),
              "Sources: Reuters · AP · ABS-CBN News · Reserve Bank of India — every event dated Friday 4 December 2026",
              font=F_FOOT, fill=MUTED)


def icon_train(d, cx, cy, s, c):
    x0, y0 = cx - s // 2, cy - s // 2
    d.rounded_rectangle([x0 + 8, y0 + 6, x0 + s - 8, y0 + s - 22], radius=8, fill=c)
    d.rectangle([x0 + 14, y0 + 14, x0 + s // 2 - 4, y0 + 32], fill=(255, 255, 255))
    d.rectangle([x0 + s // 2 + 4, y0 + 14, x0 + s - 14, y0 + 32], fill=(255, 255, 255))
    d.ellipse([x0 + 16, y0 + s - 30, x0 + 30, y0 + s - 16], fill=(255, 255, 255))
    d.ellipse([x0 + s - 30, y0 + s - 30, x0 + s - 16, y0 + s - 16], fill=(255, 255, 255))
    d.line([x0 + 2, y0 + s - 8, x0 + s - 2, y0 + s - 8], fill=c, width=3)
    d.line([x0 + 2, y0 + s - 3, x0 + s - 2, y0 + s - 3], fill=c, width=3)


def icon_ship(d, cx, cy, s, c):
    x0, y0 = cx - s // 2, cy - s // 2
    d.rectangle([x0 + 18, y0 + 8, x0 + 30, y0 + 26], fill=c)
    d.rectangle([x0 + 34, y0 + 8, x0 + 46, y0 + 26], fill=c)
    d.rectangle([x0 + 50, y0 + 8, x0 + 62, y0 + 26], fill=c)
    d.polygon([(x0 + 6, y0 + 28), (x0 + s - 6, y0 + 28), (x0 + s - 14, y0 + 52),
               (x0 + 14, y0 + 52)], fill=c)
    d.arc([x0 + 6, y0 + 56, x0 + 34, y0 + 72], 0, 180, fill=c, width=3)
    d.arc([x0 + 40, y0 + 56, x0 + s - 6, y0 + 72], 0, 180, fill=c, width=3)


def icon_breach(d, cx, cy, s, c):
    x0, y0 = cx - s // 2, cy - s // 2
    d.ellipse([x0 + 14, y0 + 6, x0 + s - 14, y0 + 22], outline=c, width=4)
    d.line([x0 + 14, y0 + 14, x0 + 14, y0 + 56], fill=c, width=4)
    d.line([x0 + s - 14, y0 + 14, x0 + s - 14, y0 + 56], fill=c, width=4)
    d.arc([x0 + 14, y0 + 46, x0 + s - 14, y0 + 64], 0, 180, fill=c, width=4)
    d.line([x0 + s // 2 - 2, y0 + 24, x0 + s // 2 + 8, y0 + 40], fill=(192, 57, 43), width=4)
    d.line([x0 + s // 2 + 8, y0 + 40, x0 + s // 2 - 2, y0 + 52], fill=(192, 57, 43), width=4)


def icon_scales(d, cx, cy, s, c):
    x0, y0 = cx - s // 2, cy - s // 2
    d.line([cx, y0 + 8, cx, y0 + s - 14], fill=c, width=4)
    d.line([x0 + 10, y0 + 16, x0 + s - 10, y0 + 16], fill=c, width=4)
    d.line([x0 + 10, y0 + 16, x0 + 20, y0 + 44], fill=c, width=3)
    d.line([x0 + 10, y0 + 16, x0 + 2, y0 + 44], fill=c, width=3)
    d.arc([x0 - 2, y0 + 38, x0 + 22, y0 + 56], 0, 180, fill=c, width=3)
    d.line([x0 + s - 10, y0 + 16, x0 + s - 20, y0 + 44], fill=c, width=3)
    d.line([x0 + s - 10, y0 + 16, x0 + s - 2, y0 + 44], fill=c, width=3)
    d.arc([x0 + s - 22, y0 + 38, x0 + s + 2, y0 + 56], 0, 180, fill=c, width=3)
    d.line([x0 + 18, y0 + s - 10, x0 + s - 18, y0 + s - 10], fill=c, width=4)


def icon_bank(d, cx, cy, s, c):
    x0, y0 = cx - s // 2, cy - s // 2
    d.polygon([(cx, y0 + 6), (x0 + s - 6, y0 + 26), (x0 + 6, y0 + 26)], fill=c)
    for i in range(3):
        bx = x0 + 16 + i * 24
        d.rectangle([bx, y0 + 32, bx + 10, y0 + 58], fill=c)
    d.rectangle([x0 + 8, y0 + 62, x0 + s - 8, y0 + 68], fill=c)
    d.rectangle([x0 + 4, y0 + 70, x0 + s - 4, y0 + 76], fill=c)


def icon_mic(d, cx, cy, s, c):
    x0, y0 = cx - s // 2, cy - s // 2
    d.rounded_rectangle([cx - 12, y0 + 6, cx + 12, y0 + 38], radius=10, fill=c)
    d.line([cx - 8, y0 + 18, cx + 8, y0 + 18], fill=(255, 255, 255), width=2)
    d.line([cx - 8, y0 + 26, cx + 8, y0 + 26], fill=(255, 255, 255), width=2)
    d.arc([cx - 18, y0 + 30, cx + 18, y0 + 58], 0, 180, fill=c, width=4)
    d.line([cx, y0 + 44, cx, y0 + 66], fill=c, width=4)
    d.line([cx - 16, y0 + 70, cx + 16, y0 + 70], fill=c, width=4)


ICONS = {"train": icon_train, "ship": icon_ship, "breach": icon_breach,
         "scales": icon_scales, "bank": icon_bank, "mic": icon_mic}

# Six stories, all verified as Friday 4 December 2026 events.
STORIES = [
    {"tag": "ASIA", "color": (192, 57, 43), "icon": "train",
     "headline": "Kim heads home after first state visit to China",
     "body": "North Korea's leader crossed back at dawn by private train after a summit "
             "with Xi Jinping — the first such state visit in 44 years.",
     "source": "Reuters"},
    {"tag": "SECURITY", "color": (108, 52, 131), "icon": "ship",
     "headline": "US warplane disables tanker in Gulf of Oman",
     "body": "US munitions hit the stern of the Palau-flagged Pacific Archer after it left "
             "Bandar Abbas — the 15th ship disabled since the blockade began.",
     "source": "AP · US Central Command"},
    {"tag": "TECH", "color": (14, 124, 123), "icon": "breach",
     "headline": "Monash IVF hit by data breach",
     "body": "One of Australia's largest fertility clinics said a breach exposed patients' "
             "health and treatment details, possibly including bank data.",
     "source": "Reuters"},
    {"tag": "JUSTICE", "color": (31, 97, 141), "icon": "scales",
     "headline": "Duterte trial: second witness takes the stand",
     "body": "A former UN Special Rapporteur, code-named P-1100, testifies in The Hague on "
             "alleged extrajudicial killings in Davao, 2007–2009.",
     "source": "ABS-CBN News"},
    {"tag": "ECONOMY", "color": (147, 81, 22), "icon": "bank",
     "headline": "RBI hikes repo rate by 50 points to 6%",
     "body": "India's central bank surprised markets with a bigger-than-expected hike "
             "to tame inflation above 6%; stance stays calibrated tightening.",
     "source": "Reuters"},
    {"tag": "POLITICS", "color": (46, 125, 50), "icon": "mic",
     "headline": "Sara Duterte testifies in impeachment trial",
     "body": "The Philippine vice president takes the stand at 10 a.m. in Manila to answer "
             "the remaining charge of alleged unexplained wealth.",
     "source": "MCT Daily Brief"},
]


CARD_W = (W - 2 * MARGIN - GUTTER) // 2
CARD_H = 268
GRID_TOP = HEADER_H + MARGIN + GUTTER


def draw_card(draw, story, x, y):
    rounded(draw, [x, y, x + CARD_W, y + CARD_H], radius=14, fill=CARD,
            outline=LINE, width=1)
    # category tag chip
    tag = story["tag"]
    tw = draw.textlength(tag, font=F_TAG)
    chip = [x + 18, y + 16, x + 18 + tw + 20, y + 16 + 26]
    draw.rounded_rectangle(chip, radius=13, fill=story["color"])
    draw.text((chip[0] + 10, chip[1] + 5), tag, font=F_TAG, fill=(255, 255, 255))
    # pictogram in a tinted square, top right
    tint = tuple(min(255, int(c * 0.25 + 255 * 0.75)) for c in story["color"])
    draw.rounded_rectangle([x + CARD_W - 96, y + 14, x + CARD_W - 18, y + 92],
                           radius=12, fill=tint)
    ICONS[story["icon"]](draw, x + CARD_W - 57, y + 53, 72, story["color"])
    # headline, up to 2 lines
    hx, hw = x + 18, CARD_W - 36
    lines = wrap(draw, story["headline"], F_HEAD, hw)[:2]
    hy = y + 98
    for ln in lines:
        draw.text((hx, hy), ln, font=F_HEAD, fill=INK)
        hy += 29
    # body, up to 3 lines
    by = hy + 4
    for ln in wrap(draw, story["body"], F_BODY, hw)[:3]:
        draw.text((hx, by), ln, font=F_BODY, fill=(52, 64, 76))
        by += 23
    # source line, bottom left
    draw.text((hx, y + CARD_H - 28), story["source"], font=F_SRC, fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    draw_header(draw)
    draw_footer(draw)
    for i, story in enumerate(STORIES):
        row, col = divmod(i, 2)
        x = MARGIN + col * (CARD_W + GUTTER)
        y = GRID_TOP + row * (CARD_H + GUTTER)
        draw_card(draw, story, x, y)
    img.save("entry.png")
    print("wrote entry.png")


if __name__ == "__main__":
    main()
