---
title: "NVIDIA releases Nemotron Cascade 3, a 30B open-weight model that activates about 3B parameters for coding agents"
summary: "NVIDIA has published Nemotron-Labs-Cascade-3-30B-A3B on Hugging Face under the OpenMDW 1.1 license. The mixture-of-experts model has about 30 billion parameters and activates about 3 billion. NVIDIA reports 75.7 on SWE-bench Verified and 85.3 on Terminal-Bench 2.1."
seoTitle: "NVIDIA Nemotron Cascade 3: open 30B for coding"
seoDescription: "NVIDIA's Nemotron Cascade 3 is an open-weight 30B MoE with about 3B active parameters; NVIDIA reports 85.3 on Terminal-Bench 2.1."
lang: en
publishedAt: 2026-12-21T06:00:00Z
entities:
  - "NVIDIA"
  - "Nemotron Cascade 3"
  - "Hugging Face"
topics:
  - Models
  - Open weights
  - Coding
  - Agents
translationKey: nvidia-nemotron-cascade-3-open-coding-model
image: /images/news/nvidia-nemotron-cascade-3-open-coding-model-2026-12-18.jpg
imageAlt: "Deyron Labs graphic: NVIDIA Nemotron Cascade 3, about 30B total and 3B active parameters, OpenMDW 1.1 license, 85.3 on Terminal-Bench 2.1 as reported by NVIDIA"
sources:
  - title: "Nemotron-Labs-Cascade-3-30B-A3B (model card)"
    url: "https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B"
    publisher: "NVIDIA on Hugging Face"
    primary: true
  - title: "NVIDIA's Nemotron Cascade 3 puts agentic coding in a 3B-active open model"
    url: "https://devops.com/nvidias-nemotron-cascade-3-puts-agentic-coding-in-a-3b-active-open-model"
    publisher: "DevOps.com"
---
## What happened

NVIDIA has published Nemotron-Labs-Cascade-3-30B-A3B, an open-weight model aimed at coding and agent work, on Hugging Face. DevOps.com dates the release to 18 December 2026; the model card we read does not print a release date.

The card says the model was post-trained from NVIDIA's Nemotron 3 Nano 30B-A3B base model using what NVIDIA calls Cascade RL, together with multi-domain on-policy distillation.

## Key details

- **Size:** about 31.6 billion parameters in the checkpoint metadata, of which about 3 billion are activated per token. It is a mixture-of-experts design with Mamba and attention layers.
- **Context:** the model configuration allows up to 1,048,576 tokens.
- **License:** OpenMDW License Agreement, version 1.1.
- **Scores reported by NVIDIA:** SWE-bench Verified 75.7, SWE Multilingual 73.1, Terminal-Bench 2.1 85.3, LiveCodeBench v6 84.2, GPQA-Diamond 84.8, AIME26 93.8, BrowseComp 70.5, Tau3 72.9, and HLE without tools 15.4.
- **Training environments:** NVIDIA says it built nearly 1 million environments and tasks covering software engineering, terminal use, front-end coding, cybersecurity and 3D creation.
- **Not stated:** the card does not describe the training data in detail. DevOps.com reports that the technical report is still listed as coming soon.

We checked these figures against the model card on 21 December 2026. We have not run the model, and we found no independent evaluation of the scores.

## Why it matters

A model that activates only about 3 billion parameters per token is much cheaper to serve than a dense 30B model, and downloadable weights mean teams can run a coding agent on their own hardware. The full set of weights still has to be loaded, so memory needs follow the 30B total, not the 3B active figure.

The benchmark numbers are NVIDIA's own. Read the license, then try the model on your own repository before relying on them.


> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Performance claims are NVIDIA's own.
