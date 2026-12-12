# etsy-clip — template-driven product promo clips

A Python script that turns **one background image + your product images** into a short MP4 for Etsy listing videos, Reels or Pins. A **JSON template** controls all the motion, layout, overlays and encoding settings.

```
background ─▶ products (animated) ─▶ foreground-images (in order) ─▶ foreground-text (in order)
```

Pillow draws each frame and pipes it straight into FFmpeg, so no PNG files are written per frame. Every image is scaled by the same amount in both directions, so its aspect ratio never changes. "cover" fits crop the image and never stretch it. Motion is sub-pixel, so slow moves glide smoothly instead of stepping one pixel at a time.

## Install & run

## Install (macOS)

```sh
brew install ffmpeg

python3 -m venv .venv
source .venv/bin/activate

python -m pip install -r requirements.txt
# pip install Pillow jsonschema          # jsonschema optional (template validation)

brew install ffmpeg                     # or apt install ffmpeg
python tools/make_demo_assets.py        # placeholder assets (already included)

python etsy_clip.py -t templates/carousel-xmas.json -o out2/carousel-xmas.mp4
python etsy_clip.py -t templates/carousel.json -o out2/carousel.mp4
python etsy_clip.py -t templates/ease-in.json -o out2/ease-in.mp4
python etsy_clip.py -t templates/fade-in.json -o out2/fade-in.mp4
python etsy_clip.py -t templates/reference.json -o out2/reference.mp4
python etsy_clip.py -t templates/slow.json -o out2/slow.mp4
python etsy_clip.py -t templates/top-to-bottom.json -o out2/top-to-bottom.mp4
python etsy_clip.py -t templates/transform-scale.json -o out2/transform-scale.mp4

python etsy_clip.py -t templates/slow.json -b my-bg.jpg -p my-products/ -o out/listing.mp4
python etsy_clip.py -t templates/slow.json -p products.txt           # .txt list, one path per line
python etsy_clip.py -t templates/slow.json --preview auto --guides   # 6-frame contact sheet, no video
python etsy_clip.py -t templates/slow.json --set output.duration=7 --set output.preset=portrait-4x5
python etsy_clip.py -t templates/slow.json --validate | --dry-run | --list-easings
```

You can also edit the `USER SETTINGS` block at the top of `etsy_clip.py` (template, background, products, output) and just run `python etsy_clip.py`.

**Path rule:** paths inside a template are relative to the template file's folder. Paths given on the command line are relative to the folder you run the command from.

## Files

| File | Purpose |
|---|---|
| `etsy_clip.py` | The renderer (single file) |
| `etsy-clip.schema.json` | JSON Schema (draft 2020-12). Strict, so typos are reported (e.g. `unknown key 'choreografy'`) |
| `templates/*.json` | `slow`, `fade-in`, `top-to-bottom`, `carousel`, `ease-in`, `transform-scale`, plus `reference.json` (every option, with its defaults) |
| `samples/` | Rendered MP4s and poster frames of every template |
| `demo-assets/` | Placeholder background, products, logo, ribbon and text files |

## Template in one screen

```jsonc
{
  "inputs":   { "background": "...", "products": "folder | list.txt | [files]" },
  "output":   { "preset": "etsy-square", "duration": 8, "fps": 30, "format": "mp4|mov|webm|gif",
                "quality": "high|balanced|small", "poster-at": 4.0 },
  "background": { "fit": "cover|contain|blur-fill", "blur": 0, "dim": "#00000033", "vignette": 0.2,
                  "ken-burns": { "zoom-from": 1, "zoom-to": 1.08, "pan-from": [..], "pan-to": [..], "yoyo": true } },
  "products": {
    "choreography": "sequence | stagger | carousel",
    "layout":  { "type": "center|row|column|grid|fan|scatter|stack|custom", "area": [x0,y0,x1,y1] },
    "size":    { "max-width": "50%", "max-height": "55%" },
    "style":   { "border": {..}, "corner-radius": 0, "shadow": {..}, "apply-to": "opaque|all" },
    "timing":  { "lead-in", "lead-out", "overlap", "stagger", "exit-order", "last-stays" },
    "enter":   { "from": "top|left|…|none|<degrees>", "distance": "6%|offscreen", "duration", "easing",
                 "opacity", "scale", "rotation" },
    "hold":    { "zoom-to", "drift-x", "drift-y", "rotate-by", "float": { "amplitude", "period" } },
    "exit":    { "to": …same as enter… }   // null = products stay
    "carousel": { "path": "ellipse|linear", "mode": "step|continuous", "revolutions": 1, … }
  },
  "foreground-images": [ { "file-path": "logo.png", "width": "12%", "anchor": "top-left" }, … ],
  "foreground-text":   [ { "file-path": "headline.txt", "attach-to": "ribbon", "size": "5%" }, … ]
}
```

**Units:** a number means pixels. A value like `"12%"` is a percentage of the relevant side: width for x and widths; height for y, heights and font size; the shorter side for gaps, blur and radii. Text settings also accept `"0.5em"`, which is relative to the font size. **Directions:** use keywords, or compass degrees where `0` = top and `90` = right. **Rotation:** positive values turn clockwise. **Easing:** any of 31 named curves, or `cubic-bezier(x1,y1,x2,y2)`.

**Foreground elements** (images and text) need only one setting, `file-path`. Everything else has a default. Position each element with `anchor` plus `margin`, or set explicit `x`/`y`. Set `start`/`end` in seconds (a negative `end` counts back from the end of the clip). Animate with `enter`/`exit` effects: `fade`, `slide`, `pop`, `zoom`, `wipe`, and `typewriter` (text only).

To put text on a ribbon, set `"attach-to": "<ribbon id>"`. The text is centred on the ribbon, auto-shrinks to fit it, and moves and fades with it.

Text can also have a stroke, a shadow, a rounded label `box`, wrapping with `max-width`, `auto-fit`, `uppercase` and similar transforms, a font fallback list (useful for Mac + Linux), named instances of variable fonts, and `direction: "rtl"` with `language` for Arabic and Urdu.

## Gap analysis — what was added beyond the brief, and why

**Etsy specifics**
- After every render the script checks the file against Etsy's rules: 5–15 s long, 100 MB or less, at least 1080 px on the shortest side, and silent. Etsy removes sound, so the script never adds an audio track (`-an`).
- The default canvas is 1080×1080 (`etsy-square`), which survives every crop Etsy applies. Presets are also included for 4:3, 4:5, 9:16, 16:9 and 2:3 (Pinterest).
- `--guides` draws the safe area, plus the centre-square crop on canvases that aren't square. `layout.area` keeps products clear of the ribbon and logo.
- Etsy plays listing videos on a loop, so most templates are loop-safe: the first and last frames are identical, which I checked pixel by pixel for `carousel` and `slow`. Use `ken-burns.yoyo` to make a background zoom loop without a jump.
- The first frame should already sell the product. That's why the carousel holds its first product front and centre at t = 0.
- `poster-at` saves a PNG still of the best moment, which you can reuse as a listing photo.

**Image correctness**
- EXIF orientation is honoured, so phone photos don't come out sideways.
- CMYK print files and wide-gamut (P3) photos are converted to sRGB.
- Transparent borders are trimmed from PNG cut-outs, so products size consistently.
- Edges are resampled with premultiplied alpha, which prevents dark fringes around cut-outs.
- A mipmap is used when images are scaled down a lot, which keeps them sharp and alias-free.
- The script warns when a product or background has to be enlarged beyond its native resolution.
- Borders and corner radii skip transparent cut-outs by default (`style.apply-to`).

**Motion direction**
- **Hold** settings (a slow push-in, drift or float) keep products from looking frozen while they rest.
- **Choreographies:**
  - `sequence`: one product at a time, with optional crossfade overlap.
  - `stagger`: all products on a layout, entering and exiting one after another (exit order: same, reverse or together).
  - `carousel`: a 3-D turntable or a linear conveyor, in step mode (pauses each product as a hero) or continuous mode.
- **Layouts:** row, column, grid, fan, scatter (seeded, so it's repeatable), stack and custom slots.
- `distance: "offscreen"` calculates exactly how far a product must travel to start or end fully outside the frame, allowing for its size, rotation and shadow.
- **Timing guards:** the script warns when a product is on screen for less than about 1.5 s, and it compresses stagger timing automatically if the template doesn't fit the clip duration.
- **"Ease-in" is ambiguous.** In CSS, ease-in means a slow *start*; in traditional animation, "slow in" means a slow *arrival*. `ease-in.json` follows professional practice: arrivals decelerate (`ease-out-*`) and departures accelerate (`ease-in-*`). The `_comment` in that file explains how to swap them.
- Drop shadows keep a fixed light direction while products rotate.

**Workflow**
- `--preview auto` produces a contact sheet so you can check composition before a full render.
- `--set` overrides any value without editing the file, which is handy for A/B tests.
- `--dry-run` prints the timeline; `--validate` checks the template against the schema with readable error messages.
- Output is written to a `.partial` file and renamed only when the encode succeeds, so a failed render never leaves a half-finished video.
- Output formats: H.264 MP4 (default), HEVC, WebM/VP9, ProRes (an editing master), and GIF (two-pass palette).

## Ideas not built (yet)
- **Price or "SALE" sticker variants** generated from a CSV, for batch rendering one video per listing.
- **Music bed** for Instagram and Facebook versions (Etsy strips audio, so it's off by default).
- **Motion blur** on fast moves (via frame blending).
- **Per-product overrides** in the template (e.g. product #2 enters from the left).
- **AI-generated b-roll** (Draw Things / LTX) as a moving background instead of a still.
