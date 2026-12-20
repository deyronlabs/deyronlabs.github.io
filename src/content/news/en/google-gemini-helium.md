---
title: "Google makes Gemini Helium generally available at $1.50/$7.50 per million tokens with a 1M-token window"
summary: "Google's AI Studio release notes list Gemini Helium (gemini-helium) as generally available on 18 December 2026, succeeding Gemini 4 Hydrogen. Google's pricing page gives $1.50 per million input tokens and $7.50 per million output tokens, a 1M-token window and five thinking levels. The pages we read contain no benchmark results."
seoTitle: "Gemini Helium: $1.50/$7.50, 1M context, GA"
seoDescription: "Google made Gemini Helium generally available on 18 Dec 2026 at $1.50 input and $7.50 output per million tokens, with a 1M-token context window."
lang: en
publishedAt: 2026-12-20T21:00:00Z
entities:
  - Google
  - Gemini Helium
  - Gemini 4 Hydrogen
  - Gemini 4 Carbon
  - Gemini 4 Neon
  - Google AI Studio
  - Gemini API
topics:
  - Models
  - Pricing
  - Google
  - Agents
translationKey: google-gemini-helium
image: /images/news/google-gemini-helium-2026-12-18.jpg
imageAlt: "Deyron Labs graphic: Google made Gemini Helium generally available on 18 December 2026; $1.50 input and $7.50 output per million tokens, 1M-token context, five thinking levels, free tier available"
sources:
  - title: "Gemini API pricing (Google AI Studio docs)"
    url: "https://aistudio.google.com/docs/pricing"
    publisher: "Google"
    primary: true
  - title: "Release notes (Google AI Studio docs)"
    url: "https://aistudio.google.com/docs/changelog"
    publisher: "Google, 18 December 2026"
    primary: true
  - title: "What's new in Gemini Helium"
    url: "https://aistudio.google.com/docs/whats-new-gemini-helium"
    publisher: "Google"
    primary: true
---

## What happened

Google's AI Studio release notes for 18 December 2026 say: "Gemini Helium (gemini-helium) generally available (GA)". The model is offered on the free and paid tiers in Google AI Studio and the Gemini API, through both the Interactions API and `generateContent`. Google describes it as succeeding `gemini-4-hydrogen`.

Google's own description is "best-in-class intelligence with speed and efficiency for high-volume workloads, parallel subagents, and complex everyday tasks". That is a Google claim; the pages we read do not back it with benchmark numbers.

## Key details

- **Price (paid tier, per 1M tokens, Google's pricing page):** $1.50 for input and $7.50 for output, with thinking tokens counted as output. Context caching is $0.075 and is implicit only. This is the same list price Google set for [Gemini 4 Hydrogen](/en/news/google-gemini-4-hydrogen/) in November.
- **Where it sits in the family:** the same page lists Gemini 4 Carbon at $4.00/$20.00 and Gemini 4 Neon at $3.00/$15.00. Google recommends Carbon for architecture, debugging and science, Neon for complex engineering, and Helium for high-volume work, subagents, computer use and code.
- **Context and thinking:** a unified 1M-token window, a 64K synchronous output limit, and five thinking levels: minimal, low, medium, high (the default) and xhigh.
- **Video and PDF:** video processing is set to "auto" by default, treating short clips statically and long videos in an agentic way; Google says this gives "up to 88% token savings on long recordings". PDFs are processed as page images (288 DPI) by default.
- **Free tier:** available at no charge, but Google's table marks free-tier content as used to improve its products ("Yes"); on the paid tier it says "No".
- **Search grounding:** 5,000 grounded requests a month free (shared across models), then $14 per 1,000.
- **Cache writes:** the pricing page notes that from 12 January 2027, cache writes on Gemini 4 models cost 1.25 times the base input rate, with cache reads at 0.05 times (see [our earlier report](/en/news/google-gemini-4-cache-write-pricing/)).

What we did not find on the pages we read: any benchmark results, an exact release time beyond the 18 December date, or confirmation of availability in the Gemini app, Search AI Mode or GitHub Copilot. We did not use third-party figures that circulated on launch day because Google's pages do not confirm them. We read these pages on 19 December 2026.

## Why it matters

For developers the practical change is a new default for high-volume and agent work at a known list price, with a free tier for testing. The price is identical to Hydrogen's, so any gain comes from the model rather than the bill; Google has not published numbers that let you judge that.

Two cost details deserve a check before migrating: the free tier's data-use terms differ from the paid tier, and the cache-write surcharge starting in January changes the maths for prompts that reuse a large cached context.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Capability and price statements are Google's own, taken from its documentation.
