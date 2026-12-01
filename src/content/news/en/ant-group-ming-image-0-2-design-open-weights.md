---
title: "Ant Group's inclusionAI opens weights for Ming-Image-0.2-Design, a 6B image model under the MIT license"
summary: "inclusionAI, Ant Group's open-model group, released the weights of Ming-Image-0.2-Design on Hugging Face under the MIT license. The 6-billion-parameter text-to-image model targets commercial design work. Its model card claims first place among open-weight models on one image leaderboard as of 25 November 2026; TechNode reported the release on 30 November."
seoTitle: "Ming-Image-0.2-Design: 6B MIT image model"
seoDescription: "Ant Group's inclusionAI released Ming-Image-0.2-Design, a 6B text-to-image model for design work, with open weights under the MIT license."
lang: en
publishedAt: 2026-12-01T03:03:00Z
entities:
  - Ant Group
  - inclusionAI
  - Ming-Image-0.2-Design
  - Ling-3.2-flash
  - TechNode
topics:
  - Image generation
  - Open-weight
  - China
translationKey: ant-group-ming-image-0-2-design-open-weights
image: /images/news/ant-group-ming-image-0-2-design-open-weights-2026-12-01.jpg
imageAlt: "Deyron Labs graphic: Ming-Image-0.2-Design, 6B text-to-image model, MIT license, model card claims first among open-weight models on AA-Image-T2I v2.1 as of 25 November 2026, validated on one 80 GiB GPU"
sources:
  - title: "inclusionAI/Ming-Image-0.2-Design"
    url: "https://huggingface.co/inclusionAI/Ming-Image-0.2-Design"
    publisher: "Hugging Face model card, inclusionAI"
    primary: true
  - title: "Ant Group opens weights for Ming image model targeting design work"
    url: "https://technode.com/2026/11/30/ant-group-opens-weights-for-ming-image-model-targeting-design-work/"
    publisher: "TechNode, 30 November 2026"
    primary: false
---

## What happened

inclusionAI released the weights of Ming-Image-0.2-Design on Hugging Face. TechNode reported on 30 November 2026 that Ant Group opened the model, which is aimed at commercial and graphic design work such as e-commerce product images, interface mockups and spatial renders. The Hugging Face collection shows an update about six days earlier, and the leaderboard figure on the card is dated 25 November 2026.

## Key details

- **Model:** a 6-billion-parameter diffusion transformer for text-to-image generation, released under the MIT license (stated on the model card).
- **Claimed improvements:** the card says the release upgrades the earlier Ming-Image-0.2-Design and improves composition, lighting and text rendering. These are the developers' claims.
- **Leaderboard claim:** the card states "#1 among open-weight models overall" on AA-Image-T2I v2.1 as of 25 November 2026. We did not check the leaderboard.
- **Running it:** default settings are 2048 x 2048 output, 12 sampling steps and CFG 1.0 in BF16; the card says it was validated on one CUDA GPU with 80 GiB of memory.
- **Related model:** TechNode says it works with Ant's Ling-3.2-flash for building web pages.
- **Our reading:** we read the Hugging Face card and TechNode's report; we did not find a separate announcement page or technical report.

## Why it matters

A permissively licensed design-focused image model is usable commercially without a separate agreement, but the 80 GiB GPU requirement puts local use out of reach for most consumer hardware. The leaderboard ranking and quality claims come from the developers and should be tested on your own prompts.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. The model card was read on huggingface.co on 1 December 2026. Figures on the card are reported by the developer. The translation and summary of Chinese-company context are ours.
