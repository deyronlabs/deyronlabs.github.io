---
title: "ModelBest and OpenBMB release MiniCPM-o 5.5, an Apache-2.0 full-duplex omni-modal model with open weights"
summary: "OpenBMB, the open-source group behind ModelBest, has published MiniCPM-o 5.5 on Hugging Face under Apache-2.0. The card describes a 35B-A3B mixture-of-experts model that takes live video, audio and text and speaks back while it listens. The lab reports scores of 76.6, 86.4 and 60.0 on three benchmarks; no independent evaluation is listed."
seoTitle: "MiniCPM-o 5.5: open full-duplex omni model"
seoDescription: "OpenBMB published MiniCPM-o 5.5 weights under Apache-2.0 on Hugging Face; the lab reports 76.6 on Omni-StreamingEval, unverified independently."
lang: en
publishedAt: 2027-01-01T14:46:00Z
entities:
  - ModelBest
  - OpenBMB
  - MiniCPM-o 5.5
  - Hugging Face
  - GPT-Live-1
  - Gemini 4 Live
  - Doubao-Seed-Realtime-1.0
topics:
  - Models
  - Open weights
  - China
translationKey: minicpm-o-5-5-modelbest
image: /images/news/minicpm-o-5-5-modelbest-2026-12-31.jpg
imageAlt: "Deyron Labs graphic: MiniCPM-o 5.5 from ModelBest and OpenBMB, open weights under Apache-2.0, 35B-A3B mixture-of-experts, lab-reported Omni-StreamingEval 76.6 vs 61.5"
sources:
  - title: "MiniCPM-o-5_5 model card"
    url: "https://huggingface.co/openbmb/MiniCPM-o-5_5"
    publisher: "OpenBMB on Hugging Face (read 31 December 2026)"
    primary: true
  - title: "OpenBMB organization page on Hugging Face"
    url: "https://huggingface.co/openbmb"
    publisher: "OpenBMB on Hugging Face"
    primary: true
---

## What happened

OpenBMB, the open-source community associated with the Chinese AI company ModelBest, has published MiniCPM-o 5.5 on Hugging Face. The model card calls it the "world's first native full-duplex omni-modal agent model". The weights are public under the Apache License 2.0. Earlier press coverage had suggested the weights would come later; they are on the page now.

## Key details

- **Architecture and size:** the card describes a 35B-A3B mixture-of-experts model. Hugging Face lists it as 36B parameters. It uses time-division multiplexing so the model can take in a live stream and respond at the same time.
- **Inputs and outputs:** live video, audio and text in, with speech and text out (model card, read through a stored copy). The card lists English and Chinese.
- **Lab-reported benchmarks:** 76.6 on Omni-StreamingEval against 61.5 for Doubao-Seed-Realtime-1.0; 86.4 on FDB v1.5 against 80.1 for GPT-Live-1; 60.0 on FDB v3 against 59.0 for Gemini 4 Live. The card says the model is "SOTA among omni-modal models under 100B parameters". Some press coverage quoted different figures for two of these benchmarks; we use the numbers on the card.
- **Variants:** the organization page also lists GGUF, AWQ and GPTQ versions.
- **Not on the page:** an independent evaluation, hardware requirements, API pricing, or an exact release date (the card was updated a few hours before we read it).

## Why it matters

Real-time voice and video models that listen while they talk have mostly been offered as closed APIs from large labs. An Apache-2.0 model in this class lets developers run and modify one themselves, and the quantized builds lower the bar for trying it locally. The comparisons with GPT-Live-1 and Gemini 4 Live are the lab's own numbers, on benchmarks it chose, so treat the ranking as a claim until someone else reproduces it.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. We read the Hugging Face pages on 31 December 2026; the benchmark figures are those reported by ModelBest and OpenBMB, and we did not test the model.
