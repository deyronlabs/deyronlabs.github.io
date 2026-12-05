---
title: "MiniMax announces M4, a 2.74-trillion-parameter multimodal model, and says open weights will follow"
summary: "MiniMax announced M4 on its blog (the page carries no date; it surfaced on 3-4 December 2026): a natively multimodal model with 2.74 trillion total parameters, 66 billion active per token and a 1-million-token context. API prices are $0.80 input and $3.10 output per million tokens. Weights are not yet released; MiniMax says it hopes to publish them in a few weeks. All figures are the company's own."
seoTitle: "MiniMax M4: 2.74T parameters, weights promised"
seoDescription: "MiniMax announced M4 in early December 2026: 2.74T parameters, 66B active, 1M context, $0.80/$3.10 API pricing; weights are promised but not yet released."
lang: en
publishedAt: 2026-12-05T00:21:00Z
entities:
  - MiniMax
  - MiniMax M4
  - Huawei
  - T-Head
  - Kimi K3.1
topics:
  - Models
  - China
  - Open-weight
translationKey: minimax-m4-2-74-trillion-parameters-weights-promised
image: /images/news/minimax-m4-2-74-trillion-parameters-weights-promised-2026-12-05.jpg
imageAlt: "Deyron Labs graphic: MiniMax M4 has 2.74 trillion parameters, 66 billion active per token and a 1-million-token context, API price $0.80 input and $3.10 output per million tokens, weights promised but not released"
sources:
  - title: "MiniMax M4: The Intelligence Frontier Under Compute Constraints"
    url: "https://www.minimax.io/blog/m4"
    publisher: "MiniMax"
    primary: true
---

## What happened

MiniMax published a blog post titled "MiniMax M4: The Intelligence Frontier Under Compute Constraints" introducing M4, a natively multimodal model. The page shows no date; the announcement surfaced on 3-4 December 2026. We read the post in a browser on 4 December 2026. Everything below is MiniMax's own description unless stated otherwise; we have not tested the model, and no independent evaluation was available when we checked.

## Key details

- **Size (MiniMax):** 2.74 trillion total parameters, 66 billion active per token, and a context window of 1 million tokens.
- **Efficiency claims (MiniMax):** 68 attention layers using a mechanism it calls MSA2, which it says cuts the KV cache per token 4x and speeds up prefill 4.48x and decoding 8x versus its previous version. A second technique, MFlashKV, keeps most of the KV cache on SSD.
- **Hardware:** MiniMax says M4 runs on Huawei 950DT and T-Head Zhenwu M890 chips. At 100 tokens per second on the 950DT it claims 3x the throughput of Kimi K3.1 on NVIDIA GB300; the Kimi figures are taken from SemiAnalysis, and MiniMax notes the 950DT has 50% of the HBM and 13% of the compute of a GB300.
- **Training claims (MiniMax):** reinforcement learning used 20% of the pre-training compute; 28 specialist domains were merged into one model; about 15% of its R&D compute used early versions of M4; a score of 38.2 on Posttrain Bench v1.2.
- **Pricing and access:** $0.80 per million input tokens, $3.10 per million output tokens and $0.05 for cached input, through the API, MiniMax's M Plan and MiniMax Code.
- **Security (MiniMax):** the company says M4 has cryptanalysis and exploitation capabilities, that the public version has reduced cyber capabilities, and that a separate Cyber edition is planned for compliant institutions.
- **Weights:** MiniMax says it will keep open-sourcing and hopes to release weights "in the next few weeks", after safety evaluations. On 4 December 2026 the MiniMaxAI organization on Hugging Face listed no M4 entry; we could not read the technical report on GitHub.
- **Not stated on the page:** a release date, a license, independent benchmark results, or an exact date for the weights.

## Why it matters

If the figures hold, M4 pairs a very large sparse model with a long context and low per-token prices, and MiniMax stresses that it serves the model on Chinese-made accelerators rather than NVIDIA hardware. Until the weights are published and outside groups test the model, the throughput comparison, the benchmark score and the cyber claims remain the lab's own statements. Developers who want to self-host should wait for the weights and license; those using the API can compare the listed prices with their current provider.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. All claims are MiniMax's own unless stated otherwise.
