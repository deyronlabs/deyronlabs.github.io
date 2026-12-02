---
title: "Ai2 releases DR Tulu 2, a 4B-parameter open deep research agent trained in simulated search environments"
summary: "Ai2 released DR Tulu 2 on 1 December 2026, a 4-billion-parameter open deep research agent trained with reinforcement learning in simulated search environments. Ai2 reports it leads open deep research agents on 9 of 10 benchmarks; the model weights, code and data are released."
seoTitle: "Ai2 DR Tulu 2: 4B open deep research agent"
seoDescription: "Ai2's DR Tulu 2 is a 4B open deep research agent trained in simulated search environments; Ai2 reports it leads open agents on 9 of 10 benchmarks."
lang: en
publishedAt: 2026-12-02T02:42:00Z
entities:
  - "Ai2"
  - "DR Tulu 2"
  - "DR-Anything"
  - "Tongyi DeepResearch"
  - "Qwen3.5-397B-A17B"
topics:
  - Models
  - Open-weight
  - Agents
translationKey: ai2-dr-tulu-2-open-deep-research-agent
sources:
  - title: "Introducing DR Tulu 2"
    url: "https://allenai.org/blog/dr-tulu2"
    publisher: "Ai2"
    primary: true
---
## What happened

On 1 December 2026, Ai2 released DR Tulu 2, an open deep research agent, together with DR-Anything, a framework for generating simulated search environments to train such agents. Ai2 says the 4-billion-parameter agent was trained with reinforcement learning in these simulated environments, without live web search APIs and without distillation. It is the second of four releases in Ai2's "Beyond the Model" event.

## Key details

- **Benchmarks, as reported by Ai2:** DR Tulu 2 sets a new state of the art among open deep research agents on 9 of 10 benchmarks and beats Tongyi DeepResearch with a page summarizer by 9.7 points on average. Its average of 49.3 is within 0.9 points of Qwen3.5-397B-A17B (50.2), a model with nearly 100 times as many total parameters. It trails Tongyi DeepResearch on BrowseComp-Plus by half a point (53.1 against 53.6).
- **Released:** model weights (huggingface.co/allenai/DR-Tulu2-4B), code (github.com/allenai/dr-tulu2), data, training infrastructure and environments, plus a tech report. Ai2's page does not name a license; check the model card before commercial use.

## Why it matters

Training search agents on live web APIs is costly and hard to reproduce. Ai2's approach, if it holds up, lets smaller groups train and study research agents with simulated search. The scores are Ai2's own and we found no independent evaluation yet, so treat the comparison with the 397B model as a claim to check.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Ai2 is not affiliated with Deyron Labs; benchmark results are Ai2's own.
