---
title: "OpenAI's GPT-Live-1.2 adds full-duplex video to its voice models and is rated High for biology and chemistry"
summary: "OpenAI's system card and API guide describe GPT-Live-1.2, the first model in its GPT-Live voice family with native full-duplex video. It is the default voice in ChatGPT and Codex for paid plans and is available in the API; the audio-only GPT-Live-1.2 Quip is not. OpenAI rates GPT-Live-1.2 High for biological and chemical capability."
seoTitle: "GPT-Live-1.2: voice with video, High bio/chem"
seoDescription: "OpenAI's GPT-Live-1.2 is its first voice model with native full-duplex video, in ChatGPT and the API, and the first GPT-Live rated High for bio/chem."
lang: en
publishedAt: 2026-12-20T21:00:00Z
entities:
  - OpenAI
  - GPT-Live-1.2
  - GPT-Live-1.2 Quip
  - GPT-Live-1.1
  - ChatGPT
  - Codex
topics:
  - Models
  - Products
  - Safety
  - OpenAI
  - Voice
translationKey: openai-gpt-live-1-2
image: /images/news/openai-gpt-live-1-2-2026-12-19.jpg
imageAlt: "Deyron Labs graphic: OpenAI GPT-Live-1.2 is the first GPT-Live voice model with native full-duplex video; default voice in ChatGPT and Codex for paid plans, in the API, rated High for biological and chemical capability"
sources:
  - title: "GPT-Live-1.2 system card"
    url: "https://deploymentsafety.openai.com/gpt-live-1-2"
    publisher: "OpenAI"
    primary: true
  - title: "Live API guide (gpt-live-1.2)"
    url: "https://developers.openai.com/api/docs/guides/live"
    publisher: "OpenAI developer docs"
    primary: true
---

## What happened

OpenAI has published a system card and an API guide for GPT-Live-1.2 and GPT-Live-1.2 Quip, which it calls its latest voice models. They follow GPT-Live-1.1 and GPT-Live-1.1 Quip. According to OpenAI, GPT-Live-1.2 is the first model in the family with native support for full-duplex video, meaning it can listen, speak and take in a live video feed at the same time. Quip is audio-only.

We read both pages on 19 December 2026. We did not read OpenAI's launch post or its GPT-Live pricing page, and neither page we read gives a release date.

## Key details

- **ChatGPT and Codex:** per OpenAI, GPT-Live-1.2 is the default voice for Plus, Pro, Business and Enterprise users in ChatGPT and Codex, and it powers calls with a Dot. Live video and screen sharing are available in the iOS and Android apps.
- **Free and Go plans:** GPT-Live-1.2 Quip is the default voice for these plans.
- **API:** developers can use `gpt-live-1.2`, including video. Quip is not in the API.
- **Design:** the voice "frontend" that listens and speaks delegates to a separate backend model; OpenAI says the frontend does not call tools directly.
- **Safety rating:** under OpenAI's Preparedness Framework, GPT-Live-1.2 is rated High for biological and chemical capability. OpenAI says it is the first GPT-Live model to reach High in any category. Quip is rated below High, and both models are below High for cybersecurity and AI self-improvement.
- **Billing:** OpenAI says billing is per session plus a separate charge for the backend. We did not read the rate card.

Figures that circulated on social media and in newsletters, such as an hourly price, a tau-Voice score and a time-to-first-audio figure, were not confirmed on the OpenAI pages we read, so we have left them out.

## Why it matters

Adding live video to a voice model that is the default in a consumer app puts camera and screen input in front of a very large audience. For developers, it is the first GPT-Live version they can call with video.

The safety rating is the less obvious change. A High rating for biological and chemical capability in a voice model is a first for this family, and it comes from OpenAI's own evaluation; there is no independent assessment in the material we read. Teams building on the API should read the system card's mitigations and the pricing page before planning production use.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Product and safety statements are OpenAI's own, taken from its documentation.
