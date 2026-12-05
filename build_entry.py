# Build script for the make.fun 2026-12-04 news-image entry.
# Deterministic: no randomness, no time, no network. Run twice -> identical bytes.
# Output: submission/entry.png (1024x1024, < 1 MiB). The submitted main.py only
# copies this file to /output/entry.png with the standard library.
from PIL import Image, ImageDraw, ImageFont
import hashlib, os

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "submission", "entry.png")

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def vgrad(draw, box, top, bottom):
    x0, y0, x1, y1 = box
    steps = max(1, y1 - y0)
    for i in range(steps):
        t = i / steps
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=c)

def text_fit(draw, cx, y, s, fnt, fill, max_w):
    # shrink font until it fits max_w
    size = fnt.size
    while size > 10:
        f = font(fnt.path, size)
        if draw.textlength(s, font=f) <= max_w:
            break
        size -= 1
    f = font(fnt.path, size)
    draw.text((cx - draw.textlength(s, font=f) / 2, y), s, font=f, fill=fill)
    return f

def caption(draw, box, lines, sub, accent):
    """Bottom caption band inside a panel box."""
    x0, y0, x1, y1 = box
    band_h = 30 + 30 * len(lines) + (26 if sub else 0)
    by0 = y1 - band_h
    draw.rectangle([x0, by0, x1, y1], fill=(8, 10, 16, 225))
    draw.rectangle([x0, by0, x0 + 8, y1], fill=accent)
    y = by0 + 10
    for ln in lines:
        f = font(BOLD, 34)
        # fit to panel width
        while f.size > 16 and draw.textlength(ln, font=f) > (x1 - x0 - 32):
            f = font(BOLD, f.size - 1)
        draw.text((x0 + 20, y), ln, font=f, fill=(255, 255, 255))
        y += f.size + 4
    if sub:
        f = font(REG, 20)
        while f.size > 12 and draw.textlength(sub, font=f) > (x1 - x0 - 32):
            f = font(REG, f.size - 1)
        draw.text((x0 + 20, y + 2), sub, font=f, fill=(205, 210, 220))

img = Image.new("RGB", (W, H), (10, 12, 18))
d = ImageDraw.Draw(img, "RGBA")

# ---------- banner ----------
d.rectangle([0, 0, W, 96], fill=(12, 16, 28))
d.rectangle([0, 96, W, 104], fill=(198, 32, 32))
d.text((24, 16), "4 DECEMBER 2026", font=font(BOLD, 52), fill=(255, 255, 255))
d.text((24, 72), "WORLD NEWS IN ONE IMAGE", font=font(BOLD, 20), fill=(255, 196, 66))
d.text((W - 24 - d.textlength("FIVE STORIES  ·  ONE DAY", font=font(BOLD, 20)), 40),
       "FIVE STORIES  ·  ONE DAY", font=font(BOLD, 20), fill=(150, 160, 180))

# ---------- hero: Houthi strike on Saudi base ----------
hx0, hy0, hx1, hy1 = 8, 112, 1016, 392
vgrad(d, (hx0, hy0, hx1, hy1), (58, 28, 66), (16, 10, 26))
# dusk glow low on the horizon (single sun, left)
d.ellipse([hx0 + 60, hy0 + 90, hx0 + 200, hy0 + 230], fill=(255, 140, 60))
d.ellipse([hx0 + 90, hy0 + 120, hx0 + 170, hy0 + 200], fill=(255, 200, 110))
# missile trail (arc kept inside the hero panel) + missile
d.arc([hx0 + 240, hy0 + 10, hx1 - 80, hy1 - 60], start=205, end=325, fill=(255, 220, 130), width=5)
d.polygon([(hx1 - 240, hy0 + 52), (hx1 - 202, hy0 + 70), (hx1 - 232, hy0 + 86)], fill=(255, 220, 130))
# explosion glow at the base, kept above the caption band, clear of towers
for r, col in [(52, (255, 170, 60)), (34, (255, 210, 110)), (18, (255, 240, 180))]:
    d.ellipse([hx0 + 320 - r, hy1 - 168 - r, hx0 + 320 + r, hy1 - 168 + r], fill=col)
# base silhouette: buildings, radar, watchtower
d.rectangle([hx0, hy1 - 78, hx1, hy1], fill=(10, 8, 16))
for bx, bw, bh in [(40, 90, 60), (150, 70, 44), (700, 110, 70), (830, 80, 50), (920, 70, 58)]:
    d.rectangle([hx0 + bx, hy1 - 78 - bh, hx0 + bx + bw, hy1 - 78], fill=(22, 18, 34))
d.rectangle([hx0 + 430, hy1 - 78 - 96, hx0 + 452, hy1 - 78], fill=(22, 18, 34))
d.ellipse([hx0 + 408, hy1 - 78 - 128, hx0 + 474, hy1 - 78 - 96], outline=(255, 220, 130), width=3)
d.line([(hx0 + 441, hy1 - 78 - 128), (hx0 + 470, hy1 - 78 - 160)], fill=(255, 220, 130), width=3)
d.rectangle([hx0 + 560, hy1 - 78 - 84, hx0 + 576, hy1 - 78], fill=(22, 18, 34))
d.rectangle([hx0 + 540, hy1 - 78 - 96, hx0 + 596, hy1 - 78 - 84], fill=(22, 18, 34))
# smoke above the explosion
for cx, cy, r in [(280, 80, 20), (320, 55, 26), (360, 82, 20)]:
    d.ellipse([hx0 + cx - r, hy0 + cy - r, hx0 + cx + r, hy0 + cy + r], fill=(120, 110, 130, 160))
caption(d, (hx0, hy0, hx1, hy1),
        ["HOUTHI STRIKE KILLS", "SYRIAN NAVY CHIEF"],
        "Missile hits Saudi base — 4 Syrian officers dead",
        (198, 32, 32))

# ---------- 2x2 grid ----------
panels = [
    # (box, sky_top, sky_bottom, accent, lines, sub, scene)
    ((8, 400, 504, 664), (24, 44, 84), (10, 16, 30), (198, 32, 32),
     ["KREMLIN READS FAKE", "UK–FRANCE CALL"],
     "London & Paris dismiss the transcript as forgery", "kremlin"),
    ((520, 400, 1016, 664), (70, 30, 26), (20, 10, 10), (255, 120, 40),
     ["FIRE AT SAROV", "NUCLEAR CENTRE"],
     "5 dead — officials say radiation levels normal", "sarov"),
    ((8, 672, 504, 936), (28, 96, 118), (12, 32, 44), (46, 160, 90),
     ["HAITI: TROOPS RETAKE", "POWER PLANT"],
     "Haitian & Salvadoran forces in Carrefour", "haiti"),
    ((520, 672, 1016, 936), (30, 60, 110), (12, 20, 40), (255, 196, 66),
     ["GONZÁLEZ RETURNS", "TO VENEZUELA"],
     "Opposition leader back after 2 years in exile", "caracas"),
]
for (x0, y0, x1, y1), top, bot, accent, lines, sub, scene in panels:
    vgrad(d, (x0, y0, x1, y1), top, bot)
    if scene == "kremlin":
        # red wall + towers with onion domes
        d.rectangle([x0, y1 - 90, x1, y1], fill=(122, 20, 24))
        for tx, tw, th in [(30, 60, 90), (120, 70, 115), (330, 70, 105), (420, 56, 85)]:
            d.rectangle([x0 + tx, y1 - 90 - th, x0 + tx + tw, y1 - 90], fill=(150, 26, 30))
            cx = x0 + tx + tw // 2
            d.ellipse([cx - tw // 2, y1 - 90 - th - 34, cx + tw // 2, y1 - 90 - th + 14], fill=(255, 196, 66))
            d.polygon([(cx - 4, y1 - 90 - th - 52), (cx + 4, y1 - 90 - th - 52), (cx, y1 - 90 - th - 34)], fill=(255, 196, 66))
        # forged transcript sheet, centre-top, clear of the domes
        d.rounded_rectangle([x0 + 190, y0 + 18, x0 + 310, y0 + 92], radius=10, fill=(240, 240, 235))
        d.line([(x0 + 206, y0 + 38), (x0 + 294, y0 + 38)], fill=(180, 40, 40), width=4)
        d.line([(x0 + 206, y0 + 54), (x0 + 294, y0 + 54)], fill=(120, 120, 120), width=3)
        d.line([(x0 + 206, y0 + 70), (x0 + 272, y0 + 70)], fill=(120, 120, 120), width=3)
        d.text((x0 + 212, y0 + 100), "✕ FAKE", font=font(BOLD, 26), fill=(255, 90, 80))
    elif scene == "sarov":
        # cooling tower (straight stack with a rim) + plant + flames
        d.rectangle([x0 + 322, y0 + 30, x0 + 362, y1 - 90], fill=(150, 150, 160))
        d.rectangle([x0 + 314, y0 + 22, x0 + 370, y0 + 34], fill=(170, 170, 180))
        d.rectangle([x0 + 40, y1 - 150, x0 + 240, y1 - 90], fill=(96, 96, 110))
        d.rectangle([x0 + 60, y1 - 190, x0 + 90, y1 - 150], fill=(96, 96, 110))
        d.rectangle([x0 + 390, y1 - 130, x0 + 470, y1 - 90], fill=(96, 96, 110))
        for fx, fh, col in [(110, 84, (255, 170, 60)), (150, 110, (255, 110, 40)), (190, 72, (255, 200, 90))]:
            d.polygon([(x0 + fx - 24, y1 - 90), (x0 + fx, y1 - 90 - fh),
                       (x0 + fx + 24, y1 - 90)], fill=col)
        for sx, sy, r in [(120, 60, 14), (150, 40, 18), (180, 62, 14)]:
            d.ellipse([x0 + sx - r, y0 + sy - r, x0 + sx + r, y0 + sy + r], fill=(150, 145, 155, 170))
        d.rectangle([x0, y1 - 90, x1, y1], fill=(16, 12, 12))
    elif scene == "haiti":
        # sun, power pylons, street
        d.ellipse([x1 - 110, y0 + 24, x1 - 30, y0 + 104], fill=(255, 196, 66))
        for px in [70, 200, 330]:
            d.line([(x0 + px, y1 - 90), (x0 + px, y0 + 90)], fill=(110, 135, 155), width=6)
            d.line([(x0 + px - 46, y0 + 110), (x0 + px + 46, y0 + 110)], fill=(110, 135, 155), width=6)
            d.line([(x0 + px - 34, y0 + 140), (x0 + px + 34, y0 + 140)], fill=(110, 135, 155), width=5)
        d.line([(x0, y0 + 110), (x1, y0 + 132)], fill=(110, 135, 155), width=3)
        d.rectangle([x0, y1 - 90, x1, y1], fill=(14, 18, 14))
        d.rectangle([x0 + 60, y1 - 150, x0 + 220, y1 - 90], fill=(72, 86, 78))
        d.rectangle([x0 + 300, y1 - 132, x0 + 430, y1 - 90], fill=(72, 86, 78))
        # flag on the left building, clear of the sun
        d.line([(x0 + 140, y1 - 150), (x0 + 140, y1 - 208)], fill=(220, 220, 220), width=4)
        d.polygon([(x0 + 140, y1 - 208), (x0 + 190, y1 - 196), (x0 + 140, y1 - 184)], fill=(46, 160, 90))
    elif scene == "caracas":
        # plane landing at dusk, runway
        d.ellipse([x0 + 40, y0 + 30, x0 + 120, y0 + 110], fill=(255, 210, 120))
        d.polygon([(x0 + 150, y0 + 90), (x0 + 400, y0 + 90), (x0 + 430, y0 + 108),
                   (x0 + 150, y0 + 108)], fill=(235, 235, 230))
        d.polygon([(x0 + 260, y0 + 90), (x0 + 300, y0 + 58), (x0 + 330, y0 + 58),
                   (x0 + 320, y0 + 90)], fill=(235, 235, 230))
        d.polygon([(x0 + 380, y0 + 90), (x0 + 420, y0 + 58), (x0 + 436, y0 + 66),
                   (x0 + 410, y0 + 90)], fill=(200, 200, 195))
        for wx in range(180, 390, 26):
            d.rectangle([x0 + wx, y0 + 94, x0 + wx + 12, y0 + 100], fill=(30, 60, 110))
        d.rectangle([x0, y1 - 70, x1, y1], fill=(16, 18, 26))
        d.rectangle([x0 + 40, y1 - 130, x0 + 180, y1 - 70], fill=(28, 34, 48))
        d.rectangle([x0 + 330, y1 - 118, x0 + 450, y1 - 70], fill=(28, 34, 48))
    caption(d, (x0, y0, x1, y1), lines, sub, accent)

# ---------- footer ----------
d.rectangle([0, 944, W, H], fill=(12, 16, 28))
d.text((24, 962), "Sources: AP · Just Security · SCMP · The Hindu — 4 Dec 2026",
       font=font(REG, 20), fill=(150, 160, 180))
d.text((W - 24 - d.textlength("EDITORIAL GRAPHIC", font=font(BOLD, 18)), 964),
       "EDITORIAL GRAPHIC", font=font(BOLD, 18), fill=(120, 130, 150))

img.save(OUT, format="PNG", optimize=True)
size = os.path.getsize(OUT)
h = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
print(f"saved {OUT} {size} bytes sha256={h}")
assert img.size == (1024, 1024) and size <= 1024 * 1024, "size constraint violated"
