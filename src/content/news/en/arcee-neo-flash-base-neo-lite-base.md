---
title: "Arcee releases Neo-Flash-Base and Neo-Lite-Base, open-weight base models of 426B and 206B parameters"
summary: "On 1 January 2027 Arcee AI published two open-weight base models: Neo-Flash-Base (426B parameters, 7.04B active, 512K context, a looped transformer) and Neo-Lite-Base (206B, 4.07B active). Both are under OpenMDW-1.1 and are not instruction-tuned. The benchmark claims come from Arcee and are unverified."
seoTitle: "Arcee Neo-Flash-Base: 426B open-weight model"
seoDescription: "Arcee released Neo-Flash-Base (426B, 7.04B active) and Neo-Lite-Base (206B) on 1 Jan 2027 as open-weight base models; benchmarks are Arcee's own."
lang: en
publishedAt: 2027-01-02T08:30:00Z
entities:
  - Arcee AI
  - Neo-Flash-Base
  - Neo-Lite-Base
  - Trinity Large
  - Hugging Face
  - OpenMDW
topics:
  - Models
  - Open weights
translationKey: arcee-neo-flash-base-neo-lite-base
image: /images/news/arcee-neo-flash-base-neo-lite-base-2027-01-01.jpg
imageAlt: "Deyron Labs graphic: Arcee Neo-Flash-Base, 426B parameters, 7.04B active, 512K context, 18T tokens, and Neo-Lite-Base, 206B parameters, 4.07B active, 65T tokens, OpenMDW-1.1 license"
sources:
  - title: "Introducing Neo-Flash-Base and Neo-Lite-Base"
    url: "https://www.arcee.ai/blog/introducing-neo-flash-base-and-neo-lite-base"
    publisher: "Arcee AI, 1 January 2027 (read 2 January 2027, stored copy)"
    primary: true
  - title: "arcee-ai/Neo-Flash-Base"
    url: "https://huggingface.co/arcee-ai/Neo-Flash-Base"
    publisher: "Hugging Face (read 2 January 2027, stored copy)"
    primary: true
  - title: "Arcee releases 426B-parameter Neo-Flash open base model trained in 19 days"
    url: "https://mlq.ai/news/arcee-releases-426b-parameter-neo-flash-open-base-model-trained-in-19-days/"
    publisher: "MLQ.ai"
    primary: false
---

## What happened

Arcee AI published two open-weight base models on 1 January 2027: Neo-Flash-Base and Neo-Lite-Base. Both are sparse mixture-of-experts models, released on Hugging Face as base checkpoints for text completion and fine-tuning, not as chat models. Arcee says post-trained Neo models are coming; the blog post says it will "share more soon" on the science behind them. We read Arcee's blog post and the Neo-Flash-Base model card on 2 January 2027 (stored copies); we did not run either model.

## Key details

- **Neo-Flash-Base (company-reported):** 426B total parameters, 7.04B active in a single pass and 13.19B weight activations per token when layer looping is counted. It has 48 layers, of which the middle 24 run three times with shared weights, for an effective depth of 96. Each layer routes 4 of 576 experts plus 1 shared expert. Context is 524,288 tokens.
- **Training:** about 18T tokens, roughly 15T at 64K context and 3T of mid-training at 512K, in under 19 days on 2,016 NVIDIA GB300 GPUs. Looping was enabled for the last 7.5T tokens. About 40% of pre-training tokens were code. The blog post's description of when looping began is inconsistent (about 70% through training in one place, 10.5T of 18T tokens in another), so treat that detail as unsettled.
- **Neo-Lite-Base:** 206B total parameters, 4.07B active per token, trained on 65T tokens, which Arcee says is nearly four times the token count of its earlier Trinity Large.
- **Arcee's comparisons:** Neo-Flash-Base beats Trinity Large by 5.16 points on Arcee's code benchmark suite while using about 24% less training compute, and a scaling fit on the code subset of Uncheatable Eval suggests it matches Trinity Large's code loss with 156 times less compute. The model card shows an Uncheatable Eval chart without numeric scores. We found no independent evaluation.
- **License and files:** OpenMDW License 1.1 (OpenMDW-1.1), not Apache-2.0. We did not read the license text. BF16 weights are about 852 GB; a prepacked format is about 340 GB. The card says no inference provider currently hosts the model and reports testing on four GB300 GPUs.
- **Not included:** an instruction-tuned version, independent benchmarks, or a technical report. The Neo-Lite-Base model card was not read separately.

## Why it matters

Open-weight releases of this size are rare outside a few large labs, and the looped design (reusing middle layers to add depth without adding stored parameters) is a concrete architecture choice others can inspect and test. A base model is a starting point: its loss curves say little about how it behaves after tuning for chat or agents, and every comparison here is Arcee's own against its own earlier model. Teams that want to build on it should read the OpenMDW-1.1 terms first and plan for fine-tuning hardware, since the weights alone are roughly 340 to 852 GB.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. We read Arcee's blog post and the Hugging Face model card on 2 January 2027; figures are those reported by Arcee, and we did not test the models.
