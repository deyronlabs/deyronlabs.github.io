---
title: "Amazon releases Ergo, a 1.1T-parameter open-weights model for coding and agents, at $1 / $3 per million tokens"
summary: "Amazon released Ergo on 1 December 2026: a text-only mixture-of-experts model with 1.1 trillion parameters (55 billion active) and a 1M-token context window, with weights on Hugging Face. Amazon's own benchmarks put it first among US open-weights models on its coding tests, but behind Kimi K3.1 Pro on several and behind closed models on its internal tasks."
seoTitle: "Amazon Ergo: 1.1T open-weights model, $1 / $3"
seoDescription: "Amazon Ergo is a 1.1T-parameter open-weights model for coding and agents, $1 input / $3 output per million tokens on Bedrock. Benchmarks are Amazon's own."
lang: en
publishedAt: 2026-12-02T02:42:00Z
video: "https://www.youtube.com/shorts/tDsEnqUzhnw"
entities:
  - "Amazon"
  - "Amazon Frontier Model Research"
  - "Ergo"
  - "Amazon Bedrock"
  - "Kimi K3.1 Pro"
  - "Moonshot AI"
  - "Claude Opus 5.5"
  - "GPT-6 Astra"
  - "Hugging Face"
topics:
  - Models
  - Open-weight
  - Coding agents
  - Pricing
translationKey: amazon-ergo-open-weights-1-1t-agentic-coding-model
image: /images/news/amazon-ergo-open-weights-1-1t-agentic-coding-model-2026-12-01.jpg
imageAlt: "Deyron Labs graphic: Amazon Ergo, a 1.1-trillion-parameter open-weights model with 55B active parameters, 1M-token context, $1 input and $3 output per million tokens on Bedrock; benchmarks are Amazon's own"
sources:
  - title: "Amazon Ergo"
    url: "https://aboutamazon.com/amazon-ergo"
    publisher: "Amazon"
    primary: true
  - title: "Amazon-FMR/Ergo model card"
    url: "https://huggingface.co/Amazon-FMR/Ergo"
    publisher: "Hugging Face / Amazon FMR"
    primary: true
  - title: "Amazon Ergo Open-Weights License"
    url: "https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md"
    publisher: "Amazon FMR"
    primary: true
  - title: "Amazon pitches open-weight model Ergo against China's top AI, but restricts resellers above $20 million"
    url: "https://the-decoder.com/amazon-pitches-open-weight-model-ergo-against-chinas-top-ai-but-restricts-resellers-above-20-million/"
    publisher: "The Decoder"
---
## What happened

On 1 December 2026, Amazon's Frontier Model Research group (FMR) released Ergo, which it describes as a fast, low-cost frontier open-weights model for software engineering and agentic workflows. The announcement on aboutamazon.com and the model card on Hugging Face give the same core specification: a mixture-of-experts transformer with 1.1 trillion total parameters and 55 billion active per token, a 1M-token context window and a 128K-token maximum output. The model is text-only; the card says it cannot read images, screenshots or diagrams in this release. Its knowledge cutoff is June 2026.

The weights are on Hugging Face under the Amazon Ergo Open-Weights License. The model is also available on Amazon Bedrock and Amazon SageMaker AI, and Amazon says it works with Claude Code, Codex, OpenCode and its own Kiro.

## Key details

- **Price and speed (Bedrock):** $1 per million input tokens, $3 per million output tokens and $0.03 per million cached input tokens. Amazon says standard serving on AWS Trainium3 runs at over 400 output tokens per second. A "turbo" mode, at about 2,200 tokens per second, is in limited preview with pricing to be announced.
- **Download sizes:** 626 GB in MXFP4, 1.17 TB in MXFP8 and 2.22 TB in BF16. The model card lists no GPU requirements; SGLang and vLLM are supported from day one.
- **Benchmarks, as reported by Amazon:** DeepSWE 74.2% (Kimi K3.1 Pro 77.9, Claude Opus 5.5 71.3); AutomationBench-AA 70.0 (Kimi K3.1 Pro 73.3, Opus 5.5 69.5), where Amazon says the competitor rows come from an independently run public leaderboard; FrontierSWE v2 31.5%, first among open-weights models; Terminal-Bench 4.0 46.2%, against 63.3 for Kimi K3.1 Pro. On Terminal-Bench Science 0.1 Ergo scores 21.3, against 35.7 for Kimi K3.1 Pro, 61.2 for Opus 5.5 and 67.9 for GPT-6 Astra.
- **Amazon's internal benchmark:** on FMR-Bench AI SWE, a held-out set built by Amazon, Ergo scores 65.4 against 58.6 for Kimi K3.1 Pro, but closed models score higher: Opus 5.5 at 85.3 and GPT-6 Astra at 80.8. Amazon reports 14.3 minutes and $1.41 per task for Ergo, against 21.7 minutes and $1.58 for Kimi K3.1 Pro.
- **License:** free to use, fine-tune, modify and redistribute commercially, with an acceptable use policy. One clause is not on Amazon's announcement page but is in the license text: a company that runs a "Model as a Service" business (giving third parties API or hosted access) with combined gross revenue above US$20 million in any 12 months needs a separate written agreement with Amazon first. Internal use and powering your own product's features are not affected. Because of this clause, the license is not a standard open-source license.
- **Safety:** Amazon says it evaluated Ergo under its Frontier Model Safety Framework with outside firms, and that a service card and a Frontier Model Safety Report are coming. We have not seen the report.

## Why it matters

Ergo adds a large US-made open-weights model to a field that, on Amazon's own tables, Chinese labs lead. By Amazon's numbers it is not the top open model on every coding test: Kimi K3.1 Pro scores higher on most of the rows in the model card, and the closed models Amazon compares against stay ahead on its internal tasks. What Ergo changes is the price and the control. At $1 / $3 per million tokens, with downloadable weights, teams that cannot send code to a closed API now have another large option to test.

Before relying on it, check three things. The headline scores are Amazon's, apart from rows Amazon says come from an independent leaderboard, and we found no independent evaluation yet. The reseller clause matters if you plan to sell hosted access. And the model is text-only, so it will not read screenshots. Run your own repositories through it, at the settings you would use in production, before you switch.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Amazon is an investor in Anthropic, and Claude Code is among the tools Amazon lists as compatible with Ergo. Deyron Labs is independent of both. Specifications and benchmark results are Amazon's own unless stated otherwise.
