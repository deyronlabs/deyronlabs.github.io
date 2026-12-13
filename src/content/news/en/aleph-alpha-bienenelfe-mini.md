---
title: "Aleph Alpha releases Bienenelfe-Mini, a small open research model in English and German"
summary: "Aleph Alpha published Bienenelfe-Mini on 12 December 2026, a reasoning model with 11.9 billion total and 0.65 billion active parameters. Weights from several training stages are available under Apache 2.0. The company says it is not for production use."
seoTitle: "Aleph Alpha releases Bienenelfe-Mini"
seoDescription: "Aleph Alpha released Bienenelfe-Mini on 12 December 2026: an Apache 2.0 English-German research model with 0.65B active parameters."
lang: en
publishedAt: 2026-12-13T06:28:00Z
entities:
  - Aleph Alpha
  - Bienenelfe-Mini
topics:
  - Models
  - Open weights
  - Research
  - Europe
translationKey: aleph-alpha-bienenelfe-mini
image: /images/news/aleph-alpha-bienenelfe-mini-2026-12-13.jpg
imageAlt: "Deyron Labs graphic: Aleph Alpha Bienenelfe-Mini; 11.9B total, 0.65B active parameters, Apache 2.0, research use"
sources:
  - title: "Bienenelfe-Mini: A Capable MoE for Research"
    url: "https://aleph-alpha.com/en/blog/bienenelfe-mini/"
    publisher: "Aleph Alpha"
    primary: true
---

## What happened

On 12 December 2026, Germany's Aleph Alpha released Bienenelfe-Mini, a mixture-of-experts reasoning model for English and German that it describes as a model to play with, train and probe.

## Key details

- **Size:** 11.9 billion total parameters and 0.65 billion active, pre-trained on 10 trillion tokens.
- **What is open:** base, supervised fine-tuned, final reinforcement-learned and GGUF versions on Hugging Face, checkpoints from each training stage, a technical report and an evaluation framework. Weights are under Apache 2.0.
- **Hardware:** the company says the default FP8 build runs on a single GPU with about 12 GB, and reinforcement learning fits on one eight-GPU node.
- **Features:** tool calling and four reasoning-effort settings.
- **Limits (company's own):** it is not intended for production, Aleph Alpha recommends Bienenelfe 1.1 for that, and it trails larger dense models on long context and agent tool use. Benchmarks were run with the authors' own harnesses.

## Why it matters

Releases that include intermediate checkpoints let small teams and students study how training changes a model, not only use the result.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
