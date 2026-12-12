#!/usr/bin/env python3
"""Generate placeholder assets so every sample template renders out of the box.
Replace them with your own background, product images, logo and ribbon."""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent / "demo-assets"
(ROOT / "products").mkdir(parents=True, exist_ok=True)
(ROOT / "text").mkdir(parents=True, exist_ok=True)
rng = random.Random(3)


def font(size, bold=True):
    for p in ["/System/Library/Fonts/Supplemental/Arial Bold.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        if Path(p).is_file():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size=size)


def background():  # 3:2 on purpose: shows "cover" cropping instead of stretching
    W, H = 3000, 2000
    im = Image.new("RGB", (W, H))
    top, bot = (246, 238, 226), (226, 212, 194)
    d = ImageDraw.Draw(im)
    for y in range(H):
        k = y / H
        d.line([0, y, W, y], fill=tuple(int(a + (b - a) * k) for a, b in zip(top, bot)))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    for _ in range(26):
        r = rng.randint(60, 220)
        x, y = rng.randint(0, W), rng.randint(0, H)
        g.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 240, rng.randint(40, 90)))
    glow = glow.filter(ImageFilter.GaussianBlur(40))
    im = Image.alpha_composite(im.convert("RGBA"), glow)
    noise = Image.effect_noise((W, H), 18).convert("RGBA")
    noise.putalpha(14)
    im = Image.alpha_composite(im, noise).convert("RGB")
    im.save(ROOT / "background.jpg", quality=92)


def mandala():  # portrait 4:5 coloring page
    W, H = 2400, 3000
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    cx, cy = W / 2, H / 2 - 80
    for ring, (r, petals) in enumerate([(980, 24), (780, 18), (580, 14), (380, 10), (200, 8)]):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline="black", width=10)
        for i in range(petals):
            a = 2 * math.pi * i / petals
            pr = r * 0.22
            px, py = cx + (r - pr) * math.cos(a), cy + (r - pr) * math.sin(a)
            d.ellipse([px - pr, py - pr * .6, px + pr, py + pr * .6], outline="black", width=8)
            d.line([cx + (r - 2 * pr) * math.cos(a), cy + (r - 2 * pr) * math.sin(a),
                    cx + r * math.cos(a), cy + r * math.sin(a)], fill="black", width=6)
    d.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], outline="black", width=10)
    d.rectangle([60, 60, W - 60, H - 60], outline=(40, 40, 40), width=6)
    d.text((W / 2, H - 150), "MANDALA · PAGE 01", font=font(64), fill="black", anchor="mm")
    im.save(ROOT / "products" / "01-mandala-page.png")


def pattern():  # square colourful print
    S = 2400
    im = Image.new("RGB", (S, S), (32, 54, 74))
    d = ImageDraw.Draw(im)
    pal = [(233, 110, 80), (242, 186, 73), (90, 170, 150), (238, 232, 220), (200, 90, 120)]
    n = 6
    c = S / n
    for i in range(n):
        for j in range(n):
            x, y = i * c, j * c
            col = pal[(i * 2 + j) % len(pal)]
            k = (i + j) % 3
            if k == 0:
                d.pieslice([x, y, x + 2 * c, y + 2 * c], 180, 270, fill=col)
            elif k == 1:
                d.ellipse([x + c * .15, y + c * .15, x + c * .85, y + c * .85], fill=col)
            else:
                d.polygon([(x, y + c), (x + c / 2, y), (x + c, y + c)], fill=col)
    im.save(ROOT / "products" / "02-geometric-print.png")


def landscape():  # 3:2 wall-art print
    W, H = 3000, 2000
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        k = y / H
        d.line([0, y, W, y], fill=(int(250 - 40 * k), int(190 - 60 * k), int(140 + 20 * k)))
    d.ellipse([1900, 380, 2400, 880], fill=(255, 236, 190))
    for i, (base, col) in enumerate([(1150, (196, 120, 110)), (1400, (140, 84, 96)), (1650, (82, 56, 76))]):
        pts = [(0, H)]
        for x in range(0, W + 100, 100):
            pts.append((x, base - 160 * math.sin(x / (420 + 90 * i) + i * 1.7) - 60 * math.sin(x / 170 + i)))
        pts.append((W, H))
        d.polygon(pts, fill=col)
    im.save(ROOT / "products" / "03-sunset-print.png")


def ornament():  # transparent cut-out (tests trim + alpha edges + shadow)
    W, H = 1800, 2200
    pad = 200
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    r = 700
    cx, cy = W / 2, H - pad - r
    ball = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(ball)
    for i in range(r, 0, -4):
        k = i / r
        bd.ellipse([cx - i - (1 - k) * 160, cy - i - (1 - k) * 200, cx + i - (1 - k) * 160, cy + i - (1 - k) * 200],
                   fill=(int(150 + 90 * (1 - k)), int(24 + 60 * (1 - k)), int(40 + 50 * (1 - k)), 255))
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    im.paste(ball, (0, 0), mask)
    d = ImageDraw.Draw(im)
    for k in (-0.35, 0, 0.35):
        y = cy + k * r
        half = math.sqrt(max(0, r * r - (k * r) ** 2))
        d.line([cx - half + 20, y, cx + half - 20, y], fill=(242, 196, 96, 255), width=26)
    d.rectangle([cx - 120, cy - r - 150, cx + 120, cy - r + 20], fill=(212, 170, 80, 255))
    d.arc([cx - 90, cy - r - 330, cx + 90, cy - r - 120], 180, 360, fill=(180, 180, 180, 255), width=22)
    im.save(ROOT / "products" / "04-ornament-cutout.png")


def logo():
    S = 900
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([10, 10, S - 10, S - 10], fill=(28, 46, 64, 255))
    d.ellipse([60, 60, S - 60, S - 60], outline=(242, 196, 96, 255), width=14)
    d.text((S / 2, S / 2 - 50), "YOUR", font=font(150), fill=(250, 244, 232), anchor="mm")
    d.text((S / 2, S / 2 + 110), "LOGO", font=font(150), fill=(242, 196, 96), anchor="mm")
    im.save(ROOT / "logo.png")


def ribbon():  # wide banner with notched ends — scaled to full width, never stretched
    W, H = 3000, 330
    ss = 2
    im = Image.new("RGBA", (W * ss, H * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    n = 90 * ss
    w, h = W * ss, H * ss
    band = [(0, 30 * ss), (w, 30 * ss), (w - n, h / 2), (w, h - 30 * ss), (0, h - 30 * ss), (n, h / 2)]
    d.polygon(band, fill=(150, 28, 46, 255))
    d.line([(n * 1.6, 58 * ss), (w - n * 1.6, 58 * ss)], fill=(242, 196, 96, 255), width=5 * ss)
    d.line([(n * 1.6, h - 58 * ss), (w - n * 1.6, h - 58 * ss)], fill=(242, 196, 96, 255), width=5 * ss)
    im = im.resize((W, H), Image.Resampling.LANCZOS)
    im.save(ROOT / "ribbon.png")


def texts():
    (ROOT / "text" / "headline.txt").write_text("12 Printable Coloring Pages\n")
    (ROOT / "text" / "badge.txt").write_text("Instant Download\n")
    (ROOT / "text" / "subline.txt").write_text("A4 · US Letter · 300 DPI\n")
    (ROOT / "text" / "products.txt").write_text(
        "# one product image per line; paths are relative to this file\n"
        "../products/01-mandala-page.png\n../products/02-geometric-print.png\n"
        "../products/03-sunset-print.png\n../products/04-ornament-cutout.png\n")


if __name__ == "__main__":
    background(); mandala(); pattern(); landscape(); ornament(); logo(); ribbon(); texts()
    print(f"demo assets written to {ROOT}")
