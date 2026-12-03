---
title: "Amazon unveils Trainium3SR, which it says runs its Ergo model at up to 2,200 tokens per second"
summary: "Amazon announced Trainium3SR, a system that pairs Trainium3 with a new SRAM-based chip for the decode stage of inference. Amazon says its Ergo model reaches up to 2,200 output tokens per second, nearly 5x its standard speed. Trainium3SR is in limited preview, with more capacity planned over the next few months."
seoTitle: "Amazon Trainium3SR: Ergo at 2,200 tokens/s"
seoDescription: "Amazon says Trainium3SR runs its Ergo model at up to 2,200 output tokens per second, nearly 5x faster; it is in limited preview as of December 2026."
lang: en
publishedAt: 2026-12-03T01:30:00Z
updatedAt: 2026-12-03T02:00:00Z
entities:
  - Amazon
  - Trainium3SR
  - Amazon Ergo
topics:
  - Hardware
  - Infrastructure
translationKey: amazon-trainium3sr-limited-preview-ergo-2200-tokens
image: /images/news/amazon-trainium3sr-limited-preview-ergo-2200-tokens-2026-12-03.jpg
imageAlt: "Deyron Labs graphic: Amazon Trainium3SR pairs Trainium3 with an SRAM-based decode chip; Amazon says Ergo reaches up to 2,200 output tokens per second, nearly 5x, limited preview"
sources:
  - title: "AWS Trainium3SR AI inference chip"
    url: "https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip"
    publisher: "Amazon"
    primary: true
---

## What happened

Amazon announced Trainium3SR, an AI inference system that pairs its Trainium3 chip with a new SRAM-based chip. We read Amazon's announcement on 3 December 2026 and re-checked the figures below on the page in a browser. The speed figures below are Amazon's own, measured on its own Ergo model, and we have not seen independent tests.

## Key details

- **Design:** Trainium3 handles the prefill phase of inference and the new SRAM-based chip handles decode, which Amazon says speeds up token generation significantly. The system combines two chips, one high-speed scale-out network and one software development kit.
- **Speed (Amazon's figures):** Ergo reaches up to 2,200 output tokens per second on Trainium3 with Trainium3SR, nearly 5x its standard speed. On Trainium3 alone Ergo runs at more than 400 tokens per second.
- **Availability:** limited preview now, with more capacity planned over the next few months. Amazon plans to optimise more models on Amazon Bedrock for Trainium3SR, including partner models.
- **Trainium4:** Amazon says Trainium4, planned for the second half of 2027, brings 10x the compute, 5x the memory bandwidth and 2x the memory capacity of Trainium3. It also says a technique it calls CPTC cuts KV-cache size by 3.5x in its tests.
- **Customers named:** Amazon's page says Anthropic's Claude models run on more than 1 million Trainium2 chips and that OpenAI has committed to 2 GW of Trainium capacity starting in 2027. These are Amazon's statements.
- **Not stated:** pricing, how much capacity is available, general availability, independent benchmarks, and results for any model other than Ergo.

## Why it matters

Splitting inference into a compute-heavy prefill stage and a memory-bound decode stage, and giving each its own chip, is a way to make answers stream faster without changing the model. If the roughly 5x gain carries over to other models, it would matter most for agents and coding tools that generate long outputs. Today it is a preview on one Amazon-built model, so customers cannot yet plan around it.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic is named in Amazon's announcement as a Trainium customer. All claims are Amazon's own unless stated otherwise.
