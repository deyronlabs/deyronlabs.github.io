---
title: "Anthropic releases Claude Opus 5.6 and Sonnet 5.6 at unchanged prices, with new research safeguards"
summary: "On 21 December 2026 Anthropic released Claude Opus 5.6 ($4 / $20 per million tokens) and Sonnet 5.6 ($2 / $10), keeping the prices of the 5.5 generation. Anthropic reports Opus 5.6 at 57.6% on FrontierCode 2.0 and 73.0% on Terminal-Bench 4.1, and says Opus 5.6 redirects LLM pretraining research to an earlier model."
seoTitle: "Claude Opus 5.6 and Sonnet 5.6: prices, tests"
seoDescription: "Anthropic released Claude Opus 5.6 and Sonnet 5.6 on 21 December 2026 at unchanged prices; see benchmarks, safeguards and availability."
lang: en
publishedAt: 2026-12-22T08:09:00Z
entities:
  - "Anthropic"
  - "Claude Opus 5.6"
  - "Claude Sonnet 5.6"
  - "Claude Fable 5.2"
  - "Claude 3D Builds"
topics:
  - Models
  - Pricing
  - Safety
translationKey: anthropic-claude-opus-5-6-sonnet-5-6
image: /images/news/anthropic-claude-opus-5-6-sonnet-5-6-2026-12-22.jpg
video: https://youtu.be/yBnCQ27PbwM
imageAlt: "Deyron Labs graphic: Claude Opus 5.6 and Sonnet 5.6 released 21 December 2026; Opus $4/$20 and Sonnet $2/$10 per million tokens; Anthropic-reported FrontierCode 2.0 57.6% and Terminal-Bench 4.1 73.0%"
sources:
  - title: "Introducing Claude Opus 5.6 and Claude Sonnet 5.6"
    url: "https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6"
    publisher: "Anthropic, 21 December 2026"
    primary: true
  - title: "Claude Opus 5.6 and Sonnet 5.6"
    url: "https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6"
    publisher: "Claude changelog, 21 December 2026"
    primary: true
  - title: "Anthropic's new Claude Opus 5.6 beats Fable 5.2, with Sonnet 5.6 close behind"
    url: "https://thenewstack.io/anthropic-opus-sonnet-5-6/"
    publisher: "The New Stack, 21 December 2026"
    primary: false
  - title: "Expanding our safeguards on AI research"
    url: "https://www.anthropic.com/news/expanding-safeguards-ai-research"
    publisher: "Anthropic, 18 December 2026"
    primary: false
---

## What happened

Anthropic released Claude Opus 5.6 and Claude Sonnet 5.6 on 21 December 2026, with API model IDs `claude-opus-5-6` and `claude-sonnet-5-6`. Both keep the per-token prices of the 5.5 generation. The launch comes three days after Anthropic said its next Opus model would block LLM pretraining research, and Opus 5.6 is the first model to ship with that safeguard.

## Key details

- **Prices (per million input / output tokens):** Opus 5.6 is $4 / $20 and Sonnet 5.6 is $2 / $10, the same as Opus 5.5 and Sonnet 5.5. An Opus 5.6 Fast mode costs $8 / $40 and is described as "up to 2.5x the speed"; it is available on Google Cloud, with the native Claude Platform listed as "coming soon".
- **Anthropic-reported benchmarks (Opus 5.6 / Sonnet 5.6):** FrontierCode 2.0 Main 57.6% / 52.1% (Xhigh effort); Terminal-Bench 4.1 73.0% / 67.9%; Terminal-Bench-Science 0.1 79.3% / 74.9%; Artificial Analysis Intelligence Index v5.1 65 / 59; AutomationBench 1.5 63.0% / 50.0%. Anthropic also reports Opus 5.6 at Medium effort scoring 56% on FrontierCode 2.0, against 31% for Opus 5.5. The New Stack lists Claude Fable 5.2 at 62 on the same index and 49.1% on FrontierCode 2.0, and notes that Sonnet 5.6 trails OpenAI's GPT-6.3 Astra (59 vs. 61) on that index. These are vendor-reported or single-source figures; we have not run our own tests.
- **Availability:** both models are in the Claude apps and Claude Code on paid plans, and on AWS, Google Cloud and Microsoft Foundry. Free users get Sonnet 5.6 by default. On Enterprise they are off by default until an owner enables them.
- **Usage promotion:** Anthropic offers up to 2x usage on eligible Pro, Max, Ultra, Team and seat-based Enterprise plans from 21 December to 3 January (4 p.m. PT).
- **Safeguards:** classifiers redirect some requests to earlier models. Biology (Opus 5.6 is judged to meet the CB-2 threshold) affects under 0.5% of sessions and goes to Opus 5 (Sonnet 5.6 goes to Sonnet 5.5); cryptography and advanced math, under 0.1%, go to Opus 5.5 or Sonnet 5.5; LLM pretraining research, Opus 5.6 only, is described as under 0.1% of sessions and goes to Opus 5.5. Harmful images are blocked without a redirect. Anthropic says false positives in its Cyber Verification Program's Defense Access tier fell by "at least 60%".
- **API and data notes:** thinking is always on, and requests that try to turn it off return an error. On the self-serve Platform, data is kept for 30 days and then deleted, except in limited cases; Zero Data Retention is available to eligible enterprise customers.
- **New feature:** Claude 3D Builds, a new artifact type that builds a 3D model from a text description, which can be refined and exported for building or 3D printing.
- **Reaction:** developers and researchers have criticized the pretraining block since it was announced. NVIDIA published comments from Jensen Huang supporting open research, and Elon Musk replied "Good point" on 20 December, according to Digital Trends. These are opinions, not findings.

## Why it matters

For people who pay per token, Anthropic is offering a higher reported capability tier at the same list prices, and Sonnet 5.6 puts a new model on the free plan. For anyone doing LLM pretraining research with Claude, Opus 5.6 now redirects that work to Opus 5.5, so results will depend on how the classifier behaves in practice; Anthropic says it will narrow the blocks over time. Benchmark leads here are mostly Anthropic's own or from partners listed on its page, and independent tests may differ.

> Disclosure: this article is about Anthropic, the company that makes Claude, one of the AI tools used to research and draft it. Treat our choice of emphasis with that conflict of interest in mind.
