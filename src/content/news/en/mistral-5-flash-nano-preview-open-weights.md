---
title: "Mistral releases Mistral 5 Flash and Nano previews as open weights with 1M-token context"
summary: "Mistral published two open-weight preview models on 17 December 2026: Mistral 5 Flash (422.1B parameters, 24.1B active) and Mistral 5 Nano (95.2B, 6.7B active). Both take text and images and have a 1M-token context window. Benchmark scores are the ones Mistral shows on its model cards."
seoTitle: "Mistral 5 Flash and Nano open weights"
seoDescription: "Mistral released Mistral 5 Flash and Nano previews on 17 December 2026: open weights, 1M-token context, with limits for large companies."
lang: en
publishedAt: 2026-12-17T17:55:00Z
entities:
  - Mistral AI
  - Mistral 5 Flash
  - Mistral 5 Nano
topics:
  - Models
  - Open weights
  - Mistral
translationKey: mistral-5-flash-nano-preview-open-weights
image: /images/news/mistral-5-flash-nano-preview-open-weights-2026-12-17.jpg
imageAlt: "Deyron Labs graphic: Mistral 5 Flash (422.1B total, 24.1B active) and Mistral 5 Nano (95.2B total, 6.7B active) open-weight previews, 1M-token context"
sources:
  - title: "Mistral 5 Flash Preview model card (NemoChonk-Flash-422B-A24B-Preview)"
    url: "https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview"
    publisher: "Mistral AI on Hugging Face"
    primary: true
  - title: "Mistral 5 Nano Preview model card (NemoChonk-Nano-95B-A7B-Preview)"
    url: "https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview"
    publisher: "Mistral AI on Hugging Face"
    primary: true
---

## What happened

On 17 December 2026, Mistral AI published the first **Mistral 5** models on Hugging Face: **Mistral 5 Flash Preview** and **Mistral 5 Nano Preview**, from a family it calls NemoChonk. Both are mixture-of-experts models released as open weights, both accept text and images and write text, and both list a context window of 1 million tokens.

## Key details

- **Size:** Flash has 422.1 billion total parameters with 24.1 billion active. Nano has 95.2 billion total with 6.7 billion active.
- **Reasoning effort:** both offer low, high (the default) and max, set per request.
- **Hardware:** Mistral lists 8x H100, 4x H200, 2x B200 or 2x B300 for Flash. Nano is listed for a single H100 or H200.
- **Flash scores (Mistral's card):** 40.4 on the Artificial Analysis Intelligence Index v5.0.2, next to 40.6 for DeepSeek V4.1 Flash. On the Coding Agent Index v2.1 it shows 43.1, behind DeepSeek's 49.0. On the Cyber Index v1, marked preliminary, it shows 65.0 against 56.8.
- **Nano scores (Mistral's card):** 35.7 on the Intelligence Index, against 24.7 for Qwen4 35B A3B. Its Coding Agent Index score of 31.1 is below GLM-5.3-Flash at 36.8.
- **License:** the Mistral 5 Ecosystem Open-Weight License, described as a modified MIT license. Commercial use is allowed, but companies with more than $1 billion in annual revenue, and businesses selling the models as a service, need a separate agreement with Mistral.
- **Availability:** Mistral recommends running the models with its own fork of vLLM. When we checked, the Flash card said no inference provider had deployed it, and we found no Mistral announcement page or API prices.

## Why it matters

Teams that want to run a model on their own hardware get two new options from a European lab, and Nano is listed as fitting on a single data-center GPU. These are previews, so results and terms may change before a final release. Read the license before building on them: it is not plain MIT, and the limits apply to large companies and to anyone reselling the model as a hosted service. The comparisons above come from Mistral's own cards, and we have not tested the models.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic competes with Mistral.
