---
title: "NVIDIA releases Nemotron 3.5 Decision, an 8B open-weight model for agent decisions"
summary: "NVIDIA published Nemotron 3.5 Decision on 15 December 2026, an 8.49 billion parameter model with downloadable weights that returns fast decisions for AI agents. NVIDIA reports a median of about 18 milliseconds per decision on one RTX PRO 6000 card."
seoTitle: "Nemotron 3.5 Decision: NVIDIA's open 8B model"
seoDescription: "NVIDIA's Nemotron 3.5 Decision (15 Dec 2026) is an 8.49B open-weight model for agent decisions, about 18 ms median on one GPU."
lang: en
publishedAt: 2026-12-16T19:50:08Z
entities:
  - "NVIDIA"
  - "Nemotron 3.5 Decision"
  - "Hugging Face"
topics:
  - "Open weights"
  - "Models"
  - "Agents"
translationKey: nvidia-nemotron-3-5-decision
image: /images/news/nvidia-nemotron-3-5-decision-2026-12-15.jpg
imageAlt: "Deyron Labs graphic: NVIDIA Nemotron 3.5 Decision, 8.49B parameters, open weights, about 18 ms median per decision"
sources:
  - title: "NVIDIA Nemotron 3.5 Decision brings fast, accurate decisions to AI agents"
    url: "https://developer.nvidia.com/blog/nvidia-nemotron-3-5-decision-brings-fast-accurate-decisions-to-ai-agents/"
    publisher: "NVIDIA"
    primary: true
  - title: "NVIDIA-Nemotron-3.5-Decision-8B model card"
    url: "https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16"
    publisher: "Hugging Face"
    primary: true
---

## What happened

On 15 December 2026 NVIDIA released Nemotron 3.5 Decision, a compact model that makes decisions inside AI agent workflows, such as screening inputs or checking for sensitive data.

## Key details

- **Size and base:** 8.49 billion parameters, built on NVIDIA's Nemotron-Labs-Diffusion-8B, which uses the Ministral 3 architecture.
- **License:** OpenMDW 1.1 on the model card; the base model is also covered by the NVIDIA Nemotron Open Model License.
- **Context:** 131,072 tokens; longer inputs are rejected.
- **Speed:** about 18 milliseconds median per decision on one RTX PRO 6000, as reported by NVIDIA.
- **Benchmark:** 66 on the Artificial Analysis Decision Index v2.1. The card says this score is for the NVFP4 build in throughput mode, not for the BF16 weights.
- **Partner reports:** Thoughtworks found 59 of 66 hidden prompt injections in a banking test; SAP reports 98.7% across 4,062 decisions.
- **Caveats:** the confidence value is not a calibrated probability, and NVIDIA says the model does not replace dedicated safety or guardrail models.

## Why it matters

It arrived the same day as Google's Gemini Decision 2, but with weights that teams can run on their own hardware. That matters where data cannot leave the company. The partner figures come from their own tests, so anyone adopting it should repeat them on their own cases.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
