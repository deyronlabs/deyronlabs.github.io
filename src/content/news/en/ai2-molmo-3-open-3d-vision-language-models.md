---
title: "Ai2 releases Molmo 3, open 4B and 8B vision-language models with 3D understanding, plus data and training code"
summary: "On 3 December 2026 the Allen Institute for AI (Ai2) released Molmo 3 in 4B and 8B sizes, which it says add 3D understanding and grounding to an open vision-language model. Ai2 is releasing the models, the training data and the training code, and reports its own benchmark scores against GPT-6 Astra, Gemini 4 Argon and SAM 3."
seoTitle: "Ai2 Molmo 3: open 4B and 8B 3D vision models"
seoDescription: "Ai2 released Molmo 3 (4B, 8B) on 3 Dec 2026 with open data and training code; it reports Depth-Eval 83.0 vs 62.0 for Gemini 4 Argon."
lang: en
publishedAt: 2026-12-03T23:11:00Z
entities:
  - Ai2
  - Molmo 3
  - Hugging Face
topics:
  - Models
  - Open-weight
  - Research
translationKey: ai2-molmo-3-open-3d-vision-language-models
image: /images/news/ai2-molmo-3-open-3d-vision-language-models-2026-12-04.jpg
imageAlt: "Deyron Labs graphic: Ai2 releases Molmo 3, 4B and 8B open vision-language models with 3D understanding, on 3 December 2026; Depth-Eval 83.0 reported by Ai2; data and training code released"
sources:
  - title: "Molmo 3: Bringing 3D understanding and grounding to an open vision-language model"
    url: "https://huggingface.co/blog/allenai/molmo3"
    publisher: "Ai2 on the Hugging Face blog, 3 December 2026"
    primary: true
---

## What happened

On 3 December 2026 Ai2 published "Molmo 3: Bringing 3D understanding and grounding to an open vision-language model" on the Hugging Face blog. Ai2 says it is releasing Molmo 3 4B and 8B "along with the data used to train them, and the training code".

## Key details

- **Sizes and openness (Ai2):** two models, 4B and 8B parameters, with open weights, training data and training code. The blog post does not state a license; check the Hugging Face collection or code repository.
- **Scores reported by Ai2 (Molmo 3 8B unless noted; not independently verified):** Depth-Eval 83.0 versus 62.0 for Gemini 4 Argon; Distance-Eval 76.0% (4B: 77.3%) versus 58.3% for Gemini 4 Argon and 55.2% for GPT-6 Astra; 3D MVP-Eval 66.6 versus 12.3 for GPT-6 Astra.
- **Pointing and segmentation (Ai2):** PixMoPoints-Eval2 pointing 86.8 F1, versus 83.4 for GPT-6 Astra and 89.0 for Gemini 4 Argon; segmentation 68.7 mIoU versus 69.5 for Gemini 4 Argon and 53.5 for SAM 3. On SACo/Gold, Molmo 3 scores 84.0 mIoU while SAM 3 scores 92.2.
- **Spatial reasoning and robotics (Ai2, 4B):** a 64.5 average across seven spatial-reasoning benchmarks versus 55.1 for Qwen3.8-27B; 98.2% on LIBERO and 86.2% on LIBERO-Plus as a robot-manipulation backbone, which Ai2 describes as comparable to similarly sized Qwen models.
- **Caveat:** all figures come from Ai2's own post. The comparison models and test conditions were chosen by Ai2.

## Why it matters

Fully open vision-language models that include their data and training code let outside researchers check and reproduce results, which closed models do not allow. The scores suggest strong spatial and depth skills for small models, and Ai2's own numbers show it trailing SAM 3 on one segmentation test. Independent evaluations are needed before treating these comparisons as settled.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. We read Ai2's post on 4 December 2026 and did not run the models; benchmark figures are Ai2's.
