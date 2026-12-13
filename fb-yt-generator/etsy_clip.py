#!/usr/bin/env python3
"""
etsy_clip.py — template-driven product promo clips: Etsy listing videos AND vertical social ads
(TikTok, Instagram Reels, YouTube Shorts, Facebook, Pinterest) with stereo AAC audio.

Layers, bottom → top
  1. background         one still image (optional Ken Burns, blur, dim, vignette)
  2. products           your product images, moved by the template's choreography
  3. foreground-images  logo, ribbon, badges … drawn in the order listed
  4. foreground-text    text read from .txt files, drawn in the order listed

Frames are drawn with Pillow and piped straight into FFmpeg (no PNG per frame).
Every image is scaled uniformly (aspect ratio locked); "cover" crops, it never
stretches. Motion is sub-pixel, so slow moves glide instead of stepping.

Quick start
  python etsy_clip.py -t templates/carousel.json
  python etsy_clip.py -t templates/slow.json -b bg.jpg -p products/ -o out/slow.mp4
  python etsy_clip.py -t templates/slow.json --preview auto --guides   # contact sheet only
  python etsy_clip.py -t templates/slow.json --set output.duration=6 --set output.preset=portrait-4x5
  python etsy_clip.py -t templates/ads/tiktok.json --preview auto --guides   # platform UI zones shaded red
  python etsy_clip.py -t templates/ads/tiktok.json                           # video + audio + ad audit
  python etsy_clip.py -t templates/ads/tiktok.json --audio-only              # just the sound (fast to iterate)
  python etsy_clip.py -t templates/ads/tiktok.json --audio my-track.mp3      # your own licensed music

Requires: Python 3.9+, Pillow >= 10.1, FFmpeg on PATH. Optional: jsonschema (validation),
pillow-heif (iPhone .heic product photos), numpy (only for the built-in music/SFX synth in clip_audio.py).
"""
from __future__ import annotations

# ═════════════════════════════════════════════════════════════════════════════
#  USER SETTINGS — edit these, or override any of them on the command line.
#  None means "use what the template's `inputs` block says".
# ═════════════════════════════════════════════════════════════════════════════
TEMPLATE = "templates/slow.json"   # -t / --template
BACKGROUND = None                  # -b / --background   e.g. "assets/bg/background.jpg"
PRODUCTS = None                    # -p / --products     folder, .txt list, or list of files
OUTPUT = None                      # -o / --output       default: out/<template-name>.<format>
FFMPEG = "ffmpeg"
FFPROBE = "ffprobe"
# ═════════════════════════════════════════════════════════════════════════════

import argparse
import copy
import io
import json
import math
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

try:
    from PIL import Image, ImageChops, ImageColor, ImageDraw, ImageFilter, ImageFont, ImageOps
    from PIL import features as _pil_features
except ImportError:  # pragma: no cover
    sys.exit("Pillow is required:  pip install Pillow")

try:  # iPhone photos
    from pillow_heif import register_heif_opener  # type: ignore
    register_heif_opener()
except Exception:
    pass

SCRIPT_DIR = Path(__file__).resolve().parent
SCHEMA_FILE = SCRIPT_DIR / "etsy-clip.schema.json"
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".tif", ".tiff", ".bmp", ".gif", ".heic", ".heif"}
RS = Image.Resampling
HAS_RAQM = bool(_pil_features.check("raqm"))

# ─────────────────────────────── built-in defaults ───────────────────────────
# Anything a template leaves out falls back to these. Keep in sync with the schema.

OUTPUT_PRESETS = {
    "etsy-square": (1080, 1080),     # safest for Etsy: survives every crop Etsy applies
    "etsy-4x3": (1440, 1080),        # matches Etsy's default 4:3 listing-photo frame
    "landscape-16x9": (1920, 1080),
    "portrait-4x5": (1080, 1350),    # Instagram / Facebook feed
    "vertical-9x16": (1080, 1920),   # Reels, TikTok, Shorts, Pinterest video
    "pinterest-2x3": (1000, 1500),
}

SOCIAL = ("tiktok", "instagram-reels", "youtube-shorts", "facebook", "pinterest")
# safe = UI-overlay margins in px at 1080×1920, (top, right, bottom, left): keep text/logos inside.
# Sources differ by a few dozen px, so the strictest published value is used. Instagram/Facebook use Meta's
# ad guidance (14% top / 35% bottom). Pinterest's are an ESTIMATE (none of the guides covered it) — verify in-app.
# size_mb is a conservative cap (Pinterest web limit is 100 MB; the others allow far more).
PLATFORMS = {
    "etsy": dict(label="Etsy listing video", duration=(5, 15), size_mb=100, safe=None, audio="none"),
    "tiktok": dict(label="TikTok", duration=(9, 15), size_mb=100, safe=(140, 180, 400, 60), audio="aac"),
    "instagram-reels": dict(label="Instagram Reels", duration=(9, 20), size_mb=100, safe=(270, 180, 670, 65), audio="aac"),
    "youtube-shorts": dict(label="YouTube Shorts", duration=(9, 20), size_mb=100, safe=(180, 180, 400, 60), audio="aac"),
    "facebook": dict(label="Facebook Reels / Feed", duration=(9, 20), size_mb=100, safe=(270, 180, 670, 65), audio="aac"),
    "pinterest": dict(label="Pinterest", duration=(9, 20), size_mb=100, safe=(200, 100, 420, 60), audio="aac"),
}

DEFAULTS = {
    "inputs": {"background": None, "products": None},
    "output": {
        "preset": None, "width": 1080, "height": 1080, "fps": 30, "duration": 8.0,
        "format": "mp4", "codec": None, "quality": "high", "crf": None,
        "encoder-preset": "veryfast", "max-file-size-mb": 100,
        "fade-in": 0.0, "fade-out": 0.0, "fade-color": "#000000",
        "safe-area": "6%", "poster-at": None, "gif-fps": 15, "gif-width": 540,
        "platform-check": "etsy", "platform": None, "safe-zone": None,
        "audio": {
            "enabled": False, "file-path": None, "synth": {}, "volume": 1.0, "fade-in": 0.0,
            "fade-out": 0.8, "loudness": -14.0, "true-peak": -1.5, "bitrate": "192k",
            "sample-rate": 48000, "start-offset": 0.0,
            "sfx": {"enabled": True, "volume": 0.8, "auto": True}, "events": [],
        },
    },
    "background": {
        "color": "#F3EEE7", "fit": "cover", "focus": ["50%", "50%"], "blur": 0,
        "dim": None, "vignette": 0.0, "ken-burns": None,
    },
    "products": {
        "choreography": "stagger",
        "trim": True,
        "z-order": "index",
        "size": {"max-width": "50%", "max-height": "55%"},
        "style": {
            "apply-to": "opaque",
            "corner-radius": 0,
            "border": {"width": 0, "color": "#FFFFFF"},
            "shadow": {"enabled": True, "color": "#0000005A", "blur": "1.6%",
                       "offset-x": 0, "offset-y": "1.2%"},
        },
        "layout": {
            "type": "auto", "area": None, "center": ["50%", "50%"], "gap": "4%",
            "columns": None, "fan-angle": 24, "fan-spread": "42%", "fan-arc": "4%",
            "scatter-rotation": 10, "seed": 7, "slots": [],
        },
        "timing": {"lead-in": 0.3, "lead-out": 0.3, "overlap": 0.0, "stagger": 0.25,
                   "exit-order": "same", "last-stays": False},
        "enter": {"from": "bottom", "distance": "6%", "duration": 0.7, "easing": "ease-out-cubic",
                  "opacity": None, "scale": 1.0, "rotation": 0},
        "exit": {"to": "top", "distance": "6%", "duration": 0.6, "easing": "ease-in-cubic",
                 "opacity": None, "scale": 1.0, "rotation": 0},
        "hold": {"zoom-to": 1.0, "drift-x": 0, "drift-y": 0, "rotate-by": 0,
                 "float": {"amplitude": 0, "period": 3.0}},
        "carousel": {
            "path": "ellipse", "mode": "step", "direction": None, "revolutions": 1,
            "move-ratio": 0.4, "easing": None, "center": ["50%", "48%"],
            "radius-x": "30%", "radius-y": "9%", "front-scale": 1.0, "back-scale": 0.55,
            "back-opacity": 0.75, "gap": "4%",
        },
    },
    "foreground-images": [],
    "foreground-text": [],
}

ANIM_DEFAULT = {"effect": "none", "duration": 0.5, "easing": None, "from": "bottom",
                "distance": "4%", "scale": None, "fade": True}

ELEMENT_COMMON = {
    "id": None, "attach-to": None, "anchor": None, "x": None, "y": None, "margin": "4%",
    "opacity": 1.0, "rotation": 0, "start": 0.0, "end": None,
    "enter": {}, "exit": {}, "space": "canvas", "below": None, "gap": "1.2%", "pulse": None,
    "sfx": None, "ignore-safe-zone": False,
}

IMAGE_DEFAULTS = {**ELEMENT_COMMON, "anchor": "top-left", "width": None, "height": None,
                  "fit": "contain", "focus": ["50%", "50%"],
                  "shadow": {"enabled": False, "color": "#00000066", "blur": 8,
                             "offset-x": 0, "offset-y": 4}}

TEXT_DEFAULTS = {**ELEMENT_COMMON, "anchor": "center", "margin": "5%",
                 "font": None, "font-weight": "bold", "font-index": 0, "font-variation": None,
                 "size": "6%", "min-size": 10, "color": "#FFFFFF", "align": "center",
                 "max-width": "90%", "max-height": None, "auto-fit": True,
                 "line-spacing": 1.15, "transform": "none",
                 "stroke": {"width": 0, "color": "#000000"},
                 "shadow": {"enabled": True, "color": "#00000066", "blur": 4,
                            "offset-x": 0, "offset-y": 2},
                 "box": {"enabled": False, "color": "#000000A6", "padding-x": "0.6em",
                         "padding-y": "0.35em", "radius": "0.3em"},
                 "direction": None, "language": None, "bullet": None, "each-line": None,
                 "text-inline": None}

FONT_CANDIDATES = {
    "bold": [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/Library/Fonts/Arial Bold.ttf",
        "/System/Library/Fonts/Supplemental/Verdana Bold.ttf",
        "C:/Windows/Fonts/arialbd.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ],
    "regular": [
        "/System/Library/Fonts/Supplemental/Arial.ttf",
        "/Library/Fonts/Arial.ttf",
        "/System/Library/Fonts/Supplemental/Verdana.ttf",
        "C:/Windows/Fonts/arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
    ],
}

QUALITY_CRF = {  # codec -> (high, balanced, small)
    "h264": (18, 21, 24), "hevc": (20, 23, 26), "vp9": (28, 32, 36),
}

# ──────────────────────────────── small helpers ──────────────────────────────


class ConfigError(Exception):
    pass


def info(msg: str) -> None:
    print(msg, flush=True)


def warn(msg: str) -> None:
    print(f"  ! {msg}", file=sys.stderr, flush=True)


def clamp(v, lo=0.0, hi=1.0):
    return lo if v < lo else hi if v > hi else v


def lerp(a, b, k):
    return a + (b - a) * k


_LEN_RE = re.compile(r"^\s*(-?\d+(?:\.\d+)?)\s*(%|px|em)?\s*$")


def length(v, ref: float, em: float | None = None, default: float = 0.0) -> float:
    """Number = pixels; '12%' = percent of `ref`; '0.5em' = multiple of font size."""
    if v is None:
        return default
    if isinstance(v, bool):
        raise ConfigError(f"Expected a length, got {v!r}")
    if isinstance(v, (int, float)):
        return float(v)
    m = _LEN_RE.match(str(v))
    if not m:
        raise ConfigError(f"Bad length {v!r}: use pixels (120), percent ('12%') or em ('0.5em')")
    n, unit = float(m.group(1)), m.group(2)
    if unit == "%":
        return n / 100.0 * ref
    if unit == "em":
        if em is None:
            raise ConfigError(f"'em' units only work on text settings ({v!r})")
        return n * em
    return n


def color(v, default=(0, 0, 0, 255)) -> tuple:
    if v is None:
        return default
    if isinstance(v, (list, tuple)):
        c = tuple(int(x) for x in v)
        return c if len(c) == 4 else c + (255,)
    s = str(v).strip()
    if s.lower() == "transparent":
        return (0, 0, 0, 0)
    try:
        c = ImageColor.getrgb(s)
    except ValueError as e:
        raise ConfigError(f"Bad colour {v!r}: use '#RRGGBB', '#RRGGBBAA' or a CSS name") from e
    return c if len(c) == 4 else c + (255,)


def deep_merge(base, over):
    if not isinstance(base, dict) or not isinstance(over, dict):
        return copy.deepcopy(over)
    out = copy.deepcopy(base)
    for k, v in over.items():
        if k.startswith("_") or k.startswith("$"):
            continue
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = deep_merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


def natural_key(p: Path):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", p.name)]


# ─────────────────────────────────── easing ──────────────────────────────────


def _bounce_out(t):
    n1, d1 = 7.5625, 2.75
    if t < 1 / d1:
        return n1 * t * t
    if t < 2 / d1:
        t -= 1.5 / d1
        return n1 * t * t + 0.75
    if t < 2.5 / d1:
        t -= 2.25 / d1
        return n1 * t * t + 0.9375
    t -= 2.625 / d1
    return n1 * t * t + 0.984375


_EASE_IN = {
    "sine": lambda t: 1 - math.cos(t * math.pi / 2),
    "quad": lambda t: t ** 2,
    "cubic": lambda t: t ** 3,
    "quart": lambda t: t ** 4,
    "quint": lambda t: t ** 5,
    "expo": lambda t: 0.0 if t <= 0 else 2 ** (10 * t - 10),
    "circ": lambda t: 1 - math.sqrt(max(0.0, 1 - t * t)),
    "back": lambda t: 2.70158 * t ** 3 - 1.70158 * t ** 2,
    "elastic": lambda t: t if t <= 0 or t >= 1 else
    -(2 ** (10 * t - 10)) * math.sin((t * 10 - 10.75) * (2 * math.pi / 3)),
    "bounce": lambda t: 1 - _bounce_out(1 - t),
}
EASINGS = {"linear": lambda t: t}
for _n, _f in _EASE_IN.items():
    EASINGS[f"ease-in-{_n}"] = _f
    EASINGS[f"ease-out-{_n}"] = (lambda f: lambda t: 1 - f(1 - t))(_f)
    EASINGS[f"ease-in-out-{_n}"] = (lambda f: lambda t: f(2 * t) / 2 if t < 0.5 else 1 - f(2 - 2 * t) / 2)(_f)
EASING_ALIASES = {"ease-in": "ease-in-cubic", "ease-out": "ease-out-cubic",
                  "ease-in-out": "ease-in-out-cubic", "ease": "ease-in-out-sine",
                  "smooth": "ease-in-out-sine"}
_BEZ_RE = re.compile(r"^cubic-bezier\(\s*([-\d.]+)\s*,\s*([-\d.]+)\s*,\s*([-\d.]+)\s*,\s*([-\d.]+)\s*\)$")
_EASE_CACHE: dict = {}


def _cubic_bezier(x1, y1, x2, y2):
    def bx(s): return 3 * (1 - s) ** 2 * s * x1 + 3 * (1 - s) * s * s * x2 + s ** 3
    def by(s): return 3 * (1 - s) ** 2 * s * y1 + 3 * (1 - s) * s * s * y2 + s ** 3

    def f(t):
        lo, hi = 0.0, 1.0
        for _ in range(28):
            mid = (lo + hi) / 2
            if bx(mid) < t:
                lo = mid
            else:
                hi = mid
        return by((lo + hi) / 2)
    return f


def easing_fn(name):
    name = (name or "linear").strip().lower()
    if name in _EASE_CACHE:
        return _EASE_CACHE[name]
    m = _BEZ_RE.match(name)
    if m:
        fn = _cubic_bezier(*map(float, m.groups()))
    else:
        key = EASING_ALIASES.get(name, name)
        if key not in EASINGS:
            raise ConfigError(f"Unknown easing {name!r}. Try: linear, ease-out-cubic, "
                              f"ease-in-out-sine, ease-out-back, cubic-bezier(.2,.8,.2,1) "
                              f"(run --list-easings for all)")
        fn = EASINGS[key]
    _EASE_CACHE[name] = fn
    return fn


def ease(name, t):
    if t <= 0:
        return 0.0
    if t >= 1:
        return 1.0
    return easing_fn(name)(t)


# ──────────────────────────── directions & anchors ───────────────────────────

DIRECTIONS = {"top": 0, "top-right": 45, "right": 90, "bottom-right": 135, "bottom": 180,
              "bottom-left": 225, "left": 270, "top-left": 315}
ANCHORS = {"top-left": (0, 0), "top": (.5, 0), "top-right": (1, 0), "left": (0, .5),
           "center": (.5, .5), "right": (1, .5), "bottom-left": (0, 1), "bottom": (.5, 1),
           "bottom-right": (1, 1)}


def direction_vec(v):
    """Compass degrees (0 = top, 90 = right …) or a keyword → unit vector in screen space."""
    if v is None or v in ("none", "center"):
        return (0.0, 0.0)
    if isinstance(v, str):
        if v not in DIRECTIONS:
            raise ConfigError(f"Unknown direction {v!r}: use {', '.join(DIRECTIONS)}, none, or degrees")
        a = DIRECTIONS[v]
    else:
        a = float(v)
    r = math.radians(a)
    return (math.sin(r), -math.cos(r))


def anchor_xy(name):
    if name not in ANCHORS:
        raise ConfigError(f"Unknown anchor {name!r}: use {', '.join(ANCHORS)}")
    return ANCHORS[name]


# ─────────────────────────────── image utilities ─────────────────────────────


def load_image(path: Path, what: str) -> Image.Image:
    if not path.is_file():
        raise ConfigError(f"{what} not found: {path}")
    try:
        im = Image.open(path)
        im.load()
    except Exception as e:
        raise ConfigError(f"Cannot open {what} {path}: {e}") from e
    im = ImageOps.exif_transpose(im)  # phone photos come in sideways otherwise
    return to_srgb_rgba(im, path)


def to_srgb_rgba(im: Image.Image, path: Path) -> Image.Image:
    """Convert anything (CMYK print files, P3 photos, palettes) to sRGB + alpha."""
    icc = im.info.get("icc_profile")
    alpha = None
    if im.mode in ("RGBA", "LA", "PA") or (im.mode == "P" and "transparency" in im.info):
        rgba = im.convert("RGBA")
        alpha = rgba.getchannel("A")
        base = rgba.convert("RGB")
    elif im.mode == "CMYK":
        base = im
        if not icc:
            warn(f"{path.name} is CMYK without a colour profile — colours may shift; export as sRGB")
    else:
        base = im.convert("RGB")
    if icc:
        try:
            from PIL import ImageCms
            src = ImageCms.ImageCmsProfile(io.BytesIO(icc))
            base = ImageCms.profileToProfile(base, src, ImageCms.createProfile("sRGB"), outputMode="RGB")
        except Exception as e:
            warn(f"{path.name}: colour profile ignored ({e})")
    out = base.convert("RGB").convert("RGBA")
    if alpha is not None:
        out.putalpha(alpha)
    return out


def trim_alpha(im: Image.Image) -> Image.Image:
    bbox = im.getchannel("A").point(lambda a: 255 if a > 8 else 0).getbbox()
    if bbox and bbox != (0, 0, im.width, im.height):
        return im.crop(bbox)
    return im


def has_transparency(im: Image.Image) -> bool:
    return im.getchannel("A").getextrema()[0] < 250


def rounded_mask(size, radius) -> Image.Image:
    w, h = size
    ss = 4
    m = Image.new("L", (w * ss, h * ss), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w * ss - 1, h * ss - 1], radius=radius * ss, fill=255)
    return m.resize((w, h), RS.LANCZOS)


def with_opacity(im: Image.Image, o: float) -> Image.Image:
    if o >= 0.999:
        return im
    im = im.copy()
    im.putalpha(im.getchannel("A").point(lambda a: int(a * o + 0.5)))
    return im


def blit(canvas: Image.Image, im: Image.Image, x: int, y: int, opacity: float = 1.0) -> None:
    """alpha_composite with clipping (and negative offsets)."""
    if im is None or opacity <= 0.002:
        return
    im = with_opacity(im, opacity)
    W, H = canvas.size
    w, h = im.size
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x0 >= x1 or y0 >= y1:
        return
    canvas.alpha_composite(im, dest=(x0, y0), source=(x0 - x, y0 - y, x1 - x, y1 - y))


def render_sprite(src_pm: Image.Image, s: float, rot_deg: float, cx: float, cy: float):
    """Uniformly scale + rotate (clockwise) a premultiplied sprite so its centre lands on the
    sub-pixel point (cx, cy). Returns (RGBA image, x0, y0) or (None, 0, 0)."""
    w, h = src_pm.size
    cx, cy = round(cx, 4), round(cy, 4)  # kill float noise so identical poses render identically (seamless loops)
    if s <= 0.002 or w == 0 or h == 0:
        return None, 0, 0
    r = math.radians(rot_deg)
    c, sn = math.cos(r), math.sin(r)
    hw = s * (w * abs(c) + h * abs(sn)) / 2
    hh = s * (w * abs(sn) + h * abs(c)) / 2
    x0, y0 = math.floor(cx - hw) - 1, math.floor(cy - hh) - 1
    ow, oh = math.ceil(cx + hw) + 1 - x0, math.ceil(cy + hh) + 1 - y0
    a, b = c / s, sn / s
    dx0, dy0 = x0 - cx, y0 - cy
    data = (a, b, a * dx0 + b * dy0 + w / 2, -b, a, -b * dx0 + a * dy0 + h / 2)
    out = src_pm.transform((ow, oh), Image.Transform.AFFINE, data,
                           resample=RS.BICUBIC, fillcolor=(0, 0, 0, 0))
    return out.convert("RGBA"), x0, y0


class Mip:
    """Half-size pyramid so big scale-downs stay sharp and alias-free."""

    def __init__(self, im: Image.Image):
        base_w = im.width
        self.levels = [(1.0, im.convert("RGBa"))]
        cur = im
        while min(cur.size) > 48:
            cur = cur.resize((max(1, round(cur.width / 2)), max(1, round(cur.height / 2))), RS.LANCZOS)
            self.levels.append((cur.width / base_w, cur.convert("RGBa")))

    def pick(self, e: float):
        best = self.levels[0]
        for f, im in self.levels:
            if f >= e * 0.999:
                best = (f, im)
            else:
                break
        return best[1], e / best[0]


def make_shadow(im: Image.Image, blur: float, col: tuple, ds: float = 0.5):
    """Blurred silhouette at `ds` resolution; centred on the same point as `im`."""
    a = im.getchannel("A")
    a = a.resize((max(1, round(a.width * ds)), max(1, round(a.height * ds))), RS.BILINEAR)
    rad = max(0.5, blur * ds)
    pad = int(math.ceil(rad * 2.5)) + 2
    m = Image.new("L", (a.width + 2 * pad, a.height + 2 * pad), 0)
    m.paste(a, (pad, pad))
    m = m.filter(ImageFilter.GaussianBlur(rad))
    m = m.point(lambda v: v * col[3] // 255)
    sh = Image.new("RGBA", m.size, col[:3] + (0,))
    sh.putalpha(m)
    return sh


# ──────────────────────────────────── fonts ──────────────────────────────────

_FONT_PATH_CACHE: dict = {}


def resolve_font_path(spec, weight: str, base_dir: Path):
    key = (json.dumps(spec), weight, str(base_dir))
    if key in _FONT_PATH_CACHE:
        return _FONT_PATH_CACHE[key]
    cands = []
    if spec:
        for s in ([spec] if isinstance(spec, str) else list(spec)):
            p = Path(os.path.expanduser(s))
            cands += [p] if p.is_absolute() else [base_dir / p, Path.cwd() / p]
    cands += [Path(p) for p in FONT_CANDIDATES.get(weight, FONT_CANDIDATES["bold"])]
    n_user = len(cands) - len(FONT_CANDIDATES.get(weight, FONT_CANDIDATES["bold"]))
    found = next((p for p in cands if p.is_file()), None)
    if spec and not any(p.is_file() for p in cands[:n_user]):
        warn(f"font {spec!r} not found — falling back to a system font")
    if found is None and shutil.which("fc-match"):
        try:
            q = "sans:bold" if weight == "bold" else "sans"
            out = subprocess.run(["fc-match", "-f", "%{file}", q], capture_output=True, text=True, timeout=5)
            if out.stdout and Path(out.stdout).is_file():
                found = Path(out.stdout)
        except Exception:
            pass
    _FONT_PATH_CACHE[key] = found
    return found


def load_font(path, size: int, index: int = 0, variation=None):
    size = max(4, int(round(size)))
    if path is None:
        return ImageFont.load_default(size=size)
    f = ImageFont.truetype(str(path), size, index=index)
    if variation:
        try:
            f.set_variation_by_name(variation)
        except Exception as e:
            warn(f"font variation {variation!r} not available in {Path(path).name} ({e})")
    return f


# ───────────────────────────────── background ────────────────────────────────


class Background:
    def __init__(self, cfg: dict, path: Path | None, W: int, H: int, T: float):
        self.W, self.H, self.T = W, H, T
        kb = cfg.get("ken-burns")
        self.kb = kb if kb else None
        if self.kb:
            self.kb = deep_merge({"zoom-from": 1.0, "zoom-to": 1.08, "pan-from": ["50%", "50%"],
                                  "pan-to": ["50%", "50%"], "easing": "linear", "yoyo": False}, kb)
            zmax = max(float(self.kb["zoom-from"]), float(self.kb["zoom-to"]), 1.0)
            if min(float(self.kb["zoom-from"]), float(self.kb["zoom-to"])) < 1.0:
                raise ConfigError("background.ken-burns zoom values must be ≥ 1.0 (1.0 = no zoom)")
        else:
            zmax = 1.0
        self.zmax = zmax
        PW, PH = math.ceil(W * zmax), math.ceil(H * zmax)
        fill = color(cfg.get("color"), (243, 238, 231, 255))
        plate = Image.new("RGBA", (PW, PH), fill[:3] + (255,))
        if path is not None:
            src = load_image(path, "background")
            fit = cfg.get("fit", "cover")
            fx = length(cfg["focus"][0], 1.0) if cfg.get("focus") else 0.5
            fy = length(cfg["focus"][1], 1.0) if cfg.get("focus") else 0.5
            if fit in ("cover", "blur-fill"):
                cov = self._cover(src, PW, PH, fx, fy)
                if fit == "blur-fill":
                    cov = cov.filter(ImageFilter.GaussianBlur(max(PW, PH) * 0.03))
                    cov = Image.alpha_composite(cov, Image.new("RGBA", cov.size, (0, 0, 0, 40)))
                plate.alpha_composite(cov)
            if fit in ("contain", "blur-fill"):
                s = min(PW / src.width, PH / src.height)
                self._check_upscale(s, src)
                im = src.resize((max(1, round(src.width * s)), max(1, round(src.height * s))), RS.LANCZOS)
                plate.alpha_composite(im, ((PW - im.width) // 2, (PH - im.height) // 2))
            elif fit != "cover":
                raise ConfigError(f"background.fit must be cover, contain or blur-fill (got {fit!r})")
        if cfg.get("blur"):
            plate = plate.filter(ImageFilter.GaussianBlur(length(cfg["blur"], min(PW, PH))))
        self.plate = plate.convert("RGB").convert("RGBA")
        # screen-space overlay: dim + vignette
        ov = None
        if cfg.get("dim"):
            ov = Image.new("RGBA", (W, H), color(cfg["dim"]))
        vg = float(cfg.get("vignette") or 0)
        if vg > 0:
            g = Image.radial_gradient("L").resize((W, H), RS.BILINEAR)  # 0 centre → 255 edge
            g = g.point(lambda v: int(clamp(((v / 255) ** 2) * 1.5 * vg) * 255))
            vlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            vlay.putalpha(g)
            ov = vlay if ov is None else Image.alpha_composite(ov, vlay)
        self.overlay = ov
        self.static = None
        if not self.kb:
            st = self.plate.copy()
            if ov is not None:
                st.alpha_composite(ov)
            self.static = st

    def _check_upscale(self, s, src):
        if s > 1.35:
            warn(f"background is {src.width}×{src.height}; it is being enlarged {s:.1f}× and may look soft")

    def _cover(self, src, PW, PH, fx, fy):
        s = max(PW / src.width, PH / src.height)
        self._check_upscale(s, src)
        w, h = max(PW, round(src.width * s)), max(PH, round(src.height * s))
        im = src.resize((w, h), RS.LANCZOS)
        x = int(clamp(fx * w - PW / 2, 0, w - PW))
        y = int(clamp(fy * h - PH / 2, 0, h - PH))
        return im.crop((x, y, x + PW, y + PH))

    def frame(self, t: float) -> Image.Image:
        if self.static is not None:
            return self.static.copy()
        kb = self.kb
        u = t / self.T if self.T else 0
        if kb.get("yoyo"):  # there and back again: last frame matches the first, so the loop is seamless
            u = 1 - abs(2 * u - 1)
        k = ease(kb.get("easing", "linear"), u)
        z = lerp(float(kb["zoom-from"]), float(kb["zoom-to"]), k)
        PW, PH = self.plate.size
        rw, rh = self.W * self.zmax / z, self.H * self.zmax / z
        fx = lerp(length(kb["pan-from"][0], 1.0), length(kb["pan-to"][0], 1.0), k) * PW
        fy = lerp(length(kb["pan-from"][1], 1.0), length(kb["pan-to"][1], 1.0), k) * PH
        x0 = clamp(fx - rw / 2, 0, PW - rw)
        y0 = clamp(fy - rh / 2, 0, PH - rh)
        im = self.plate.transform((self.W, self.H), Image.Transform.EXTENT,
                                  (x0, y0, x0 + rw, y0 + rh), resample=RS.BICUBIC)
        if self.overlay is not None:
            im.alpha_composite(self.overlay)
        return im


# ───────────────────────────────── particles ─────────────────────────────────


class Particles:
    """Optional falling snow / floating glitter drawn over the background (cfg: background.particles).

    One object or a list of objects, each:
      type "snow" (falls, sways) | "glitter" (floats up, twinkles) | "dust" (drifts slowly)
      count, size [min, max] radius px @1080 wide, speed [min, max] px/s, sway px, wind px/s, color,
      opacity [min, max], soft 0-1 (edge softness), twinkle 0-1, seed, layer "back" (behind products) | "front".
    Every particle is a function of time only, so previews and renders match frame for frame.
    """

    def __init__(self, spec, W: int, H: int):
        self.W, self.H = W, H
        specs = [] if not spec else (spec if isinstance(spec, list) else [spec])
        self.items = {"back": [], "front": []}
        k = W / 1080.0
        for si, sp in enumerate(specs):
            sp = deep_merge({"type": "snow", "count": 60, "size": [2.0, 6.0], "speed": None, "sway": None,
                             "wind": None, "color": "#FFFFFF", "opacity": [0.35, 0.9], "soft": 0.5,
                             "twinkle": 0.0, "seed": 5 + si, "layer": "back"}, sp)
            typ = sp["type"]
            if typ not in ("snow", "glitter", "dust"):
                raise ConfigError(f"background.particles.type must be snow, glitter or dust (got {typ!r})")
            if sp["layer"] not in ("back", "front"):
                raise ConfigError("background.particles.layer must be back or front")
            speed = sp["speed"] or ({"snow": [60, 170], "glitter": [-40, -12], "dust": [6, 22]}[typ])
            sway = float(sp["sway"] if sp["sway"] is not None else {"snow": 26, "glitter": 14, "dust": 30}[typ])
            wind = float(sp["wind"] if sp["wind"] is not None else {"snow": -22, "glitter": 0, "dust": 8}[typ])
            col = color(sp["color"])
            rng = random.Random(int(sp["seed"]))
            for _ in range(int(sp["count"])):
                r = rng.uniform(*sp["size"]) * k
                op = rng.uniform(*sp["opacity"])
                spr = self._sprite(r, col, op, float(sp["soft"]), glint=(typ == "glitter"))
                self.items[sp["layer"]].append(dict(
                    spr=spr, r=r, x0=rng.uniform(0, W), y0=rng.uniform(0, H),
                    v=rng.uniform(*speed) * k * (0.6 + 0.8 * (r / max(1e-6, sp["size"][1] * k))) if typ == "snow"
                    else rng.uniform(*speed) * k,
                    sway=sway * k * rng.uniform(0.4, 1.0), f=rng.uniform(0.35, 1.1), ph=rng.uniform(0, 6.283),
                    wind=wind * k, tw=float(sp["twinkle"]), twf=rng.uniform(0.8, 2.2)))

    @staticmethod
    def _sprite(r, col, op, soft, glint=False):
        D = max(3, int(math.ceil(r * 2)) + 2)
        im = Image.new("RGBA", (D, D), col[:3] + (0,))
        px = im.load()
        c = (D - 1) / 2.0
        for y in range(D):
            for x in range(D):
                dx, dy = (x - c) / max(r, 0.5), (y - c) / max(r, 0.5)
                d = math.hypot(dx, dy)
                if glint:  # little 4-point star
                    a = max(0.0, 1 - min(abs(dx), abs(dy)) * 4.5) * max(0.0, 1 - d * 0.9)
                    a = max(a, max(0.0, 1 - d * 1.6))
                else:
                    edge = 1.0 - soft * 0.95
                    a = 1.0 if d <= edge else max(0.0, 1 - (d - edge) / max(1e-6, 1 - edge))
                    a = a * a * (3 - 2 * a)
                if a > 0:
                    px[x, y] = col[:3] + (int(255 * a * op * (col[3] / 255)),)
        return im

    def draw(self, canvas: Image.Image, t: float, layer: str = "back") -> None:
        W, H = self.W, self.H
        for p in self.items[layer]:
            r = p["r"]
            y = (p["y0"] + p["v"] * t + r) % (H + 4 * r + 8) - 2 * r - 4
            x = (p["x0"] + p["wind"] * t + p["sway"] * math.sin(2 * math.pi * p["f"] * t + p["ph"])) % (W + 4 * r) - 2 * r
            op = 1.0
            if p["tw"]:
                op = 1 - p["tw"] * (0.5 + 0.5 * math.sin(2 * math.pi * p["twf"] * t + p["ph"]))
            spr = p["spr"]
            blit(canvas, spr, int(round(x - spr.width / 2)), int(round(y - spr.height / 2)), op)


# ────────────────────────────────── products ─────────────────────────────────


class Product:
    def __init__(self, idx: int, path: Path, trim: bool):
        self.idx, self.path = idx, path
        im = load_image(path, "product image")
        self.src = trim_alpha(im) if trim else im
        self.transparent = has_transparency(self.src)
        # filled in by plan()
        self.rest = None        # dict(cx, cy, rot, scale)
        self.t = None           # (t0, t1, t2, t3)
        self.m = 1.0            # base sprite resolution multiplier
        self.mip = None
        self.shadow = None
        self.rest_w = self.rest_h = 0

    def prepare(self, box_w, box_h, m, style, W, H):
        mind = min(W, H)
        framed = style.get("apply-to", "opaque") == "all" or not self.transparent
        bw = length(style["border"].get("width", 0), mind) if framed else 0.0
        s = min((box_w - 2 * bw) / self.src.width, (box_h - 2 * bw) / self.src.height)
        if s * m > 1.15:
            warn(f"{self.path.name} ({self.src.width}×{self.src.height}) is enlarged {s * m:.1f}× — "
                 f"supply a larger file for crisp results")
        self.m = m
        bw_px = round(bw * m)
        iw, ih = max(1, round(self.src.width * s * m)), max(1, round(self.src.height * s * m))
        im = self.src.resize((iw, ih), RS.LANCZOS)
        if bw_px > 0:
            framed = Image.new("RGBA", (iw + 2 * bw_px, ih + 2 * bw_px), color(style["border"].get("color", "#FFFFFF")))
            framed.alpha_composite(im, (bw_px, bw_px))
            im = framed
        rad = length(style.get("corner-radius", 0), mind) * m if framed else 0.0
        if rad > 0:
            im.putalpha(ImageChops.multiply(im.getchannel("A"), rounded_mask(im.size, rad)))
        self.rest_w, self.rest_h = im.width / m, im.height / m
        self.mip = Mip(im)
        sh = style.get("shadow") or {}
        if sh.get("enabled", True) and sh:
            blur = length(sh.get("blur", "1.6%"), mind) * m
            self.shadow = make_shadow(im, blur, color(sh.get("color", "#0000005A")), ds=0.5)
            self.shadow_pm = self.shadow.convert("RGBa")
            self.shadow_off = (length(sh.get("offset-x", 0), mind), length(sh.get("offset-y", "1.2%"), mind))

    def draw(self, canvas, st):
        cx, cy, sc, rot, op = st["cx"], st["cy"], st["scale"], st["rot"], st["opacity"]
        if op <= 0.003 or sc <= 0.003:
            return
        e = sc / self.m
        if self.shadow is not None:
            ox, oy = self.shadow_off
            im, x0, y0 = render_sprite(self.shadow_pm, e / 0.5, rot, cx + ox * sc, cy + oy * sc)
            blit(canvas, im, x0, y0, op)
        src, resid = self.mip.pick(e)
        im, x0, y0 = render_sprite(src, resid, rot, cx, cy)
        blit(canvas, im, x0, y0, op)

    def half_extent(self, scale, rot):
        r = math.radians(rot)
        c, s = abs(math.cos(r)), abs(math.sin(r))
        w, h = self.rest_w * scale, self.rest_h * scale
        extra = 0
        if self.shadow is not None:  # keep the soft shadow from peeking in at the edge
            extra = max(abs(self.shadow_off[0]), abs(self.shadow_off[1])) * scale + \
                (self.shadow.width * 2 / self.m - self.rest_w) / 2 * scale
        return (w * c + h * s) / 2 + extra + 4, (w * s + h * c) / 2 + extra + 4


class Choreographer:
    """Turns products + template into a per-frame state for each product."""

    def __init__(self, cfg: dict, products: list[Product], W: int, H: int, T: float, safe: float,
                 safe_rect=None):
        self.cfg, self.products, self.W, self.H, self.T = cfg, products, W, H, T
        self.safe_rect = safe_rect
        self.mode = cfg["choreography"]
        if self.mode not in ("sequence", "stagger", "carousel"):
            raise ConfigError(f"products.choreography must be sequence, stagger or carousel (got {self.mode!r})")
        self.safe = safe
        self.enter, self.exit, self.hold = cfg["enter"], cfg["exit"], cfg["hold"]
        if self.enter is None:
            self.enter = {"from": "none", "duration": 0.0, "opacity": 1.0}
        self.enter = deep_merge(DEFAULTS["products"]["enter"], self.enter)
        if self.exit is not None:
            self.exit = deep_merge(DEFAULTS["products"]["exit"], self.exit)
        self._plan()

    # ---- layout -------------------------------------------------------------
    def _area(self):
        lay = self.cfg["layout"]
        W, H = self.W, self.H
        if lay.get("area"):
            a = lay["area"]
            return (length(a[0], W), length(a[1], H), length(a[2], W), length(a[3], H))
        if self.safe_rect:
            return tuple(self.safe_rect)
        s = self.safe
        return (s, s, W - s, H - s)

    def _slots(self, N):
        lay = self.cfg["layout"]
        W, H = self.W, self.H
        typ = lay.get("type", "auto")
        if self.mode == "carousel":
            typ = "center"
        if typ == "auto":
            typ = "center" if self.mode == "sequence" else ("row" if N <= 3 else "grid")
        x0, y0, x1, y1 = self._area()
        aw, ah = x1 - x0, y1 - y0
        cx = length(lay["center"][0], W)
        cy = length(lay["center"][1], H)
        gap = length(lay.get("gap", "4%"), min(W, H))
        rng = random.Random(lay.get("seed", 7))
        big = 10 ** 9
        slots = []
        if typ == "center":
            slots = [dict(cx=cx, cy=cy, rot=0, scale=1, bw=big, bh=big)] * N
        elif typ == "row":
            cw = (aw - gap * (N - 1)) / N
            slots = [dict(cx=x0 + cw / 2 + i * (cw + gap), cy=cy, rot=0, scale=1, bw=cw, bh=ah) for i in range(N)]
        elif typ == "column":
            ch = (ah - gap * (N - 1)) / N
            slots = [dict(cx=cx, cy=y0 + ch / 2 + i * (ch + gap), rot=0, scale=1, bw=aw, bh=ch) for i in range(N)]
        elif typ in ("grid", "scatter"):
            cols = int(lay.get("columns") or math.ceil(math.sqrt(N)))
            rows = math.ceil(N / cols)
            cw, ch = (aw - gap * (cols - 1)) / cols, (ah - gap * (rows - 1)) / rows
            for i in range(N):
                r, c = divmod(i, cols)
                in_row = min(cols, N - r * cols)
                off = (cols - in_row) * (cw + gap) / 2
                sx = x0 + off + cw / 2 + c * (cw + gap)
                sy = y0 + ch / 2 + r * (ch + gap)
                rot = 0
                bw, bh = cw, ch
                if typ == "scatter":
                    sx += rng.uniform(-.18, .18) * cw
                    sy += rng.uniform(-.18, .18) * ch
                    rot = rng.uniform(-1, 1) * float(lay.get("scatter-rotation", 10))
                    bw, bh = cw * 1.2, ch * 1.2
                slots.append(dict(cx=sx, cy=sy, rot=rot, scale=1, bw=bw, bh=bh))
        elif typ == "fan":
            A = float(lay.get("fan-angle", 24))
            spread = length(lay.get("fan-spread", "42%"), W)
            arc = length(lay.get("fan-arc", "4%"), H)
            for i in range(N):
                u = 0.5 if N == 1 else i / (N - 1)
                slots.append(dict(cx=cx + spread * (u - .5), cy=cy + arc * (2 * u - 1) ** 2,
                                  rot=-A / 2 + A * u, scale=1, bw=big, bh=big))
        elif typ == "stack":
            R = float(lay.get("scatter-rotation", 10))
            for i in range(N):
                slots.append(dict(cx=cx + rng.uniform(-.03, .03) * W, cy=cy + rng.uniform(-.03, .03) * H,
                                  rot=rng.uniform(-1, 1) * R, scale=1, bw=big, bh=big))
        elif typ == "custom":
            spec = lay.get("slots") or []
            if not spec:
                raise ConfigError("products.layout.type 'custom' needs a non-empty 'slots' list")
            for i in range(N):
                s = spec[i % len(spec)]
                slots.append(dict(cx=length(s.get("x", "50%"), W), cy=length(s.get("y", "50%"), H),
                                  rot=float(s.get("rotation", 0)), scale=float(s.get("scale", 1)),
                                  bw=length(s["width"], W) if s.get("width") else big,
                                  bh=length(s["height"], H) if s.get("height") else big))
        else:
            raise ConfigError(f"Unknown products.layout.type {typ!r}")
        self.layout_type = typ
        return slots

    # ---- planning -----------------------------------------------------------
    def _plan(self):
        cfg, W, H, T = self.cfg, self.W, self.H, self.T
        N = len(self.products)
        slots = self._slots(N)
        size = cfg["size"]
        sbw, sbh = length(size.get("max-width", "50%"), W), length(size.get("max-height", "55%"), H)
        car = cfg["carousel"]
        hold = self.hold
        for p, sl in zip(self.products, slots):
            peak = max(1.0, float(self.enter.get("scale", 1) or 1),
                       float((self.exit or {}).get("scale", 1) or 1),
                       float(hold.get("zoom-to", 1) or 1))
            if self.mode == "carousel":
                peak = max(peak, float(car.get("front-scale", 1)))
            m = peak * sl["scale"]
            p.prepare(min(sbw, sl["bw"]), min(sbh, sl["bh"]), m, cfg["style"], W, H)
            p.rest = dict(cx=sl["cx"], cy=sl["cy"], rot=sl["rot"], scale=sl["scale"])
        if self.mode == "carousel":
            self._plan_carousel()
            return
        tm = cfg["timing"]
        lead_in, lead_out = float(tm["lead-in"]), float(tm["lead-out"])
        avail = T - lead_in - lead_out
        ed = float(self.enter.get("duration", .7))
        xd = float(self.exit.get("duration", .6)) if self.exit else 0.0
        if self.mode == "sequence":
            ov = float(tm.get("overlap", 0))
            S = (avail + (N - 1) * ov) / N
            if S <= ov:
                raise ConfigError(f"timing.overlap ({ov}s) is too long for {N} products in {T}s")
            if S - ov < 1.0:
                warn(f"each product is on screen only {S:.1f}s — viewers need ~1.5s to register a product; "
                     f"use fewer products or a longer duration")
            ed_, xd_ = min(ed, .45 * S), min(xd, .45 * S)
            if ed_ < ed - 1e-6 or xd_ < xd - 1e-6:
                warn(f"enter/exit shortened to {ed_:.2f}s/{xd_:.2f}s to fit {N} products")
            for i, p in enumerate(self.products):
                t0 = lead_in + i * (S - ov)
                t3 = t0 + S
                stays = not self.exit or (tm.get("last-stays") and i == N - 1)
                p.t = (t0, t0 + ed_, T + 1 if stays else t3 - xd_, T + 1 if stays else t3)
        else:  # stagger
            st = float(tm.get("stagger", .25))
            order = tm.get("exit-order", "same")
            need = ed + xd + 2 * (N - 1) * st if order != "together" else ed + xd + (N - 1) * st
            if need > avail:
                k = avail / need * 0.9
                warn(f"stagger timing compressed ×{k:.2f} to fit {T}s")
                st, ed, xd = st * k, ed * k, xd * k
            for i, p in enumerate(self.products):
                t0 = lead_in + i * st
                if not self.exit:
                    p.t = (t0, t0 + ed, T + 1, T + 1)
                    continue
                j = {"same": i, "reverse": N - 1 - i, "together": 0}.get(order)
                if j is None:
                    raise ConfigError("timing.exit-order must be same, reverse or together")
                last = 0 if order == "together" else (N - 1)
                t2 = T - lead_out - xd - (last - j) * st
                p.t = (t0, t0 + ed, t2, t2 + xd)
        if (self.cfg.get("z-order") == "reverse"):
            self.products_z = list(reversed(self.products))
        else:
            self.products_z = list(self.products)

    def _plan_carousel(self):
        car, W, H = self.cfg["carousel"], self.W, self.H
        self.car = car
        N = len(self.products)
        path = car.get("path", "ellipse")
        if path not in ("ellipse", "linear"):
            raise ConfigError("carousel.path must be ellipse or linear")
        self.car_path = path
        self.car_mode = car.get("mode", "step")
        if self.car_mode not in ("step", "continuous"):
            raise ConfigError("carousel.mode must be step or continuous")
        self.car_ease = car.get("easing") or ("ease-in-out-cubic" if self.car_mode == "step" else "linear")
        if path == "linear":
            d = car.get("direction") or "left"
            if d not in ("left", "right", "up", "down"):
                raise ConfigError("linear carousel direction must be left, right, up or down")
            self.axis = 0 if d in ("left", "right") else 1
            self.sign = 1 if d in ("left", "up") else -1
            gap = length(car.get("gap", "4%"), min(W, H))
            ext = [(p.rest_w if self.axis == 0 else p.rest_h) for p in self.products]
            seq = list(range(N))
            canvas_ext = W if self.axis == 0 else H
            # repeat the product list until the loop is longer than the screen + one item
            while sum(ext[i] + gap for i in seq) < canvas_ext + max(ext) + gap:
                seq += list(range(N))
            self.track = seq
            centers, acc = [], 0.0
            for i in seq:
                centers.append(acc + ext[i] / 2)
                acc += ext[i] + gap
            self.track_len = acc
            self.track_centers = centers
            if len(seq) > N:
                info(f"  carousel: {N} products repeated to {len(seq)} slots so the loop never shows a gap")
        else:
            d = car.get("direction") or "ccw"
            if d not in ("cw", "ccw"):
                raise ConfigError("ellipse carousel direction must be cw or ccw")
            self.sign = 1 if d == "ccw" else -1
        self.products_z = list(self.products)

    # ---- per-frame state ----------------------------------------------------
    def _progress(self, u, steps):
        """0..1 timeline → steps travelled (float), honouring step/continuous mode."""
        if self.car_mode == "continuous":
            return ease(self.car_ease, u) * steps
        k = u * steps
        n = min(int(k), steps - 1)
        local = k - n
        mr = clamp(float(self.car.get("move-ratio", .4)), .05, 1)
        hold = 1 - mr  # hold first so frame 0 shows a product front and centre
        mv = 0.0 if local < hold else ease(self.car_ease, (local - hold) / mr)
        return n + mv

    def states(self, t: float):
        out = []
        if self.mode == "carousel":
            return self._carousel_states(t)
        W, H = self.W, self.H
        hold = self.hold
        fl = hold.get("float") or {}
        amp = length(fl.get("amplitude", 0), H)
        per = float(fl.get("period", 3) or 3)
        for p in self.products_z:
            t0, t1, t2, t3 = p.t
            if t < t0 or t > t3:
                continue
            r = p.rest
            hold_end = min(t2, self.T)
            hp = clamp((t - t1) / max(1e-6, hold_end - t1))
            cx = r["cx"] + length(hold.get("drift-x", 0), W) * hp
            cy = r["cy"] + length(hold.get("drift-y", 0), H) * hp
            sc = r["scale"] * lerp(1, float(hold.get("zoom-to", 1) or 1), hp)
            rot = r["rot"] + float(hold.get("rotate-by", 0) or 0) * hp
            op = 1.0
            if amp:
                cy += amp * math.sin(2 * math.pi * t / per + p.idx * 1.3)
            if t < t1:
                cx, cy, sc, rot, op = self._blend(p, self.enter, "from", cx, cy, sc, rot,
                                                  1 - ease(self.enter["easing"], (t - t0) / max(1e-6, t1 - t0)))
            elif t > t2 and self.exit:
                cx, cy, sc, rot, op = self._blend(p, self.exit, "to", cx, cy, sc, rot,
                                                  ease(self.exit["easing"], (t - t2) / max(1e-6, t3 - t2)))
            out.append((p, dict(cx=cx, cy=cy, scale=sc, rot=rot, opacity=clamp(op))))
        return out

    def _blend(self, p, spec, key, cx, cy, sc, rot, k):
        """k = 0 → rest state, k = 1 → the enter-from / exit-to state."""
        ux, uy = direction_vec(spec.get(key))
        dist_spec = spec.get("distance", "6%")
        offscreen = dist_spec == "offscreen"
        sc_off = sc * float(spec.get("scale", 1) if spec.get("scale") is not None else 1)
        rot_off = rot + float(spec.get("rotation", 0) or 0)
        if (ux or uy) and offscreen:
            hw, hh = p.half_extent(max(sc, sc_off), rot_off)
            cands = []
            if ux > 1e-6:
                cands.append((self.W - cx + hw) / ux)
            if ux < -1e-6:
                cands.append((cx + hw) / -ux)
            if uy > 1e-6:
                cands.append((self.H - cy + hh) / uy)
            if uy < -1e-6:
                cands.append((cy + hh) / -uy)
            d = min(cands) + 2
        else:
            d = 0.0 if offscreen else length(dist_spec, min(self.W, self.H))
        op_off = spec.get("opacity")
        if op_off is None:
            op_off = 1.0 if (offscreen and (ux or uy)) else 0.0
        return (cx + ux * d * k, cy + uy * d * k, lerp(sc, sc_off, k), lerp(rot, rot_off, k),
                lerp(1.0, float(op_off), k))

    def _carousel_states(self, t):
        car, W, H = self.car, self.W, self.H
        u = t / self.T if self.T else 0
        revs = float(car.get("revolutions", 1))
        cx, cy = length(car["center"][0], W), length(car["center"][1], H)
        fs, bs = float(car.get("front-scale", 1)), float(car.get("back-scale", .55))
        bo = float(car.get("back-opacity", .75))
        out = []
        if self.car_path == "ellipse":
            N = len(self.products)
            steps = max(1, round(N * revs))
            k = self._progress(u, steps)
            rx, ry = length(car.get("radius-x", "30%"), W), length(car.get("radius-y", "9%"), H)
            for p in self.products:
                th = 2 * math.pi * (p.idx - self.sign * k) / N
                d = (math.cos(th) + 1) / 2  # 1 = front
                out.append((d, p, dict(cx=cx + rx * math.sin(th), cy=cy + ry * math.cos(th),
                                       scale=lerp(bs, fs, d), rot=0, opacity=lerp(bo, 1, d))))
            out.sort(key=lambda x: x[0])
            return [(p, s) for _, p, s in out]
        # linear conveyor
        L = self.track_len
        steps = max(1, round(len(self.track) * revs))
        k = self._progress(u, steps)
        pos = k * (L / len(self.track)) if self.car_mode == "continuous" else self._step_offset(k)
        c0 = self.track_centers[0]
        half = L / 2
        for slot, (i, c) in enumerate(zip(self.track, self.track_centers)):
            p = self.products[i]
            v = ((c - c0 - self.sign * pos + half) % L) - half
            x, y = (W / 2 + v, cy) if self.axis == 0 else (cx, H / 2 + v)
            out.append((p, dict(cx=x, cy=y, scale=fs, rot=0, opacity=1.0)))
        return out

    def _step_offset(self, k):
        """Step mode on a linear track: move exactly one item pitch per step."""
        n = int(math.floor(k))
        f = k - n
        cs, M = self.track_centers, len(self.track)
        def at(j):
            q, r = divmod(j, M)
            return q * self.track_len + cs[r] - cs[0]
        return lerp(at(n), at(n + 1), f)

    def describe(self):
        lines = [f"  choreography: {self.mode}" + (f" ({self.layout_type} layout)" if self.mode != "carousel" else
                                                  f" ({self.car_path}, {self.car_mode})")]
        for p in self.products:
            r = p.rest
            line = f"   #{p.idx + 1} {p.path.name:<28} rest {p.rest_w:.0f}×{p.rest_h:.0f}px at ({r['cx']:.0f},{r['cy']:.0f})"
            if p.t:
                t0, t1, t2, t3 = p.t
                tail = "stays" if t2 > self.T else f"exit {t2:.2f}→{t3:.2f}s"
                line += f"  in {t0:.2f}→{t1:.2f}s  {tail}"
            lines.append(line)
        return "\n".join(lines)


# ──────────────────────────── foreground elements ────────────────────────────


class Element:
    kind = "element"

    def __init__(self, cfg: dict, ctx: "Clip", idx: int):
        self.cfg, self.ctx, self.idx = cfg, ctx, idx
        self.id = cfg.get("id") or f"{self.kind}-{idx + 1}"
        self.parent: Element | None = None
        pid = cfg.get("attach-to")
        if pid:
            self.parent = ctx.elements_by_id.get(pid)
            if self.parent is None:
                raise ConfigError(f"{self.id}: attach-to {pid!r} does not match an earlier element id")
        W, H, T = ctx.W, ctx.H, ctx.T
        self.start = float(cfg.get("start") or 0)
        end = cfg.get("end")
        self.end = T + 1 if end is None else (T + float(end) if float(end) < 0 else float(end))
        self.opacity = float(cfg.get("opacity", 1))
        self.rotation = float(cfg.get("rotation", 0) or 0)
        self.enter = self._anim(cfg.get("enter"), True)
        self.exit = self._anim(cfg.get("exit"), False)

    def _anim(self, spec, entering):
        a = deep_merge(ANIM_DEFAULT, spec or {})
        eff = a["effect"]
        if eff not in ("none", "fade", "slide", "pop", "zoom", "wipe", "typewriter"):
            raise ConfigError(f"{self.id}: unknown effect {eff!r}")
        if eff == "typewriter" and (self.kind != "text" or not entering):
            raise ConfigError(f"{self.id}: typewriter only works as a text enter effect")
        if a["easing"] is None:
            a["easing"] = ("linear" if eff == "typewriter" else "ease-out-back" if eff == "pop"
                           else "ease-out-cubic" if entering else "ease-in-cubic")
        if a["scale"] is None:
            a["scale"] = 0.6 if eff == "pop" else 1.25
        if eff == "wipe" and a.get("from") not in ("left", "right", "top", "bottom"):
            a["from"] = "left"
        easing_fn(a["easing"])  # validate early
        return a

    @property
    def is_static(self):
        return (self.start <= 0 and self.end > self.ctx.T and self.enter["effect"] == "none"
                and self.exit["effect"] == "none" and not self.cfg.get("pulse")
                and (self.parent is None or self.parent.is_static))

    def sfx_kind(self):
        k = self.cfg.get("sfx")
        if k:
            return None if k == "none" else k
        return {"slide": "whoosh", "wipe": "whoosh", "pop": "pop", "zoom": "pop"}.get(self.enter["effect"])

    def ref_box(self):
        """(x, y, w, h) that percentages for x / y / max-width refer to."""
        if self.parent is not None:
            return self.parent.box
        if self.cfg.get("space") == "safe" and self.ctx.safe_rect:
            x0, y0, x1, y1 = self.ctx.safe_rect
            return (x0, y0, x1 - x0, y1 - y0)
        return (0, 0, self.ctx.W, self.ctx.H)

    def place(self, cw, ch):
        """Rest top-left of the element's visible box from anchor/x/y/margin."""
        bx, by, bw, bh = self.ref_box()
        anc = self.cfg.get("anchor") or ("center" if self.parent else "top-left")
        ax, ay = anchor_xy(anc)
        mg = 0.0 if self.parent else length(self.cfg.get("margin", "4%"), min(bw, bh))
        x = self.cfg.get("x")
        y = self.cfg.get("y")
        px = bx + (length(x, bw) if x is not None else mg + ax * (bw - 2 * mg))
        py = by + (length(y, bh) if y is not None else mg + ay * (bh - 2 * mg))
        below = self.cfg.get("below")
        if below:  # stack under an earlier element (its resting box) — used by feature lists
            ref = self.ctx.elements_by_id.get(below)
            if ref is None:
                raise ConfigError(f"{self.id}: below {below!r} does not match an earlier element id")
            top = ref.box[1] + ref.box[3] + length(self.cfg.get("gap", "1.2%"), self.ctx.H)
            self.box = (px - ax * cw, top, cw, ch)
            return
        self.box = (px - ax * cw, py - ay * ch, cw, ch)

    def state(self, t):
        if t < self.start or t > self.end:
            return None
        st = dict(dx=0.0, dy=0.0, op=self.opacity, scale=1.0, wipe=1.0, chars=None)
        for spec, entering in ((self.enter, True), (self.exit, False)):
            eff = spec["effect"]
            if eff == "none":
                continue
            d = float(spec["duration"])
            if entering:
                q = (t - self.start) / d if d > 0 else 1
                if q >= 1:
                    continue
                k = 1 - ease(spec["easing"], q)
            else:
                if self.end > self.ctx.T:
                    continue
                q = (t - (self.end - d)) / d if d > 0 else 0
                if q <= 0:
                    continue
                k = ease(spec["easing"], q)
            W, H = self.ctx.W, self.ctx.H
            if eff == "fade":
                st["op"] *= clamp(1 - k)
            elif eff == "slide":
                ux, uy = direction_vec(spec.get("from"))
                dspec = spec.get("distance", "4%")
                if dspec == "offscreen":  # travel exactly until the element is fully outside the frame
                    ex, ey, ew, eh = self.box
                    c = []
                    if ux > 1e-6:
                        c.append((W - ex) / ux)
                    if ux < -1e-6:
                        c.append((ex + ew) / -ux)
                    if uy > 1e-6:
                        c.append((H - ey) / uy)
                    if uy < -1e-6:
                        c.append((ey + eh) / -uy)
                    dist = (min(c) if c else 0.0) + 4
                else:
                    dist = length(dspec, min(W, H))
                st["dx"] += ux * dist * k
                st["dy"] += uy * dist * k
                if spec.get("fade", True):
                    st["op"] *= clamp(1 - k)
            elif eff in ("pop", "zoom"):
                st["scale"] *= lerp(1, float(spec["scale"]), k)
                st["op"] *= clamp(1 - k)
            elif eff == "wipe":
                st["wipe"] = clamp(1 - k)
            elif eff == "typewriter":
                st["chars"] = clamp(1 - k)
        pl = self.cfg.get("pulse")
        if pl:  # gentle attention-grabbing heartbeat, e.g. on a CTA button
            lead = float(self.enter["duration"]) if self.enter["effect"] != "none" else 0.0
            t0 = self.start + lead + float(pl.get("delay", 0))
            if t >= t0:
                per = float(pl.get("period", 1.0)) or 1.0
                st["scale"] *= 1 + float(pl.get("amplitude", 0.05)) * (0.5 - 0.5 * math.cos(2 * math.pi * (t - t0) / per))
        if self.parent is not None:
            ps = self.parent.state(t)
            if ps is None:
                return None
            st["dx"] += ps["dx"]
            st["dy"] += ps["dy"]
            st["op"] *= ps["op"] / max(1e-6, self.parent.opacity)
        return st

    def sprite(self, st):
        raise NotImplementedError

    def draw(self, canvas, t):
        st = self.state(t)
        if not st or st["op"] <= 0.003 or st["wipe"] <= 0.001:
            return
        spr, spr_pm = self.sprite(st)
        if spr is None:
            return
        if st["wipe"] < 1:
            spr = self._wipe(spr, st["wipe"])
            spr_pm = None
        bx, by, bw, bh = self.box
        cx, cy = bx + bw / 2 + st["dx"], by + bh / 2 + st["dy"]
        moving = abs(st["dx"] - round(st["dx"])) > 0.01 or abs(st["dy"] - round(st["dy"])) > 0.01
        if st["scale"] == 1 and self.rotation == 0 and not moving:
            blit(canvas, spr, round(cx - spr.width / 2), round(cy - spr.height / 2), st["op"])
        else:
            im, x0, y0 = render_sprite(spr_pm or spr.convert("RGBa"), st["scale"], self.rotation, cx, cy)
            blit(canvas, im, x0, y0, st["op"])

    def _wipe(self, spr, frac):
        frm = self.enter["from"] if self.enter["effect"] == "wipe" else self.exit["from"]
        w, h = spr.size
        box = {"left": (0, 0, round(w * frac), h), "right": (round(w * (1 - frac)), 0, w, h),
               "top": (0, 0, w, round(h * frac)), "bottom": (0, round(h * (1 - frac)), w, h)}[frm]
        out = Image.new("RGBA", spr.size, (0, 0, 0, 0))
        if box[2] > box[0] and box[3] > box[1]:
            out.paste(spr.crop(box), box[:2])
        return out


class ImageElement(Element):
    kind = "image"

    def __init__(self, cfg, ctx, idx):
        super().__init__(cfg, ctx, idx)
        path = ctx.resolve(cfg["file-path"], from_template=True)
        im = load_image(path, f"foreground image {self.id}")
        bx, by, bw, bh = self.ref_box()
        w_spec, h_spec = cfg.get("width"), cfg.get("height")
        if w_spec is None and h_spec is None:
            w_spec = "18%"
        tw = length(w_spec, bw) if w_spec is not None else None
        th = length(h_spec, bh) if h_spec is not None else None
        if tw and th:
            if cfg.get("fit", "contain") == "cover":  # fill the box exactly by cropping, never stretching
                s = max(tw / im.width, th / im.height)
                rw, rh = round(im.width * s), round(im.height * s)
                im = im.resize((rw, rh), RS.LANCZOS)
                fx, fy = (length(v, 1.0) for v in cfg.get("focus", ["50%", "50%"]))
                x = int(clamp(fx * rw - tw / 2, 0, rw - tw))
                y = int(clamp(fy * rh - th / 2, 0, rh - th))
                im = im.crop((x, y, x + round(tw), y + round(th)))
            else:
                s = min(tw / im.width, th / im.height)
                im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), RS.LANCZOS)
        else:
            s = (tw / im.width) if tw else (th / im.height)
            if s > 1.2:
                warn(f"{path.name} is enlarged {s:.1f}× — supply a larger file for crisp edges")
            im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), RS.LANCZOS)
        cw, ch = im.size
        sh = cfg.get("shadow") or {}
        if sh.get("enabled"):
            blur = float(length(sh.get("blur", 8), min(ctx.W, ctx.H)))
            ox = length(sh.get("offset-x", 0), min(ctx.W, ctx.H))
            oy = length(sh.get("offset-y", 4), min(ctx.W, ctx.H))
            pad = int(math.ceil(blur * 2.5 + max(abs(ox), abs(oy)))) + 2
            spr = Image.new("RGBA", (cw + 2 * pad, ch + 2 * pad), (0, 0, 0, 0))
            shadow = make_shadow(im, blur, color(sh.get("color", "#00000066")), ds=1.0)
            spr.alpha_composite(shadow, (round(pad + ox - (shadow.width - cw) / 2), round(pad + oy - (shadow.height - ch) / 2)))
            spr.alpha_composite(im, (pad, pad))
            im = spr
        self.spr = im
        self.spr_pm = im.convert("RGBa")
        self.place(cw, ch)

    def sprite(self, st):
        return self.spr, self.spr_pm


class TextElement(Element):
    kind = "text"

    def __init__(self, cfg, ctx, idx):
        super().__init__(cfg, ctx, idx)
        path = ctx.resolve(cfg["file-path"], from_template=True)
        if cfg.get("text-inline") is not None:  # one line of a list expanded from `each-line`
            text = str(cfg["text-inline"])
        else:
            if not path.is_file():
                raise ConfigError(f"text file not found: {path}")
            text = path.read_text(encoding="utf-8-sig").replace("\r\n", "\n").strip("\n")
        tr = cfg.get("transform", "none")
        text = {"uppercase": text.upper(), "lowercase": text.lower(), "title": text.title()}.get(tr, text)
        if not text.strip():
            warn(f"{path.name} is empty")
        self.text = text
        W, H = ctx.W, ctx.H
        bx, by, bw, bh = self.ref_box()
        self.font_path = resolve_font_path(cfg.get("font"), cfg.get("font-weight", "bold"), ctx.template_dir)
        self.kw = {}
        if cfg.get("direction") or cfg.get("language"):
            if HAS_RAQM:
                if cfg.get("direction"):
                    self.kw["direction"] = cfg["direction"]
                if cfg.get("language"):
                    self.kw["language"] = cfg["language"]
            else:
                warn(f"{self.id}: direction/language need Pillow with libraqm; ignored")
        maxw = length(cfg.get("max-width", "90%"), bw)
        bl = cfg.get("bullet")
        self.bullet = (deep_merge({"shape": "check", "color": "#24B5AE", "mark": "#FFFFFF", "gap": "0.4em",
                                   "scale": 0.95}, {"shape": bl} if isinstance(bl, str) else bl) if bl else None)
        mh = cfg.get("max-height")
        maxh = length(mh, bh) if mh is not None else (bh * 0.8 if self.parent else None)
        size = length(cfg.get("size", "6%"), H)
        minsize = float(cfg.get("min-size", 10))
        while True:
            font = load_font(self.font_path, size, int(cfg.get("font-index", 0)), cfg.get("font-variation"))
            lead = self._lead(size)
            lines, widths, block_h, lh, asc = self._layout(font, maxw - lead, size)
            fits = max(widths or [0]) + lead <= maxw + 0.5 and (maxh is None or block_h + self._pad_y(size) * 2 <= maxh)
            if fits or not cfg.get("auto-fit", True) or size <= minsize:
                break
            size = max(minsize, size * 0.94)
        if not fits:
            warn(f"{self.id}: text does not fit its box even at {size:.0f}px")
        self.font, self.size, self.lines, self.widths = font, size, lines, widths
        self.block_h, self.lh, self.asc = block_h, lh, asc
        self.total_chars = sum(len(l) for l in lines)
        self._cache = {}
        self.spr, self.spr_pm, cw, ch = self._render(None)
        self.place(cw, ch)

    def _lead(self, size):
        """Width reserved on the left for a bullet icon."""
        if not self.bullet:
            return 0.0
        return size * float(self.bullet.get("scale", 0.95)) + length(self.bullet.get("gap", "0.4em"), self.ctx.H, em=size)

    def _bullet_tile(self, size):
        b, S = self.bullet, 4
        D = max(8, int(round(size * float(b.get("scale", 0.95)))))
        big = Image.new("RGBA", (D * S, D * S), (0, 0, 0, 0))
        g = ImageDraw.Draw(big)
        col, mk = color(b.get("color")), color(b.get("mark"))
        shape = b.get("shape", "check")
        if shape in ("check", "dot"):
            g.ellipse([0, 0, D * S - 1, D * S - 1], fill=col)
        if shape == "check":
            g.line([(x * D * S, y * D * S) for x, y in ((.27, .52), (.44, .68), (.74, .34))], fill=mk,
                   width=max(2, int(D * S * .12)), joint="curve")
        elif shape == "star":
            pts = []
            for i in range(10):
                r = (0.5 if i % 2 == 0 else 0.21) * D * S
                a = -math.pi / 2 + i * math.pi / 5
                pts.append((D * S / 2 + r * math.cos(a), D * S / 2 + r * math.sin(a)))
            g.polygon(pts, fill=col)
        elif shape == "arrow":
            g.polygon([(.15 * D * S, .12 * D * S), (.9 * D * S, .5 * D * S), (.15 * D * S, .88 * D * S)], fill=col)
        return big.resize((D, D), RS.LANCZOS)

    def _pad_y(self, size):
        bx = self.cfg.get("box") or {}
        return length(bx.get("padding-y", "0.35em"), self.ctx.H, em=size) if bx.get("enabled") else 0

    def _layout(self, font, maxw, size):
        d = ImageDraw.Draw(Image.new("L", (1, 1)))
        def tl(s):
            return d.textlength(s, font=font, **self.kw)
        lines = []
        for para in self.text.split("\n"):
            words = para.split(" ")
            cur = ""
            for w in words:
                trial = w if not cur else cur + " " + w
                if cur and tl(trial) > maxw:
                    lines.append(cur)
                    cur = w
                else:
                    cur = trial
            lines.append(cur)
        asc, desc = font.getmetrics()
        lh = size * float(self.cfg.get("line-spacing", 1.15))
        widths = [tl(l) for l in lines]
        block_h = asc + desc + (len(lines) - 1) * lh
        return lines, widths, block_h, lh, asc

    def _render(self, frac):
        cfg = self.cfg
        n = None if frac is None or frac >= 1 else int(round(frac * self.total_chars))
        if n in self._cache:
            return self._cache[n]
        size, H = self.size, self.ctx.H
        box = cfg.get("box") or {}
        st = cfg.get("stroke") or {}
        sw = int(round(length(st.get("width", 0), H, em=size)))
        sh = cfg.get("shadow") or {}
        px = length(box.get("padding-x", "0.6em"), H, em=size) if box.get("enabled") else 0
        py = length(box.get("padding-y", "0.35em"), H, em=size) if box.get("enabled") else 0
        tw = max(self.widths or [1])
        lead = self._lead(size)
        cw, ch = tw + lead + 2 * (px + sw), self.block_h + 2 * (py + sw)
        sblur = length(sh.get("blur", 4), H, em=size) if sh.get("enabled", True) else 0
        sox = length(sh.get("offset-x", 0), H, em=size) if sh.get("enabled", True) else 0
        soy = length(sh.get("offset-y", 2), H, em=size) if sh.get("enabled", True) else 0
        pad = int(math.ceil(sblur * 2.5 + max(abs(sox), abs(soy)))) + 2
        SW, SH = int(math.ceil(cw)) + 2 * pad, int(math.ceil(ch)) + 2 * pad
        txt = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
        d = ImageDraw.Draw(txt)
        fill = color(cfg.get("color", "#FFFFFF"))
        align = cfg.get("align", "center")
        remaining = n
        if self.bullet:
            tile = self._bullet_tile(size)
            txt.alpha_composite(tile, (int(round(pad + px + sw)),
                                       int(round(pad + py + sw + self.asc - 0.36 * size - tile.height / 2))))
        for i, (line, lw) in enumerate(zip(self.lines, self.widths)):
            if remaining is not None:
                if remaining <= 0:
                    break
                line = line[:remaining]
                remaining -= len(self.lines[i])
            x = pad + px + sw + lead + {"left": 0, "center": (tw - lw) / 2, "right": tw - lw}.get(align, 0)
            y = pad + py + sw + self.asc + i * self.lh
            if line:
                d.text((x, y), line, font=self.font, fill=fill, anchor="ls",
                       stroke_width=sw, stroke_fill=color(st.get("color", "#000000")), **self.kw)
        out = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
        if box.get("enabled"):
            rad = length(box.get("radius", "0.3em"), H, em=size)
            bl = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
            ImageDraw.Draw(bl).rounded_rectangle([pad, pad, pad + cw, pad + ch], radius=rad,
                                                 fill=color(box.get("color", "#000000A6")))
            out.alpha_composite(bl)
        if sh.get("enabled", True):
            a = txt.getchannel("A").filter(ImageFilter.GaussianBlur(max(0.1, sblur)))
            sc = color(sh.get("color", "#00000066"))
            a = a.point(lambda v: v * sc[3] // 255)
            shl = Image.new("RGBA", (SW, SH), sc[:3] + (0,))
            shl.putalpha(a)
            blit(out, shl, int(round(sox)), int(round(soy)))
        out.alpha_composite(txt)
        res = (out, out.convert("RGBa"), cw, ch)
        self._cache[n] = res
        return res

    def sprite(self, st):
        if st.get("chars") is not None:
            spr, pm, _, _ = self._render(st["chars"])
            return spr, pm
        return self.spr, self.spr_pm


# ──────────────────────────────────── clip ───────────────────────────────────


class Clip:
    def __init__(self, cfg: dict, template_path: Path | None, background=None, products=None):
        self.cfg = cfg
        self.template_dir = template_path.parent if template_path else Path.cwd()
        out = cfg["output"]
        if out.get("preset"):
            if out["preset"] not in OUTPUT_PRESETS:
                raise ConfigError(f"Unknown output.preset {out['preset']!r}: {', '.join(OUTPUT_PRESETS)}")
            out["width"], out["height"] = OUTPUT_PRESETS[out["preset"]]
        W, H = int(out["width"]), int(out["height"])
        if W % 2 or H % 2:
            warn(f"{W}×{H} rounded down to even numbers (required by H.264/HEVC)")
            W, H = W - W % 2, H - H % 2
        self.W, self.H = W, H
        self.fps = float(out["fps"])
        self.T = float(out["duration"])
        if self.T <= 0:
            raise ConfigError("output.duration must be > 0")
        self.safe = length(out.get("safe-area", "6%"), min(W, H))
        plat = out.get("platform")
        if not plat:
            pc = out.get("platform-check", "etsy")
            plat = pc if pc and pc != "none" else None
        if plat and plat not in PLATFORMS:
            raise ConfigError(f"Unknown platform {plat!r}: use {', '.join(PLATFORMS)}")
        self.platform = plat
        self.safe_rect = None
        zone = out.get("safe-zone")
        if zone:  # explicit [top, right, bottom, left] — pixels or percentages
            if len(zone) != 4:
                raise ConfigError("output.safe-zone must be [top, right, bottom, left]")
            t_, r_, b_, l_ = (length(zone[0], H), length(zone[1], W), length(zone[2], H), length(zone[3], W))
        elif plat and PLATFORMS[plat]["safe"]:
            zt, zr, zb, zl = PLATFORMS[plat]["safe"]
            t_, r_, b_, l_ = zt * H / 1920, zr * W / 1080, zb * H / 1920, zl * W / 1080
        else:
            t_ = None
        if t_ is not None:
            self.safe_rect = (l_, t_, W - r_, H - b_)

        bg_path = background if background is not None else cfg["inputs"].get("background")
        bg_path = self.resolve(bg_path, from_template=background is None) if bg_path else None
        self.bg = Background(cfg["background"], bg_path, W, H, self.T)
        self.particles = Particles(cfg["background"].get("particles"), W, H)

        prod_spec = products if products is not None else cfg["inputs"].get("products")
        paths = self.product_paths(prod_spec, from_template=products is None)
        if not paths:
            raise ConfigError("No product images: pass -p/--products or set inputs.products in the template")
        self.products = [Product(i, p, cfg["products"].get("trim", True)) for i, p in enumerate(paths)]
        self.choreo = Choreographer(cfg["products"], self.products, W, H, self.T, self.safe, self.safe_rect)

        self.elements: list[Element] = []
        self.elements_by_id: dict = {}
        for i, e in enumerate(self.element_list("foreground-images")):
            self._add(ImageElement(deep_merge(IMAGE_DEFAULTS, e), self, i))
        for i, e in enumerate(self.element_list("foreground-text")):
            self._add(TextElement(deep_merge(TEXT_DEFAULTS, e), self, i))
        self._build_static_groups()

    def _add(self, el):
        if el.id in self.elements_by_id:
            raise ConfigError(f"duplicate element id {el.id!r}")
        self.elements.append(el)
        self.elements_by_id[el.id] = el

    def element_list(self, key):
        v = self.cfg.get(key) or []
        if isinstance(v, dict):  # {"logo": {...}, "ribbon": {...}} form
            v = [dict({"id": k}, **(e or {})) for k, e in v.items()]
        for e in v:
            if not e.get("file-path"):
                raise ConfigError(f"every {key} entry needs a 'file-path'")
        if key == "foreground-text":
            v = [x for e in v for x in self._expand_lines(e)]
        return v

    def _expand_lines(self, e):
        """`each-line`: one text file → one stacked, staggered element per non-empty line (feature lists)."""
        spec = e.get("each-line")
        if not spec:
            return [e]
        spec = {} if spec is True else spec
        path = self.resolve(e["file-path"], True)
        if not path.is_file():
            raise ConfigError(f"text file not found: {path}")
        lines = [l.strip() for l in path.read_text(encoding="utf-8-sig").splitlines()
                 if l.strip() and not l.strip().startswith("#")]
        if not lines:
            raise ConfigError(f"{path.name} has no lines to list")
        base, out = e.get("id") or "list", []
        for i, line in enumerate(lines):
            it = {k: v for k, v in e.items() if k != "each-line"}
            it.update({"id": f"{base}-{i + 1}", "text-inline": line,
                       "start": float(e.get("start") or 0) + i * float(spec.get("stagger", 0.4))})
            it.setdefault("sfx", spec.get("sfx", "tick"))
            if i:
                it["below"] = f"{base}-{i}"
                it["gap"] = spec.get("gap", "1.6%")
                it.pop("y", None)
            out.append(it)
        return out

    # ---- sound + audits --------------------------------------------------------
    def audio_events(self):
        """Sound-effect cues derived from the timeline (so edits to timings stay in sync) + explicit events."""
        ac = self.cfg["output"]["audio"]
        ev = []
        if (ac.get("sfx") or {}).get("auto", True):
            ch = self.choreo
            if ch.mode != "carousel":
                kind = "pop" if ch.enter.get("from") in (None, "none") else "whoosh"
                ev += [{"at": pr.t[0], "type": kind} for pr in ch.products if pr.t and pr.t[0] < self.T - 0.5]
            for el in self.elements:
                k = el.sfx_kind()
                if k and el.start < self.T - 0.2:
                    ev.append({"at": el.start, "type": k})
        for e in ac.get("events") or []:
            at = float(e["at"])
            ev.append({**e, "at": self.T + at if at < 0 else at})
        gap = {"whoosh": 0.28, "pop": 0.1, "tick": 0.12}
        out, last = [], {}
        for e in sorted(ev, key=lambda x: x["at"]):
            if e["at"] - last.get(e["type"], -9) < gap.get(e["type"], 0.07):
                continue
            last[e["type"]] = e["at"]
            out.append(e)
        return out

    def _build_static_groups(self):
        """Merge runs of static foreground layers into one pre-rendered overlay."""
        self.layers = []
        run = None
        for el in self.elements:
            if el.is_static:
                if run is None:
                    run = Image.new("RGBA", (self.W, self.H), (0, 0, 0, 0))
                    self.layers.append(run)
                el.draw(run, 0.0)
            else:
                run = None
                self.layers.append(el)

    def resolve(self, p, from_template: bool) -> Path:
        p = Path(os.path.expanduser(str(p)))
        if p.is_absolute():
            return p
        return (self.template_dir / p) if from_template else (Path.cwd() / p)

    def product_paths(self, spec, from_template: bool):
        if spec is None:
            return []
        items = spec if isinstance(spec, list) else [spec]
        out = []
        for it in items:
            p = self.resolve(it, from_template)
            if p.is_dir():
                out += sorted((q for q in p.iterdir() if q.suffix.lower() in IMAGE_EXTS and not q.name.startswith(".")),
                              key=natural_key)
            elif p.suffix.lower() == ".txt":
                if not p.is_file():
                    raise ConfigError(f"product list not found: {p}")
                for line in p.read_text(encoding="utf-8-sig").splitlines():
                    line = line.strip()
                    if line and not line.startswith("#"):
                        q = Path(os.path.expanduser(line))
                        out.append(q if q.is_absolute() else p.parent / q)
            else:
                out.append(p)
        missing = [str(q) for q in out if not q.is_file()]
        if missing:
            raise ConfigError("product image(s) not found:\n    " + "\n    ".join(missing))
        return out

    # ---- frames -------------------------------------------------------------
    def frame(self, t: float, guides: bool = False) -> Image.Image:
        canvas = self.bg.frame(t)
        self.particles.draw(canvas, t, "back")
        for p, st in self.choreo.states(t):
            p.draw(canvas, st)
        self.particles.draw(canvas, t, "front")
        for layer in self.layers:
            if isinstance(layer, Image.Image):
                canvas.alpha_composite(layer)
            else:
                layer.draw(canvas, t)
        out = self.cfg["output"]
        fi, fo = float(out.get("fade-in") or 0), float(out.get("fade-out") or 0)
        a = 0.0
        if fi > 0 and t < fi:
            a = 1 - t / fi
        if fo > 0 and t > self.T - fo:
            a = max(a, (t - (self.T - fo)) / fo)
        if a > 0:
            c = color(out.get("fade-color", "#000000"))
            canvas = Image.blend(canvas, Image.new("RGBA", canvas.size, c[:3] + (255,)), clamp(a))
        if guides:
            self._guides(canvas)
        return canvas.convert("RGB")

    def _guides(self, canvas):
        d = ImageDraw.Draw(canvas)
        s, W, H = self.safe, self.W, self.H
        if self.safe_rect:  # platform UI zones shaded red; the orange box is where text/logos may live
            x0, y0, x1, y1 = self.safe_rect
            ov = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
            od = ImageDraw.Draw(ov)
            red = (255, 40, 40, 90)
            for r in ([0, 0, W, y0], [0, y1, W, H], [0, y0, x0, y1], [x1, y0, W, y1]):
                od.rectangle(r, fill=red)
            canvas.alpha_composite(ov)
            d = ImageDraw.Draw(canvas)
            d.rectangle([x0, y0, x1, y1], outline=(255, 170, 0, 255), width=3)
            d.text((x0 + 10, 10), f"{PLATFORMS[self.platform]['label']} UI zone — keep text/logos in the orange box",
                   fill=(255, 255, 255, 255), font=load_font(resolve_font_path(None, "bold", Path.cwd()), 26))
            d.line([W / 2, 0, W / 2, H], fill=(255, 255, 255, 90), width=1)
            return
        d.rectangle([s, s, W - s, H - s], outline=(255, 0, 140, 255), width=2)
        if W != H:  # the centred square Etsy may crop to
            q = min(W, H)
            d.rectangle([(W - q) / 2, (H - q) / 2, (W + q) / 2, (H + q) / 2], outline=(0, 200, 255, 255), width=2)
        d.line([W / 2, 0, W / 2, H], fill=(255, 0, 140, 120), width=1)
        d.line([0, H / 2, W, H / 2], fill=(255, 0, 140, 120), width=1)

    @property
    def n_frames(self):
        return max(1, int(round(self.T * self.fps)))


# ─────────────────────────────────── ad audit ────────────────────────────────


def ad_audit(clip: "Clip") -> bool:
    """Marketing checks you would otherwise do by eye. Prints a report; returns True when nothing is flagged."""
    from PIL import ImageStat
    W, H, T = clip.W, clip.H, clip.T
    rows = []

    def ok(m):
        rows.append(("✓", m))

    def bad(m):
        rows.append(("!", m))

    # 1. the first frame is also the thumbnail: it must not be empty
    base = clip.bg.frame(0).convert("RGB")
    diff = ImageChops.difference(base, clip.frame(0).convert("RGB")).convert("L").point(lambda v: 255 if v > 14 else 0)
    cover = diff.histogram()[255] / (W * H)
    (ok if cover >= 0.04 else bad)(f"first frame (thumbnail/autoplay): {cover:.0%} of pixels differ from the bare background"
                                   + ("" if cover >= 0.04 else " — nearly empty, weak hook"))
    # 2. hook: text AND a product on screen early
    texts = [e for e in clip.elements if e.kind == "text"]
    hook = [e for e in texts if e.start <= 1.0]
    (ok if hook else bad)("hook text starts by 1.0 s" if hook else "no text starts within the first second — add a hook headline")
    ch = clip.choreo
    prod_early = ch.mode == "carousel" or any(pr.t and pr.t[0] <= 1.0 for pr in ch.products)
    (ok if prod_early else bad)("a product is moving by 1.0 s" if prod_early else "no product moves in the first second")
    # 3. motion in the first two seconds
    ts = [i * 0.25 for i in range(9)]
    fr = [clip.frame(t).convert("L").resize((W // 4, H // 4)) for t in ts]
    mot = sum(ImageStat.Stat(ImageChops.difference(a, b)).mean[0] for a, b in zip(fr, fr[1:])) / (len(fr) - 1)
    (ok if mot >= 1.5 else bad)(f"motion energy in first 2 s: {mot:.1f}" + ("" if mot >= 1.5 else " — too static; scroll-stoppers move"))
    # 4. branding early, CTA late
    logos = [e for e in clip.elements if e.kind == "image" and any(k in e.id for k in ("logo", "brand"))]
    if logos:
        early = [e for e in logos if e.start <= 2.0]
        (ok if early else bad)("logo visible by 2 s" if early else "logo appears after 2 s — brand recall suffers")
    end_vis = [e for e in texts if (st := e.state(T - 0.3)) and st["op"] > 0.5]
    (ok if end_vis else bad)(f"closing frame carries {len(end_vis)} text layer(s)" if end_vis
                             else "closing frame has no text — add a CTA / shop link")
    # 5. legibility: size + time to read
    small, rush = [], []
    for e in texts:
        if e.size < 36 * W / 1080 and not e.cfg.get("ignore-small"):
            small.append(f"{e.id} ({e.size:.0f}px)")
        lead = float(e.enter["duration"]) if e.enter["effect"] != "none" else 0.0
        seen = min(e.end, T) - (e.start + lead)
        need = max(1.0, len(e.text) / 17 + 0.3)
        if seen < need - 0.05:
            rush.append(f"{e.id} {seen:.1f}s<{need:.1f}s")
    (bad if small else ok)("small text (<36 px at 1080 wide): " + ", ".join(small) if small else "all text ≥ 36 px")
    (bad if rush else ok)("not enough time to read: " + ", ".join(rush) if rush else "every text stays up long enough to read (≈17 chars/s)")
    # 6. platform UI zones
    if clip.safe_rect:
        x0, y0, x1, y1 = clip.safe_rect
        offenders = []
        for e in clip.elements:
            if e.cfg.get("ignore-safe-zone") or (e.kind == "image" and e.box[2] > 0.6 * W):
                continue
            bx, by, bw, bh = e.box
            sides = [n for n, v in (("left", bx < x0 - 2), ("top", by < y0 - 2), ("right", bx + bw > x1 + 2),
                                    ("bottom", by + bh > y1 + 2)) if v]
            if sides:
                offenders.append(f"{e.id} ({'/'.join(sides)})")
        label = PLATFORMS[clip.platform]["label"]
        (bad if offenders else ok)(f"{label} UI zones: " + (", ".join(offenders) + " would be covered by app UI" if offenders
                                                               else "all text/logos sit inside the safe area"))
    info(f"  Ad audit — {PLATFORMS[clip.platform]['label'] if clip.platform else 'generic'}")
    for m, t in rows:
        (info if m == "✓" else warn)(f"    {m} {t}" if m == "✓" else t)
    return all(m == "✓" for m, _ in rows)


# ─────────────────────────────────────── audio ───────────────────────────────────


def _ff(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise ConfigError(f"FFmpeg failed:\n{r.stderr.strip()[-1500:]}\ncommand: {' '.join(cmd)}")
    return r.stderr


def build_audio(clip: "Clip", tmp: Path) -> Path:
    """Music/file + sound effects → loudness-normalised stereo 48 kHz WAV exactly as long as the clip."""
    ac = clip.cfg["output"]["audio"]
    sr, T = int(ac.get("sample-rate", 48000)), clip.T
    sf = ac.get("sfx") or {}
    events = clip.audio_events() if sf.get("enabled", True) else []
    synth = dict(ac.get("synth") or {})
    vol = float(ac.get("volume", 1.0))
    sys.path.insert(0, str(SCRIPT_DIR))
    try:
        import clip_audio
    except ImportError as e:
        raise ConfigError("audio needs numpy and clip_audio.py next to etsy_clip.py  (pip install numpy)") from e
    src = ac.get("file-path")
    if src:
        sp = clip.resolve(src, from_template=True)
        if not sp.is_file():
            raise ConfigError(f"audio file not found: {sp}")
        inputs = ["-ss", str(float(ac.get("start-offset", 0))), "-stream_loop", "-1", "-i", str(sp)]
        pre = f"[0:a]aresample={sr},aformat=channel_layouts=stereo,volume={vol}[m]"
        if events:
            clip_audio.render_audio(tmp / "sfx.wav", T, synth, events, float(sf.get("volume", 0.8)), with_music=False)
            inputs += ["-i", str(tmp / "sfx.wav")]
            pre += ";[m][1:a]amix=inputs=2:duration=first:normalize=0[mix]"
        else:
            pre += ";[m]anull[mix]"
    else:
        clip_audio.render_audio(tmp / "mix.wav", T, synth, events, float(sf.get("volume", 0.8)))
        inputs = ["-i", str(tmp / "mix.wav")]
        pre = f"[0:a]aresample={sr},aformat=channel_layouts=stereo,volume={vol}[mix]"

    def run(tail, out):
        return _ff([FFMPEG, "-hide_banner", "-nostats", "-y", *inputs, "-filter_complex", f"{pre};[mix]{tail}[o]",
                    "-map", "[o]", "-t", f"{T:.3f}", *out])

    fi, fo = float(ac.get("fade-in") or 0), float(ac.get("fade-out") or 0)
    fades = (f",afade=t=in:st=0:d={fi}" if fi > 0 else "") + (f",afade=t=out:st={max(0, T - fo):.3f}:d={fo}" if fo > 0 else "")
    tail = f"aresample={sr}{fades},aformat=sample_fmts=s16:channel_layouts=stereo"
    target = ac.get("loudness")
    if target is not None:
        I, TP = float(target), float(ac.get("true-peak", -1.5))
        err = run(f"loudnorm=I={I}:TP={TP}:LRA=11:print_format=json", ["-f", "null", "-"])
        m = None
        try:
            m = json.loads(re.findall(r"\{[^{}]*\}", err)[-1])
            float(m["input_i"])
        except Exception:
            m = None
        if m:
            ln = (f"loudnorm=I={I}:TP={TP}:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
                  f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
        else:
            ln = f"loudnorm=I={I}:TP={TP}:LRA=11"
        tail = ln + "," + tail
    out = tmp / "audio.wav"
    run(tail, ["-ar", str(sr), "-c:a", "pcm_s16le", str(out)])
    return out


def measure_loudness(path: Path):
    r = subprocess.run([FFMPEG, "-hide_banner", "-nostats", "-i", str(path), "-vn", "-af", "ebur128=peak=true",
                        "-f", "null", "-"], capture_output=True, text=True)
    i = re.search(r"Integrated loudness:\s*\n\s*I:\s*(-?[\d.]+|-inf) LUFS", r.stderr)
    tp = re.search(r"True peak:\s*\n\s*Peak:\s*(-?[\d.]+|-inf) dBFS", r.stderr)
    f = lambda m: float(m.group(1)) if m else None  # noqa: E731
    return f(i), f(tp)


# ─────────────────────────────────── encoding ────────────────────────────────


def encoder_args(out: dict, W: int, H: int, fps: float):
    fmt = out.get("format", "mp4").lower()
    codec = out.get("codec") or {"mp4": "h264", "mov": "h264", "webm": "vp9", "gif": "gif"}.get(fmt)
    if codec is None:
        raise ConfigError(f"output.format must be mp4, mov, webm or gif (got {fmt!r})")
    q = out.get("quality", "high")
    qi = {"high": 0, "balanced": 1, "small": 2}.get(q)
    if qi is None:
        raise ConfigError("output.quality must be high, balanced or small (or set output.crf)")
    preset = out.get("encoder-preset", "veryfast")
    if codec == "gif":
        gfps = min(float(out.get("gif-fps", 15)), fps)
        gw = int(out.get("gif-width") or W)
        vf = (f"fps={gfps},scale={gw}:-2:flags=lanczos,split[a][b];"
              f"[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle")
        return ["-vf", vf, "-loop", "0"], fmt
    crf = out.get("crf")
    if crf is None:
        crf = QUALITY_CRF.get(codec, QUALITY_CRF["h264"])[qi]
    # RGB→YUV: say explicitly it is BT.709/limited range (ffmpeg would otherwise use BT.601 and colours shift)
    cs = ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709",
          "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]
    if codec == "h264":
        a = [*cs, "-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-pix_fmt", "yuv420p",
             "-profile:v", "high", "-tag:v", "avc1", "-r", f"{fps:g}"]
    elif codec == "hevc":
        a = [*cs, "-c:v", "libx265", "-preset", preset, "-crf", str(crf), "-pix_fmt", "yuv420p", "-tag:v", "hvc1",
             "-x265-params", "log-level=error"]
    elif codec == "vp9":
        a = [*cs, "-c:v", "libvpx-vp9", "-crf", str(crf), "-b:v", "0", "-row-mt", "1", "-deadline", "good",
             "-cpu-used", "4", "-pix_fmt", "yuv420p"]
    elif codec == "prores":
        a = ["-c:v", "prores_ks", "-profile:v", "3", "-pix_fmt", "yuv422p10le"]
    else:
        raise ConfigError(f"output.codec must be h264, hevc, vp9 or prores (got {codec!r})")
    if fmt in ("mp4", "mov"):
        a += ["-movflags", "+faststart"]
    return a, fmt


def render_video(clip: Clip, out_path: Path) -> None:
    if not shutil.which(FFMPEG):
        raise ConfigError(f"'{FFMPEG}' not found on PATH — install FFmpeg (macOS: brew install ffmpeg)")
    o = clip.cfg["output"]
    args, fmt = encoder_args(o, clip.W, clip.H, clip.fps)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = out_path.with_name(out_path.stem + ".partial" + out_path.suffix)
    ac = o.get("audio") or {}
    want_audio = bool(ac.get("enabled"))
    if want_audio and fmt == "gif":
        warn("GIF cannot carry audio — rendering silent")
        want_audio = False
    tmpdir = tempfile.TemporaryDirectory()
    audio = None
    if want_audio:
        info("  ♪ building audio (music + sfx → loudness-normalised stereo)…")
        audio = build_audio(clip, Path(tmpdir.name))
    acodec = ["-an"]
    if audio:
        acodec = (["-c:a", "libopus", "-b:a", "128k", "-ac", "2"] if fmt == "webm" else
                  ["-c:a", "aac", "-b:a", str(ac.get("bitrate", "192k")), "-ar", str(ac.get("sample-rate", 48000)),
                   "-ac", "2"])
    cmd = [FFMPEG, "-hide_banner", "-loglevel", "error", "-y",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{clip.W}x{clip.H}", "-r", f"{clip.fps:g}", "-i", "-",
           *(["-i", str(audio)] if audio else []), "-map", "0:v:0", *(["-map", "1:a:0"] if audio else []),
           *args, *acodec, *(["-shortest"] if audio else []), str(tmp)]
    log = tempfile.TemporaryFile()
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=log)
    n = clip.n_frames
    t_start = time.time()
    last = -1
    try:
        for i in range(n):
            proc.stdin.write(clip.frame(i / clip.fps).tobytes())
            pct = int(100 * (i + 1) / n)
            if pct // 10 != last // 10:
                last = pct
                print(f"\r  rendering {pct:3d}%  ({i + 1}/{n} frames, {time.time() - t_start:.1f}s)", end="", flush=True)
        proc.stdin.close()
    except BrokenPipeError:
        pass
    finally:
        rc = proc.wait()
        print()
    if rc != 0:
        log.seek(0)
        msg = log.read().decode(errors="replace").strip()
        tmp.unlink(missing_ok=True)
        raise ConfigError(f"FFmpeg failed (exit {rc}):\n{msg}\ncommand: {' '.join(cmd)}")
    os.replace(tmp, out_path)
    tmpdir.cleanup()


def probe(path: Path):
    if not shutil.which(FFPROBE):
        return None
    r = subprocess.run([FFPROBE, "-v", "error", "-show_entries",
                        "format=duration,size:stream=codec_type,codec_name,width,height,r_frame_rate,channels,sample_rate",
                        "-of", "json", str(path)], capture_output=True, text=True)
    try:
        return json.loads(r.stdout)
    except Exception:
        return None


def platform_check(clip: Clip, path: Path):
    o = clip.cfg["output"]
    size_mb = path.stat().st_size / 1e6
    p = probe(path)
    streams = (p or {}).get("streams", [])
    dur = float(p["format"]["duration"]) if p and "duration" in p.get("format", {}) else clip.T
    vs = [x for x in streams if x.get("codec_type") == "video"]
    aus = [x for x in streams if x.get("codec_type") == "audio"]
    w, h = (vs[0]["width"], vs[0]["height"]) if vs else (clip.W, clip.H)
    info(f"  ✓ {path}  {w}×{h}  {dur:.2f}s  {size_mb:.1f} MB" + (f"  [{vs[0]['codec_name']}]" if vs else "")
         + (f" + [{aus[0]['codec_name']} {aus[0].get('channels')}ch {int(aus[0].get('sample_rate', 0)) // 1000}kHz]" if aus else ""))
    plat = clip.platform
    if not plat or plat == "none":
        return
    spec = PLATFORMS[plat]
    lo, hi = spec["duration"]
    issues = []
    if not lo <= dur <= hi:
        issues.append(f"{spec['label']} target length is {lo}–{hi} s (this is {dur:.1f}s)")
    cap = float(o.get("max-file-size-mb", spec["size_mb"]))
    if size_mb > cap:
        issues.append(f"file is {size_mb:.0f} MB; cap is {cap:.0f} MB — use quality 'balanced'/'small' or a higher crf")
    if plat == "etsy":
        if min(w, h) < 1080 and o.get("format") != "gif":
            issues.append(f"shortest side is {min(w, h)}px; Etsy recommends at least 1080px")
        if aus:
            issues.append("Etsy removes audio from listing videos")
    else:
        if (w, h) != (1080, 1920):
            issues.append(f"{w}×{h}: use 1080×1920 (9:16)")
        if not aus:
            issues.append("no audio track — enable output.audio (these platforms are sound-on)")
        else:
            a = aus[0]
            if a.get("codec_name") != "aac" or int(a.get("channels", 0)) != 2:
                issues.append(f"audio is {a.get('codec_name')} {a.get('channels')}ch — want stereo AAC")
            if int(a.get("sample_rate", 0)) != 48000:
                issues.append(f"audio sample rate {a.get('sample_rate')} Hz — want 48000")
            lufs, tp = measure_loudness(path)
            if lufs is not None:
                info(f"  ♪ loudness {lufs:.1f} LUFS integrated, true peak {tp:.1f} dBTP  (target −14 LUFS, ≤ −1 dBTP)")
                if not -16.5 <= lufs <= -11.5:
                    issues.append(f"integrated loudness {lufs:.1f} LUFS is far from −14")
                if tp is not None and tp > -0.5:
                    issues.append(f"true peak {tp:.1f} dBTP may distort after platform re-encoding")
    for m in issues:
        warn(m)
    if not issues:
        info(f"  ✓ meets {spec['label']} targets ({lo}–{hi} s, ≤{cap:.0f} MB"
             + (", silent" if plat == "etsy" else ", 1080×1920, stereo AAC 48 kHz") + ")")


# ───────────────────────────────── template I/O ──────────────────────────────


def set_path(d: dict, dotted: str, value):
    keys = dotted.split(".")
    cur = d
    for i, k in enumerate(keys[:-1]):
        nxt_is_idx = keys[i + 1].isdigit()
        if isinstance(cur, list):
            cur = cur[int(k)]
            continue
        if k not in cur or cur[k] is None:
            cur[k] = [] if nxt_is_idx else {}
        cur = cur[k]
    last = keys[-1]
    if isinstance(cur, list):
        cur[int(last)] = value
    else:
        cur[last] = value


def parse_value(s: str):
    try:
        return json.loads(s)
    except json.JSONDecodeError:
        return s


def validate_schema(raw: dict, label: str) -> bool:
    if not SCHEMA_FILE.is_file():
        warn(f"schema file {SCHEMA_FILE.name} not found next to the script — skipping validation")
        return True
    try:
        import jsonschema
    except ImportError:
        warn("jsonschema not installed (pip install jsonschema) — skipping schema validation")
        return True
    schema = json.loads(SCHEMA_FILE.read_text())
    v = jsonschema.Draft202012Validator(schema)
    errs = sorted(v.iter_errors(raw), key=lambda e: list(e.path))
    for e in errs:
        while e.context:  # oneOf/anyOf: report the most specific nested reason
            e = max(e.context, key=lambda c: (len(c.absolute_path), c.validator != "type"))
        loc = "/".join(str(x) for x in e.absolute_path) or "(top level)"
        msg = e.message
        if e.validator == "additionalProperties":
            known = set((e.schema.get("properties") or {}).keys())
            bad = [k for k in e.instance if k not in known and not k.startswith(("_", "$"))]
            msg = f"unknown key(s) {', '.join(map(repr, bad))} — check spelling (allowed: {', '.join(sorted(known))})"
        elif e.validator == "required":
            msg = e.message.replace("is a required property", "is required")
        elif len(msg) > 160:
            msg = msg[:157] + "…"
        warn(f"{label}: {loc}: {msg}")
    return not errs


def load_template(path: Path | None, sets: list[str]):
    raw = {}
    if path is not None:
        if not path.is_file():
            raise ConfigError(f"template not found: {path}")
        try:
            raw = json.loads(path.read_text(encoding="utf-8-sig"))
        except json.JSONDecodeError as e:
            raise ConfigError(f"{path} is not valid JSON: line {e.lineno} col {e.colno}: {e.msg}") from e
    for s in sets or []:
        if "=" not in s:
            raise ConfigError(f"--set needs key.path=value (got {s!r})")
        k, v = s.split("=", 1)
        set_path(raw, k.strip(), parse_value(v.strip()))
    return raw


def contact_sheet(frames: list[tuple[float, Image.Image]], cols=3) -> Image.Image:
    tw = 480
    th = round(frames[0][1].height * tw / frames[0][1].width)
    rows = math.ceil(len(frames) / cols)
    gap, lab = 12, 28
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * gap, rows * (th + lab) + (rows + 1) * gap), (24, 24, 28))
    d = ImageDraw.Draw(sheet)
    f = load_font(resolve_font_path(None, "regular", Path.cwd()), 16)
    for i, (t, im) in enumerate(frames):
        r, c = divmod(i, cols)
        x, y = gap + c * (tw + gap), gap + r * (th + lab + gap)
        sheet.paste(im.resize((tw, th), RS.LANCZOS), (x, y + lab))
        d.text((x, y + 4), f"t = {t:.2f}s", fill=(230, 230, 230), font=f)
    return sheet


# ──────────────────────────────────── main ───────────────────────────────────


def main(argv=None):
    ap = argparse.ArgumentParser(description="Render a short product promo clip from a JSON template.",
                                 formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__)
    ap.add_argument("-t", "--template", default=TEMPLATE, help="JSON template (default: %(default)s)")
    ap.add_argument("-b", "--background", default=BACKGROUND, help="background image (overrides template)")
    ap.add_argument("-p", "--products", nargs="+", default=PRODUCTS,
                    help="product images: files, a folder, or a .txt list (one path per line)")
    ap.add_argument("-o", "--output", default=OUTPUT, help="output file (default: out/<template>.<format>)")
    ap.add_argument("--set", action="append", default=[], metavar="KEY=VALUE",
                    help="override any template value, e.g. --set output.duration=6 --set products.enter.easing=ease-out-back")
    ap.add_argument("--preview", metavar="TIMES",
                    help="write still frames instead of a video: 'auto' (contact sheet of 6) or '0.5,2,4.25'")
    ap.add_argument("--guides", action="store_true", help="draw safe-area guides on previews")
    ap.add_argument("--poster", type=float, metavar="SECONDS", help="also save a PNG poster frame at this time")
    ap.add_argument("--validate", action="store_true", help="validate the template against the schema and exit")
    ap.add_argument("--dry-run", action="store_true", help="load everything, print the timeline, render nothing")
    ap.add_argument("--list-easings", action="store_true", help="print every easing name and exit")
    ap.add_argument("--audio", metavar="FILE", help="use this music file (mp3/wav/m4a…) instead of the built-in synth")
    ap.add_argument("--no-audio", action="store_true", help="render silent, whatever the template says")
    ap.add_argument("--audio-only", action="store_true", help="write only the soundtrack (.m4a) — fast way to tune audio")
    ap.add_argument("--audit", action="store_true", help="run the ad audit (hook, safe zones, legibility) and exit")
    a = ap.parse_args(argv)

    if a.list_easings:
        print("\n".join(sorted(EASINGS)) + "\n" + "\n".join(f"{k} → {v}" for k, v in EASING_ALIASES.items())
              + "\ncubic-bezier(x1,y1,x2,y2)")
        return 0
    tpath = Path(a.template).expanduser().resolve() if a.template else None
    try:
        raw = load_template(tpath, a.set)
        label = tpath.name if tpath else "template"
        ok = validate_schema(raw, label)
        if a.validate:
            info(f"{label}: {'valid' if ok else 'INVALID'}")
            return 0 if ok else 1
        if not ok:
            warn("continuing despite schema warnings")
        cfg = deep_merge(DEFAULTS, raw)
        if a.audio:
            cfg["output"]["audio"].update({"enabled": True, "file-path": str(Path(a.audio).expanduser().resolve())})
        if a.no_audio:
            cfg["output"]["audio"]["enabled"] = False
        name = raw.get("name") or (tpath.stem if tpath else "clip")
        info(f"▶ {name}" + (f" — {raw['description']}" if raw.get("description") else ""))
        bg = a.background
        prods = a.products if a.products is None or isinstance(a.products, list) else [a.products]
        clip = Clip(cfg, tpath, background=bg, products=prods)
        fmt = cfg["output"].get("format", "mp4")
        out = Path(a.output) if a.output else Path("out") / f"{name}.{fmt}"
        info(f"  {clip.W}×{clip.H} @ {clip.fps:g} fps, {clip.T:g}s, {len(clip.products)} products, "
             f"{len(clip.elements)} foreground layers")
        info(clip.choreo.describe())
        au = cfg["output"]["audio"]
        if au.get("enabled"):
            ev = clip.audio_events() if (au.get("sfx") or {}).get("enabled", True) else []
            src = au.get("file-path") or f"synth '{(au.get('synth') or {}).get('style', 'pulse')}'"
            info(f"  ♪ audio: {src}, {len(ev)} sfx cues, target {au.get('loudness')} LUFS")
        if a.dry_run:
            return 0
        if a.audit:
            return 0 if ad_audit(clip) else 1
        if a.audio_only:
            if not au.get("enabled"):
                raise ConfigError("this template has no audio (output.audio.enabled is false); use --audio FILE or edit it")
            with tempfile.TemporaryDirectory() as td:
                wav = build_audio(clip, Path(td))
                m4a = out.with_suffix(".m4a")
                m4a.parent.mkdir(parents=True, exist_ok=True)
                _ff([FFMPEG, "-hide_banner", "-loglevel", "error", "-y", "-i", str(wav), "-c:a", "aac", "-b:a",
                     str(au.get("bitrate", "192k")), "-ar", str(au.get("sample-rate", 48000)), "-ac", "2", str(m4a)])
            lufs, tp = measure_loudness(m4a)
            info(f"  ✓ {m4a}  {clip.T:g}s  {lufs:.1f} LUFS, true peak {tp:.1f} dBTP")
            return 0
        if a.preview:
            if a.preview == "auto":
                times = [round(clip.T * k / 6 + clip.T / 12, 2) for k in range(6)]
            else:
                times = [float(x) for x in a.preview.split(",") if x.strip()]
            frames = [(t, clip.frame(min(t, clip.T - 1 / clip.fps), guides=a.guides)) for t in times]
            out.parent.mkdir(parents=True, exist_ok=True)
            if a.preview == "auto":
                p = out.with_name(out.stem + ".contact.png")
                contact_sheet(frames).save(p)
                info(f"  ✓ contact sheet {p}")
            else:
                for t, im in frames:
                    p = out.with_name(f"{out.stem}.t{t:05.2f}.png")
                    im.save(p)
                    info(f"  ✓ {p}")
            return 0
        render_video(clip, out)
        platform_check(clip, out)
        if clip.platform in SOCIAL:
            ad_audit(clip)
        pt = a.poster if a.poster is not None else cfg["output"].get("poster-at")
        if pt is not None:
            p = out.with_suffix(".poster.png")
            clip.frame(min(float(pt), clip.T - 1 / clip.fps)).save(p)
            info(f"  ✓ poster {p}")
        return 0
    except ConfigError as e:
        print(f"✗ {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
