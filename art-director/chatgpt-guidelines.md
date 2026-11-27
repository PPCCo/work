I would make a fairly significant architectural change to your framework, but I would **not start by replacing your image models or rewriting all your existing prompts**.

Your framework sounds like it has already solved much of the production problem: product research, ideation, prompt generation, image generation, templates, and automated workflows.

What it probably needs now is a layer of **creative intelligence, artistic taste and visual authorship**.

Think about the difference between these two approaches:

- Production-oriented AI: "Generate a beautiful, high-quality vintage Christmas wall art print."
- Art-directed AI: "Create a nostalgic Christmas scene that feels like a forgotten postcard discovered in an old family travel album. A tiny village bakery glows beneath a deep turquoise winter sky. A crooked fir tree casts an unusual shadow across the snow. Use faded lithographic colours, charmingly imperfect lettering, slightly off-register printing, and generous negative space."

Both describe Christmas artwork. But the second has a concept, an atmosphere, a story, a composition, a material identity and an emotional intention.

That is the kind of thinking I would introduce into your framework.

# **1. The architecture I would introduce**

I would add a new creative pipeline between your product ideation and image-generation stages.

## **Proposed creative intelligence pipeline**

**Existing product ideation**

Product • Buyer • Market • Occasion • Requirements

NEW

**1. Creative concept engine**

Original ideas, emotional hooks, visual metaphors, unexpected combinations

NEW

**2. Art director agent**

Composition, colour, artistic medium, shape language, visual hierarchy and atmosphere

NEW

**3. Visual reference and moodboard engine**

Reference collection, visual inspiration, style DNA, aesthetic exploration

**4. Model-specific prompt engineering**

Qwen / FLUX prompt translation and generation parameters

**5. Draw Things generation**

Creative exploration → selected concepts → refined artwork

NEW

**6. Artistic critic and quality reviewer**

Aesthetic quality, originality, emotional impact, composition and product suitability

NEW

**7. Creative refinement and finishing**

Selective editing, texture, line refinement, layout, print preparation and collection consistency

**Final product artwork**

Distinctive, cohesive, aesthetically considered and production-ready

The important point is that image generation is no longer responsible for inventing everything. The creative agents make the artistic decisions first.

# **2. Build a Creative Concept Engine**

This is probably the most important addition.

Your current ideation engine may be good at identifying products and themes, but a theme is not necessarily a creative concept.

For example:

| Product theme       | Actual creative concept                                                             |
| ------------------- | ----------------------------------------------------------------------------------- |
| Woodland animals    | A tiny woodland post office where animals exchange handwritten letters              |
| Christmas wall art  | A nostalgic winter evening viewed through the window of a little European bakery    |
| Kitchen labels      | An illustrated vintage botanical apothecary collection                              |
| Kids colouring book | A secret miniature world hidden inside an old garden                                |
| Keepsake kit        | A collection of imaginary letters, tickets and souvenirs from a childhood adventure |
| Party decorations   | A whimsical garden party inspired by vintage botanical illustrations                |

The difference is the creative hook.

I would make the Creative Concept Agent responsible for producing three to five genuinely different creative directions for every product.

Each direction should have:

- **Creative premise:** What is the underlying idea?
- **Emotional intention:** What should the artwork make someone feel?
- **Visual metaphor:** Is there an interesting visual interpretation?
- **Narrative element:** Is something happening in the illustration?
- **Unexpected detail:** What makes this concept memorable?
- **Artistic direction:** What visual language would suit it?
- **Commercial relevance:** Why would the intended buyer want it?

### **Introduce controlled creative randomness**

This is another technique I particularly recommend.

Rather than asking the LLM to repeatedly generate more ideas around the same theme, create a creative combination engine.

For example, it could combine:

## **Creative combination engine**

**Subject**

Woodland animals, botanicals, food, houses, flowers

**Artistic era**

1940s, 1950s, Victorian, Art Nouveau, folk art

**Medium**

Gouache, coloured pencil, engraving, screen print, watercolour

**Visual metaphor**

Hidden worlds, miniature scenes, unusual scale, personification

**Composition**

Asymmetric, editorial, framed, panoramic, floating elements

**Atmosphere**

Nostalgic, playful, intimate, dreamy, mysterious

**Example resulting concept**

A Victorian botanical field-guide illustration of miniature woodland creatures living inside an enormous antique teapot, rendered in muted gouache with delicate engraved details and an unexpected asymmetrical composition.

The key is that combinations must be curated, not purely random. The agent should reject combinations that look incoherent or visually predictable.

I would also introduce a novelty rule:

**At least one major creative decision must distinguish every proposed concept from an ordinary marketplace version of that product.**

# **3. Introduce an Art Director Agent**

I would give this agent a very different responsibility from your existing image prompt engineer.

The prompt engineer translates instructions into language the image model understands.

The Art Director decides what the artwork should actually look like.

I would make it responsible for a detailed visual direction containing the following.

| Creative dimension  | What it decides                                              |
| ------------------- | ------------------------------------------------------------ |
| Artistic medium     | Watercolour, ink, gouache, pencil, woodcut, lithograph, etc. |
| Visual language     | Organic, geometric, expressive, delicate, handcrafted        |
| Composition         | Asymmetry, balance, focal point, visual movement             |
| Colour system       | Dominant, supporting and accent colours                      |
| Shape language      | Rounded, angular, elongated, irregular forms                 |
| Line character      | Confident, delicate, loose, broken, expressive               |
| Texture             | Paper grain, brush variation, ink bleed, print imperfections |
| Lighting            | Soft, directional, atmospheric, dramatic                     |
| Negative space      | Where the artwork breathes                                   |
| Emotional character | Nostalgia, warmth, wonder, playfulness, tranquillity         |
| Signature details   | Small artistic decisions that make the artwork memorable     |

## **A particularly important concept: visual imperfection**

A lot of AI-generated artwork looks sterile because everything is too perfect.

Real artistic work often has character because of subtle imperfections.

[Red Flower With Green Leafs Cartoon PNG Images | EPS Free Download - Pikbest](https://images.openai.com/static-rsc-4/-DS9I1ZkqrHz3vh1Dbw5pIkdHBYOvARuCpFcAZp8-crdJDuExWCHk7qKYP40a3g-CKUtcF7jfp2HTR9mT7E5TrM7mUK-hWDdYEqHeWiihVQCs1TnUqgP7o05s-N-MOlMDMPn_ySW9gZInsAuIqTHWuhzUaAJpNW6SC-WyV34388?purpose=inline)

**Overly polished**

Uniform shapes, mechanical symmetry, perfectly smooth edges.

[Workshops — Morag Stokes Art Studio](https://images.openai.com/static-rsc-4/2QLqxFI7nIe55Ft8wx78uIopUYcX3vNwN3-SejHvCXH2eMQ3gLZA1vBFG3Vw8S943fT1rVi4ALN3B5lMh1s7J1zuHIqbiyTAkpPkSTCFQbEnftyx0Rqhmmeyi5RmBkkIs_v4j0gwy3HglAQw27Mxw0yzAg_ZTAG13lpthFrHMuU?purpose=inline)

**Artistically expressive**

Organic shapes, imperfect lines, varied textures and deliberate asymmetry.

Examples of intentional imperfections:

- Slightly irregular hand-drawn outlines.
- Visible pencil construction marks where appropriate.
- Subtle variations in brush strokes.
- Uneven ink coverage.
- Natural asymmetry in flowers and foliage.
- Slight misregistration in vintage print styles.
- Organic rather than mechanically repeated patterns.
- Different levels of detail across the composition.

However, don't simply add random grain and noise. The imperfection must suit the medium.

A vintage lithograph should feel different from a hand-painted children's illustration.

# **4. Give your framework a Visual Reference and Moodboard System**

This is one of the biggest opportunities I see for your setup.

Currently, I suspect most of your creativity is flowing through text prompts. Text is useful, but artistic direction is often easier to communicate visually.

An image can communicate subtle qualities that are difficult to describe:

- The way an artist uses negative space.
- The relationship between foreground and background.
- Line weight and line variation.
- Colour harmony.
- Texture and material.
- Composition and visual balance.
- The difference between a polished digital illustration and a handmade illustration.

I would create a dedicated Visual Research Agent.

Its job would be to collect and analyse visual references and produce a structured creative moodboard.

[Naturgeschichte des Pflanzenreichs in Bildern. Nach der Anordnung des allgemein bekannten und beliebten Lehrbuchs der Naturgeschichte. Bearbeitet von Ch(ristian) F(erdinand Friedrich) Hochstetter). von Schubert, G(otthilf) H(einrich) v.: (1854) | Antiquariat Haufe & Lutz](https://images.openai.com/static-rsc-4/_sbMRzyqTnOJGGx2HN7UNbVq7eBQ3S1nfwep2jjIc360nDF4Y8cPd1IzNZBNOMqDtq1LuvbcnI5dOFF3VDTKIPrKT0Co1hJSZoiwMpxeTzkyNxI1QiuMuN0OK3xFHVN1Bl9DDsqhQyJg9olrtquvAC2j1tHllCjMWduKuE-oaC8?purpose=inline)

[Vintage Mid Century Christmas Tree Town Square Carolers Folk Art Greeting Card | eBay](https://images.openai.com/static-rsc-4/UbhBIxWL5AMY0sx98FGL7hovGv9y-hRtGQSi315IInxcZeqPaesd3JKpLWIJPwJb7zSUvtR5POnVbrO6kGkUCZIbRfSbLPNKVOiK06rwtj3AYPsR-ueQOngthb7WB71YLp--gE5oSvKetpBu7a_J17PluyVSd9kqoYYDs0KAxzs?purpose=inline)

[Woodland Path- Fine Art Print  – Sofie Swetter Fine Art](https://images.openai.com/static-rsc-4/r1WkssAI_d_N2a6KH-tkq6waUvrKxd7tMd_w9iTgVYLO8Tg1NANdjH1FbrGkdyiV4Bp0CkX-Ke_xc-ApDammbS76mvFAxMNZvQINHnVJPiIvYYWc2-grs0pbyxyZRpRXkYtqKILFq7DBQ2jlUo3ETCjj5SAeYuX6oHu5sFb2usA?purpose=inline)

24

### **How I would implement it**

For every product collection:

1. Collect 5–10 relevant visual references from legitimate sources.
2. Analyse the artistic characteristics of each image.
3. Extract useful visual properties rather than copying the artwork.
4. Identify the common visual language.
5. Create a consolidated moodboard.
6. Pass the moodboard and written art direction into the image-generation workflow.

For example, rather than telling the model:

"Create artwork in the style of a vintage illustration."

You could give it a visual direction such as:

- Delicate engraved linework from antique botanical books.
- Muted terracotta, olive green and warm ivory.
- Slightly irregular hand-painted shapes.
- Asymmetrical composition.
- Subtle aged paper characteristics.
- Restrained decorative details.

This describes the design language instead of relying on a generic style label.

**Something interesting for your specific setup:** Draw Things introduced a new moodboard interface in its October 8, 2026 update, including the ability to extract depth maps to the moodboard in a subsequent update. This is worth investigating as part of your reference workflow.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://drawthings.ai\&sz=32)

drawthings.ai



I would also maintain your own reference library organised by medium, era, composition, colour palette, linework and texture. Respect image licensing and use references for design analysis rather than copying another artist's distinctive work.

# **5. Create a Style DNA Library**

This is something I would make a permanent component of your framework.

At the moment, your products might have different prompts and templates, but do they have distinct artistic identities?

I would create a dedicated Style DNA Library.

For example:

## **Example artistic style library**

[Shirley Barber Vintage Board Book Page: Martha B. Rabbit, Woodland Fairies - Etsy](https://images.openai.com/static-rsc-4/dFT15hmghGvtb3i0xeYVCbTewKKxm6m5V4wQ2XvmBRHgLgOvhk-FlddAe5luZCkNsarjnLm8i43B17EhlSFqvxSuGV6cCPiMGD20DWwvclOP7qjxtxWTKxezOS1Uk1LQR5ofImC_wTPshHkqp7lKVXoRps1C2d1gpN1iL5mYk1g?purpose=inline)

**01. Whimsical Storybook**

Hand-painted gouache, soft organic shapes, charming character proportions, warm palettes, expressive linework.

[Lot 147 - Curtis. Flora Londinensis, Vol 1 of 2 only,](https://images.openai.com/static-rsc-4/1Ey4rQI2NZ7L2V6OZ49L4-W9USY7lNjGbpPBD820XPteKOZIUdcfQmCTTNO1nVNLRl1wSXhDnE_VjCfDHmBClBTwRaa6vDBWkGrXgJHHbpbGm12oKSQUrw-H3OXhQ2qi2wIodTfYCT7FDE5j03vVb7RgjbqVHSzYkbHJF7D0rX0?purpose=inline)

**02. Antique Botanical**

Fine engraving, detailed botanical structures, delicate contours, muted natural colours, archival paper.

[Retro Christmas Tree With Gifts  Free Stock Photo - Public Domain Pictures](https://images.openai.com/static-rsc-4/onBQ28tpEjoRZtJBMHVeAUAY7HHx96ywDWNtQhc0KF84OjNRFjRUsNAMJWv5d8htxauzHPGLktDjRLziOXaOA9FShSWZ5sjsO25C7-hT8c5acW4JqJlROwJLHCeabYnbfliuS1BKqlp_exC9KP5qRMT-zYnioGDJJgpkpoM4C9I?purpose=inline)

**03. Retro Holiday Print**

Mid-century graphic shapes, limited palette, textured printing, strong visual hierarchy, nostalgic lettering.

[Woodless Graphite Pencils — Bari Zaki Studio](https://images.openai.com/static-rsc-4/klEpDOf61ipo8i8kDLwpVCwI6r2S01WEzx56B8xOSW_Fz4U-DpLB8j4uOGN8PZliuvxDsvRYjYPF7BEy9yN3Ie-kmbTCfNJfpbycfjERy08NVrl97Gny_zRGREGcRBskTCUmSiIC5kPC7oNAXCqy_AiCY5yg9xmXwH5gdI1XLlw?purpose=inline)

**04. Expressive Sketchbook**

Confident pencil strokes, loose construction lines, selective shading, visible paper texture, imperfect contours.

[Scandinavian Folk Floral Pattern 9 Quilting Cotton Fabric  – FabricMegaStore.com](https://images.openai.com/static-rsc-4/BCoTL-YYrmv8htUp50trjRHeYW0XZP-gSG79C6MZAx2_I187UB4CcWH1a408g-RXiCPzDtysmYK0UzjOoR1WnuDJBcvzkQ1FL2mFTiMl1ZxNnOfdXBuLqgYhtfu7UtajB_xDr2tZg6L_TyUKaFk0WcQQcntEvGx9Av6BRFEsSfU?purpose=inline)

**05. Contemporary Folk Art**

Bold organic forms, simplified flowers, playful symmetry, earthy colours, handcrafted decorative motifs.

Each style should have its own specification file containing:

```
style_id: whimsical_storybook

identity:
  mood: warm, curious, nostalgic, playful

medium:
  primary: hand-painted gouache
  secondary: coloured pencil details

visual_language:
  shapes: organic, rounded, expressive
  linework: varied, delicate, slightly imperfect
  composition: story-driven, layered, asymmetric

colour:
  palette:
    - warm_cream
    - muted_sage
    - dusty_rose
    - ochre
    - muted_blue
  saturation: restrained

texture:
  paper: subtle natural grain
  paint: visible brush variation
  edges: organic and imperfect

signature_characteristics:
  - charming character proportions
  - small environmental details
  - expressive facial details
  - subtle narrative moments

avoid:
  - generic stock clipart
  - mechanical symmetry
  - excessive gradients
  - plastic digital appearance
  - unnecessary visual clutter
```

These are just illustrative settings; the Art Director should be able to refine them for each collection.

**My recommendation:** Don't make every product use one master aesthetic. Develop a portfolio of distinct but recognisable creative languages. A kids' storybook, a vintage Christmas wall print and a modern spice-label sheet should not all look as though they came from the same template.

# **6. Introduce an Artistic Critic Agent**

This might be the second most important addition after the Creative Concept Engine.

One problem with many AI image pipelines is that the same AI system generates the image and decides whether it is good.

It often approves technically correct but artistically mediocre results.

I would introduce an independent image-review stage.

The reviewer should assess the actual generated image, not merely the prompt.

## **My suggested creative quality rubric**

Example scoring system, 1–10 for each dimension.

| Evaluation criterion | What it assesses                                                           |
| -------------------- | -------------------------------------------------------------------------- |
| Originality          | Does it feel different from generic marketplace artwork?                   |
| Artistic character   | Does it have a distinctive visual identity?                                |
| Aesthetic harmony    | Are colours, forms and textures working together?                          |
| Composition          | Does the eye move naturally through the artwork?                           |
| Emotional impact     | Does it evoke a feeling or tell a story?                                   |
| Craftsmanship        | Does it look deliberately illustrated rather than automatically generated? |
| Cohesion             | Does it belong to its intended collection?                                 |
| Product suitability  | Is it actually suitable for the intended printed product?                  |

I would also introduce rejection rules.

For example:

- Reject generic compositions without a distinctive visual concept.
- Reject excessive decorative clutter.
- Reject inconsistent linework or competing artistic styles.
- Reject artwork that looks like generic stock clipart.
- Reject an image that technically follows the prompt but misses its emotional intention.

The critic should identify specific weaknesses and recommend no more than three improvements per iteration.

One important detail: use visual inspection, preferably through a vision-capable reviewer, and require evidence from the actual image. An LLM that only reads the prompt cannot reliably judge the artistic result.

# **7. Change your image-generation strategy: Explore first, refine second**

I would introduce two distinct generation modes.

**Mode A – Creative exploration**

Divergent

[Original Illustration — Fox (The Little Prince) — Helena Perez Garcia](https://images.openai.com/static-rsc-4/fvWfvJ-FG-whl5HNW-cjR1vYKfd7VdoKQdTXKb5Ctbq-X6-MftDmYZf6kbF3FMGPD4v3xIQStPlkHkFUNegJPePDhZgE8-mZRuiAUmt_-uyy27kglhexOOAfD6K-IabSd2hsn_9o_DF6SeuxeeyLBuuzncMbntJPWs5awuHB8VM?purpose=inline)

[Dreamy Folk Art Linocut Prints Midjourney Prompt | PromptBase](https://images.openai.com/static-rsc-4/TQCOeW6HO4ay_uHRFZorjwypgTGMmtduQQiz0X5vktfRwQrSEU0hdWCzLENbrVqosaZDlYufPjFdKxTj4Be4OAFX4XpVVe0IvnKj2tru07w4RvUtl3PfKJZWHXV1LlP335mOk8g6RrsK63hLgj-nptHeDI7nSMTXVaIY8E3VsPY?purpose=inline)

[Felix Lorioux | Illustration, Illustrators, Art](https://images.openai.com/static-rsc-4/Lw3-P7wDRTbOVNoy9TSKUpravJsmxv5P8ajZGyFUrvd8JXMaZoqKi6jO50uHD3a-2Pgb6IkfXTwZIe6N1q1KywQBpKxI91JJZ7DyKt838yPWHIqbj8m1oHNENlbY1rwV73s8DiDQ7deyQioWe2z1hny_OXtHlPCjngji9EI-Phw?purpose=inline)

24

Generate multiple genuinely different interpretations of the same creative concept.

Vary the artistic medium, composition, palette, storytelling and visual language.

The objective is discovering interesting artwork, not producing the final image immediately.

**Mode B – Artistic refinement**

Convergent

[How to Illustrate a Children's Book | ImagineArt](https://images.openai.com/static-rsc-4/lA_gbJ3KvlktnJz5wguOLxJfS4dGbq7Z2j0zUwlHGq7KkpzbvTJ_ji708M0fnif5RNWAEin78QbLPlncGr-d1cO0ZhekHk2aPoUiemquJpMR9BrgzpCTfI_NhgVLMkQv0DG4rUEd6NrLSTr4dErGoL9F_SlvLf1ZmTPipRfZUPc?purpose=inline)

[Vintage Fox Couple Love Letter  Free Stock Photo - Public Domain Pictures](https://images.openai.com/static-rsc-4/Jh6qJllh1w0US7uvrUBr0cV2up1rB_rVGNwmUjI5X4ZYsMwnsM-q5XpjsiYgFCxZqx6RHSxTWS60Qy1rPP6Wf_OX1M_sR7T9a57JxvMKt2EhHSssChuylGoeyFQOTZyXlHkg2jm9d2LDzPM4ltGdPTb6mdkotKlMxFKuTBXC7wE?purpose=inline)

[Христя](https://images.openai.com/static-rsc-4/lTjkS6aF9CQCWCID4UghVUWQHyKsW6vOj74oc_ILo9HRmS7fVLNvEDkwDvsGm0csoF_-H7oLG4wMsWu3ybm2GJbYoKmrUAC7zDJRLjmvJwpFXazc6FRUTx6BcjC7H99JZzpPBeYgWb8R7ukMsNuXccu2zmuDRSIkejwsKIr-S1M?purpose=inline)

19

Once an interesting result is selected, preserve what works and improve specific details.

Refine composition, expression, linework, colour balance, texture and print quality through targeted edits rather than continuously regenerating the entire image.

A practical rule:

**Never let the first acceptable image automatically become the final image.**

The framework should explore, compare, select and refine.

Also, don't generate ten versions by changing only the seed. That tends to explore variations within the same underlying direction. Change the art direction itself.

# **8. Make better use of your image models**

I wouldn't abandon Qwen or FLUX.2 Klein. They are useful tools, but they shouldn't be expected to solve the creative direction problem themselves.

There are some relevant developments in Draw Things worth your attention.

**Your current image stack**

Keep and benchmark

[Voyage En Territoire Chimérique, Digital Arts by Sid | ArtMajeur](https://images.openai.com/static-rsc-4/ZBVhmLeFQI3PoQxwJmQgDDkqR4AXZvhCMl7lv4jDXwIbGHmtdKZ8WeND0Nx0vFl4kIkXkTuanS7Y3mdOGUHmSGZMtk-TmEdtQEP9mF3pTYv1ZQk-AJyHbZXXTXPWlxKK_gdPkPMF8ub1dm5nsdLUKlpFwe6hv7VTVmIZJdT9MGc?purpose=inline)

**Qwen-Image-2512**

Useful for detailed natural rendering, text and composition. Its model card highlights improvements in natural detail, human realism and text rendering.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://huggingface.co\&sz=32)

Hugging Face



[Vintage Symbolic Collage Narratives Midjourney Prompt | PromptBase](https://images.openai.com/static-rsc-4/iP88B48-nCu3Xy9khLUVjIq325w3HIblYvzPeHBeU9OKi01YxXJm1HXyB_MkmdO76LHwGADLi2pJsooMbTeWZpZaG3LR6mi0qB_AqHiZIsj54vnn1QrdbePjWZVJiubKVpLSvsaLA1GwtdVVqC61aVaYeLWlCpkrEgFcuspF8uI?purpose=inline)

**FLUX.2 Klein**

Keep it as another generation route, especially useful for testing alternative visual interpretations. Maintain model-specific prompt and parameter configurations.

**Models worth evaluating next**

Newer options

[qwen-image-max 在 AI「油画印象派风格」测试表现平稳：77 分 - XSCT Bench](https://images.openai.com/static-rsc-4/6GLkQMAusETuo7rmOOKTYjJ38AXQs-D_fdSJy4ZEi04-Y5x1ma6CybCwev7S4pAYfzl5mCrOpNXANzMk2dou7Sxo8AGpdFbYlDhze9yRL_bi_v63zHbT5mPtuPvDjlyQNNwl1hkdDdSryeOOUC6oc4FAXMErFDv6pDtq_gBVEDo?purpose=inline)

**Qwen Image 2.1**

Draw Things added support for Qwen Image 2.1, including LoRAs, in September 2026. Worth benchmarking against your 2512 checkpoint.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://drawthings.ai\&sz=32)

drawthings.ai



[black-forest-labs/FLUX.2-klein-9b-kv-fp8 · Hugging Face](https://images.openai.com/static-rsc-4/ObHOiKcLpr88no-f_Ux1Gn9BXMPpnBDVkDtEpWEuiprkp6faZdGllfOGJQYCLxQ4D4lwVxu81-Eh9ehkeTLTzuvY9vReXT_B1iDtDBQ4R-goDT11cO0rjuBdoZk-NGUySqssTKEuHVDR1J5xbDDnHPOgVYgeDMCkfwZlYtTeWWQ?purpose=inline)

**FLUX.3 Klein**

Draw Things added support for importing FLUX.3 Klein in its November 24, 2026 release. I would include it in your next model evaluation.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://drawthings.ai\&sz=32)

drawthings.ai



I would run a controlled benchmark using 20 representative prompts from your product categories. Give each model the same creative brief, compare several variations, and have the artistic critic evaluate the results blindly.

Don't judge models only on detail or prompt adherence. Judge them on the visual qualities your products actually need.

## **Custom LoRAs: A particularly interesting opportunity**

You could eventually create your own visual identity using custom LoRAs.

For example:

- Your own whimsical storybook illustration LoRA.
- Your own vintage botanical illustration LoRA.
- Your own retro holiday illustration LoRA.
- Your own expressive sketch LoRA.

Draw Things added LoRA training support for FLUX.2 Klein 4B/9B and Qwen Image in its April 2026 updates.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://drawthings.ai\&sz=32)

drawthings.ai



I would approach this only after establishing your Style DNA Library.

Use a carefully curated, consistently captioned collection of artwork that you own or have permission to use. A LoRA can help reproduce an established visual language, but it cannot replace creative concept development or good composition.

# **9. Apply different artistic intelligence to different products**

This is especially important because your framework creates very different kinds of products.

You shouldn't use the same creativity rules for every category.

[Enchanted Squirrel with Nuts Coloring Page | FaveCrafts.com](https://images.openai.com/static-rsc-4/TLZc_XuLWTD8ulMpQF5Vrr9oaG83dUgRoTx8G0ig4aSemRwChf_5a9YXCeuuY1IzIh25mvdec5dloIv8LbVyJM4whvd68xJgKzZGv9eyPNNbmZdoz_KRU3c9J4t6cyQEYHYTXps4BjQ5uO5cvv5J_shOAjf7dgBBZdSGtfEfJSI?purpose=inline)

**Kids and adults colouring books**

Focus on storytelling, character personalities, visual rhythm, varied levels of detail, interesting silhouettes and intentional areas for colouring.

An illustration should be an interesting scene rather than just a collection of objects.

[Bloom Series - Drawings :: Behance](https://images.openai.com/static-rsc-4/o66Iy6aNVNsSU0g4Z0zQ6aGBn2L9RhDIscRHP5AyCAJPnQ63sttZEXb6sglgsi3oSCSVkbYWMH0quotA4wMuL4aOXFOPbmLXq7Zc7amjUSBo91jLgjiIQs5T5PnWA_i-QejtEFkC52F-bhr0m4qkzFMC6Y-1mqsGpEXxfNxb9oQ?purpose=inline)

**Sketches and drawings**

Focus on gesture, expressive strokes, confident imperfections, paper texture, selective detail and varied line weight.

Avoid making every drawing uniformly detailed and mechanically polished.

[Vintage Botanical Prints Gallery Wall Set | 6 Piece Sketch Flower Art WG112 - Etsy](https://images.openai.com/static-rsc-4/l6RPxMJysiEKODvXxcV3KD8MsDwYl6LWhL6jzoSJbse0tcM-EO1bWfYeY5-018V38K5SwBVjl2Nrl8xCJZSwQtYhk1YhZ8HOg9WP190_v-dR5xB1iF9_KxqkDR192eaiFN3E1xD10nDHu-Tt_jQO0vvNee3Iw3HqmEyxVLXDO4w?purpose=inline)

**Wall art**

Focus on composition, negative space, focal hierarchy, palette, visual balance and an identifiable artistic direction.

Think like an editorial art director rather than an illustration generator.

[Herb and Spice Apothecary Labels Digital Printable Vintage Labels for Jars Bottles Tags and Scrapbook Embellishment - Etsy](https://images.openai.com/static-rsc-4/0GZ4mtqb1OjqQRu9skVmwsg00T3U21BronPxBS-HhN_ILQmAshMUddHoayB4_wViqbGmEV_UjzLJBJ1ZdDOPkt1bJPOQcpRm-8lqd4pDf6kW-iWtBdMholChVkr9JZR4SXuDt1sJjCgC1xCJZOzu5yRKqeutoO9PUjIVDBpiDqo?purpose=inline)

**Spice and sticker labels**

Focus on typography, hierarchy, illustration, grid consistency, visual identity and readability.

A beautiful label collection needs a coherent design system, not just attractive individual illustrations.

[Printable Christmas Tag Vintage Gift Label Watercolor Holiday Download Digital Festive Santa Wrapping Sticker Reindeer Packaging Instant - Etsy](https://images.openai.com/static-rsc-4/r7sVOj9Yt-51RnaPaYESoUIUaAFskZvCTQpK3tW9xaoFOrdBLXvvDEwtxJAM129C3s9F24govm-U8j1cci5IMAvMrUEUXzMmn5WMgKS51YtAiMA9J_FttA46bXahj5VhSwqbrluXLHzE4pwQAPzKiYA68D91LfLK2N20PucWfIY?purpose=inline)

**Party decor, keepsake kits and seasonal printables**

Focus on the entire collection's visual identity, not just individual assets.

The greeting cards, gift tags, invitations, labels and decorative elements should look as though they belong to one thoughtfully art-directed collection.

# **10. My recommended new ClaudeCode skills and agents**

Rather than changing your entire existing framework, I'd add a dedicated creative subsystem.

Here is the structure I would consider:

```
creative-intelligence/
│
├── agents/
│   ├── creative-director.md
│   ├── visual-researcher.md
│   ├── artistic-critic.md
│   ├── composition-specialist.md
│   ├── style-curator.md
│   └── collection-art-director.md
│
├── skills/
│   ├── creative-concept-development/
│   ├── art-direction/
│   ├── visual-moodboard/
│   ├── artistic-style-dna/
│   ├── composition-design/
│   ├── visual-quality-review/
│   ├── artistic-refinement/
│   └── collection-consistency/
│
├── standards/
│   ├── visual-creativity.md
│   ├── artistic-quality.md
│   ├── composition-principles.md
│   ├── colour-theory.md
│   ├── artistic-mediums.md
│   └── print-artwork-quality.md
│
├── style-library/
│   ├── storybook/
│   ├── botanical/
│   ├── vintage-retro/
│   ├── folk-art/
│   ├── expressive-sketch/
│   ├── minimalist/
│   └── seasonal/
│
├── templates/
│   ├── creative-brief.yaml
│   ├── art-direction.yaml
│   ├── style-dna.yaml
│   ├── moodboard.yaml
│   └── critique-report.yaml
│
└── workflows/
    ├── discover-creative-concepts.md
    ├── create-art-direction.md
    ├── generate-creative-variations.md
    ├── review-and-refine-artwork.md
    └── art-direct-product-collection.md
```

### **Responsibilities of the most important agents**

| Agent                   | Main responsibility                                     |
| ----------------------- | ------------------------------------------------------- |
| Creative Director       | Invents interesting concepts and artistic directions    |
| Visual Researcher       | Studies reference images and visual design languages    |
| Art Director            | Makes decisions about the look and feel of artwork      |
| Style Curator           | Maintains consistent and distinctive visual identities  |
| Composition Specialist  | Improves composition, balance, scale and visual flow    |
| Artistic Critic         | Evaluates generated images and identifies weaknesses    |
| Collection Art Director | Ensures that all artwork in a collection feels cohesive |

I would make these agents work independently where possible.

For example, the Creative Director proposes concepts, the Art Director selects and defines an artistic direction, and the Artistic Critic independently reviews the output.

Don't have one agent responsible for coming up with an idea, generating the image and approving its own work.

# **11. The most important new skill:&#x20;**`/art-direct`

I would actually make this the central entry point for your new creative subsystem.

Its job would be to transform an ordinary product idea into a detailed artistic brief before any image-generation prompt is created.

For example, its input could be:

```
Product: Kids woodland animal colouring book
Theme: Woodland adventures
Audience: Children aged 5–8
Quantity: 30 illustrations
```

Its output should be something like:

```
creative_direction:

  concept:
    name: The Secret Woodland Society
    premise: >
      A hidden woodland community where small animals
      have their own homes, shops, traditions and adventures.

  emotional_intention:
    - curiosity
    - wonder
    - warmth
    - playful discovery

  visual_identity:
    medium: expressive storybook ink illustration
    linework: varied hand-drawn outlines
    shapes: organic and characterful
    proportions: slightly exaggerated
    composition: narrative and asymmetrical

  signature_elements:
    - unexpected miniature details
    - expressive animal personalities
    - imaginative environments
    - small storytelling moments

  artistic_rules:
    - distinct characters
    - intentional negative space
    - varied composition across pages
    - clear printable contours
    - substantial colouring areas

  originality_rules:
    - avoid generic woodland clipart
    - avoid repetitive compositions
    - every illustration must contain a unique visual idea
```

The result should then go to your prompt engineer, which translates it into a model-specific prompt.

The artistic brief becomes the source of truth. The prompt is just its implementation.

# **12. How I would prioritise implementation**

I wouldn't build all these components simultaneously. I would start with the additions that will have the greatest impact.

| Priority | Component                    | Expected impact |
| -------- | ---------------------------- | --------------- |
| 1        | Creative Concept Engine      | Very high       |
| 2        | Art Director Agent           | Very high       |
| 3        | Artistic Critic              | Very high       |
| 4        | Style DNA Library            | Very high       |
| 5        | Moodboard / Visual Research  | High            |
| 6        | Creative variation workflow  | High            |
| 7        | Custom LoRAs                 | Medium–high     |
| 8        | Advanced refinement pipeline | Medium–high     |

I would use a single product category, such as children's colouring books, as your pilot.

Create ten concepts, develop three different art directions for each, generate variations, and independently evaluate the results. Compare these against your existing production workflow.

This will give you evidence that the new creative layer is actually improving the artwork rather than simply making prompts more elaborate.

# **My final recommendation**

There is one bigger idea I would like you to consider.

**Don't build a framework that simply generates attractive printable products. Build a framework that develops original artistic collections.**

For example, rather than producing 30 unrelated woodland colouring pages, your system should be able to invent an entire fictional woodland world, develop its visual identity, create distinctive characters, define its illustration language, and then produce 30 illustrations that feel like pages from the same beautifully illustrated book.

Likewise, rather than creating 20 unrelated Christmas prints, it should develop a complete artistic collection with a shared visual identity, a consistent palette, complementary compositions and interesting individual concepts.

That is where I think your framework could become much more distinctive.

## **One thing I'd like to explore with you**

Since you already have a sophisticated ClaudeCode framework, I think the most productive next step would be to design the **Creative Intelligence subsystem as a reusable, production-grade module**, rather than just create another prompt-writing skill.

I would build it around four core capabilities:

1. **Creative Intelligence** – original concepts, storytelling, creative combinations and artistic inspiration.
2. **Art Direction Intelligence** – style DNA, composition, aesthetics, medium and visual identity.
3. **Visual Intelligence** – moodboards, image references, visual analysis and image critique.
4. **Artistic Refinement** – iteration, enhancement, consistency and print finishing.

This would let your existing publishing framework call the creative subsystem whenever a product requires artwork, while keeping your existing product-specific workflows intact.
