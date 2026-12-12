---
title: "Cloudflare open-sources Infire, its Rust inference engine for running large models"
summary: "Cloudflare released Infire under the Apache 2.0 license on 11 December 2026. It reports up to about 44% faster prefill and 14% faster decode than SGLang 0.5.18 on Kimi K2.7 Code, and calls the engine a research project rather than production-ready software."
seoTitle: "Cloudflare open-sources Infire inference engine"
seoDescription: "Cloudflare released Infire, a Rust inference engine, under Apache 2.0 on 11 December 2026, reporting up to 44% faster prefill than SGLang 0.5.18."
lang: en
publishedAt: 2026-12-12T17:30:00Z
entities:
  - Cloudflare
  - Infire
  - SGLang
  - vLLM
  - Kimi K2.7 Code
topics:
  - Open weights
  - Research
  - Hardware
translationKey: cloudflare-infire-open-source-inference-engine
image: /images/news/cloudflare-infire-open-source-inference-engine-2026-12-12.jpg
imageAlt: "Deyron Labs graphic: Cloudflare open-sources the Infire inference engine; Apache 2.0; up to 44% faster prefill in its own test"
sources:
  - title: "Open sourcing Infire"
    url: "https://blog.cloudflare.com/open-sourcing-infire/"
    publisher: "Cloudflare"
    primary: true
  - title: "cloudflareresearch/infire"
    url: "https://github.com/cloudflareresearch/infire"
    publisher: "Cloudflare"
---

## What happened

On 11 December 2026, Cloudflare published the source code of Infire, its own inference engine written in Rust. An inference engine loads model weights onto GPUs, batches requests, manages the cache and generates tokens. The code is available under the Apache 2.0 license.

## Key details

- **Benchmarks (Cloudflare's own):** on Kimi K2.7 Code with eight H200 GPUs per machine in an isolated setup, Infire reached up to about 44% faster prefill and about 14% faster decode at higher concurrency than SGLang 0.5.18.
- **Disaggregated serving:** prefill and decode can run on separate servers, moving the cache over RDMA. This mode supports FP8 only and has no application-layer authentication, so Cloudflare says to keep those servers on a private network.
- **Requirements:** a Rust toolchain, an NVIDIA driver and CUDA toolkit 13.0 or later.
- **Status:** Cloudflare calls it a research project and a reference implementation, not production-ready software. It says Infire is about a generation behind other engines in model and feature support and that it does not currently plan to use it for new model deployments.

## Why it matters

Teams that run their own models get another open codebase to study, especially for how prefill and decode are split. For production use, SGLang and vLLM remain the more obvious options, and the speed figures should be reproduced on your own hardware and workload before relying on them.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
