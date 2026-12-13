# Social video ads (TikTok · Reels · Shorts · Facebook · Pinterest)

One template per platform in `templates/ads/`. All are 1080x1920 (9:16), H.264 + stereo AAC-LC 48 kHz, BT.709, loudness-normalised to about -14 LUFS.

| Template | Length | Music (original synth) | CTA copy |
|---|---|---|---|
| `tiktok.json` | 13 s | pulse, 128 bpm, punchy | SHOP NOW / Link in bio |
| `instagram-reels.json` | 15 s | warm, 108 bpm | SHOP NOW / Link in bio |
| `youtube-shorts.json` | 16 s | bright, 116 bpm | SHOP NOW / Link in description |
| `facebook.json` | 18 s | smooth, 100 bpm | SHOP NOW / Tap Shop Now to browse |
| `pinterest.json` | 15 s | calm, 84 bpm | SAVE FOR LATER / Tap to shop |

## Structure of every ad
- **0-2 s hook**: big headline is on screen from frame 0 (strong thumbnail), products slam in, sub-boom + pop SFX, logo wipes in left-to-right at 0.2 s.
- **Middle**: product fan, then an animated feature checklist (`each-line` + `bullet: "check"`, one tick sound per line).
- **Last 3 s**: pulsing SHOP NOW pill, `etsy.com/shop/EvrinGoods`, platform-specific note, riser then chime.

## Edit the copy
All copy lives in `assets/text/ads/*.txt` (hooks, features, notes, CTA, `shop-link.txt`). Replace `assets/ads/logo-wide.png` with your real logo (wide, transparent PNG) and the products folder with your listings. Regenerate placeholder backgrounds with `python tools/make_ad_assets.py`.

## Run

```bash
brew install ffmpeg

python3 -m venv .venv
source .venv/bin/activate

pip install pillow numpy jsonschema
```

```bash
python etsy_clip.py -t templates/ads/tiktok.json -o out1/tiktok.mp4
python etsy_clip.py -t templates/ads/instagram-reels.json -o out1/instagram-reels.mp4
python etsy_clip.py -t templates/ads/pinterest.json -o out1/pinterest.mp4
python etsy_clip.py -t templates/ads/youtube-shorts.json -o out1/youtube-shorts.mp4
python etsy_clip.py -t templates/ads/facebook.json -o out1/facebook.mp4

# contact sheet with UI zones shaded
python etsy_clip.py -t templates/ads/tiktok.json --preview auto --guides
python etsy_clip.py -t templates/ads/instagram-reels.json --preview auto --guides
python etsy_clip.py -t templates/ads/pinterest.json --preview auto --guides
python etsy_clip.py -t templates/ads/youtube-shorts.json --preview auto --guides
python etsy_clip.py -t templates/ads/facebook.json --preview auto --guides

python etsy_clip.py -t templates/ads/tiktok.json --audio-only -o track.m4a
python etsy_clip.py -t templates/ads/tiktok.json --audio my-licensed-track.mp3
```
Needs `` and ffmpeg.

## Notes and caveats
- Safe zones (`clip` `output.safe-zone`) use the strictest published figures; sources disagree by a few dozen px. **Pinterest's is an estimate.** Override with `output.safe-zone: [top,right,bottom,left]`.
- Pinterest recommends 6-15 s; the others here use your 9-20 s range (TikTok 9-15 s).
- -14 LUFS is an industry convention, not a number each platform publishes. Meta requires stereo AAC >=128 kbps (we use 192k).
- The music is generated in code (original, royalty-free). For trending sounds, add them inside TikTok/Instagram after upload; for your own track use `--audio`.
- Copy makes no review or rating claims. Keep it that way unless you can substantiate them.
- Logo is a placeholder ("YOUR LOGO").
- Renders in earlier Etsy videos had slightly off colours (BT.601 tag); fixed here with BT.709 tagging.
- Tested: all five templates validate; TikTok, Reels, Shorts, Facebook, Pinterest each rendered once, passing the platform check; hook/safe-zone audits clean except as noted when you change copy lengths.

# Christmas sale ads refresh

Unzip over your video-generator folder (same paths). Then:
    `python etsy_clip.py -t templates/ads/tiktok.json --preview auto --guides`

New / changed
- templates/ads/*.json        all 5 platform templates redesigned
- assets/promo/               festive backgrounds, light logo for dark scenes, 50% OFF badges, ribbons, seals, sparkles, glows
- assets/fonts/               Poppins, Playfair Display, Pacifico (SIL OFL)
- assets/text/ads/            new ad copy (hooks, categories, offer lines, CTAs) - edit the .txt files to change wording
- tools/make_promo_assets.py  regenerates assets/promo (change the SALE dict at the top for another discount)
- etsy_clip.py + etsy-clip.schema.json   new optional background.particles (falling snow / glitter). Off by default, so Etsy templates are unaffected.

## Fixes and Changes

- **Hook text and overlaps:** Each hook is a two-line stack in the same font family, in white and gold. Nothing sits on top of anything else any more.
- **Visual polish:** All five templates have falling snow, twinkling sparkles, subtle motion on the background and products, and a pulsing SHOP NOW button.

**Promo copy in every video**
- **Sale badge:** A "CHRISTMAS SALE 50% OFF" starburst sticker pops in at the start.
- **Closing offer:** "LIMITED-TIME CHRISTMAS SALE / 50% OFF / EVERYTHING" appears at the end.
- **"Make your Christmas…":** Each platform has its own version: magical, sparkle, stress-free, merry & bright. Pinterest uses "magical" and adds a "Save this for later" hook.
- **Categories:** Chips call out classroom activities, crafts, party planner and games, gift exchange, table styling, pet sitter and travel, and Crosswords and Sudoku.
- **Hooks:** TikTok opens with "POV: Christmas is sorted" and Shorts with "Still planning Christmas?". Facebook uses "Skip the store. Print Christmas today.", and Pinterest and Reels have their own openers.
- **Extras:** There are sale ribbons, an "Instant download" seal and a "Link in bio" note.

Each platform has its own colour scheme and product motion: TikTok has a purple collage that slams in, Reels a carousel on green, Shorts a scrolling row on blue, Facebook a fan on red, and Pinterest one cover at a time on cream.

**Things to know**
- **Script change:** I added an optional snow and glitter setting to `etsy_clip.py` and its schema. It is off unless a template turns it on, so your Etsy templates are unchanged.
- **Product images:** You only have five product images. Crosswords, Sudoku, classroom and gift exchange appear as text chips, not product shots. Drop more images into `assets/products` and the layouts will adapt.
- **Urgency wording:** The urgency copy says "limited-time" and I didn't invent an end date. Add your real sale end date to the offer text files if you have one.
- **Changing the discount:** Edit the `SALE` setting at the top of `tools/make_promo_assets.py` and rerun it. All the copy lives in `assets/text/ads/*.txt`.
