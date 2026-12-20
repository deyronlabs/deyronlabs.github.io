---
title: "Thinking Machines Lab opens Inkling Interaction, a real-time voice, video and screen model, to a free US-only playground"
summary: "On 17 December 2026 Thinking Machines Lab opened a public playground for Inkling Interaction, a full-duplex model for live voice, video and screen with about 410B total and 11.6B active parameters. The playground is free for US adults with a verified payment method; the API is limited to design partners and no weights are mentioned."
seoTitle: "Inkling Interaction: real-time model, US test"
seoDescription: "Thinking Machines Lab opened Inkling Interaction on 17 Dec 2026: ~410B parameters, free US playground, API for design partners only."
lang: en
publishedAt: 2026-12-20T20:00:00Z
entities:
  - Thinking Machines Lab
  - Inkling Interaction
  - Inkling 2
  - Gemini 4 Live
  - GPT-Live-1
  - Grok Voice 3
  - Artificial Analysis
topics:
  - Models
  - Voice
translationKey: thinking-machines-inkling-interaction
image: /images/news/thinking-machines-inkling-interaction-2026-12-20.jpg
imageAlt: "Deyron Labs graphic: Inkling Interaction has about 410B total and 11.6B active parameters, a free US-only playground with 15 sessions a day of up to 6 minutes, and an API for design partners only"
sources:
  - title: "Introducing Inkling Interaction"
    url: "https://thinkingmachines.ai/news/inkling-interaction/"
    publisher: "Thinking Machines Lab"
    primary: true
  - title: "Thinking Machines Lab launches Inkling Interaction for real-time AI"
    url: "https://www.unite.ai/thinking-machines-lab-launches-inkling-interaction-for-real-time-ai/"
    publisher: "Unite.AI"
    primary: false
---

## What happened

On 17 December 2026, Thinking Machines Lab published "Introducing Inkling Interaction" and opened a public playground for the model. Inkling Interaction is a full-duplex model, meaning it can listen and speak at the same time, for real-time voice, video and screen input. The lab says it follows a research preview of "interaction models" from May and that it can fork parallel branches for agentic tasks and merge the results back into the conversation.

Access is narrow. The playground is free in the United States for users aged 18 or older, who must verify a payment method (a hold may appear on the card, but the page says no charge is made). The Interaction API is a preview for a small group of design partners, with a public waitlist; the lab says it plans to open it "to everyone in the coming months". The post does not mention open weights.

## Key details

- **Size:** the lab gives "~410B total and ~11.6B active parameters". The model belongs to its Inkling 2 family.
- **Changes versus the preview (lab-reported):** the audio token rate was halved from 20 Hz to 10 Hz, and full-duplex pretraining data grew four times, to 400B tokens.
- **Playground limits:** up to 15 sessions a day, each up to 6 minutes; some features are unavailable on mobile; sessions are recorded and may be reviewed, which the lab says is not used for training. Artifacts cannot be exported.
- **Lab-reported benchmarks** (two figures per row: standalone / with an Inkling 2 backend): Artificial Analysis Speech to Speech Index 86.9 / 87.4, against 86.6 for Gemini 4 Live; τ-Voice 2.0 78.9 / 88.4, against 80.4 for GPT-Live-1; Big Bench Audio 97.7 / 99.1, against 98.5 for Grok Voice 3.
- **Latency:** about 0.55 seconds to first audio in standalone mode; the lab lists Gemini 4 Live as faster at 0.41 seconds. For live translation (mTEDx) it reports the shortest delay of the models tested, while saying Gemini 4 Live Translate scores slightly higher on quality.
- **Caveats the lab lists:** it often waits for the user to finish speaking before calling tools; standalone mode can lose track in long chains of dependent tool calls; the playground samples video at 1 frame per second and can miss fast events; it can hallucinate text that is only roughly legible. MCP access is API-only. The lab says some benchmarks were run by the lab itself and some competitor scores were not published.
- **Not stated:** API pricing, a date for general API availability beyond "the coming months", and any open-weight plan.

## Why it matters

Real-time voice and video models are now a crowded category: OpenAI, Google and xAI all have live models, and the lab's own table shows Inkling Interaction ahead on some tests and behind on others. For ordinary users the practical point is limited reach: only US adults can try it, for six-minute sessions, and developers outside the design-partner group have to wait for the API.

Treat the numbers as the lab's. The comparison models and some scores were selected and, in part, run by the lab, and independent evaluations had not been checked when this article was written.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic is not a party to this announcement. Performance claims are Thinking Machines Lab's own unless stated otherwise. The lab's page was read on 20 December 2026 through a text conversion, so layout and any tables or footnotes were not seen directly; the figures above come from that text. Playground access and API availability were not tested.
