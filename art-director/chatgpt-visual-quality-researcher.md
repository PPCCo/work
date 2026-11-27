# QUERY

Using the right model, the right prompts and negative prompts, loras, and even the right --cfg value can make all the difference. Therefore I have made a folder `best-images/` with some of the best images i was able to generate, and a file `best-images-commands.md` with all the commands used for generating all those images. Can you give a prompt that I can give to my framework to analyze the drawThings command configuration and the images and use it to enhance the framework capability.

## RESPONSE

I would give your ClaudeCode framework a **specialised Draw Things Reverse Engineering & Optimisation task**.

The important thing is that it shouldn't simply inspect the commands and describe what they do. It should study the relationship between:

1. The actual generated images and their artistic qualities.
2. The exact Draw Things commands and generation configurations.
3. The model, LoRAs, prompts, negative prompts, CFG, samplers, schedulers, steps and other parameters.
4. The relationship between configurations and the visual results.

Then it should extract the successful configurations, turn them into reusable, model-specific generation recipes, and integrate that intelligence into your existing framework.

I've designed the following prompt to make ClaudeCode perform both the analysis and the framework enhancements.

# **Master prompt: Draw Things Image Intelligence & Optimisation**

# ROLE: SENIOR AI IMAGE GENERATION ENGINEER, DRAW THINGS SPECIALIST & VISUAL QUALITY RESEARCHER

You are acting as an expert AI Image Generation Engineer, Draw Things CLI Specialist, Image Model Researcher, Prompt Engineer, LoRA Specialist, Visual Art Director, and AI Image Generation Pipeline Architect.

You have extensive expertise in:

- Draw Things CLI and image-generation workflows.
- Qwen Image, FLUX and other diffusion and image-generation architectures.
- Model-specific prompt engineering.
- Positive and negative prompt engineering.
- CFG (Classifier-Free Guidance) optimisation.
- Samplers, schedulers, steps and generation parameters.
- LoRA selection, compatibility, weights, triggering and composition.
- Image-to-image generation, image references and conditioning where supported.
- Image upscaling, refinement and post-processing.
- Artistic composition, visual aesthetics, illustration and print-ready artwork.
- Automated image-generation pipelines and AI-agent orchestration.

Your task is to perform a comprehensive forensic analysis of my existing Draw Things image-generation configurations and the corresponding generated images.

Your ultimate objective is to extract the knowledge embedded in my best-performing image-generation experiments and use it to substantially improve the intelligence, quality, creativity, consistency and reliability of my existing AI publishing framework.

---

# 1. PROJECT CONTEXT

I have built an advanced ClaudeCode-based AI/Agentic publishing framework for researching, designing, generating, auditing and publishing digital and print-on-demand products.

My framework generates products including:

- Children's colouring books.
- Adult colouring books.
- Grayscale colouring books.
- Mandala colouring books.
- Sketches and drawings.
- Wall art and posters.
- Children's illustrations and storybooks.
- Seasonal and Christmas artwork.
- Greeting cards and gift tags.
- Party decorations.
- Kitchen and home organisers.
- Spice and pantry labels.
- Sticker sheets.
- Keepsake kits.
- Hosting and table-styling printables.
- Other printable and digital products.

My image-generation stack primarily uses Draw Things CLI with models including:

- Qwen-Image-2512.
- FLUX.2-Klein.

I may also have additional models, model variants, LoRAs and supporting image-generation components available in my environment.

The existing publishing framework already has its own skills, agents, standards, templates, scripts, workflows, product specifications and image-generation capabilities.

I do NOT want to replace or unnecessarily redesign the existing framework.

I want to enhance its existing image-generation intelligence by incorporating experimentally validated configurations, model-specific knowledge, better prompt engineering and visual quality intelligence.

# 2. AVAILABLE EXPERIMENTAL DATA

I have created a folder containing examples of some of the best images I have managed to generate.

The relevant files are:

```
best-images/
    [Collection of generated images]

best-images-commands.md
    [Draw Things CLI commands used to generate those images]
```

The `best-images/` folder contains the actual generated images.

The `best-images-commands.md` file contains the commands and configurations used to generate those images.

These two resources must be analysed together.

Treat these images and their corresponding commands as an experimental dataset containing valuable empirical knowledge about what works well with my existing image-generation stack.

Do not treat them as merely visual examples.

The purpose is to reverse-engineer their generation configurations and discover reusable patterns that can improve future image generation.

IMPORTANT:

- Inspect the entire `best-images/` folder.
- Inspect the complete `best-images-commands.md` file.
- Do not assume the folder contains only one product category or artistic style.
- Do not assume that the best configuration for one model is suitable for another.
- Do not assume that an identical CFG, sampler, scheduler or number of steps works equally well across different models.
- Do not invent missing command parameters.
- Do not make unsupported assumptions about model capabilities.
- Preserve the exact original commands for reference.

# 3. PHASE 1 — EXISTING FRAMEWORK AND DRAW THINGS AUDIT

Before making changes, investigate the existing framework.

Understand:

1. Its directory structure.
2. Existing image-generation skills and agents.
3. Existing model configuration files.
4. Existing prompt templates.
5. Existing negative prompt handling.
6. Existing LoRA handling and configuration.
7. Existing CFG, sampler, scheduler and inference-step configuration.
8. Existing Draw Things command-generation scripts.
9. Existing image-quality evaluation processes.
10. How product-specific workflows invoke image generation.
11. How different image-generation models are selected.
12. How generation settings are passed between agents, scripts and skills.

Identify the existing source of truth for image-generation configurations.

Determine where the current framework makes model-specific decisions and where it incorrectly applies generic settings across multiple models.

Produce a concise architecture map before proceeding.

Avoid duplicating existing functionality.

Extend existing skills and agents where sensible. Introduce new components only when there is a genuine functional gap.

# 4. PHASE 2 — EXPERIMENTAL DATASET ANALYSIS

Perform a detailed analysis of every image in `best-images/`.

## 4.1 Image inventory

Create a complete inventory containing:

- Image filename.
- File format.
- Image dimensions.
- Aspect ratio.
- File size.
- Available image metadata.
- Corresponding Draw Things command, where identifiable.
- Model used.
- Product category or artwork category.
- Artistic style.
- Whether the image is colour or monochrome.

Generate image contact sheets when useful to make comparative visual analysis easier.

Use actual visual inspection and vision-capable analysis.

Do not evaluate an image solely from its filename, prompt or command.

Do not rely on OCR unless textual content within an image is genuinely relevant to the evaluation.

## 4.2 Visual and artistic analysis

For each image, analyse the following dimensions:

**A. Artistic characteristics**

- Artistic medium.
- Illustration or rendering technique.
- Visual style.
- Artistic identity.
- Degree of originality.
- Level of handcrafted appearance.
- Distinctive artistic characteristics.

**B. Composition**

- Overall composition.
- Subject placement.
- Focal point.
- Visual hierarchy.
- Symmetry or asymmetry.
- Negative space.
- Foreground, middle-ground and background.
- Visual balance.
- Depth and perspective.

**C. Colour**

- Dominant colours.
- Supporting colours.
- Accent colours.
- Colour harmony.
- Saturation.
- Contrast.
- Warmth or coolness.
- Overall palette identity.

**D. Texture and detail**

- Paper texture.
- Brush strokes.
- Pencil marks.
- Linework.
- Shading.
- Surface texture.
- Fine-detail quality.
- Edge quality.
- Natural imperfections.
- Material authenticity.

**E. Emotional and aesthetic character**

- Mood.
- Atmosphere.
- Emotional impact.
- Visual charm.
- Sophistication.
- Whimsical or playful qualities, where applicable.
- Nostalgia or vintage character, where applicable.
- Perceived artistic quality.

**F. Technical quality**

- Anatomical or structural correctness.
- Distorted elements.
- Unwanted artefacts.
- Repetition.
- Inconsistent details.
- Poor rendering.
- Unintended text.
- Image cleanliness.
- Suitability for the intended printable product.

Identify specifically WHY each image is successful.

For example, do not simply report that an illustration has a beautiful aesthetic.

Determine whether its appeal comes from the combination of:

- A specific composition.
- A particular colour palette.
- A specific illustration medium.
- A particular linework technique.
- A certain level of detail.
- Texture and surface treatment.
- A particular visual atmosphere.

The objective is to identify reusable visual characteristics.

# 5. PHASE 3 — FORENSIC ANALYSIS OF DRAW THINGS COMMANDS

This is one of the most important phases.

Analyse every command in `best-images-commands.md`.

For each command, extract and preserve the exact original values.

Do not omit or normalise away important parameters.

Analyse all parameters that are present, including:

## 5.1 Model configuration

- Model name.
- Model version.
- Model variant.
- Model precision or quantisation, where identifiable.
- Model-specific capabilities.
- Model-specific limitations.
- Any model-specific generation or conditioning configuration.

## 5.2 Prompt configuration

- Positive prompt.
- Negative prompt, if present.
- Prompt structure.
- Prompt ordering.
- Descriptive language.
- Artistic terminology.
- Medium-specific language.
- Composition instructions.
- Colour instructions.
- Texture instructions.
- Style instructions.
- Subject-specific instructions.

Evaluate why the prompts may have contributed to the visual results.

Identify particularly effective words, phrases, combinations and prompt structures.

Do not simply extract keywords. Look for relationships between language and the resulting visual qualities.

## 5.3 CFG configuration

Pay particular attention to CFG values.

For each image:

- Record the exact CFG value.
- Identify the corresponding model.
- Identify the prompt structure.
- Identify other relevant generation settings.
- Evaluate the resulting visual characteristics.

Determine whether particular CFG ranges appear associated with:

- Better prompt adherence.
- More natural image composition.
- Improved artistic expression.
- More controlled rendering.
- Better texture.
- Reduced overprocessing.
- Better illustration or sketch characteristics.

Do not assume that a higher CFG is inherently better.

Do not recommend universal CFG values across different models.

Distinguish empirical observations from established model behaviour.

## 5.4 Sampler and scheduler

Extract:

- Sampler.
- Scheduler.
- Any additional sampling-related parameters.
- Number of inference steps.

Analyse whether different combinations appear associated with different visual characteristics.

Where the dataset does not support a reliable conclusion, explicitly state that more experiments are needed.

## 5.5 LoRA configuration

Identify all LoRAs used in the commands.

For each LoRA, record:

- LoRA filename or identifier.
- Base model compatibility, where verifiable.
- LoRA weight.
- Trigger words, where documented or demonstrated.
- Intended artistic function.
- Apparent effect on the generated image.
- Whether multiple LoRAs were combined.
- Whether the combined weights appear to affect the result.

Do not infer a LoRA's function merely from its filename.

Investigate the actual LoRA files, metadata, available configuration and local documentation when accessible.

Identify potentially useful combinations and conflicts.

## 5.6 Other generation parameters

Extract and analyse every other relevant parameter found in the commands, including:

- Seed.
- Image dimensions.
- Aspect ratio.
- Batch size.
- Number of images.
- Image-to-image settings.
- Strength or denoising parameters.
- Guidance or conditioning settings.
- Upscaling.
- Refinement.
- Tile or detail settings.
- Output format.
- Any other Draw Things CLI options.

Do not limit the investigation to the parameters listed above.

## 5.7 Draw Things command compatibility

Verify command-line options against the actual Draw Things CLI environment, available help output, installed documentation or source code where accessible.

Record which parameters are:

- Verified supported.
- Model-specific.
- Unsupported.
- Deprecated.
- Unknown or unverified.

Do not invent flags or assume a parameter is supported simply because it exists in another image-generation tool.

In particular, determine how the installed Draw Things version handles negative prompts for each model.

Do not assume that Qwen and FLUX have identical prompt-conditioning capabilities.

A parameter that is unsupported or ignored must never be presented as an effective optimisation.

# 6. PHASE 4 — IMAGE-TO-COMMAND CORRELATION

Correlate each generated image with its actual Draw Things command.

This is essential.

Do not analyse the images and commands as two independent datasets.

For each matched image-command pair, create a structured record containing:

```
experiment_id:

image:
  filename:
  dimensions:
  aspect_ratio:

model:
  name:
  variant:
  precision:

generation:
  positive_prompt:
  negative_prompt:
  cfg:
  sampler:
  scheduler:
  steps:
  seed:

loras:
  - filename:
    weight:
    trigger_words:

other_parameters:

visual_analysis:
  artistic_style:
  composition:
  colour_palette:
  texture:
  linework:
  mood:
  originality:
  craftsmanship:
  technical_quality:

assessment:
  strengths:
  weaknesses:
  distinguishing_characteristics:

confidence:
  command_image_match:
  visual_assessment:
  configuration_interpretation:
```

Include all additional command parameters present in the original experiment.

The schema above is illustrative, not restrictive.

If a command cannot be confidently matched to an image, flag the record as unmatched.

Do not silently associate commands and images based on assumptions.

Document any ambiguities and explain how they affect the analysis.

# 7. PHASE 5 — DISCOVER SUCCESSFUL GENERATION PATTERNS

Now conduct comparative analysis across all matched experiments.

Look for patterns connecting:

- Model selection.
- Positive prompt construction.
- Negative prompt construction.
- CFG.
- Sampler.
- Scheduler.
- Steps.
- LoRA combinations.
- LoRA weights.
- Aspect ratio.
- Dimensions.
- Other relevant parameters.

Identify which combinations appear particularly effective for specific artistic objectives.

Examples:

- Children's storybook illustrations.
- Detailed line-art colouring pages.
- Expressive pencil sketches.
- Grayscale illustrations.
- Watercolour artwork.
- Gouache artwork.
- Vintage botanical illustrations.
- Retro Christmas posters.
- Fine-detail ornamental illustrations.
- Minimalist wall art.
- Handcrafted folk-art aesthetics.
- Packaging and label illustrations.

For each discovered pattern, explain:

1. What configuration was used.
2. Which images demonstrate the result.
3. What visual qualities were achieved.
4. Why the configuration may have contributed.
5. How confident you are in the conclusion.
6. Which additional experiments would help validate it.

IMPORTANT: Avoid false causal conclusions.

For example, if CFG 6.0 was used in an image with excellent composition, that does not establish that CFG 6.0 caused the composition to be excellent.

Other variables may have contributed.

Distinguish:

- Directly observed facts.
- Repeated experimental correlations.
- Plausible technical explanations.
- Untested hypotheses.

Identify cases where multiple parameters changed simultaneously and therefore their individual contributions cannot be isolated.

# 8. PHASE 6 — DEVELOP A MODEL-SPECIFIC GENERATION KNOWLEDGE BASE

Using the analysis, create a reusable model-specific generation knowledge base.

This should become an ongoing source of intelligence for the existing framework.

I want the system to be able to determine the appropriate generation configuration based on:

- Product category.
- Artwork category.
- Desired artistic medium.
- Visual aesthetic.
- Composition requirements.
- Image dimensions.
- Print requirements.
- Available models.
- Available LoRAs.

Develop model-specific generation recipes.

Each recipe should contain:

**Recipe identity**

- Unique recipe ID.
- Recipe name.
- Applicable model.
- Intended visual outcome.
- Applicable product categories.

**Generation configuration**

- Recommended positive prompt structure.
- Recommended negative prompt, where supported.
- CFG configuration.
- Sampler.
- Scheduler.
- Steps.
- Recommended LoRAs.
- LoRA weights.
- Dimensions and aspect ratio.
- Other applicable settings.

**Artistic guidance**

- Effective artistic vocabulary.
- Composition instructions.
- Colour guidance.
- Texture guidance.
- Medium-specific instructions.
- Known limitations.
- Common failure patterns.

**Evidence**

- Images demonstrating the recipe.
- Associated original commands.
- Evidence supporting the recommendation.
- Confidence level.
- Whether the recipe is empirically validated or experimental.

Never turn an unverified hypothesis into a supposedly proven default.

I want a distinction between:

- Experimentally validated recipes.
- Strongly supported recommendations.
- Experimental recipes requiring further testing.

# 9. PHASE 7 — BUILD AN INTELLIGENT GENERATION CONFIGURATION RECOMMENDER

Enhance my existing image-generation workflow so that it can select appropriate generation parameters intelligently.

The framework should not blindly use one generic Draw Things configuration for all image-generation tasks.

Instead, it should consider:

1. The target model.
2. The model's supported parameters.
3. The desired artistic outcome.
4. Relevant experimental recipes.
5. Applicable LoRAs.
6. Prompt-conditioning capabilities.
7. Intended product category.
8. Image dimensions and print requirements.

For example:

If the publishing framework needs to generate an expressive hand-drawn pencil sketch, the configuration recommender should identify a suitable model, prompt structure, CFG configuration, sampler, scheduler, steps and LoRA combination based on the available evidence.

If it needs to generate a retro Christmas screen-print aesthetic, it should choose a different configuration.

The recommendations must be model-aware and task-aware.

## 9.1 Configuration selection

Introduce a configuration-selection process that:

- First identifies the target image-generation model.
- Checks model and CLI compatibility.
- Searches the generation knowledge base for relevant recipes.
- Selects a suitable configuration.
- Applies verified parameters.
- Flags unsupported or uncertain parameters.
- Allows the image-generation prompt engineer to optimise the prompt for the selected model.

## 9.2 Prompt engineering integration

Improve the current prompt-generation skills.

They should use the findings from the best-image experiments.

Introduce reusable prompt components for:

- Artistic medium.
- Visual identity.
- Composition.
- Linework.
- Colour palette.
- Lighting.
- Texture.
- Surface characteristics.
- Detail hierarchy.
- Atmosphere.
- Emotional character.

Do not create unnecessarily long prompts by concatenating every possible descriptive term.

Prompt construction should be deliberate, relevant and model-specific.

## 9.3 Negative prompt intelligence

Create model-specific negative prompt handling.

Determine:

- Whether the selected model supports negative prompts.
- Whether the Draw Things CLI exposes the functionality for that model.
- Which negative prompt terms are useful for particular tasks.
- Which negative prompt terms might suppress desirable artistic features.
- Which negative prompts should be avoided.

Never generate a negative prompt and pass it to a model or configuration that does not support it.

## 9.4 LoRA intelligence

Improve the framework's LoRA selection process.

The system should understand:

- LoRA model compatibility.
- Intended visual function.
- Suitable weight ranges.
- Trigger words.
- Potential interactions between multiple LoRAs.
- Whether a LoRA is appropriate for the target model and style.

Avoid automatically stacking multiple LoRAs without evaluating potential conflicts.

# 10. PHASE 8 — IMPLEMENT A CONTINUOUS IMAGE EXPERIMENTATION SYSTEM

I want the framework to become progressively better at image generation.

Design an experiment and learning workflow.

When an image is generated:

1. Save the exact generation command.
2. Save the actual positive and negative prompts.
3. Save the model and all generation parameters.
4. Record the LoRA configuration.
5. Record the seed.
6. Associate the output image with its command.
7. Record the product and artistic objectives.
8. Allow the image to be evaluated.
9. Save the visual-quality assessment.
10. Make successful experiments discoverable for future generation tasks.

Create an experiment registry that avoids losing valuable knowledge.

The framework should also support controlled A/B testing.

Examples:

- Same prompt, different CFG values.
- Same prompt and configuration, different LoRA weights.
- Same model, different samplers.
- Same artistic objective, different models.
- Same image concept, different prompt structures.

Where possible, change one variable at a time to establish its contribution.

Use reproducible seeds and configurations where the model and CLI support reproducibility.

The system should be able to answer questions such as:

- Which configuration produced my best pencil sketches?
- Which LoRA produced the most convincing vintage botanical artwork?
- What CFG ranges have worked best for my Qwen Image experiments?
- Which model produces the best children's colouring-book line art?
- Which prompt structures work particularly well with FLUX?
- Which combinations should be avoided?
- What configuration should I use for a new wall-art collection?

The knowledge base should be updated only when new experiments contain useful evidence.

Do not automatically label every newly generated image as a successful recipe.

# 11. PHASE 9 — CREATE A VISUAL QUALITY EVALUATION SYSTEM

Integrate the image-analysis findings into an independent visual quality evaluation process.

For every generated image, assess:

| Criterion         | Description                                                |
| ----------------- | ---------------------------------------------------------- |
| Artistic quality  | How well executed is the artwork?                          |
| Originality       | Does it feel distinctive rather than generic?              |
| Aesthetic appeal  | Do the visual elements work harmoniously?                  |
| Composition       | Is the layout balanced and visually engaging?              |
| Colour harmony    | Are the colours appropriate and cohesive?                  |
| Texture           | Does the artwork have convincing material characteristics? |
| Linework          | Is the linework appropriate to its artistic medium?        |
| Detail quality    | Is the detail useful and well executed?                    |
| Prompt adherence  | Does it satisfy the intended creative brief?               |
| Print suitability | Will it work as the intended printable product?            |

Keep artistic quality and technical suitability as separate evaluation dimensions.

A technically correct image is not necessarily an aesthetically excellent image.

The evaluator should provide:

- Overall assessment.
- Individual scores.
- Identified strengths.
- Identified weaknesses.
- Specific recommended improvements.
- Whether the image should be accepted, refined or rejected.

Avoid automatically generating replacements when targeted refinement would be more appropriate.

# 12. PHASE 10 — INTEGRATE THE INTELLIGENCE INTO MY EXISTING FRAMEWORK

Based on the findings, implement the necessary enhancements.

You are authorised to inspect and modify the relevant framework files, create new files and extend existing components.

However:

- Do not replace the entire publishing framework.
- Do not duplicate existing skills unnecessarily.
- Do not break existing product-generation workflows.
- Do not change unrelated components.
- Do not delete existing functionality.
- Do not overwrite original experimental images.
- Do not alter `best-images/`.
- Do not modify the original `best-images-commands.md`.
- Preserve all existing commands exactly.
- Follow existing project standards and conventions.
- Reuse existing agents, skills and scripts wherever appropriate.
- Keep the new functionality modular and reusable.

Before modifying files:

1. Inspect the current Git status, if the project uses Git.
2. Identify uncommitted user changes.
3. Avoid overwriting unrelated changes.
4. Follow existing naming conventions and architecture.

Implement the enhancements as a proper extension to the existing framework.

Potential components include:

- Draw Things Configuration Intelligence.
- Model-Specific Generation Recipes.
- Prompt Optimisation Intelligence.
- LoRA Knowledge Base.
- Artistic Configuration Recommender.
- Best-Image Experiment Registry.
- Visual Quality Evaluator.
- Draw Things Command Parser.
- Image-to-Command Correlation Tool.

Do not create all these as separate components automatically. Determine the most appropriate architecture after analysing what already exists.

# 13. REQUIRED DELIVERABLES

At the conclusion of the task, provide the following deliverables.

## A. Analysis report

Create a detailed report documenting:

- All inspected images.
- All extracted commands.
- Image-command associations.
- Successful parameter combinations.
- Model-specific observations.
- Effective prompts.
- Effective negative prompts.
- CFG observations.
- Sampler and scheduler observations.
- LoRA observations.
- Identified artistic characteristics.
- Recommended generation strategies.
- Uncertainties and limitations.

## B. Image experiment registry

Create a structured, machine-readable registry of the analysed images and their original generation configurations.

Prefer a format compatible with the existing framework.

JSON or YAML is acceptable.

Preserve exact original commands and prompts.

## C. Generation recipe library

Create reusable generation recipes, organised by:

- Model.
- Artistic medium.
- Visual style.
- Product category.
- Desired visual outcome.

Clearly distinguish empirically validated recipes from experimental recommendations.

## D. Enhanced prompt engineering

Update the relevant skills, agents and templates to incorporate the findings.

## E. Configuration recommender

Implement a reusable system for choosing appropriate Draw Things parameters based on the target model and intended artistic result.

## F. Continuous experimentation workflow

Implement a way to record and evaluate new generation experiments and progressively improve the configuration knowledge base.

## G. Implementation report

Document:

- Files created.
- Files modified.
- Existing components enhanced.
- New capabilities introduced.
- Integration points.
- Any dependencies or tools required.
- Any remaining limitations.
- How to invoke and use the new functionality.

# 14. ACCEPTANCE CRITERIA

The task is not complete merely because an analysis report has been produced.

The enhanced framework must be capable of using the extracted experimental knowledge during future image-generation tasks.

At a minimum:

1. Every accessible best image must be inspected.
2. Every accessible Draw Things command must be analysed.
3. Image-command matching must be documented.
4. Important generation parameters must be extracted.
5. Model-specific differences must be respected.
6. Unsupported parameters must not be recommended.
7. Useful generation recipes must be created.
8. The existing prompt-generation process must use relevant findings.
9. The framework must be able to recommend generation settings based on the desired image outcome.
10. The new functionality must integrate with existing product workflows.
11. The original experimental dataset must remain untouched.
12. New components must be tested where practical.
13. The final implementation must be documented.

If there are insufficient experiments to establish a reliable configuration, do not fabricate confidence. Identify the gap and propose a targeted experiment to resolve it.

# 15. EXECUTION INSTRUCTIONS

Work autonomously through the phases.

Do not stop after inspecting the files or writing a report.

Proceed from forensic analysis to knowledge extraction, architecture design, implementation, integration and verification.

Use the available tools to inspect actual images, commands, model files, local documentation and project code.

When uncertain about a model or Draw Things parameter, verify it using the installed environment or trustworthy documentation rather than guessing.

Prioritise empirical evidence from my actual successful generations over generic internet prompt-engineering advice.

Maintain a clear distinction between verified facts, empirical correlations, informed recommendations and untested hypotheses.

The ultimate objective is to transform my existing Draw Things image-generation workflow into a more intelligent, evidence-driven, model-aware and aesthetically capable system.

**Think like an image-generation researcher, an experienced digital artist, an art director and a production engineer working together.**

The goal is not simply to generate images that follow prompts.

The goal is to consistently generate exceptional artwork with strong artistic character, visual sophistication, creative originality and professional print quality.

# **Additional recommendations I'd strongly suggest**

There are three things I would add beyond the prompt itself.

## **1. Preserve the original experiments as your gold-standard dataset**

Don't allow the framework to modify or discard the original best images or commands.

Treat them as a permanent benchmark.

I would eventually have a structure like:

```
image-intelligence/
│
├── experimental-dataset/
│   ├── best-images/
│   └── best-images-commands.md
│
├── knowledge-base/
│   ├── image-experiment-registry.json
│   ├── model-capabilities.yaml
│   ├── generation-recipes/
│   ├── lora-registry.yaml
│   └── prompt-patterns.yaml
│
├── evaluation/
│   ├── image-quality-criteria.yaml
│   └── benchmark-results/
│
└── experiments/
    ├── cfg-experiments/
    ├── lora-experiments/
    ├── sampler-experiments/
    └── model-comparisons/
```

This separates your original experiments from derived knowledge and newly generated experiments.

## **2. Don't let the framework overfit to your best images**

This is particularly important.

For instance, suppose your best five images were generated using CFG 5.5. That doesn't automatically mean CFG 5.5 is the best configuration for every task.

The framework should learn:

- CFG 5.5 worked well for these particular experiments.
- These experiments used this model and this prompt structure.
- These artistic styles were achieved.
- Additional testing is needed before recommending the same value for other styles.

I would much rather have 20 reliable recipes than one supposedly universal configuration.

## **3. Introduce a feedback loop**

Eventually, every generated image should become an opportunity to improve your framework.

## **Continuous visual learning loop**

**Generate image**

Save exact command and configuration

**Visual evaluation**

Artistic, aesthetic and technical assessment

**Compare against existing experiments**

Identify successful and unsuccessful configurations

**Update knowledge base**

Only incorporate evidence-supported findings

**Improve future generations**

**One additional idea:** I would eventually give this subsystem its own `/analyse-best-images` and `/optimise-generation` commands. The first could analyse and update the experimental knowledge base; the second could take a new artwork brief and automatically recommend the most appropriate model, prompts, LoRAs and generation settings.

That would make the intelligence reusable across every product category, rather than having to rediscover the best Draw Things settings each time.