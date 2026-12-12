---
title: "Google will charge 1.25x the input rate for Gemini 4 cache writes from 12 January 2027"
summary: "A Gemini API changelog entry dated 11 December 2026 says cache writes on all Gemini 4 models will cost 1.25 times the service tier's base input rate from 12 January 2027, with a default minimum five-minute time to live for the 95% cached-read discount. An opt-out is described."
seoTitle: "Gemini 4 cache writes cost 1.25x from Jan 12"
seoDescription: "From 12 January 2027 Google will bill Gemini 4 cache writes at 1.25x the base input rate, per the Gemini API changelog dated 11 December 2026."
lang: en
publishedAt: 2026-12-12T06:54:00Z
entities:
  - "Google"
  - "Gemini 4"
  - "Gemini API"
  - "Google AI Studio"
topics:
  - Pricing
  - Models
  - Products
translationKey: google-gemini-4-cache-write-pricing
image: /images/news/google-gemini-4-cache-write-pricing-2026-12-12.jpg
imageAlt: "Deyron Labs graphic: Gemini 4 cache writes will cost 1.25x the base input rate from 12 January 2027, according to Google's Gemini API changelog"
sources:
  - title: "Gemini API changelog, 11 December 2026"
    url: "https://aistudio.google.com/docs/changelog"
    publisher: "Google AI Studio"
    primary: true
---

## What happened

Google's Gemini API changelog, in an entry dated 11 December 2026, announces a change to how caching is billed on Gemini 4. It takes effect on 12 January 2027.

## Key details

- **Cache writes:** in Google's words, "cache writes on all Gemini 4 models cost 1.25x your service tier's base input rate".
- **Time to live:** a default minimum of five minutes applies for the 95% discount on cached reads.
- **Opt-out:** the entry describes how to opt out ahead of the change. Read it before deciding, as opting out may affect the discount you get.
- **Not checked:** we did not read the separate pricing page, so we give no dollar figures per model.

## Why it matters

Whether this costs you more depends on how often a cached prompt is reused. A write costs a quarter more than ordinary input, while each cached read is billed at a steep discount, so prompts reused even once within the cache window can still come out ahead, and one-off long prompts would pay more. If you run Gemini 4 in production, check your cache hit rate before 12 January.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic is a competitor of Google.
