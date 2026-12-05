---
title: "Google releases MedGemma 2, an open Gemma 4-based model for health AI developers with native medical tool calling"
summary: "Google's Health AI Developer Foundations page presents MedGemma 2, built on Gemma 4, in two sizes: a 26B mixture-of-experts model and an E4B model, with native medical tool calling, grounding with citations and multimodal input. Google says it is not clinical-grade and needs further adaptation. The page shows no release date or benchmark numbers."
seoTitle: "Google MedGemma 2: open health model on Gemma 4"
seoDescription: "Google's MedGemma 2 is built on Gemma 4, comes in 26B MoE and E4B sizes with medical tool calling, and is described as not clinical-grade."
lang: en
publishedAt: 2026-12-05T01:00:00Z
entities:
  - Google
  - MedGemma 2
  - Gemma 4
  - Hugging Face
  - Model Garden
topics:
  - Models
  - Open-weight
  - Science
translationKey: google-medgemma-2-gemma-4-medical-tool-calling
image: /images/news/google-medgemma-2-gemma-4-medical-tool-calling-2026-12-05.jpg
imageAlt: "Deyron Labs graphic: Google MedGemma 2 built on Gemma 4 in 26B mixture-of-experts and E4B sizes with medical tool calling; Google says it is not clinical-grade and requires further adaptation"
sources:
  - title: "MedGemma 2: our most capable open model for health AI developers"
    url: "https://developers.google.com/health-ai-developer-foundations/medgemma"
    publisher: "Google"
    primary: true
---

## What happened

Google's Health AI Developer Foundations site presents "MedGemma 2: our most capable open model for health AI developers". The page shows no release date. We read it in a browser on 4 December 2026. Everything below is Google's own description; we have not run the model.

## Key details

- **Base and capabilities (Google):** MedGemma 2 is built on Gemma 4 and adds native calling of medical tools, grounding with citations, and code for clinical scores.
- **Inputs and output:** multimodal input (2D medical images, clinical text including FHIR, and audio on the E4B model) with text output.
- **Sizes and hardware:** a 26B mixture-of-experts model that Google says fits on one GPU with 80 GB or more, and an E4B model for a 24 GB GPU, plus a 4-bit .litertlm build for phones with 12 GB or more.
- **Availability and terms:** on Hugging Face and Model Garden, under the Health AI Developer Foundations terms; the page does not list a standard open-source license.
- **Limits stated by Google:** the model "isn't clinical-grade and requires further adaptation".
- **Not stated:** a release date, benchmark numbers in the text (MedAgentBench, AgentEHR and MedCalc-Bench-Verified are named but no results are given), or pricing.

## Why it matters

Open models with tool calling and citations lower the effort for teams building health-related research tools, and the phone-sized build makes local experiments possible. The Google warning matters: this is a developer foundation, not a medical device, and output from it is not medical advice. Without published benchmark numbers or independent tests, claims about its capability cannot yet be judged, and the custom terms should be read before any product use.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Claims are Google's own unless stated otherwise. Nothing here is medical advice.
