---
title: "Cloudflare releases Clef 2, an open-weight decision model that now reads up to 32 images"
summary: "Cloudflare added Clef 2 to Workers AI on 11 December 2026. The Apache 2.0 model returns probabilities for typed questions, costs $0.24 per million input tokens and accepts up to 32 images per request, against four for Clef."
seoTitle: "Cloudflare Clef 2: open-weight decision model"
seoDescription: "Cloudflare released Clef 2 on 11 December 2026: an Apache 2.0 decision model at $0.24 per million input tokens, with up to 32 images."
lang: en
publishedAt: 2026-12-13T06:28:00Z
entities:
  - Cloudflare
  - Clef 2
  - Workers AI
  - Qwen4
topics:
  - Models
  - Open weights
  - Agents
translationKey: cloudflare-clef-2-open-weight-decision-model
image: /images/news/cloudflare-clef-2-open-weight-decision-model-2026-12-13.jpg
imageAlt: "Deyron Labs graphic: Cloudflare Clef 2; $0.24 per million input tokens, up to 32 images, Apache 2.0"
sources:
  - title: "Introducing Clef 2: our most accurate decision model, now on Workers AI"
    url: "https://developers.cloudflare.com/changelog/post/2026-12-11-clef-2-workers-ai/"
    publisher: "Cloudflare"
    primary: true
  - title: "Cloudflare/clef-2 model card"
    url: "https://huggingface.co/Cloudflare/clef-2"
    publisher: "Hugging Face"
    primary: true
---

## What happened

On 11 December 2026, Cloudflare added Clef 2 to its Workers AI platform. It is the second generation of the company's decision models, which do not write text: they return a probability for each allowed answer to a set of typed questions.

## Key details

- **Base:** a Qwen4 mixture-of-experts backbone; the model card names Qwen4-35B-A3B. It reads text, JSON and images, not audio or video.
- **Price:** $0.24 per million input tokens and nothing for output, the same as Clef.
- **Images:** up to 32 per request, compared with four for Clef. For a separate answer per image, Cloudflare recommends at most 12.
- **Speed (company figures):** about 100 ms for a typical request, and 1.9 to 2.7 times faster than Clef on the longest inputs.
- **Accuracy (company figures):** Cloudflare reports large gains over Clef in classification, reasoning and tool calling. Some rival models still score higher on certain tasks.
- **Switching:** the API is unchanged; existing users replace the model ID.
- **Weights:** on Hugging Face under Apache 2.0.

## Why it matters

Decision models are used for routing, filtering and checking what AI agents do, where a fixed set of answers is easier to handle than free text. Test Clef 2 on your own cases before relying on the vendor's scores.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
