---
title: "Ai2 releases Olmicro, five fully open small language models from 275M to 2.7B parameters"
summary: "The Allen Institute for AI (Ai2) released Olmicro on 30 November 2026: five base models of 275M, 450M, 810M, 1.4B and 2.7B parameters that mix Gated DeltaNet and full-attention layers. Ai2 publishes training data, code, evaluations and 1,707 intermediate checkpoints. The model license was not stated in the pages we read."
seoTitle: "Ai2 Olmicro: open 275M to 2.7B models"
seoDescription: "Ai2 released Olmicro on 30 Nov 2026: five open hybrid models from 275M to 2.7B parameters with data, code and 1,707 checkpoints."
lang: en
publishedAt: 2026-12-01T03:02:00Z
entities:
  - Ai2
  - Allen Institute for AI
  - Olmicro
  - SmolLM3
topics:
  - Models
  - Open-weight
  - Research
translationKey: ai2-olmicro-small-hybrid-models
image: /images/news/ai2-olmicro-small-hybrid-models-2026-12-01.jpg
imageAlt: "Deyron Labs graphic: Ai2 Olmicro, five open models from 275M to 2.7B parameters, 2.7B scores 56.5 vs 56.7 for SmolLM3 3B on OlmoBaseEval as reported by Ai2, 1,707 checkpoints released"
sources:
  - title: "Introducing Olmicro: Small, efficient hybrid models built in the open"
    url: "https://allenai.org/blog/olmicro"
    publisher: "Ai2, 30 November 2026"
    primary: true
  - title: "Olmicro: Scaling Down to Accelerate the Science of Language Models"
    url: "https://allenai.org/papers/olmicro"
    publisher: "Ai2 technical report (first ~40,000 characters read)"
    primary: true
---

## What happened

Ai2 announced Olmicro on 30 November 2026, a family of five fully open base language models built to make language-model research cheaper to run. Ai2 also published a technical report, model collection and code on Hugging Face and GitHub.

## Key details

- **Sizes:** 275M, 450M, 810M, 1.4B and 2.7B parameters. The report's table gives 275.5M, 454.2M, 810.4M, 1.42B and 2.69B total parameters.
- **Architecture:** per Ai2, 80% Gated DeltaNet layers and 20% full attention (a 4:1 ratio) with no positional encodings. At a 65,536-token context, Ai2 says memory for context is 1.55 GiB, against 7.50 GiB for an all-attention model.
- **What is released:** 1,707 intermediate checkpoints, training data, code and evaluations. Ai2 also links an SFT dataset.
- **Reported results (Ai2's own numbers, not independently verified):** the 2.7B model averages 56.5 on OlmoBaseEval, against 56.7 for SmolLM3 3B; Ai2's comparison lists 5.27T and 11.2T training tokens for the two. After reinforcement learning, MATH-500 for the 2.7B model goes from 37.4% to 77.3% and AIME 2026 from 1.5% to 14.5%; with supervised fine-tuning it reaches 35% on AIME 2026.
- **Training recipe (technical report):** pretraining at 2,000 tokens per non-embedding parameter, then 100B mid-training tokens and 100B long-context tokens.
- **Not stated:** the license of the model weights did not appear in the blog post or in the part of the report we read, and we did not open the Hugging Face model cards.

## Why it matters

Small models that are fully open, with data and intermediate checkpoints, let researchers and hobbyists study training and run experiments on modest hardware. Check the license on the Hugging Face cards before using the models commercially, and treat the benchmark figures as Ai2's until others reproduce them.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. The blog post was read on allenai.org on 1 December 2026.
