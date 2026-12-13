---
title: "Zyphra releases ZAYA1.5-8B-Diffusion, an open model that drafts text by diffusion"
summary: "Zyphra published ZAYA1.5-8B-Diffusion, dated 10 December 2026, under Apache 2.0. The company reports 61.1% on SWE-bench Verified and up to 2.1 times faster decoding than token-by-token generation on one NVIDIA B200."
seoTitle: "Zyphra ZAYA1.5-8B-Diffusion is open-weight"
seoDescription: "Zyphra released ZAYA1.5-8B-Diffusion under Apache 2.0, dated 10 December 2026, and reports up to 2.1x faster decoding."
lang: en
publishedAt: 2026-12-13T06:28:00Z
entities:
  - Zyphra
  - ZAYA1.5-8B-Diffusion
topics:
  - Models
  - Open weights
  - Coding
translationKey: zyphra-zaya1-5-8b-diffusion
image: /images/news/zyphra-zaya1-5-8b-diffusion-2026-12-13.jpg
imageAlt: "Deyron Labs graphic: Zyphra ZAYA1.5-8B-Diffusion; up to 2.1x faster decoding, 61.1% SWE-bench Verified"
sources:
  - title: "ZAYA1.5-8B-Diffusion"
    url: "https://www.zyphra.com/our-work/zaya1.5-8b-diffusion"
    publisher: "Zyphra"
    primary: true
  - title: "Zyphra/ZAYA1.5-8B-Diffusion model card"
    url: "https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion"
    publisher: "Hugging Face"
    primary: true
---

## What happened

Zyphra released ZAYA1.5-8B-Diffusion, an open-weight model that drafts a block of tokens by diffusion and checks them in the same forward pass, using one set of weights. The company's page is dated 10 December 2026.

## Key details

- **Size:** 8.8 billion total parameters, 1.3 billion active per token, with a context window of 131,072 tokens. Text only.
- **Licence:** Apache 2.0. Zyphra says a technical report will follow.
- **Scores (company figures):** 61.1% on SWE-bench Verified, 58.3% on SWE-bench Pro v2, and an average of 49.5 across 16 coding, agent and reasoning tests, level with Nemotron 3.5 Lightning.
- **Speed (company figures):** about 2.1 times faster than token-by-token decoding for a single request, falling to 1.4 times at 128 concurrent requests, on one NVIDIA B200.
- **Software:** the speed-up needs Zyphra's vLLM build; standard Transformers loads the model but decodes the usual way.
- **Weak spot:** the model card calls long-context reasoning its weakest result for its size.

## Why it matters

Faster decoding lowers the cost and waiting time of running a coding assistant on your own hardware. The gain depends on the text and the load, so measure it on your workload.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
