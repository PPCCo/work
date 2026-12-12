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
All copy lives in `demo-assets/text/ads/*.txt` (hooks, features, notes, CTA, `shop-link.txt`). Replace `demo-assets/ads/logo-wide.png` with your real logo (wide, transparent PNG) and the products folder with your listings. Regenerate placeholder backgrounds with `python tools/make_ad_assets.py`.

## Run

```bash
brew install ffmpeg

python3 -m venv .venv
source .venv/bin/activate

pip install pillow numpy jsonschema
```

```bash
python etsy_clip.py -t templates/ads/tiktok.json -o ./out/tiktok.mp4        # render + platform check + ad audit
python etsy_clip.py -t templates/ads/instagram-reels.json -o out/instagram-reels.mp4
python etsy_clip.py -t templates/ads/pinterest.json -o out/pinterest.mp4
python etsy_clip.py -t templates/ads/youtube-shorts.json -o out/youtube-shorts.mp4
python etsy_clip.py -t templates/ads/facebook.json -o out/facebook.mp4

python etsy_clip.py -t templates/ads/tiktok.json --preview auto --guides   # contact sheet with UI zones shaded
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
