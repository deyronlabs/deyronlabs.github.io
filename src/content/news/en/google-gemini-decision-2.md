---
title: "Google releases Gemini Decision 2 at $0.10 per million input tokens, with no output charge"
summary: "Google's Gemini Decision 2, announced on 15 December 2026, is a model for fast yes-or-no and classification style decisions. It costs $0.10 per million input tokens with no output charge, the same as Decision 1, and accepts up to 256K tokens of text, image, audio, video or PDF."
seoTitle: "Gemini Decision 2: $0.10 per 1M input tokens"
seoDescription: "Google's Gemini Decision 2 (15 Dec 2026) takes text, images, audio, video and PDFs for $0.10 per 1M input tokens, output free."
lang: en
publishedAt: 2026-12-16T06:40:00Z
entities:
  - "Google"
  - "Gemini Decision 2"
  - "Google AI Studio"
  - "Decisions API"
topics:
  - "Models"
  - "Pricing"
  - "Google"
translationKey: google-gemini-decision-2
image: /images/news/google-gemini-decision-2-2026-12-15.jpg
imageAlt: "Deyron Labs graphic: Gemini Decision 2 costs $0.10 per 1M input tokens, $0 output, takes up to 256K tokens"
sources:
  - title: "Introducing Gemini Decision 2"
    url: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/"
    publisher: "Google"
    primary: true
---

## What happened

On 15 December 2026 Google announced Gemini Decision 2 (`gemini-decision-2`), a model built to return decisions such as classifications and checks rather than long answers.

## Key details

- **Price:** $0.10 per million input tokens and $0 for output, unchanged from Decision 1. AI Studio now has a no-cost tier.
- **Inputs:** up to 256,000 tokens per request, across text, images, audio, video and PDF.
- **Benchmark:** Google cites 79 on the Artificial Analysis Decision Index, tied for first and 13 points above the previous version.
- **Speed:** Google reports 120 to 170 milliseconds end to end.
- **Availability:** AI Studio, a public preview in Gemini for business, and third-party tools including OpenRouter, LangChain, Vercel, LiteLLM, Pydantic AI, Pipecat, LiveKit and OpenCode.
- **Usage:** Google says more than 30 billion decisions have been scored through the Decisions API since its launch last month.

The benchmark and latency figures are as published by Google; Deyron Labs has not reproduced them.

## Why it matters

Many AI pipelines spend most calls on small judgments: is this document signed, is this request safe, which queue should it go to. A low, input-only price makes it cheaper to run such checks on every item. Teams should still measure accuracy on their own data before trusting the scores.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
