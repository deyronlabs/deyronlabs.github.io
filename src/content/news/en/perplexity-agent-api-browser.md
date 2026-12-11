---
title: "Perplexity adds a browser tool to its Agent API"
summary: "On 10 December 2026 Perplexity added a Chromium browser to its Agent API, so agents can click, fill forms and read pages that search and fetch cannot reach. Browser use is included in sandbox pricing, according to Perplexity."
seoTitle: "Perplexity Agent API gets a browser"
seoDescription: "Perplexity added a Chromium browser tool to its Agent API on 10 December 2026, with no separate browser fee."
lang: en
publishedAt: 2026-12-11T07:00:00Z
entities:
  - "Perplexity"
topics:
  - Agents
  - Products
  - API
translationKey: perplexity-agent-api-browser
image: /images/news/perplexity-agent-api-browser.jpg
imageAlt: "Deyron Labs graphic: Perplexity Agent API browser tool, 23 browser functions, included in sandbox pricing"
sources:
  - title: "Introducing the browser in the Agent API"
    url: "https://www.perplexity.ai/hub/blog/introducing-the-browser-in-the-agent-api"
    publisher: "Perplexity, 10 December 2026"
    primary: true
---

## What happened

Perplexity added a browser tool to its Agent API on 10 December 2026.

## Key details

- **How it works:** the model writes short scripts to navigate, click and fill forms, mostly using the page's accessibility tree rather than screenshots. There are 23 browser functions and a live view link.
- **Default:** included in the high, xhigh and ultra effort levels; custom requests add a `browser` tool.
- **Price:** no separate browser fee; use is part of sandbox pricing.
- **Perplexity's own benchmark:** on 200 live-site tasks (BU Bench V2.1) it reports 75.1% with GPT-6.2 Sol, against 66.5% for OpenAI's computer use. These results are not independently checked.

## Why it matters

Developers building agents get web interaction without running their own browser. An agent that can fill forms can also act wrongly on a real site, so limit its steps and keep sensitive accounts out of reach.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
