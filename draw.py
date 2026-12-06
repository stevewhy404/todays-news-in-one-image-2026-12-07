#!/usr/bin/env python3
"""Render the Monday 7 December 2026 world-news front page (1024x1024 PNG).

Drawn with Pillow + DejaVu fonts at build time; the committed entry.png is
what main.py copies to /output/entry.png. Run: python3 draw.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (246, 241, 231)
INK = (20, 20, 20)
RED = (163, 22, 33)
SLATE = (46, 64, 87)
GREY = (90, 86, 78)
SKY = (174, 205, 225)
SAND = (238, 214, 170)
SEA = (64, 130, 168)
GREEN = (58, 122, 74)

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, fill=INK, leading=1.28):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def rule(draw, y, x0=36, x1=988, w=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=w)


def scene_skyline(draw, x0, y0, x1, y1):
    # Dawn sky, sun, city silhouette, one white dove.
    draw.rectangle([x0, y0, x1, y1], fill=(250, 214, 165))
    draw.rectangle([x0, y0 + (y1 - y0) // 2, x1, y1], fill=(238, 178, 120))
    cx, cy, r = x0 + (x1 - x0) // 4, y0 + 52, 26
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 244, 214))
    base = y1
    heights = [0.42, 0.62, 0.5, 0.74, 0.56, 0.68, 0.46]
    bw = (x1 - x0) / len(heights)
    for i, h in enumerate(heights):
        bx = x0 + i * bw
        top = base - int((y1 - y0) * h)
        draw.rectangle([bx + 3, top, bx + bw - 3, base], fill=SLATE)
        for wy in range(int(top) + 10, int(base) - 8, 16):
            draw.rectangle([bx + 8, wy, bx + 13, wy + 7], fill=(255, 220, 130))
    # Dove: body ellipse, head, one swept wing.
    dx, dy = x0 + (x1 - x0) * 0.68, y0 + 46
    draw.ellipse([dx - 26, dy - 9, dx + 26, dy + 9], fill=(255, 255, 255))
    draw.ellipse([dx + 20, dy - 14, dx + 32, dy - 2], fill=(255, 255, 255))
    draw.polygon([(dx - 4, dy - 4), (dx - 30, dy - 32), (dx - 10, dy - 2)],
                 fill=(255, 255, 255))


def scene_dome(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=SKY)
    cx = (x0 + x1) // 2
    ground = y1 - 4
    draw.rectangle([x0, ground, x1, y1], fill=(120, 110, 96))
    # Drum, dome and lantern, all inside the box.
    draw.rectangle([cx - 40, ground - 18, cx + 40, ground], fill=(214, 200, 170))
    draw.pieslice([cx - 40, ground - 52, cx + 40, ground - 16], 180, 360,
                  fill=(150, 120, 80))
    draw.rectangle([cx - 5, ground - 58, cx + 5, ground - 50],
                   fill=(150, 120, 80))
    for i in range(4):
        px = x0 + 12 + i * ((x1 - x0 - 24) // 3)
        draw.rectangle([px, ground - 12, px + 7, ground], fill=(240, 234, 220))


def scene_bigben(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(210, 222, 232))
    cx = (x0 + x1) // 2
    ground = y1 - 4
    draw.rectangle([x0, ground, x1, y1], fill=(110, 104, 92))
    # Tower and spire, scaled to the box.
    draw.rectangle([cx - 20, y0 + 22, cx + 20, ground], fill=(176, 148, 96))
    draw.polygon([(cx - 24, y0 + 22), (cx + 24, y0 + 22), (cx, y0 + 2)],
                 fill=(90, 70, 52))
    draw.ellipse([cx - 13, y0 + 30, cx + 13, y0 + 56], fill=(255, 250, 230))
    draw.line([(cx, y0 + 43), (cx, y0 + 34)], fill=INK, width=2)
    draw.line([(cx, y0 + 43), (cx + 6, y0 + 47)], fill=INK, width=2)
    for i in range(2):
        wy = y0 + 62 + i * 12
        if wy + 7 < ground:
            draw.rectangle([cx - 9, wy, cx + 9, wy + 7], fill=(60, 52, 44))


def scene_beach(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=SKY)
    draw.ellipse([x1 - 34, y0 + 4, x1 - 10, y0 + 28], fill=(255, 236, 170))
    mid = y0 + (y1 - y0) // 2
    draw.rectangle([x0, mid, x1, y1 - 12], fill=SEA)
    for k in range(3):
        ax = x0 + 8 + k * 48
        draw.arc([ax, mid + 4, ax + 34, mid + 16], 180, 360,
                 fill=(255, 255, 255), width=2)
    draw.rectangle([x0, y1 - 12, x1, y1], fill=SAND)
    draw.polygon([(x0 + 16, y1 - 12), (x0 + 40, y1 - 12), (x0 + 28, y1 - 30)],
                 fill=RED)
    draw.line([(x0 + 28, y1 - 30), (x0 + 28, y1 - 12)], fill=INK, width=2)


def scene_rupee(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=(255, 255, 255))
    draw.text((x0 + 8, y0 + 2), "\u20b9", font=SERIF_B(34), fill=RED)
    pts = [(x0 + 62, y1 - 10), (x0 + 84, y1 - 26), (x0 + 102, y1 - 20),
           (x0 + 122, y1 - 34), (x0 + 138, y1 - 42)]
    draw.line(pts, fill=SLATE, width=4, joint="curve")
    draw.polygon([(x0 + 138, y1 - 42), (x0 + 126, y1 - 40), (x0 + 134, y1 - 30)],
                 fill=SLATE)
    draw.line([(x0 + 58, y1 - 6), (x1 - 6, y1 - 6)], fill=GREY, width=2)
    draw.text((x0 + 62, y0 + 4), "6.00%", font=SANS_B(18), fill=SLATE)


def scene_cricket(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], fill=GREEN)
    draw.rectangle([x0, y1 - 12, x1, y1], fill=(196, 164, 120))
    cx = (x0 + x1) // 2
    for i, off in enumerate([-12, 0, 12]):
        draw.rectangle([cx + off - 3, y1 - 30, cx + off + 3, y1 - 12],
                       fill=(255, 220, 90))
    draw.rectangle([cx - 19, y1 - 33, cx + 19, y1 - 30], fill=(255, 220, 90))
    draw.ellipse([x1 - 30, y0 + 8, x1 - 12, y0 + 26], fill=(178, 34, 34))
    draw.polygon([(x0 + 18, y0 + 12), (x0 + 32, y0 + 6), (x0 + 46, y0 + 32),
                  (x0 + 32, y0 + 36)], fill=(214, 178, 120))
    draw.rectangle([x0 + 14, y0 + 2, x0 + 24, y0 + 14], fill=(160, 120, 70))


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead.
    title = "THE DAILY WORLD"
    tw = d.textlength(title, font=SERIF_B(62))
    d.text(((W - tw) / 2, 26), title, font=SERIF_B(62), fill=INK)
    rule(d, 104, w=3)
    rule(d, 110, w=1)
    d.text((36, 120), "MONDAY 7 DECEMBER 2026", font=SANS_B(19), fill=INK)
    right = "ONE PAGE  ·  WORLD NEWS"
    d.text((988 - d.textlength(right, font=SANS_B(19)), 120), right,
           font=SANS_B(19), fill=INK)
    rule(d, 148, w=1)

    # Lead story.
    d.text((36, 160), "MIDDLE EAST — LEAD STORY", font=SANS_B(17), fill=RED)
    d.text((36, 186), "HAMAS MILITARY CHIEF", font=SERIF_B(38), fill=INK)
    d.text((36, 228), "KILLED IN GAZA STRIKE", font=SERIF_B(38), fill=INK)
    body = ("The Israeli military said it killed Nafez Sbeih, the head of "
            "Hamas' armed wing, in an overnight strike on Gaza.")
    y = para(d, 36, 282, body, SANS(21), 600)
    d.text((36, y + 8), "Reuters — 7 Dec 2026", font=SANS(16), fill=GREY)
    scene_skyline(d, 660, 186, 988, 424)
    d.text((660, 430), "Gaza at dawn. Illustration.",
           font=SANS(14), fill=GREY)
    rule(d, 452, w=2)

    # Row two: two columns.
    col_w = 464
    # Vatican.
    d.text((36, 470), "THE VATICAN", font=SANS_B(16), fill=RED)
    y = para(d, 36, 494, "POPE LEO: END THE WAR, AID GAZA'S FLOODS",
             SERIF_B(27), col_w)
    y = para(d, 36, y + 6,
             "Pope Leo condemned attacks on Ukrainian civilians and urged "
             "urgent Gaza flood aid.",
             SANS(19), col_w)
    d.text((36, y + 6), "Reuters — 7 Dec 2026", font=SANS(15), fill=GREY)
    scene_dome(d, 36, 640, 200, 700)
    # London.
    d.text((524, 470), "LONDON", font=SANS_B(16), fill=RED)
    y = para(d, 524, 494, "MI6 CHIEF: RUSSIA WAGING SABOTAGE WAR",
             SERIF_B(27), col_w)
    y = para(d, 524, y + 6,
             "Britain's MI6 chief accused Russia of sabotage, assassinations "
             "and cyber attacks.",
             SANS(19), col_w)
    d.text((524, y + 6), "BBC — 7 Dec 2026", font=SANS(15), fill=GREY)
    scene_bigben(d, 524, 640, 688, 700)
    d.line([(500, 470), (500, 700)], fill=GREY, width=1)
    rule(d, 712, w=2)

    # Row three: three columns.
    cw, gap = 300, 26
    xs = [36, 36 + cw + gap, 36 + 2 * (cw + gap)]
    stories = [
        ("AUSTRALIA", "BONDI REMEMBERS, ONE YEAR ON",
         "Crowds gathered on Bondi Beach to mark the anniversary of the "
         "mass shooting, almost one year on.",
         "BBC — 7 Dec 2026", scene_beach),
        ("INDIA — BUSINESS", "RBI LIFTS RATE TO 6%",
         "The Reserve Bank of India raised its repo rate by 50 basis points "
         "to 6% to cool inflation.",
         "Jagran Josh — 7 Dec 2026", scene_rupee),
        ("SPORT", "INDIA U19s WIN 5–0",
         "India's Under-19 women beat England by seven wickets in Surat to "
         "complete a 5–0 T20 series win.",
         "Jagran Josh — 7 Dec 2026", scene_cricket),
    ]
    for x, (kick, head, text, src, scene) in zip(xs, stories):
        d.text((x, 730), kick, font=SANS_B(15), fill=RED)
        y = para(d, x, 754, head, SERIF_B(24), cw)
        y = para(d, x, y + 6, text, SANS(18), cw)
        d.text((x, y + 6), src, font=SANS(14), fill=GREY)
        scene(d, x, 916, x + 150, 956)
    d.line([(362, 730), (362, 954)], fill=GREY, width=1)
    d.line([(688, 730), (688, 954)], fill=GREY, width=1)
    rule(d, 968, w=2)
    foot = ("Sources: Reuters · BBC · Jagran Josh — every story dated "
            "7 December 2026")
    fw = d.textlength(foot, font=SANS(16))
    d.text(((W - fw) / 2, 980), foot, font=SANS(16), fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG")
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    build()
