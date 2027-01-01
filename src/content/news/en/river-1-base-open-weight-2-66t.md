---
title: "River AI releases River-1-Base, a 2.66 trillion-parameter open-weight base model built by a four-person team"
summary: "River AI, a US startup, published River-1-Base on 31 December 2026: a 2.66T-parameter mixture-of-experts base model with 52.8B active parameters, a 1M-token context and weights under its own River Open Model License. The company reports it beats DeepSeek-V4 Pro Base on several benchmarks; the figures are its own and unverified."
seoTitle: "River-1-Base: 2.66T open-weight model"
seoDescription: "River AI released River-1-Base on 31 Dec 2026: 2.66T parameters, 15.42T tokens, open weights; benchmark claims are the company's own."
lang: en
publishedAt: 2027-01-01T19:39:00Z
entities:
  - River AI
  - River-1-Base
  - DeepSeek-V4 Pro Base
  - Hugging Face
topics:
  - Models
  - Open weights
translationKey: river-1-base-open-weight-2-66t
image: /images/news/river-1-base-open-weight-2-66t-2027-01-01.jpg
imageAlt: "Deyron Labs graphic: River AI's River-1-Base, 2.66T-parameter open-weight base model, 52.8B active, 15.42T training tokens, company-reported SWE-bench Verified Func 59.91%"
sources:
  - title: "River-1-Base"
    url: "https://river.ai/river-1-base"
    publisher: "River AI (read 1 January 2027, stored copy)"
    primary: true
  - title: "riverai-org/River-1-Base"
    url: "https://huggingface.co/riverai-org/River-1-Base"
    publisher: "Hugging Face (read 1 January 2027, stored copy)"
    primary: true
  - title: "TLDR AI, 1 January 2027 (newsletter)"
    url: "https://tldr.tech/ai"
    publisher: "TLDR"
    primary: false
---

## What happened

River AI Inc., a US company, published River-1-Base on 31 December 2026. It is a pretrained base model, not a chat model, and the company says weights are on Hugging Face under the name riverai-org/River-1-Base. The page says a team of four built it in about 60 days. We read the company page and the Hugging Face listing on 1 January 2027; we did not run the model. The listing exists, is tagged with the River Open Model License and holds 254 safetensors shards totaling about 4,958 GiB (roughly 5.3 TB), mostly in BF16, with no release date shown. The Rundown AI's 1 January newsletter describes River AI as founded by xAI co-founder Igor Babuschkin; that comes from the newsletter, not the model page.

## Key details

- **Size and design (company-reported):** 2.66T total parameters, 52.8B active per token, with 1,536 routed experts per layer, 16 active and 2 shared. 62 layers, a mix of local sliding-window and global attention, and a native 1,048,576-token context.
- **Training:** 15.42T tokens in stages, about 4.88e24 FLOPs on 2,304 NVIDIA GB300 GPUs, roughly 1.38M GPU-hours. River gives about $7.5M as an example cost at $5.45 per GPU-hour; that is an illustration on its page, not an audited figure.
- **Benchmarks (River's own evaluations):** against DeepSeek-V4 Pro Base, River reports SWE-bench Verified Func 59.91% vs 44.40%, MATH 82.18% vs 71.24%, GPQA Diamond 57.07% vs 51.52%, MMLU-Pro 74.34% vs 71.98% and Aider Polyglot 50.22% vs 48.44%. It says River-1-Base trails DeepSeek on SimpleQA and TriviaQA. The page's comparison with Kimi K3.1 is not base-to-base, because Kimi K3.1 Pro is post-trained.
- **License:** the River Open Model License. River says it allows commercial use, research, fine-tuning, distillation and redistribution, and requires "River" in the name of distributed derivatives. It is a custom license, not a standard open-source one; read the text before building on it.
- **Availability:** weights on Hugging Face (listing confirmed); post-training through a River API; hosting on River Cloud or inside a customer's own cluster.
- **Not on the page:** independent evaluation, a chat or post-trained version, or hardware needed to run the weights. The license text itself was not read.

## Why it matters

If the training details are accurate, a base model of this size trained in two months by four people lowers the bar for who can build frontier-scale open weights. Base-model numbers also say little about how a model behaves once it is tuned for chat or agents, and every comparison here is the company's own, so treat the ranking against DeepSeek as a claim until someone reproduces it. Developers should check the license terms first.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. We read River AI's page on 1 January 2027; benchmark and training figures are those reported by River AI, and we did not test the model.
