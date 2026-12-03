---
title: "Ai2 releases MolmoWeb 2, open visual web agents it says score 75.3% on Online-Mind2Web"
summary: "On 2 December 2026 the Allen Institute for AI (Ai2) released MolmoWeb 2, a family of open visual web agents built on Qwen3.5 in three sizes up to 27B. Ai2 reports 75.3% task success for the 27B model on Online-Mind2Web. Weights, training data and code are published; the licence is not stated in the post."
seoTitle: "Ai2 MolmoWeb 2: 75.3% on Online-Mind2Web"
seoDescription: "Ai2 released MolmoWeb 2 on 2 December 2026, open web agents up to 27B; it reports 75.3% on Online-Mind2Web. Weights and data are public."
lang: en
publishedAt: 2026-12-03T01:30:00Z
entities:
  - Ai2
  - MolmoWeb 2
  - Qwen3.5
topics:
  - Models
  - Open-weight
  - Agents
translationKey: ai2-molmoweb-2-open-visual-web-agents
image: /images/news/ai2-molmoweb-2-open-visual-web-agents-2026-12-03.jpg
imageAlt: "Deyron Labs graphic: Ai2 MolmoWeb 2 open visual web agents, 27B scores 75.3 percent on Online-Mind2Web, 46.0 percent on Odysseys, figures reported by Ai2, weights and data public"
sources:
  - title: "Introducing MolmoWeb 2: Advancing open visual web agents with reinforcement learning"
    url: "https://huggingface.co/blog/allenai/molmoweb2"
    publisher: "Ai2 on Hugging Face"
    primary: true
---

## What happened

On 2 December 2026 Ai2 released MolmoWeb 2, a family of open visual web agents trained with reinforcement learning for long browsing tasks. It is built on Qwen3.5 and comes in three sizes, from a 4B model to a 27B model. We read Ai2's post on 3 December 2026. The benchmark results are Ai2's own.

## Key details

- **Online-Mind2Web:** the 27B model reaches 75.3% task success, up from 64.8% before reinforcement learning. Ai2 lists GLM-5.3-Flash at 70.7% and Claude Opus 4.6 at 65.8% on the same benchmark. The 4B model reaches 60.3%.
- **Odysseys:** the 27B model perfectly completes 46.0% of tasks, up from 37.8%; Ai2 lists Claude Opus 4.6 at 44.5%.
- **WebVoyager:** 94.2%, versus 95.4% for GLM-5.3-Flash.
- **Refusals:** on WebTailBench-Refusals the model refuses 95.5% of harmful requests, up from 61.9%.
- **What is released:** model weights and training data on Hugging Face, a technical report, the data-generation pipeline, training code and evaluation harness on GitHub, and a live demo.
- **Not stated:** the licence in the post (Ai2 points to the Hugging Face collection and GitHub repository), and which comparison models were run by Ai2 versus reported elsewhere.

## Why it matters

Open web agents that publish their training data and code let others check and build on the result, which closed browsing agents do not allow. The comparisons are Ai2's own and cover a small set of benchmarks, so the headline gap over other models should be treated as a claim to test. Anyone planning to use the model should read the licence in the repository first.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic made Claude Opus 4.6, which Ai2 uses as a comparison. All claims are Ai2's own unless stated otherwise.
