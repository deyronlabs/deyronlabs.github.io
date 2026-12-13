---
title: "Google DeepMind presents CANOS models that cut simulated power line overloads in milliseconds"
summary: "On 11 December 2026, Google DeepMind described CANOS-PST and CANOS-Switch, two models that suggest grid adjustments to relieve congestion. In simulations they reduced line overloads by 31% and 21%. They are not deployed in control rooms."
seoTitle: "DeepMind CANOS models target grid congestion"
seoDescription: "Google DeepMind's CANOS models cut line overloads by 31% and 21% in simulations reported on 11 December 2026. They are not yet deployed."
lang: en
publishedAt: 2026-12-13T06:28:00Z
entities:
  - Google DeepMind
  - CANOS-PST
  - CANOS-Switch
topics:
  - Research
  - Science
  - Models
translationKey: google-deepmind-canos-grid-congestion-models
image: /images/news/google-deepmind-canos-grid-congestion-models-2026-12-13.jpg
imageAlt: "Deyron Labs graphic: DeepMind CANOS grid models; 31% and 21% fewer line overloads in simulations"
sources:
  - title: "CANOS-PST and CANOS-Switch: easing power grid congestion"
    url: "https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/"
    publisher: "Google DeepMind"
    primary: true
---

## What happened

On 11 December 2026, Google DeepMind's Energy Grids Team presented CANOS-PST and CANOS-Switch, two machine learning models that help grid operators relieve congestion on transmission lines. The company says they produce answers in milliseconds.

## Key details

- **CANOS-PST** adjusts phase-shifting transformers to steer power flow. On a synthetic network with more than 1,000 substations and 29 such transformers, it cut total line overloads by 31%, matching a traditional optimizer while running two to three orders of magnitude faster.
- **CANOS-Switch** opens or closes switches inside substations. On a similar network with 15 switches it cut overloads by 21%, compared with 10% for a fast approximate solver and 20% for a slower, accurate optimizer.
- **Method:** both pair a graph neural network with a differentiable power flow solver so that predictions stay physically valid.
- **Limits:** all results are Google's own simulations. The two models control their equipment separately, while real control rooms coordinate several types at once.
- **Availability:** not deployed. Google says domain experts must test either model offline and against live operations first.

## Why it matters

Congestion raises electricity costs and can slow the connection of new supply and demand. Faster optimisation could let operators check more options in real time, but nothing here shows the models work on a live grid yet.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
