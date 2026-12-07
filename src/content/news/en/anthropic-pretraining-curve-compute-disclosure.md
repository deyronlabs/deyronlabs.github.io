---
title: "Anthropic publishes its pretraining-loss curve and says most Claude models released in 2026 used less than 1e26 FLOPs"
summary: "In an essay dated 4 December 2026, Anthropic's Jared Kaplan publishes the company's own pretraining-loss curve and says most Claude models released this year were trained with less than 1e26 FLOPs of compute. He argues pretraining loss alone is a weak basis for pacing the frontier and proposes combining several measures. Anthropic makes Claude."
seoTitle: "Anthropic: most 2026 Claude used <1e26 FLOPs"
seoDescription: "Anthropic's Jared Kaplan publishes a pretraining-loss curve and says most 2026 Claude models used under 1e26 FLOPs of training compute."
lang: en
publishedAt: 2026-12-07T22:06:00Z
entities:
  - Anthropic
  - Jared Kaplan
  - OpenAI
  - METR
  - Epoch AI
topics:
  - Safety
  - Policy
  - Research
translationKey: anthropic-pretraining-curve-compute-disclosure
image: /images/news/anthropic-pretraining-curve-compute-disclosure-2026-12-05.jpg
imageAlt: "Deyron Labs graphic: Anthropic essay publishes a pretraining-loss curve, says most 2026 Claude models used under 1e26 FLOPs, and says loss alone is a weak measure for pacing the frontier"
sources:
  - title: "Measuring model capabilities for pacing the frontier"
    url: "https://www.anthropic.com/research/measuring-capabilities-pacing-frontier"
    publisher: "Anthropic"
    primary: true
---

## What happened

On 4 December 2026 Anthropic published "Measuring model capabilities for pacing the frontier," an essay by Jared Kaplan, co-founder and Chief Science Officer. It responds to a recent OpenAI essay by Jakub Pachocki on using pretraining loss to pace frontier development, and it publishes Anthropic's own pretraining-loss curve. The page was read in a browser by our production workflow on 5 December 2026. Anthropic makes Claude, one of the AI tools used to draft this article, so everything below is Anthropic's own account and should be read with that in mind.

## Key details

- **Compute (Anthropic):** the essay says most of the Claude models Anthropic released this year were trained with less compute than 1e26 FLOPs, and in many cases considerably less.
- **The curve (Anthropic):** the figure covers Claude 1, Claude 3 Opus, Claude 3.5 Sonnet, Opus 4, Mythos Preview and internal models. Anthropic notes each lab measures loss on its own codebase, so scales are not comparable between labs.
- **Loss versus capability (Anthropic):** using Anthropic's internal version of the Epoch Capabilities Index, Claude 3.5, 3.6 and 3.7 Sonnet have almost identical pretraining loss but score 130, 133 and 140. The essay also cites OpenAI loss figures of about 0.904 (GPT-4o and o1), 0.902 (o3) and about 0.876 (GPT-4.5), and cites METR as saying OpenAI's loss has fallen roughly 4 to 10 times faster since 2026 without a comparable acceleration in the public index.
- **Proposal (Anthropic):** the essay argues loss does not capture reinforcement learning, can be gamed, and could push labs toward more RL. It suggests combining post-training capability indices, the ability to evade monitors, and how much AI accelerates AI research, plus embedded evaluators.
- **Not in the essay:** it does not launch a model, does not propose a specific compute threshold, and does not give per-model compute figures. The internal models are unreleased and unnamed.
- **Not independently verified:** the figures come from Anthropic and from the labs and groups it cites; we found no outside check.

## Why it matters

Pacing rules for frontier AI need a measurable trigger, and compute and pretraining loss are the two most discussed. Anthropic's statement that most of its 2026 models used under 1e26 FLOPs is a concrete data point for anyone debating compute-based thresholds, while its example of near-identical loss with rising capability scores argues those thresholds can miss progress made after pretraining. Because Anthropic is both the author and one of the labs being measured, readers should look for outside evaluation before treating the numbers as settled.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic is the author of the essay described and the maker of Claude. All figures are Anthropic's own or attributed to the sources it cites.
