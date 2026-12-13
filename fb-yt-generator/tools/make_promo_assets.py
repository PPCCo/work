#!/usr/bin/env python3
"""
make_promo_assets.py — generates the art used by templates/ads/*.json (Christmas sale look).

Writes to assets/promo/:
  bg-<theme>.jpg          1080x1920 festive scenes (night sky, glow behind the product stage, bokeh, string lights,
                          snowy pine hills). Built per platform so the empty "UI zones" carry artwork, not blank colour.
  logo-light.png          Evrin logo re-coloured for DARK backgrounds (wordmark -> warm ivory, icon colours kept)
  logo-dark.png           the original lock-up (for light backgrounds), trimmed
  badge-sale-<c>.png      "50% OFF" starburst sticker (gold / red)
  ribbon-<c>.png          swallow-tail banner, no text (the text is a template text layer, so it is editable)
  sparkle.png / sparkle-gold.png   4-point glints (twinkle via `pulse`)
  glow-gold.png / glow-white.png   soft halos (sit behind the CTA / stickers)

Edit SALE below to change the offer, then:  python tools/make_promo_assets.py
Requires Pillow + numpy.
"""
from __future__ import annotations

import math
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "promo"
FONTS = ROOT / "assets" / "fonts"
W, H = 1080, 1920

# ───────────────────────────── the offer (edit me) ─────────────────────────────
SALE = {"percent": "50%", "word": "OFF"}

# bottom of the platform safe zone (px from the top @1080x1920) — the scene starts below it
SAFE_BOTTOM = {"tiktok": 1520, "reels": 1250, "shorts": 1520, "facebook": 1250, "pinterest": 1500}

# name -> palette. sky = (top, mid, bottom) gradient, glow = stage light, tree = silhouette colours
THEMES = {
    "midnight": dict(plat="tiktok", sky=("#0E0A33", "#2A1A74", "#180F4A"), glow="#7A4DE0", glow_a=0.55,
                     bokeh=["#FFC857", "#FF6FB1", "#9D7BFF", "#FFFFFF"], tree=("#1A1260", "#0F0B3C", "#08062A"),
                     snow="#E9E4FF", snow_shadow="#8E86D6", wire="#D9B25A", lights=["#FFC857", "#FF6FB1", "#7FE3FF", "#FFFFFF"]),
    "emerald": dict(plat="reels", sky=("#041D16", "#0C4D38", "#06281E"), glow="#2FB383", glow_a=0.50,
                    bokeh=["#F5C76A", "#FFE9B0", "#7FE0B4", "#FFFFFF"], tree=("#0B3A2B", "#062619", "#03170F"),
                    snow="#EAFBF3", snow_shadow="#7DB8A0", cabin=(800, 0), wire="#C9A24D", lights=["#FFD97A", "#FFF1CC", "#FF8A6B", "#9FF0CE"]),
    "winter": dict(plat="shorts", sky=("#071A33", "#0F4778", "#0A2A4D"), glow="#4DB0F2", glow_a=0.55,
                   bokeh=["#BFE6FF", "#FFFFFF", "#FFD27A", "#7FC8FF"], tree=("#0F3A63", "#0A2748", "#061A33"),
                   snow="#F2FAFF", snow_shadow="#8FBCE0", wire="#9FB8CE", lights=["#BFE6FF", "#FFFFFF", "#FFD27A", "#FF8FA8"]),
    "cranberry": dict(plat="facebook", sky=("#3C0710", "#8A1626", "#52091A"), glow="#E8505E", glow_a=0.50,
                      bokeh=["#FFD27A", "#FFE9B0", "#FF9AA4", "#FFFFFF"], tree=("#144B35", "#0B2F21", "#061C13"),
                      snow="#FFF6F0", snow_shadow="#D9A3A8", cabin=(270, 0), wire="#D8B15A", lights=["#FFD27A", "#FFFFFF", "#7FE0B4", "#FF9AA4"]),
    "cream": dict(plat="pinterest", sky=("#FFF9EE", "#F7E6C8", "#F2DDBA"), glow="#FFFFFF", glow_a=0.85,
                  bokeh=["#E0B25A", "#C8423E", "#8FB08F", "#FFFFFF"], tree=("#9CB89B", "#5E8A68", "#2F5D46"),
                  snow="#FFFFFF", snow_shadow="#E3D2B5", wire="#B89350", lights=["#E8B44C", "#D45A55", "#7FA97F", "#FFFFFF"],
                  light=True),
}


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONTS / name), size)


def hexc(h: str, a: int = 255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def rgb(h):
    return hexc(h)[:3]


def lerp(a, b, k):
    return a + (b - a) * k


# ───────────────────────────────── backgrounds ─────────────────────────────────

def vgrad(top, mid, bot):
    y = np.linspace(0, 1, H)[:, None]
    t, m, b = (np.array(rgb(c), float) for c in (top, mid, bot))
    k1 = np.clip(y / 0.5, 0, 1)
    k2 = np.clip((y - 0.5) / 0.5, 0, 1)
    col = np.where(y < 0.5, t + (m - t) * k1, m + (b - m) * k2)
    return np.repeat(col[:, None, :], W, axis=1)


def radial(cx, cy, rx, ry, power=2.0):
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
    return np.clip(1 - d, 0, 1) ** power


def bokeh_layer(th, rng, safe_bottom):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    cols = th["bokeh"]
    light = th.get("light")
    for _ in range(44):
        r = rng.choice([14, 18, 24, 30, 38, 46, 58, 72])
        x, y = rng.uniform(-20, W + 20), rng.uniform(40, safe_bottom + 120)
        c = hexc(rng.choice(cols))
        a = int(rng.uniform(22, 70) if not light else rng.uniform(26, 58))
        d.ellipse([x - r, y - r, x + r, y + r], fill=c[:3] + (a,))
        if r > 30 and rng.random() < .6:  # lens-ring edge
            d.ellipse([x - r, y - r, x + r, y + r], outline=c[:3] + (min(255, a + 40),), width=2)
    return lay.filter(ImageFilter.GaussianBlur(3.2))


def glint(size, color, arms=4, thin=0.10, glow=0.55):
    """Soft 4-point star glint (RGBA)."""
    S = size * 4
    yy, xx = np.mgrid[0:S, 0:S]
    x = (xx - S / 2) / (S / 2)
    y = (yy - S / 2) / (S / 2)
    a = np.zeros((S, S))
    for ang in ([0, math.pi / 2] if arms == 4 else [0]):
        c, s = math.cos(ang), math.sin(ang)
        u = x * c + y * s            # along the arm
        v = -x * s + y * c           # across the arm
        arm = np.exp(-(v / (thin * (1 - np.abs(u) * .92) + 1e-3)) ** 2 * 1.2) * np.clip(1 - np.abs(u), 0, 1) ** 1.6
        a = np.maximum(a, arm)
    r = np.sqrt(x ** 2 + y ** 2)
    a = np.maximum(a, np.exp(-(r / (0.16)) ** 2) * 1.0)         # hot centre
    a = np.maximum(a, np.exp(-(r / (0.5)) ** 2) * glow * .5)     # halo
    a = np.clip(a, 0, 1)
    im = np.zeros((S, S, 4), np.uint8)
    im[..., :3] = rgb(color) if isinstance(color, str) else color
    im[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(im, "RGBA").resize((size, size), Image.LANCZOS)


def sparkle_layer(th, rng, safe_bottom):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    base = "#FFFFFF" if not th.get("light") else "#E0B25A"
    for _ in range(46):
        s = rng.choice([14, 18, 22, 28, 36, 52])
        x, y = rng.uniform(10, W - 10), rng.uniform(10, safe_bottom + 60)
        g = glint(s, base if rng.random() < .7 else th["bokeh"][0])
        g.putalpha(g.getchannel("A").point(lambda v: int(v * rng.uniform(.35, .9))))
        lay.alpha_composite(g, (int(x - s / 2), int(y - s / 2)))
    return lay


def string_lights(th, rng, y0, depth):
    """Hanging fairy-light garland across the top (lives in the platform's unusable top margin)."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d, g = ImageDraw.Draw(lay), ImageDraw.Draw(glow)
    wire = hexc(th["wire"])
    swags = 3 if depth > 160 else 2
    seg = (W + 120) / swags
    pts_all = []
    for i in range(swags):
        x0 = -60 + i * seg
        x1 = x0 + seg
        pts = []
        for k in range(61):
            u = k / 60
            x = lerp(x0, x1, u)
            y = y0 + depth * 4 * u * (1 - u)       # parabola sag
            pts.append((x, y))
        d.line(pts, fill=wire[:3] + (200,), width=4, joint="curve")
        pts_all.append(pts)
        for k in range(1, 7):
            x, y = pts[int(k / 7 * 60)]
            c = hexc(rng.choice(th["lights"]))
            r = 13
            g.ellipse([x - r * 2.6, y + 8 - r * 2.6, x + r * 2.6, y + 8 + r * 2.6], fill=c[:3] + (90,))
            d.ellipse([x - 7, y - 4, x + 7, y + 4], fill=wire[:3] + (255,))               # socket
            d.ellipse([x - r + 2, y, x + r - 2, y + 2 * r + 4], fill=c[:3] + (255,))       # bulb
            d.ellipse([x - 4, y + 5, x + 1, y + 12], fill=(255, 255, 255, 200))            # highlight
    glow = glow.filter(ImageFilter.GaussianBlur(14))
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    out.alpha_composite(glow)
    out.alpha_composite(lay)
    return out


def pine(d, cx, base_y, h, w, fill, snow=None, tiers=5, jag=True, rng=None):
    """Stylised pine: stacked, slightly drooping tiers (drawn on a supersampled canvas)."""
    tier_h = h / (tiers + .6)
    for i in range(tiers):
        top = base_y - h + i * tier_h * .86
        bot = top + tier_h * 1.55
        half = w * (0.30 + 0.70 * (i + 1) / tiers) / 2
        pts = [(cx, top)]
        n = 4
        for k in range(n + 1):                       # right edge, scalloped
            u = k / n
            pts.append((cx + half * (0.18 + .82 * u) + (6 if (jag and k % 2) else 0), lerp(top + tier_h * .55, bot, u)))
        for k in range(n, -1, -1):                   # left edge
            u = k / n
            pts.append((cx - half * (0.18 + .82 * u) - (6 if (jag and k % 2) else 0), lerp(top + tier_h * .55, bot, u)))
        d.polygon(pts, fill=fill)
        if snow:
            cap = [(cx, top), (cx + half * .42, top + tier_h * .75), (cx + half * .12, top + tier_h * .66),
                   (cx - half * .12, top + tier_h * .8), (cx - half * .45, top + tier_h * .78)]
            d.polygon(cap, fill=snow)
    d.rectangle([cx - w * .035, base_y - h * .05, cx + w * .035, base_y + h * .02], fill=fill)


def scene(th, safe_bottom, rng):
    """Snowy hills + three depths of pines. Starts just below the platform's safe zone."""
    S = 2
    lay = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    avail = min(H - safe_bottom, 460)
    horizon = safe_bottom + min((H - safe_bottom) * 0.12, 54)
    light = th.get("light")
    t_far, t_mid, t_near = (hexc(c) for c in th["tree"])
    snow, shade = hexc(th["snow"]), hexc(th["snow_shadow"])

    def hill(y0, amp, ph, col, freq=1.0):
        pts = [(0, H * S)]
        for x in range(0, W * S + 1, 8):
            u = x / (W * S)
            y = y0 + amp * (math.sin(u * math.pi * 2 * freq + ph) * .6 + math.sin(u * math.pi * 5 * freq + ph * 2) * .25)
            pts.append((x, y * S))
        pts.append((W * S, H * S))
        d.polygon(pts, fill=col)

    # far hills (blend toward the sky)
    sky_b = hexc(th["sky"][2])
    far = tuple(int(lerp(sky_b[i], shade[i], .35)) for i in range(3)) + (255,)
    hill(horizon - avail * .08, 30, 0.6, far, 0.8)
    # far pines
    for _ in range(11):
        x = rng.uniform(-30, W + 30)
        h = rng.uniform(avail * .26, avail * .42)
        pine(d, x * S, (horizon + 14) * S, h * S, h * .50 * S, t_far, tiers=5, rng=rng)
    hill(horizon, 30, 1.9, tuple(int(lerp(shade[i], snow[i], .45)) for i in range(3)) + (255,), 1.1)
    # mid pines
    for _ in range(8):
        x = rng.uniform(-30, W + 30)
        h = rng.uniform(avail * .36, avail * .56)
        pine(d, x * S, (horizon + avail * .16) * S, h * S, h * .52 * S, t_mid, tiers=5, rng=rng)
    hill(horizon + avail * .16, 38, 0.2, tuple(int(lerp(shade[i], snow[i], .7)) for i in range(3)) + (255,), 0.9)
    # near pines framing the left and right edges (larger, with snow caps)
    for side in (0, 1):
        for j in range(2):
            x = (rng.uniform(-10, 70) + j * 120) if side == 0 else (W - rng.uniform(-10, 70) - j * 120)
            h = avail * (.80 - j * .22) + rng.uniform(-10, 10)
            pine(d, x * S, (horizon + avail * .42) * S, h * S, h * .56 * S, t_near,
                 snow=(snow[:3] + (235,)) if not light else (255, 255, 255, 235), tiers=6, rng=rng)
    hill(horizon + avail * .40, 44, 1.2, snow, 0.7)

    if th.get("cabin"):
        bx, by = th["cabin"]            # base-centre of the cabin on the mid hill
        bx, by = bx * S, (horizon + avail * .26) * S
        wd, ht = 250 * S, 130 * S
        wall = hexc(th["tree"][2])
        d.polygon([(bx - wd / 2, by), (bx + wd / 2, by), (bx + wd / 2, by - ht), (bx - wd / 2, by - ht)], fill=wall)
        d.rectangle([bx + wd * .22, by - ht - 70 * S, bx + wd * .36, by - ht + 10 * S], fill=wall)           # chimney
        d.polygon([(bx - wd * .62, by - ht + 8 * S), (bx, by - ht - 110 * S), (bx + wd * .62, by - ht + 8 * S)], fill=wall)
        d.polygon([(bx - wd * .62, by - ht + 8 * S), (bx, by - ht - 110 * S), (bx + wd * .62, by - ht + 8 * S),
                   (bx + wd * .5, by - ht + 22 * S), (bx, by - ht - 88 * S), (bx - wd * .5, by - ht + 22 * S)], fill=snow)
        for wx in (-.26, .26):
            x0 = bx + wd * wx
            d.rectangle([x0 - 24 * S, by - ht * .72, x0 + 24 * S, by - ht * .30], fill=(255, 214, 120, 255))
            d.line([x0, by - ht * .72, x0, by - ht * .30], fill=wall, width=3 * S)
        d.rectangle([bx - 22 * S, by - ht * .55, bx + 22 * S, by], fill=(255, 190, 90, 255))                 # door
        glow = Image.new("RGBA", lay.size, (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        for wx in (-.26, .26, 0):
            x0 = bx + wd * wx
            gd.ellipse([x0 - 70 * S, by - ht * .5 - 70 * S, x0 + 70 * S, by - ht * .3 + 70 * S], fill=(255, 190, 80, 90))
        lay.alpha_composite(glow.filter(ImageFilter.GaussianBlur(26 * S)))
        # re-draw snow in front of the cabin foot
        d = ImageDraw.Draw(lay)
        hill(horizon + avail * .34, 30, 0.9, tuple(int(lerp(shade[i], snow[i], .85)) for i in range(3)) + (255,), 0.9)
    # soft blue shade line on the snow and tiny sparkles
    lay = lay.resize((W, H), Image.LANCZOS)
    # tint the foreground snow toward the theme's shadow colour so it is not a flat white slab
    yy = np.linspace(0, 1, H)[:, None]
    k = np.clip((yy - (horizon / H)) / (1 - horizon / H), 0, 1) ** 1.4 * 0.55
    a = np.array(lay).astype(float)
    sh = np.array(shade[:3], float)
    mask = (a[..., 3:4] > 250)
    a[..., :3] = np.where(mask, a[..., :3] * (1 - k[..., None]) + sh * k[..., None], a[..., :3])
    lay = Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")
    return lay


def make_background(name, th, seed):
    rng = random.Random(seed)
    sb = SAFE_BOTTOM[th["plat"] if th["plat"] != "reels" else "reels"]
    base = vgrad(*th["sky"])
    # light pool behind the product stage + faint top glow
    gl = np.array(rgb(th["glow"]), float)
    for cx, cy, rx, ry, k in ((W * .45, H * .42, 760, 760, th["glow_a"]), (W * .5, H * .05, 900, 360, .22)):
        m = radial(cx, cy, rx, ry, 2.2)[..., None] * k
        base = base * (1 - m) + gl * m
    img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    img.alpha_composite(sparkle_layer(th, rng, sb))
    img.alpha_composite(bokeh_layer(th, rng, sb))
    top_margin = {"tiktok": 140, "reels": 270, "shorts": 180, "facebook": 270, "pinterest": 200}[th["plat"]]
    img.alpha_composite(string_lights(th, rng, y0=26, depth=min(70, top_margin * .42)))
    img.alpha_composite(scene(th, sb, rng))
    # bottom fade so any UI that lands there is calm, then a gentle vignette
    arr = np.array(img.convert("RGB")).astype(float)
    yy, xx = np.mgrid[0:H, 0:W]
    v = (((xx - W / 2) / (W * .75)) ** 2 + ((yy - H * .48) / (H * .72)) ** 2)
    arr *= (1 - np.clip(v - .25, 0, 1)[..., None] * (0.30 if not th.get("light") else 0.10))
    out = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")
    out.save(OUT / f"bg-{name}.jpg", quality=93, subsampling=0)
    print("  bg", name)


# ─────────────────────────────────── logo ───────────────────────────────────

def make_logos():
    src = Image.open(ROOT / "assets/logo/logo_text_3.png").convert("RGBA")   # circle badge + wordmark + descriptor
    a = np.array(src).astype(float)
    alpha = a[..., 3]
    lum = 0.3 * a[..., 0] + 0.59 * a[..., 1] + 0.11 * a[..., 2]
    mx, mn = a[..., :3].max(2), a[..., :3].min(2)
    sat = (mx - mn) / np.maximum(mx, 1)
    dark = (lum < 105) & (sat < .75) | (lum < 70)
    # keep the round badge exactly as designed (its dark disc is the identity); recolour only the wordmark region
    xs = np.where(alpha > 20)[1]
    badge_right = 556
    dark[:, :badge_right] = False
    ivory = np.array([255, 244, 222], float)
    # smooth: blend by darkness so anti-aliased edges stay clean
    k = np.clip((100 - lum) / 40, 0, 1)
    k[:, :badge_right] = 0
    rgbv = a[..., :3] * (1 - k[..., None]) + ivory * k[..., None]
    out = np.dstack([rgbv, alpha]).clip(0, 255).astype(np.uint8)
    light = Image.fromarray(out, "RGBA")
    # a whisper of gold glow behind the wordmark keeps it readable on any scene
    bb = light.getbbox()
    light = light.crop(bb)
    pad = 40
    canvas = Image.new("RGBA", (light.width + 2 * pad, light.height + 2 * pad), (0, 0, 0, 0))
    halo = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    halo.paste((0, 0, 0, 120), (pad, pad), light.getchannel("A"))
    halo = halo.filter(ImageFilter.GaussianBlur(14))
    canvas.alpha_composite(halo)
    canvas.alpha_composite(light, (pad, pad))
    canvas.save(OUT / "logo-light.png")
    dark_im = src.crop(src.getbbox())
    canvas2 = Image.new("RGBA", (dark_im.width + 2 * pad, dark_im.height + 2 * pad), (0, 0, 0, 0))
    canvas2.alpha_composite(dark_im, (pad, pad))
    canvas2.save(OUT / "logo-dark.png")
    print("  logos", canvas.size)


# ──────────────────────────── badges / ribbons / glows ───────────────────────────

def gradient_fill(size, c_top, c_bot, angle=90):
    w, h = size
    y = np.linspace(0, 1, h)[:, None]
    t, b = np.array(rgb(c_top), float), np.array(rgb(c_bot), float)
    col = t + (b - t) * y
    return Image.fromarray(np.repeat(col[:, None, :], w, axis=1).astype(np.uint8), "RGB")


def starburst(n, r_out, r_in, rot=0):
    return [((math.cos(rot + i * math.pi / n) * (r_out if i % 2 == 0 else r_in)),
             (math.sin(rot + i * math.pi / n) * (r_out if i % 2 == 0 else r_in))) for i in range(2 * n)]


def text_fit(d, xy, s, f, fill, anchor="mm", stroke=0, stroke_fill=None):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=stroke_fill)


def make_badge(name, outer, inner, ring, txt1, txt2):
    S = 3
    D = 560 * S
    cx = D / 2
    im = Image.new("RGBA", (D, D), (0, 0, 0, 0))
    # starburst
    burst = Image.new("RGBA", (D, D), (0, 0, 0, 0))
    ImageDraw.Draw(burst).polygon([(cx + x, cx + y) for x, y in starburst(18, D * .495, D * .42, -math.pi / 2)], fill=(255, 255, 255, 255))
    fillimg = gradient_fill((D, D), outer[0], outer[1]).convert("RGBA")
    fillimg.putalpha(burst.getchannel("A"))
    im.alpha_composite(fillimg)
    d = ImageDraw.Draw(im)
    # gold rim + inner disc
    r1, r2 = D * .365, D * .335
    d.ellipse([cx - r1, cx - r1, cx + r1, cx + r1], fill=hexc(ring))
    disc = gradient_fill((D, D), inner[0], inner[1]).convert("RGBA")
    m = Image.new("L", (D, D), 0)
    ImageDraw.Draw(m).ellipse([cx - r2, cx - r2, cx + r2, cx + r2], fill=255)
    disc.putalpha(m)
    im.alpha_composite(disc)
    d = ImageDraw.Draw(im)
    # text
    f1 = font("Poppins-Black.ttf", int(D * .255))
    f2 = font("Poppins-ExtraBold.ttf", int(D * .15))
    f3 = font("Poppins-Bold.ttf", int(D * .052))
    text_fit(d, (cx, cx - D * .035), txt1, f1, (255, 255, 255, 255))
    text_fit(d, (cx, cx + D * .135), txt2, f2, hexc(ring))
    # small arc-less label above
    text_fit(d, (cx, cx - D * .205), "CHRISTMAS SALE", f3, hexc(ring))
    # inner highlight sweep
    sw = Image.new("RGBA", (D, D), (0, 0, 0, 0))
    ImageDraw.Draw(sw).polygon([(cx - D * .35, cx - D * .3), (cx - D * .05, cx - D * .42), (cx - D * .3, cx + D * .05)], fill=(255, 255, 255, 38))
    sw.putalpha(ImageChops.multiply(sw.getchannel("A"), m))
    im.alpha_composite(sw)
    im = im.resize((D // S, D // S), Image.LANCZOS)
    im.save(OUT / f"badge-sale-{name}.png")
    print("  badge", name)


def make_ribbon(name, c1, c2, edge, w=1800, h=210):
    S = 2
    W2, H2 = w * S, h * S
    notch = int(h * .34 * S)
    body_y0, body_y1 = int(H2 * .18), int(H2 * .82)
    im = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    poly = [(notch * .1, body_y0), (W2 - notch * .1, body_y0), (W2 - notch * 1.1, (body_y0 + body_y1) / 2),
            (W2 - notch * .1, body_y1), (notch * .1, body_y1), (notch * 1.1, (body_y0 + body_y1) / 2)]
    mask = Image.new("L", (W2, H2), 0)
    ImageDraw.Draw(mask).polygon(poly, fill=255)
    fillimg = gradient_fill((W2, H2), c1, c2).convert("RGBA")
    fillimg.putalpha(mask)
    # soft drop shadow under the ribbon
    sh = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    sh.putalpha(mask.filter(ImageFilter.GaussianBlur(10 * S)).point(lambda v: int(v * .45)))
    im.alpha_composite(sh, (0, 10 * S))
    im.alpha_composite(fillimg)
    d = ImageDraw.Draw(im)
    # gold stitch lines inset from the edge
    ins = 10 * S
    for off, wd in ((ins, 3 * S), (ins + 7 * S, 1 * S)):
        inner = [(notch * .1 + off * 1.2, body_y0 + off), (W2 - notch * .1 - off * 1.2, body_y0 + off),
                 (W2 - notch * 1.1 - off * .2, (body_y0 + body_y1) / 2), (W2 - notch * .1 - off * 1.2, body_y1 - off),
                 (notch * .1 + off * 1.2, body_y1 - off), (notch * 1.1 + off * .2, (body_y0 + body_y1) / 2)]
        d.line(inner + [inner[0]], fill=hexc(edge, 235), width=wd, joint="curve")
    # glossy top highlight
    gl = Image.new("RGBA", (W2, H2), (0, 0, 0, 0))
    ImageDraw.Draw(gl).rectangle([0, body_y0, W2, body_y0 + (body_y1 - body_y0) * .42], fill=(255, 255, 255, 34))
    gl.putalpha(ImageChops.multiply(gl.getchannel("A"), mask))
    im.alpha_composite(gl)
    im = im.resize((w, h), Image.LANCZOS)
    im.save(OUT / f"ribbon-{name}.png")
    print("  ribbon", name)



def make_seal(name, c1, c2, ring, small, big1, big2, tcol="#FFFFFF"):
    """Round 'INSTANT DOWNLOAD' style seal (scalloped edge, gold ring)."""
    S = 3
    D = 400 * S
    cx = D / 2
    im = Image.new("RGBA", (D, D), (0, 0, 0, 0))
    scal = Image.new("L", (D, D), 0)
    sd = ImageDraw.Draw(scal)
    n = 28
    for i in range(n):
        a = i * 2 * math.pi / n
        r = D * .43
        x, y = cx + math.cos(a) * r, cx + math.sin(a) * r
        sd.ellipse([x - D * .055, y - D * .055, x + D * .055, y + D * .055], fill=255)
    sd.ellipse([cx - D * .43, cx - D * .43, cx + D * .43, cx + D * .43], fill=255)
    fill = gradient_fill((D, D), c1, c2).convert("RGBA")
    fill.putalpha(scal)
    im.alpha_composite(fill)
    d = ImageDraw.Draw(im)
    r = D * .365
    d.ellipse([cx - r, cx - r, cx + r, cx + r], outline=hexc(ring), width=int(D * .014))
    r2 = D * .335
    d.ellipse([cx - r2, cx - r2, cx + r2, cx + r2], outline=hexc(ring, 150), width=int(D * .005))
    text_fit(d, (cx, cx - D * .185), small, font("Poppins-Bold.ttf", int(D * .05)), hexc(ring))
    text_fit(d, (cx, cx - D * .045), big1, font("Poppins-Black.ttf", int(D * .125)), hexc(tcol))
    text_fit(d, (cx, cx + D * .085), big2, font("Poppins-Black.ttf", int(D * .098)), hexc(tcol))
    text_fit(d, (cx, cx + D * .205), "★ ★ ★", font("Poppins-Bold.ttf", int(D * .05)), hexc(ring))
    im = im.resize((D // S, D // S), Image.LANCZOS)
    im.save(OUT / f"seal-{name}.png")
    print("  seal", name)

def make_glows():
    for name, col in (("gold", "#FFC857"), ("white", "#FFFFFF")):
        S = 512
        yy, xx = np.mgrid[0:S, 0:S]
        r = np.sqrt(((xx - S / 2) / (S / 2)) ** 2 + ((yy - S / 2) / (S / 2)) ** 2)
        a = np.clip(1 - r, 0, 1) ** 2.2
        im = np.zeros((S, S, 4), np.uint8)
        im[..., :3] = rgb(col)
        im[..., 3] = (a * 255).astype(np.uint8)
        Image.fromarray(im, "RGBA").save(OUT / f"glow-{name}.png")
    glint(256, "#FFFFFF").save(OUT / "sparkle.png")
    glint(256, "#FFD27A").save(OUT / "sparkle-gold.png")
    print("  glows + sparkles")


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    print("Generating promo assets →", OUT)
    make_logos()
    make_glows()
    make_badge("gold", ("#FFE08A", "#E9A93A"), ("#B3162B", "#7E0C1C"), "#FFD97A", SALE["percent"], SALE["word"])
    make_badge("red", ("#E23B4E", "#A8132A"), ("#12684C", "#07382A"), "#FFD97A", SALE["percent"], SALE["word"])
    make_seal("instant", "#1D8A68", "#0B4A39", "#FFD97A", "PRINT AT HOME", "INSTANT", "DOWNLOAD")
    make_seal("instant-gold", "#FFE08A", "#E2A331", "#7E0C1C", "PRINT AT HOME", "INSTANT", "DOWNLOAD", tcol="#7E0C1C")
    make_ribbon("red", "#C9243A", "#8C1022", "#FFD97A")
    make_ribbon("green", "#14664B", "#0A3D2C", "#FFD97A")
    make_ribbon("gold", "#FFE08A", "#E2A331", "#8B5A12")
    for i, (name, th) in enumerate(THEMES.items()):
        make_background(name, th, seed=11 + i)
    print("done")


if __name__ == "__main__":
    main()
