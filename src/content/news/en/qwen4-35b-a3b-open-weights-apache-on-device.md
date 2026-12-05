---
title: "Alibaba's Qwen team releases Qwen4-35B-A3B, an open-weight model with a 1M-token context that targets on-device use"
summary: "On 4 December 2026 Hugging Face published a post, written with Alibaba's Qwen team, introducing Qwen4-35B-A3B: about 35B main parameters with about 3.8B active per token, text, image and video input, a 1-million-token context and an Apache-2.0 license listed in the post. Checkpoints come in BF16, FP8, OMLX and GGUF. Benchmark figures are the lab's own."
seoTitle: "Qwen4-35B-A3B: open weights, 1M context"
seoDescription: "Hugging Face and Alibaba's Qwen team introduced Qwen4-35B-A3B on 4 December 2026: ~3.8B active parameters, 1M context, Apache-2.0 listed, GGUF available."
lang: en
publishedAt: 2026-12-05T01:00:00Z
entities:
  - Alibaba
  - Qwen
  - Qwen4-35B-A3B
  - Hugging Face
topics:
  - Models
  - Open-weight
  - China
translationKey: qwen4-35b-a3b-open-weights-apache-on-device
image: /images/news/qwen4-35b-a3b-open-weights-apache-on-device-2026-12-05.jpg
imageAlt: "Deyron Labs graphic: Qwen4-35B-A3B, about 35 billion main parameters and 3.8 billion active per token, 1-million-token context, Apache-2.0 license listed, checkpoints in BF16, FP8, OMLX and GGUF"
sources:
  - title: "Welcome Qwen 4: Cutting-edge intelligence on-device"
    url: "https://huggingface.co/blog/qwen4"
    publisher: "Hugging Face"
    primary: true
  - title: "Qwen/Qwen4-35B-A3B model page"
    url: "https://huggingface.co/Qwen/Qwen4-35B-A3B"
    publisher: "Hugging Face"
---

## What happened

On 4 December 2026 Hugging Face published "Welcome Qwen 4: Cutting-edge intelligence on-device", written together with Alibaba's Qwen team, introducing the open-weight model Qwen4-35B-A3B. We read the post in a browser on 4 December 2026. The model page on Hugging Face loaded (last updated 4 December 2026, 04:11 GMT, and showing 57B parameters in total), but we could not extract the model card's text, so the license and benchmark tables were not read directly from the card. We did not read an Alibaba announcement on the Qwen site itself.

## Key details

- **Architecture (per the post):** about 35B main parameters, about 3.8B active per token, about 20.5B parameters in Per-Layer N-gram Embeddings (PLE) and 256 routed experts. The post says it follows the architectural preview in Qwen3.8-Flash-Next.
- **Inputs and context:** text, image and video in, text out, with a 1-million-token context window.
- **License:** the post lists Apache-2.0 in the model's specifications; we could not confirm it on the card.
- **Checkpoints and tooling:** BF16, FP8, OMLX and GGUF checkpoints, with day-0 support listed for transformers, llama.cpp, vLLM, SGLang, TRL, Inference Providers and Inference Endpoints. Reasoning effort is adjustable ("xhigh", "high", "low", "off").
- **Benchmarks:** the post points to the model card and shows an image comparing eight "Frontier List" benchmarks against Qwen3.8-Flash-Next, Qwen3.8-27B and another model. The numbers are in the image, which we did not read, and they are the lab's own figures, not an independent evaluation.
- **Example from the post:** a Hugging Face demo that used TRL reinforcement learning for security-alert triage reported 4 of 12 CyberDefense Bench tasks solved by the base model and 6 of 12 by an adapter at step 50. This is a Hugging Face demo, not a Qwen claim.
- **Not stated in the text we read:** prices, benchmark figures in the body text, or comparisons with non-Qwen models.

## Why it matters

A mid-sized mixture-of-experts model with about 3.8B active parameters, a long context and an Apache-2.0 license (if the card confirms it) is the kind of release local-inference users can try quickly, since quantized formats and common runtimes are supported from day one. The performance claims remain the lab's own until independent tests appear, and the license should be checked on the model card before commercial use. This is a different model from Qwen4-Max, which we covered on 16 November.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Claims are those of Hugging Face and the Qwen team unless stated otherwise.
