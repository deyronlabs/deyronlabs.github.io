---
title: "OpenAI research shows a model steering an exploit live against a known NGINX flaw"
summary: "OpenAI described on 15 December 2026 controlled tests in which GPT-6 Cyber chose each next step while attacking an already patched NGINX HTTP/2 vulnerability, CVE-2026-123007. Operators should run NGINX 1.31.9 or 1.30.7."
seoTitle: "OpenAI test: AI-steered NGINX exploit"
seoDescription: "OpenAI's 15 Dec 2026 research on model-driven exploitation: patch NGINX CVE-2026-123007 with version 1.31.9 or 1.30.7."
lang: en
publishedAt: 2026-12-16T06:40:00Z
entities:
  - "OpenAI"
  - "NGINX"
  - "F5"
  - "GPT-6 Cyber"
topics:
  - "Security"
  - "Research"
  - "OpenAI"
translationKey: openai-dynamic-weird-machine-programming
image: /images/news/openai-dynamic-weird-machine-programming-2026-12-15.jpg
imageAlt: "Deyron Labs graphic: OpenAI research on a model-steered NGINX exploit; fixed in NGINX 1.31.9 and 1.30.7"
sources:
  - title: "Dynamic Weird Machine Programming"
    url: "https://openai.com/index/dynamic-weird-machine-programming"
    publisher: "OpenAI"
    primary: true
---

## What happened

On 15 December 2026 OpenAI researcher Dave Aitel described an approach in which a model decides the next step of an exploit while it runs, instead of following a fixed script.

## Key details

- **Test case:** a heap vulnerability in NGINX's HTTP/2 handling, CVE-2026-123007, which OpenAI says Ikotas Labs found using Codex.
- **Fix:** F5 patched it in NGINX Open Source 1.31.9 and 1.30.7.
- **Result:** on a loaded Rocky Linux test server, the scripted exploit failed in every observed run while the model-driven version achieved code execution in every run.
- **Conditions:** the method needs a working way to read memory, and the tests were controlled and guided by experts.
- **Advice from the authors:** upgrade, use AI-assisted triage, revisit severity scoring and move to memory-safe languages.

## Why it matters

A flaw rated as hard to exploit reliably may be less hard if software can adapt during the attack. If you run NGINX with HTTP/2, check your version.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
