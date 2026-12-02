---
title: "NVIDIA announces Model Risk Bench, an open suite built on a risk taxonomy it developed with Microsoft"
summary: "NVIDIA announced Model Risk Bench on 1 December 2026, a suite of shared risk definitions, evaluations and post-training steps for open models, built on a taxonomy it developed with Microsoft. The code is on GitHub; NVIDIA gives no general-availability date."
seoTitle: "NVIDIA Model Risk Bench: open AI risk tests"
seoDescription: "NVIDIA's Model Risk Bench combines a risk taxonomy built with Microsoft, partner evaluations and post-training for open AI models. Code is on GitHub."
lang: en
publishedAt: 2026-12-02T06:00:00Z
entities:
  - "NVIDIA"
  - "Microsoft"
  - "Model Risk Bench"
  - "Nemotron"
  - "Artificial Analysis"
  - "Open Secure AI Alliance"
topics:
  - Safety
  - Open-weight
  - Evaluations
translationKey: nvidia-model-risk-bench-open-risk-taxonomy-microsoft
sources:
  - title: "NVIDIA Announces Model Risk Bench to Help Identify and Mitigate Safety Risks"
    url: "https://blogs.nvidia.com/blog/open-model-risk-management-framework/"
    publisher: "NVIDIA"
    primary: true
---
## What happened

On 1 December 2026, as part of GTC Washington, D.C., NVIDIA announced Model Risk Bench, a suite that helps developers and enterprises assess the risks of AI models and test mitigations. NVIDIA says it builds on joint risk-management and evaluation work with Microsoft and on contributions from the Open Secure AI Alliance and the wider ecosystem.

## Key details

- **Shared taxonomy:** NVIDIA and Microsoft developed a common risk taxonomy covering cybersecurity, data protection, content, human-AI interaction and bias. The enterprise taxonomy and guidance are published on GitHub.
- **Partners named by NVIDIA:** for evaluation and benchmarking, ALICE, Applied Compute, Fleet AI, Gray Swan, Hirundo, Hugging Face, Mercor, Reflection and Scale AI; for post-training and validation, AfterQuery, AI21, Inflection AI, Nous Research, Prime Intellect and Straiker; for detection and mitigation, Cisco and Goodfire.
- **Open pieces:** Reflection is open-sourcing two safeguards (Iris Cyber Probe and Iris Content Guard), Inflection AI released an open safety dataset, and ALICE contributes open evaluation datasets.
- **Independent use:** Artificial Analysis applied elements of the taxonomy in its Safety Index, which compares open-weight and proprietary models and starts with cybersecurity and content harms.
- **Availability:** Model Risk Bench is on GitHub at github.com/NVIDIA/model-risk-bench; NVIDIA gives no general-availability date. Post-trained models can run as NVIDIA NIM microservices.

## Why it matters

Teams that deploy open models have had to assemble their own risk tests. A shared taxonomy and evaluation set from two large vendors gives them a common vocabulary and a starting point, and an independent index already uses part of it. We have not tested the suite, and NVIDIA's page reports no results, so its value depends on how complete the evaluations are in practice.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. NVIDIA, Microsoft and the named partners are not affiliated with Deyron Labs; descriptions are NVIDIA's own.
