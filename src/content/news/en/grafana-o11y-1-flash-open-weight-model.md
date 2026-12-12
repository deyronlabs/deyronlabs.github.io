---
title: "Grafana Labs releases O11y-1 Flash, an open-weight model for observability tasks"
summary: "Grafana Labs released O11y-1 Flash on 10 December 2026, a fine-tune of Qwen3.8-27B under Apache 2.0, plus Gavel decision models that judge agent results. The company reports 81.3% on o11y-bench against 64.1% for the best listed Qwen3.8-27B result."
seoTitle: "Grafana releases open-weight O11y-1 Flash"
seoDescription: "Grafana Labs released O11y-1 Flash, a Qwen3.8-27B fine-tune under Apache 2.0, on 10 December 2026 and reports 81.3% on o11y-bench."
lang: en
publishedAt: 2026-12-12T17:30:00Z
entities:
  - Grafana Labs
  - O11y-1 Flash
  - Gavel-1
  - Qwen3.8-27B
topics:
  - Models
  - Open weights
  - Agents
translationKey: grafana-o11y-1-flash-open-weight-model
image: /images/news/grafana-o11y-1-flash-open-weight-model-2026-12-12.jpg
imageAlt: "Deyron Labs graphic: Grafana O11y-1 Flash open-weight model; 81.3% versus 64.1% on o11y-bench, company figures"
sources:
  - title: "Grafana Labs introduces specialized open-weight and decision models"
    url: "https://grafana.com/press/2026/12/10/grafana-labs-introduces-specialized-open-weight-and-decision-models/"
    publisher: "Grafana Labs"
    primary: true
---

## What happened

On 10 December 2026, Grafana Labs announced O11y-1 Flash, an open-weight model for observability work such as building dashboards, writing queries and investigating incidents. It also announced the Gavel-1 family of decision models, which judge whether an AI agent did what the user asked.

## Key details

- **O11y-1 Flash:** fine-tuned from Qwen3.8-27B on 11,976 assistant-turn examples, released under Apache 2.0, downloadable in BF16 and FP8 versions. It can connect to a stack through the open-source Grafana MCP server.
- **Benchmark (Grafana's figures):** 52 of 64 tasks on o11y-bench, or 81.3%, compared with 41 of 64, or 64.1%, for the best Qwen3.8-27B result on the official leaderboard.
- **Gavel-1:** in private preview in Grafana Cloud. Gavel-1 Flash and Gavel-1 Nano have open weights on Hugging Face; the announcement does not name their license.
- **Judge test:** on Grafana's internal JudgeBench, Gavel-1 scored 88 against 66 for the previous decision model, at about a quarter of the cost per session.
- **Price:** the announcement gives none.

## Why it matters

A small specialised model that runs on your own hardware could handle routine monitoring queries without sending operational data to an outside provider. The scores come from the vendor, one of the tests is internal, and the results have not been independently verified, so test it on your own dashboards and incidents first.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
