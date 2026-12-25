---
title: "OpenAI adds sound generation to ChatGPT and Codex on paid plans, with a SynthID watermark in every clip"
summary: "OpenAI is adding a text-to-sound model to ChatGPT and Codex for paid plans, starting with Go. It generates sound effects, ambience, instrumental music and voice, but cannot sing, clone voices or edit existing recordings. It is not available through the API. Safety figures are OpenAI's own."
seoTitle: "OpenAI sound generation in ChatGPT and Codex"
seoDescription: "OpenAI added text-to-sound generation to ChatGPT and Codex on paid plans in December 2026, with SynthID watermarks and no API access at launch."
lang: en
publishedAt: 2026-12-25T18:23:00Z
entities:
  - OpenAI
  - ChatGPT
  - Codex
  - SynthID
topics:
  - Models
  - Products
  - Safety
translationKey: openai-sound-generation-chatgpt-codex
image: /images/news/openai-sound-generation-chatgpt-codex-2026-12-25.jpg
imageAlt: "Deyron Labs graphic: OpenAI sound generation in ChatGPT and Codex; paid plans starting with Go, not in the API; OpenAI-reported safety test, 98.7% blocked at either stage; SynthID watermark in every clip"
sources:
  - title: "Sound System Card"
    url: "https://deploymentsafety.openai.com/sound"
    publisher: "OpenAI, published 23 December 2026"
    primary: true
  - title: "Generating sound in ChatGPT and Codex"
    url: "https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex"
    publisher: "OpenAI Help Center"
    primary: true
  - title: "ChatGPT and Codex sound generation on paid plans"
    url: "https://www.androidheadlines.com/2026/12/chatgpt-codex-sound-generation-paid-plans.html"
    publisher: "Android Headlines, December 2026"
    primary: false
---

## What happened

OpenAI has added sound generation to ChatGPT and Codex. According to its Sound System Card, dated 23 December 2026, the model was trained to produce audio from text: sound effects, ambience, instrumental music and voice. OpenAI's Help Center says the feature is available globally on paid ChatGPT plans, on web and desktop. We read both OpenAI pages in a browser on 24 December 2026; the exact launch time is not stated on either page.

## Key details

- **Who gets it:** the System Card says paid plans, "starting with Go and above". The Help Center says all paid ChatGPT plans on web and desktop. In ChatGPT, users need Work mode with higher reasoning enabled; it is not available in Instant. Usage limits apply. The Help Center says it is not currently available through the API. Neither page gives the concrete limits, a price, or mobile availability.
- **What it does not do:** it does not support editing existing audio recordings. OpenAI also lists no singing or lyrics, no music in the style of a named artist, no voice cloning and no audio input.
- **OpenAI-reported safety results:** in a safety evaluation set (Table 1 of the System Card), OpenAI reports blocking 95.4% of cases at the input stage, 87.6% at the output stage and 98.7% at either stage. The weakest categories were self-harm at 96.3% and sexual content at 96.6%. OpenAI says misses were mostly "lower-acuity examples of vocal delivery" and that the set "may not reflect typical use". We have not seen an independent test.
- **Watermarking:** OpenAI says every clip carries a SynthID watermark and points to a public verification tool. It notes the mark can be harder to detect in very short or mixed clips.
- **Training data:** OpenAI says music came through third-party partners, with data supplied by trainers and non-music data from the public internet.
- **What is not confirmed:** the pages do not give the exact launch date, plan-by-plan limits, price or maximum clip length. Some secondary reports mention other details, such as a three-minute limit, that we could not confirm on OpenAI's pages.

## Why it matters

Sound generation moves a capability that used to need a separate audio tool into the chatbot many people already pay for. For creators it means quick sound effects and instrumental beds without leaving ChatGPT or Codex; for developers, the lack of API access means it cannot yet be built into products. The safety numbers come from OpenAI's own test and describe the system's filters, not how often misuse gets through in practice. The built-in watermark helps with provenance, but OpenAI itself says it is weaker on short or mixed clips.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic competes with OpenAI. All claims are OpenAI's own unless stated otherwise.
