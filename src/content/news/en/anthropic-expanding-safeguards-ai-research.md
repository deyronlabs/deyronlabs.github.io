---
title: "Anthropic will block LLM pretraining research on its next Opus model"
summary: "In a post dated 18 December 2026, Anthropic said its next Opus model will block research on LLM pretraining data, tokenizers, architectures, optimizers and scaling, and that it already changed how it trains public models to slow gains in this area. Anthropic's internal research models are not subject to the limits."
seoTitle: "Anthropic to block LLM pretraining research"
seoDescription: "Anthropic's 18 December 2026 post says its next Opus model will block LLM pretraining research, while internal research models keep full access."
lang: en
publishedAt: 2026-12-20T19:59:00Z
entities:
  - "Anthropic"
  - "Claude Opus"
  - "Claude Fable 5.2"
topics:
  - Safety
  - Policy
  - Research
translationKey: anthropic-expanding-safeguards-ai-research
image: /images/news/anthropic-expanding-safeguards-ai-research-2026-12-19.jpg
imageAlt: "Deyron Labs graphic: Anthropic to block LLM pretraining research on its next Opus model; blocked topics include data, tokenizers, architectures, optimizers and scaling; internal research models exempt"
sources:
  - title: "Expanding our safeguards on AI research"
    url: "https://www.anthropic.com/news/expanding-safeguards-ai-research"
    publisher: "Anthropic, Sam McCandlish, 18 December 2026"
    primary: true
  - title: "Anthropic will block LLM pretraining research on its next Claude Opus"
    url: "https://mlq.ai/news/anthropic-will-block-llm-pretraining-research-on-its-next-claude-opus/"
    publisher: "MLQ.ai, 19 December 2026"
    primary: false
  - title: "Anthropic's guardrails against open science will rapidly increase AI risk"
    url: "https://www.interconnects.ai/p/anthropics-guardrails-against-open"
    publisher: "Interconnects (Nathan Lambert), 19 December 2026"
    primary: false
---

## What happened

Anthropic co-founder and Responsible Scaling Officer Sam McCandlish published a post on 18 December 2026 describing new safeguards on AI research. Starting with the next Opus model, Claude will block research on LLM pretraining, the first stage of building large language models.

## Key details

- **What is blocked:** work on LLM pretraining data, tokenizers, model architectures, optimizers and scaling, at all model sizes. Most reinforcement learning and kernel work will not be blocked on that model, but Anthropic says more blocks are expected, possibly including RL. Coding and machine-learning work on non-LLM models, such as financial or fraud-prevention tools, is not targeted.
- **How it works:** blocks are visible to the user. In Anthropic's apps, blocked work falls back to an earlier Claude model, and API developers can opt in to that fallback. Anthropic says the blocks will not be perfect and may flag some work it did not mean to block.
- **Training changes:** since the launch of Claude Fable 5.2, Anthropic says it has changed how it trains publicly released models to slow how quickly each new one improves at LLM research and development. The stated aim is to keep new models from advancing substantially beyond Claude Opus 5.5 in this area.
- **Company-reported measurements:** the post gives Fable 5.2 an honesty score of 1,137 Elo, against 1,118 for a version without the training changes, and 86.7 against 87.3 on a “no wrong fact stated” measure. Anthropic describes coding and traditional ML scores as within noise of that version. These are Anthropic's own figures.
- **Internal models:** the post states that Anthropic's internal research models do not have these limits, and acknowledges that people may reasonably object that the company is keeping a capability for itself.
- **Timing:** Anthropic says it has delayed its next major pretraining run by at least six weeks and is testing a 14-day waiting period before using new frontier models for capabilities research.
- **Reaction:** Nathan Lambert, who writes the Interconnects newsletter and is building a non-profit around open LLM research, called the policy a “control game” in a post on 19 December. That is one commentator's opinion, not a finding.

## Why it matters

If the blocks ship as described, anyone who uses Claude for LLM pretraining work, including academic and open-source researchers, will be routed to an older model, and Lambert reports that some researchers already avoid Claude for core work. Anthropic frames the policy as slowing risky algorithmic discoveries, while critics argue it concentrates knowledge in a few labs. We have not independently tested how the blocks behave, and the effect depends on the next Opus release.

> Disclosure: this article is about Anthropic, the company that makes Claude, one of the AI tools used to research and draft it. Treat our choice of emphasis with that conflict of interest in mind.
