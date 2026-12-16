---
title: "Perplexity releases Hydra 1 Flash, an open-weight 321B model trained to coordinate research agents"
summary: "On 16 December 2026 Perplexity described Hydra, a multi-agent reinforcement learning method, and published Hydra 1 Flash under the MIT license. The 321B mixture-of-experts model is post-trained from GLM-5.3-Flash. Perplexity reports 55.77% on Vals AI Legal Research Bench v2 at $0.09 a task, against 47.60% at $0.23 for the base."
seoTitle: "Perplexity Hydra 1 Flash: open 321B model"
seoDescription: "Perplexity's Hydra 1 Flash (16 Dec 2026): 321B MoE, MIT license, built from GLM-5.3-Flash, with lab-reported research benchmark gains."
lang: en
publishedAt: 2026-12-16T19:49:08Z
entities:
  - "Perplexity"
  - "Hydra"
  - "Hydra 1 Flash"
  - "GLM-5.3-Flash"
topics:
  - Models
  - Open weights
  - Agents
translationKey: perplexity-hydra-multi-agent-research-model
image: /images/news/perplexity-hydra-1-flash-open-weights-2026-12-16.jpg
imageAlt: "Deyron Labs graphic: Perplexity Hydra 1 Flash, 321B open-weight model under MIT license, 55.77% on Vals Legal Research Bench v2 at $0.09 a task"
sources:
  - title: "Hydra: multi-agent reinforcement learning for research (Perplexity, 16 December 2026)"
    url: "https://www.perplexity.ai/hub/blog/hydra-multi-agent-rl-for-research"
    publisher: "Perplexity"
    primary: true
  - title: "Hydra 1 Flash model card"
    url: "https://huggingface.co/perplexity-ai/hydra-1-flash"
    publisher: "Perplexity"
    primary: true
---

## What happened

On 16 December 2026 Perplexity published a post on Hydra, a method that trains a model to run several research agents together, and put the Hydra 1 Flash weights on Hugging Face.

## Key details

- **Model:** 321B parameters, mixture of experts with 8 of 288 experts active, post-trained from Z.ai's GLM-5.3-Flash. MIT license, FP8-GPTQ weights, served with vLLM or SGLang.
- **Legal research (Perplexity's figures):** 55.77% at $0.09 a task on Vals AI Legal Research Bench v2, against 47.60% at $0.23 for the base model.
- **Finance:** 63.52% at $0.06 on Finance Agent v2.1, against 60.59% at $0.07.
- **More agents:** on WANDR the score rises from 65.5% with one agent to 80.6% with four.
- **Training:** Perplexity cites about 43 trillion tokens of experiments over a month and a final run of about five days on 1,000 GB300 GPUs.
- **Not out yet:** the technical report is listed as coming soon.

## Why it matters

An open license on a model built for long research tasks lets teams run it on their own hardware, although 321B parameters needs a multi-GPU server. All scores and costs come from Perplexity and have not been reproduced by Deyron Labs. The model also shows US companies building on Chinese open weights.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
