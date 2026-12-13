# Christmas sale ad refresh

Unzip over your video-generator folder (same paths). Then:
    python etsy_clip.py -t templates/ads/tiktok.json --preview auto --guides

New / changed
- templates/ads/*.json        all 5 platform templates redesigned
- assets/promo/               festive backgrounds, light logo for dark scenes, 50% OFF badges, ribbons, seals, sparkles, glows
- assets/fonts/               Poppins, Playfair Display, Pacifico (SIL OFL)
- assets/text/ads/            new ad copy (hooks, categories, offer lines, CTAs) - edit the .txt files to change wording
- tools/make_promo_assets.py  regenerates assets/promo (change the SALE dict at the top for another discount)
- etsy_clip.py + etsy-clip.schema.json   new optional background.particles (falling snow / glitter). Off by default, so Etsy templates are unaffected.
