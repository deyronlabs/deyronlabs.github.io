---
title: "OpenAI reports a median ChatGPT or Codex query used 0.33 Wh of electricity and 0.002 mL of on-site water in July"
summary: "OpenAI published per-query estimates for July 2026: a median of 0.33 watt-hours and 0.002 mL of on-site water, but averages of 2.9 watt-hours and 0.97 mL. The figures cover inference only, not training or API traffic, and are OpenAI's own measurements."
seoTitle: "OpenAI: 0.33 Wh per median ChatGPT query"
seoDescription: "OpenAI's 9 Dec 2026 report puts a median ChatGPT or Codex query at 0.33 Wh and 0.002 mL of on-site water; the average is 2.9 Wh."
lang: en
publishedAt: 2026-12-10T06:30:00Z
entities:
  - OpenAI
  - ChatGPT
  - Codex
topics:
  - Research
  - Hardware
  - OpenAI
translationKey: openai-chatgpt-water-electricity-per-query
image: /images/news/openai-chatgpt-water-electricity-per-query-2026-12-09.jpg
imageAlt: "Deyron Labs graphic: OpenAI says a median ChatGPT or Codex query used 0.33 Wh and 0.002 mL on-site water in July 2026; average 2.9 Wh; inference only"
sources:
  - title: "How much water and electricity does AI use?"
    url: "https://openai.com/index/how-much-water-and-electricity-does-ai-use/"
    publisher: "OpenAI"
    primary: true
  - title: "Inference Water and Energy Use (PDF)"
    url: "https://cdn.openai.com/pdf/inference-energy-and-water-use.pdf"
    publisher: "OpenAI"
    primary: true
---

## What happened

On 9 December 2026 OpenAI published estimates of the electricity, water and emissions behind ChatGPT and Codex queries, based on July 2026 data. It says one query includes all steps, such as web searches, images and audio, plus cooling and spare equipment.

## Key details

- **Electricity per query:** median 0.33 Wh, average 2.9 Wh, 90th percentile 2.7 Wh. A small share of long, demanding jobs pulls the average above the 90th percentile.
- **On-site water:** median 0.002 mL, average 0.97 mL, 90th percentile 1.0 mL.
- **Water used to make the electricity (U.S. sites only):** median 0.91 mL, average 11 mL. This is far larger than the on-site figure.
- **Emissions (U.S. sites only, local grid):** median 0.15 g CO2e, average 1.5 g.
- **Trend:** from March to July average electricity per query fell 27% and on-site water 49%, which OpenAI attributes mostly to software.
- **Left out:** model training, API traffic, data center construction and chip manufacturing. The sample covers just over a quarter of OpenAI's inference capacity. OpenAI does not give a total footprint.

## Why it matters

Anyone comparing "water per prompt" claims now has a first-party number, and also a warning about which one to quote. The median describes a typical short request. The average, about nine times higher for electricity, reflects heavy agent and coding work. Because the report has no totals and no independent audit that we know of, it cannot show how much electricity or water OpenAI uses overall or what that does to a particular town's supply.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
