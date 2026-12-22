---
title: "Moonshot AI launches Kimi K3.2 Flash with a 1M-token context at $0.30 per million input tokens"
summary: "Moonshot AI's Kimi blog lists Kimi K3.2 Flash on 21 December 2026: a smaller model priced at $0.30 per million input tokens and $1.20 per million output tokens, with a 1-million-token context and native image and video input. Moonshot says weights will be opened \"in the coming weeks\"; the license is not named."
seoTitle: "Kimi K3.2 Flash: $0.30 input, 1M context"
seoDescription: "Moonshot AI's Kimi K3.2 Flash, listed 21 Dec 2026, costs $0.30 per million input tokens, has 1M context and weights promised in coming weeks."
lang: en
publishedAt: 2026-12-22T08:14:00Z
entities:
  - "Moonshot AI"
  - "Kimi K3.2 Flash"
  - "Kimi K3.1 Pro"
topics:
  - Models
  - Pricing
  - Open-weight
  - China
translationKey: moonshot-kimi-k3-2-flash
image: /images/news/moonshot-kimi-k3-2-flash-2026-12-22.jpg
imageAlt: "Deyron Labs graphic: Moonshot AI's Kimi K3.2 Flash, listed 21 December 2026; $0.30 input and $1.20 output per million tokens, 1M-token context, weights promised in the coming weeks"
sources:
  - title: "Kimi K3.2 Flash"
    url: "https://www.kimi.ai/blog/kimi-k3-2-flash"
    publisher: "Moonshot AI (Kimi blog), listed 21 December 2026"
    primary: true
---

## What happened

Moonshot AI published a post on its Kimi blog, listed under 21 December 2026, introducing Kimi K3.2 Flash. The post describes it as a smaller model focused on speed and cost efficiency, available now in Kimi.ai, the Kimi app, Kimi Work and Kimi Code. API access on the Kimi API Platform is described as coming soon, with no date.

## Key details

- **Pricing (per the Kimi post):** $0.30 per million input tokens, $1.20 per million output tokens and $0.006 per million cached input tokens, which the post says is 98% less than uncached input. Cache writes are listed at $0.30 (5 minutes) and $0.60 (1 hour) per million tokens.
- **Context and inputs:** a 1-million-token context window and native image and video input.
- **Weights:** not released yet. Moonshot says it will "open the model weights in the coming weeks." The post does not name a license, parameter count or architecture.
- **Benchmarks:** the post includes a chart comparing K3.2 Flash with DeepSeek-V4.1-Flash-1214, MiniMax M4, GPT 6.2 Sol and Claude Opus 5.5 across coding, agentic, reasoning, knowledge and multimodal tasks. We could not read the chart's numbers from the page text, so we do not repeat any. The post itself says Kimi K3.1 Pro is stronger on more demanding tasks and that a gap remains with other frontier models.
- **Hardware:** Moonshot says the model is optimized for Huawei Ascend 950DT and T-Head Zhenwu M890 chips.
- **Rollout:** the post says availability in the Kimi app may take up to 12 hours to reach everyone.

## Why it matters

If the stated prices hold on the API, K3.2 Flash gives developers a 1M-context, multimodal model at a low per-token cost, and the planned open weights would let others self-host it. The claims here are Moonshot's own; no independent evaluation or Hugging Face listing was available when we checked, and the open-weight promise has no date or license yet. We will update this article if the weights or API pricing are published.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Claude Opus 5.5 appears as a comparison model in Moonshot's chart. Performance claims are Moonshot's own.
