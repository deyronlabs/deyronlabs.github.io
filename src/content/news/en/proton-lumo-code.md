---
title: "Proton launches Lumo Code, a coding agent for the terminal, and an API for its Lumo models"
summary: "On 10 December 2026 Proton released Lumo Code, a coding agent for macOS, Windows and Linux, and the Lumo API. Proton calls both open source and says requests are never used for training. Lumo Code needs an API key, and API prices start at $0.25 per million input tokens."
seoTitle: "Proton launches Lumo Code and Lumo API"
seoDescription: "Proton released the Lumo Code agent and Lumo API on 10 December 2026, with API prices from $0.25 per million input tokens."
lang: en
publishedAt: 2026-12-11T07:00:00Z
entities:
  - "Proton"
  - "Lumo Code"
  - "Lumo"
topics:
  - Coding
  - Agents
  - Products
  - Pricing
translationKey: proton-lumo-code
image: /images/news/proton-lumo-code.jpg
imageAlt: "Deyron Labs graphic: Proton Lumo Code, a coding agent for macOS, Windows and Linux, with Lumo Lite at $0.25 and Lumo Max at $1.50 per million input tokens"
sources:
  - title: "Lumo Code and API: Private AI for coding and building"
    url: "https://proton.me/blog/lumo-code-api"
    publisher: "Proton, 10 December 2026"
    primary: true
---

## What happened

Proton announced Lumo Code, a coding agent that works on your project files, and the Lumo API, an OpenAI-compatible endpoint, on 10 December 2026.

## Key details

- **What it does:** Lumo Code edits files, runs commands and tests, and shows changes for review. It reads and writes only inside the folder it was started in.
- **Controls:** a read-only Plan mode, an approve-each-change mode and a signed activity record that can be checked with `lumo verify`.
- **Compatibility:** it reads `AGENTS.md` or `CLAUDE.md` and supports Skills, hooks and MCP servers.
- **Models:** Lumo 2.0 Max by default; Anthropic, OpenAI or local models (Ollama, LM Studio) can be connected.
- **API prices per million tokens:** Lumo Lite $0.25 input and $1 output; Lumo Max $1.50 input and $5 output.
- **Plans per month:** Basic from $9.99, Plus from $19.99, Ultra from $39.99 with $50 in API credits. On the free tier Lumo Code requires an API key.
- **Privacy (Proton's claims):** infrastructure in Switzerland and the EU, and requests never used to train models. Requests sent to another provider follow that provider's policy.
- **Open source:** Proton describes both as open source; the announcement as we read it does not name the license, and gives no benchmarks.

## Why it matters

It adds a privacy-focused option to the crowded field of coding agents. The privacy promise applies to Proton's own models: if you plug in a third-party model, your code goes to that company. Check the license before building on the code.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
