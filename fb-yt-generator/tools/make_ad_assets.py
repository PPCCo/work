#!/usr/bin/env python3
"""Placeholder assets for the social-ad templates (vertical backgrounds, wide logo, scrims, sample copy).
Replace logo-wide.png with your real logo, and edit the text files — every template reads them by name."""
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent / "demo-assets"
ADS = ROOT / "ads"
TXT = ROOT / "text" / "ads"
ADS.mkdir(parents=True, exist_ok=True)
TXT.mkdir(parents=True, exist_ok=True)
W, H = 1080, 1920
rng = random.Random(11)


def font(size):
    for p in ["/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]:
        if Path(p).is_file():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size=size)


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def background(name, top, bottom, glow, glow_alpha=70, bokeh=22):
    top, bottom, glow = hexrgb(top), hexrgb(bottom), hexrgb(glow)
    g = Image.linear_gradient("L").resize((W, H))
    im = Image.composite(Image.new("RGB", (W, H), bottom), Image.new("RGB", (W, H), top), g)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for _ in range(bokeh):
        r = rng.randint(50, 220)
        x, y = rng.randint(-50, W + 50), rng.randint(0, H)
        d.ellipse([x - r, y - r, x + r, y + r], fill=glow + (rng.randint(glow_alpha // 2, glow_alpha),))
    lay = lay.filter(ImageFilter.GaussianBlur(34))
    im = Image.alpha_composite(im.convert("RGBA"), lay)
    noise = Image.effect_noise((W, H), 16).convert("RGBA")
    noise.putalpha(12)
    Image.alpha_composite(im, noise).convert("RGB").save(ADS / name, quality=93)


def logo_wide():
    w, h = 1200, 300
    S = 2
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w * S - 1, h * S - 1], radius=h * S // 2, fill=hexrgb("#FFFFF0") + (255,))
    d.ellipse([34 * S, 34 * S, (h - 34) * S, (h - 34) * S], fill=hexrgb("#162550") + (255,))
    d.ellipse([58 * S, 58 * S, (h - 58) * S, (h - 58) * S], outline=hexrgb("#F4BD68") + (255,), width=8 * S)
    d.text((410 * S, 150 * S), "YOUR LOGO", font=font(112 * S), fill=hexrgb("#162550") + (255,), anchor="lm")
    im.resize((w, h), Image.Resampling.LANCZOS).save(ADS / "logo-wide.png")


def scrims():
    Image.new("RGBA", (64, 64), hexrgb("#162550") + (255,)).save(ADS / "scrim-solid.png")
    ramp = Image.linear_gradient("L").resize((W, H))  # 0 at top → 255 at bottom
    ink = Image.new("RGBA", (W, H), hexrgb("#162550") + (0,))
    top = ink.copy()
    top.putalpha(ramp.transpose(Image.Transpose.FLIP_TOP_BOTTOM).point(lambda v: int(max(0, (v - 150) / 105) * 215)))
    bot = ink.copy()
    bot.putalpha(ramp.point(lambda v: int(max(0, (v - 110) / 145) * 225)))
    top.save(ADS / "scrim-top.png")
    bot.save(ADS / "scrim-bottom.png")
    dual = Image.alpha_composite(top, bot)
    dual.save(ADS / "scrim-dual.png")


def copy():
    shared = {"shop-link": "etsy.com/shop/EvrinGoods", "tagline": "Download. Print. Enjoy.", "cta-shop-now": "SHOP NOW",
              "cta-save": "SAVE FOR LATER", "badge-instant": "INSTANT DOWNLOAD"}
    per = {
        "tiktok": {"hook": "BORED KIDS?\nSOLVED.", "features": "Instant digital download\nPrint at home in minutes\nReuse again and again",
                   "note": "Link in bio"},
        "reels": {"hook": "Pretty printables,\nready in minutes", "features": "Instant digital download\nPrint at home in minutes\n"
                  "A4 and US Letter sizes\nReuse again and again", "note": "Link in bio"},
        "shorts": {"hook": "STILL HUNTING FOR\nTHE PERFECT PRINTABLE?", "features": "Instant download\nPrint at home\nReuse forever",
                   "note": "Link in description"},
        "facebook": {"hook": "Skip the store.\nPrint it today.", "features": "Instant digital download\nPrint at home in minutes\n"
                     "A4 and US Letter sizes\nReuse again and again", "note": "Tap Shop Now to browse"},
        "pinterest": {"hook": "Printable activity\npages for kids", "features": "Instant download\nPrint at home\nReuse again and again",
                      "note": "Tap to shop"},
    }
    for k, v in shared.items():
        (TXT / f"{k}.txt").write_text(v + "\n")
    for plat, d in per.items():
        for k, v in d.items():
            (TXT / f"{plat}-{k}.txt").write_text(v + "\n")


if __name__ == "__main__":
    background("bg-indigo.jpg", "#162550", "#4A3A9A", "#7655C9", 80)       # Midnight Indigo → Amethyst
    background("bg-ivory.jpg", "#FFFFF0", "#F4DDB0", "#FFFFFF", 110)       # Ivory → Soft Amber (light, airy)
    background("bg-teal.jpg", "#0F3A55", "#24B5AE", "#A9D5F0", 60)         # deep blue → Turquoise
    logo_wide()
    scrims()
    copy()
    print(f"ad assets written to {ADS} and {TXT}")
