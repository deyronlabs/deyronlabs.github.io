---
title: "Prime Intellect releases INTELLECT-4, a 284B open-weight model for long-running agents, under an MIT license"
summary: "On 18 December 2026 Prime Intellect released INTELLECT-4, a mixture-of-experts model with 284 billion total and 13 billion active parameters and a 1-million-token context, post-trained from DeepSeek-V4-Flash-Base. The Hugging Face card lists an MIT license. The company reports 81.0 on Terminal-Bench 2.1."
seoTitle: "INTELLECT-4: 284B open model, MIT license"
seoDescription: "Prime Intellect released INTELLECT-4 on 18 Dec 2026: a 284B open-weight MoE, 13B active, 1M context, MIT license on Hugging Face."
lang: en
publishedAt: 2026-12-21T07:25:00Z
entities:
  - "Prime Intellect"
  - "INTELLECT-4"
  - "DeepSeek"
  - "Hugging Face"
  - "OpenRouter"
topics:
  - Models
  - Open weights
  - Agents
translationKey: prime-intellect-intellect-4-open-weight-model
image: /images/news/prime-intellect-intellect-4-open-weight-model-2026-12-18.jpg
imageAlt: "Deyron Labs graphic: Prime Intellect INTELLECT-4, 284B total and 13B active parameters, 1M-token context, MIT license"
sources:
  - title: "INTELLECT-4 (announcement)"
    url: "https://www.primeintellect.ai/blog/intellect-4"
    publisher: "Prime Intellect"
    primary: true
  - title: "PrimeIntellect/INTELLECT-4 (model card)"
    url: "https://huggingface.co/PrimeIntellect/INTELLECT-4"
    publisher: "Hugging Face"
    primary: true
  - title: "INTELLECT-4 technical report"
    url: "https://www.primeintellect.ai/papers/intellect-4.pdf"
    publisher: "Prime Intellect"
    primary: true
---
## What happened

Prime Intellect released INTELLECT-4 on 18 December 2026. It is an open-weight model built for long agent tasks, post-trained from DeepSeek-V4-Flash-Base. The company says it also published the software stack used around it, including prime-rl, verifiers and Prime Agent.

## Key details

- **Size and context:** 284 billion total parameters, 13 billion active (mixture-of-experts), 1 million tokens of context.
- **License:** MIT, according to the Hugging Face model card.
- **Access:** weights on Hugging Face; hosted use through Prime Inference and OpenRouter, which has paid and free tiers. The announcement lists no prices.
- **Training, per the technical report:** supervised fine-tuning on 136 billion tokens, then reinforcement learning over more than 5 million rollouts in about 9.5 days on 456 B200 GPUs.
- **Scores reported by Prime Intellect:** Terminal-Bench 2.1 81.0, DeepSWE 1.1 58.0, AutomationBench v1.0.6 74.5, HLE-Diamond (text only) 68.3.
- **Where it trails in the company's own table:** GLM-5.3 Flash scores 84.3 on Terminal-Bench 2.1, and Inkling 2 Small scores 72.1 on DeepSWE 1.1.
- **Limits named in the report:** text only, the same knowledge cutoff as its base model, and occasional repetition loops at top-p 1 (the authors recommend 0.95).

INTELLECT-4 was designed for and tested in Prime Agent, the company's own harness, while some competitors were measured in other harnesses. For each benchmark the announcement reports the higher of the published score and the company's own. We checked the figures on 21 December 2026 and have not run the model.

## Why it matters

An MIT license allows commercial use and modification with very few conditions, and the accompanying training stack shows how an existing open base model was turned into an agent model. That is useful for teams that want to adapt a model rather than only call an API.

At 284 billion total parameters this is not a desktop model, so most people will try it through a hosted endpoint. Because the harness differs between rows, treat the comparisons with other models as the vendor's claim until independent tests exist.


> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Performance claims are Prime Intellect's own.
