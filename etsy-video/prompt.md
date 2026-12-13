# TASK

i need to make a small 5-10 sec clip for Etsy thumbnail video that will have one still background image, and shows some product images moving around (that I already have).

Can you create a python script that takes some arguments at the top (background image file path, a txt file with) ffmpeg 

I want you to also create multiple JSON templates that would be used by the script to determine attributes like image IN/OUT angle and speeds, output format, output quality, dimensions, etc. No image should be stretched or distorted in the generated video.

## foreground-images

The template would also take an optional nested object named "foreground-images" for multiple foreground images, for example a small logo at top left and a ribbon at bottom covering full width, where user can add text over it (see input texts requirement below). These foreground images will always be at the top of moving images and background image, but below the text layer. There will be comprehensive but optional configs for each foreground-image, like `file-path`, size, font color, x-y positions, and other font stylings. The `file-path` will be the only mandatory config, the rest of the configs will have sensible defaults in the code, in case they are not provided in the template.

## foreground-text

The template would also take an optional nested object named "foreground-text" for multiple input texts. Each nested object will have comprehensive but optional configs for each text object, like `file-path`, font, font size, font color, x-y positions, and other font stylings. The `file-path` will be the only mandatory config, the rest of the configs will have sensible defaults in the code, in case they are not provided in the template. Texts will be the top most layers, the hierarchy of texts themselves will be in the order they appear.

## sample JSON templates

Create these six sample JSON templates to illustrate the script:

- `slow.json` - Demo slow movement
- `fade-in.json` - Demo fade-in movement
- `top-to-bottom.json` - Demo top-to-bottom movement
- `carousel.json` - Demo carousel movement
- `ease-in.json` - Demo ease-in movement
- `transform-scale.json` - Demo scale transform

## JSON Schema for the template

Also create a JSON Schema for the template along with a brief/small description to guide implementation.

## IMPORTANT

I've stated some random ideas to give you a sense of what I want to achieve. I expect you to Act like a Video Director and a Professional Promotional Video creator and Developer, do a gap analysis of anything I might have missed, and come up with best ideas and configurations.

---
---
---
# Video Ads

I also want to create Video Ads to advertise my products on social media platforms TikTok, Instagram Reels, YouTube Shorts, Facebook, and Pinterest.

Act as a Marketing and Social Media Expert and Video Producer who is an expert in creating promotional videos and ads, using either the same `etsy_clip.py` or enhancing it or creating a completely new python script if needed.

Only give me one template for each platform, containing appropriate animation, format, etc that's best for each platform. No need to generate the actual mp4, unless you need to do it for audit.

Note that the Best Dimension for all these platforms is 1080 × 1920 px, and Aspect Ratio of 9:16.

Also note that while the purpose of Etsy video was to showcase products, the purpose of social media videos is to advertize the products, so do the animation etc accordingly, for example, include the etsy shop link (`etsy.com/shop/EvrinGoods`), animated features list, etc, and animating the logo left-to-right, whatever you deem suitable as a Social Media Expert.

There should also be stereo AAC audio, and the video length would also be longer (TikTok 9-15 sec, 9–20 sec for Pinterest, Instagram Reels, YouTube Shorts, and Facebook Reels).

Also note that there should be a Hook in the first 2 seconds.

## IMPORTANT

I've stated some random ideas to give you a sense of what I want to achieve. I expect you to Act like a Video Director and a Professional Promotional Video creator and Developer, and come up with best ideas and configurations.

---
---
---
# Modify templates

I want to promote Christmas products, including classroom activities, christmas crafts, dinner table styling, pet sitter and holiday travel, party planner and games, family gift exchange system, party printables, Crosswords, Sudoku Puzzles, etc.

I have a script `etsy_clip.py` that creates videos for Etsy thumbnail video as well as Video Ads for social media platforms TikTok, Instagram Reels, YouTube Shorts, Facebook, and Pinterest. The script works well, but the templates are not good, and the videos generated is not looking professional and aesthetically good, for example, Logo, text, products, everything coming on top of each other with so much empty space at the bottom, the hook text formatting is not so good, the logo is if not placed properly, and it is a transparent png with dark text, so on dark background, the visibility gets reduced.

Act as a Marketing and Social Media Advertizing Expert and Video Producer who is an expert in creating promotional videos and ads, and review the contact sheets I've generated in `out/` folder via `python etsy_clip.py -t templates/ads/<PLATFORM>.json --preview auto --guides`. The update the templates in `templates/ads/` to give the videos a professional, creative, and attractive look.

I also want you to add these promo features in every video (please rephrase them to Ad lingo):

- 50% Christmas sale on all products
- Make your Christmas with ...
- Any other text you this would be good for advertizing as a Marketing and Advertizing Expert.

# IMPORTANT

- You are the expert, you need to come with ideas and changes as you see necessary, so feel free to use any version of logo or modify the log or add effects, or change anything you like to make the videos better. Feel free to change the templates configs, like preset, layout, width, color, choreography, etc.

---
---
---
