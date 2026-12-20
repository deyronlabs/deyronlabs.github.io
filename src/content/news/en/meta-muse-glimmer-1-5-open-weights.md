---
title: "Meta releases Muse Glimmer 1.5, a 30B open-weight model for local agents, under Apache 2.0"
summary: "On 18 December 2026 Meta released Muse Glimmer 1.5, a 30-billion-parameter dense multimodal model, under Apache 2.0, with weights, INT4 and NVFP4 quantized builds and an inference package. Meta reports 74.1 on DeepSWE v1.1, up from 4.4 for Glimmer 1.0, and says it runs on a single consumer GPU."
seoTitle: "Meta Muse Glimmer 1.5: open 30B, Apache 2.0"
seoDescription: "Meta released Muse Glimmer 1.5 on 18 Dec 2026: a 30B dense multimodal open-weight model under Apache 2.0 that Meta says runs on a single consumer GPU."
lang: en
publishedAt: 2026-12-20T18:30:00Z
entities:
  - Meta
  - Muse Glimmer 1.5
  - Muse Glimmer 1.0
  - Hugging Face
  - OpenRouter
topics:
  - Models
  - Open-weight
  - Meta
translationKey: meta-muse-glimmer-1-5-open-weights
image: /images/news/meta-muse-glimmer-1-5-open-weights-2026-12-18.jpg
imageAlt: "Deyron Labs graphic: Meta Muse Glimmer 1.5 is a 30B dense open-weight model under Apache 2.0; Meta reports DeepSWE v1.1 of 74.1, up from 4.4 for Glimmer 1.0"
sources:
  - title: "Muse Glimmer 1.5 (Meta Superintelligence Labs, research.meta.ai)"
    url: "https://research.meta.ai/blog/muse-glimmer-1-5"
    publisher: "Meta"
    primary: true
  - title: "Meta releases Muse Glimmer 1.5 for local coding and AI agents"
    url: "https://www.testingcatalog.com/meta-releases-muse-glimmer-1-5-for-local-coding-and-ai-agents/"
    publisher: "TestingCatalog"
  - title: "Muse-Glimmer-1.5-30B (model card, License: apache-2.0)"
    url: "https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B"
    publisher: "Hugging Face (meta-models)"
    primary: true
  - title: "Meta: Muse Glimmer 1.5 (model listing)"
    url: "https://openrouter.ai/meta/muse-glimmer-1.5"
    publisher: "OpenRouter"
---

## What happened

On 18 December 2026, Meta published Muse Glimmer 1.5, a 30-billion-parameter dense multimodal model that accepts text, image and video input. Meta says it is "releasing Muse Glimmer 1.5 under Apache 2.0", with full-precision weights, two quantized builds (INT4 and NVFP4), speculative-decoding drafters called DFlash-2, and an open-source inference package named `muse-inference`. Meta lists the weights on Hugging Face and on its developer site, dev.meta.ai.

The model is the successor to Muse Glimmer 1.0, which Meta released in August 2026. It is built for coding and agent tasks that run on the user's own machine.

## Key details

- **Size and context:** 30 billion parameters, dense (not mixture-of-experts), multimodal. Meta's page describes a context of up to 1 million tokens.
- **License:** Apache 2.0, which allows commercial use and modification.
- **Hardware, as stated by Meta:** it runs on a Mac or PC with a single consumer GPU. With a 1-million-token KV cache, the INT4 build needs about 22.1 GiB and the NVFP4 build (for NVIDIA Blackwell GPUs such as the RTX 50 series) about 21.8 GiB, excluding roughly 2.5 to 3.5 GiB of runtime buffers. Meta says 24 GiB cards fit a 512K context, or 1M with vision-encoder CPU offloading, and that 32 GB of RAM is enough for 1M tokens with 4-bit KV-cache quantization. Meta reports 2.0% degradation for INT4 and 1.3% for NVFP4.
- **Benchmarks are Meta's own table** (Glimmer 1.5 at "xhigh" reasoning against Glimmer 1.0 at "high"): DeepSWE v1.1 74.1 (1.0: 4.4); Terminal-Bench 4.1-AA 34.9 (0.5); OSWorld v2.1 32.1 (1.9); Agents' Last Exam v1.1 39.7 (13.2); AutomationBench-AA 65.0 (6.8); HLE Diamond-AA 24.7 (9.1); VideoMME v2 66.0 (52.3).
- **Not a clean sweep:** Meta's own table shows other models ahead on some rows. For example, Inkling 2 Mini leads on ScreenSpot Pro, and Qwen4-35B-A3B leads on AA-Omniscience, where Glimmer 1.5 scores -5.9.
- **Price:** Meta's page gives no hosted-API price. OpenRouter lists the model at $0.30 per million input tokens and $1.20 per million output tokens, with a 1.0M context window.

We checked these figures against Meta's announcement page, and the Apache 2.0 licence against the Hugging Face model card, on 20 December 2026. Meta's table also reports an Artificial Analysis Intelligence Index of 34 for the model, attributed to Artificial Analysis. We found no independent evaluation of the benchmark rows.

## Why it matters

A permissive license plus a size that fits one consumer GPU is what makes this release practical: developers can download it, run it locally, fine-tune it and ship it commercially without asking Meta. The model targets the tasks people now give coding agents, such as fixing software issues and working in a terminal.

The size of the claimed jump deserves caution. Going from 4.4 to 74.1 on DeepSWE v1.1 is large, and the two versions were run at different reasoning settings in Meta's table. Because the scores are Meta's, wait for independent tests, and try the model on your own code before switching tools.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Performance claims are Meta's own unless stated otherwise.
