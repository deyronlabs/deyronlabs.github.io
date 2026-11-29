---
title: "China Telecom paper describes a 285B-parameter Xing 4 model pretrained on 8,192 Huawei Ascend 910C cards"
summary: "A paper from China Telecom's Xingchen AGI Lab, posted to arXiv on 17 November 2026, describes pretraining a 285-billion-parameter model on 8,192 Huawei Ascend 910C cards. The South China Morning Post reported it on 29 November; weights, licence and benchmarks are not confirmed."
seoTitle: "China Telecom Xing 4: 285B model on Ascend"
seoDescription: "China Telecom's arXiv paper (17 Nov 2026) describes a 285B-parameter model pretrained on 8,192 Huawei Ascend 910C cards; weights and licence are unconfirmed."
lang: en
publishedAt: 2026-11-29T18:15:00Z
entities:
  - China Telecom
  - Xingchen AGI Lab
  - Huawei
  - Ascend 910C
  - MindSpore
  - TeleChat
topics:
  - Models
  - Hardware
  - Research
translationKey: china-telecom-open-weight-model-huawei-ascend
image: /images/news/china-telecom-open-weight-model-huawei-ascend-2026-11-29.jpg
imageAlt: "Deyron Labs graphic: China Telecom paper describes a 285B-parameter model pretrained on 8,192 Huawei Ascend 910C cards; weights, licence and benchmarks not confirmed"
sources:
  - title: "TeleChat to Xing4: Advancing Frontier Agentic Models on Domestic Chips and Frameworks (arXiv 2611.22115)"
    url: "https://arxiv.org/abs/2611.22115"
    publisher: "Xingchen AGI Lab, China Telecom; v1 17 Nov 2026, v2 23 Nov 2026"
    primary: true
  - title: "China Telecom trains AI model on Huawei chips as US tightens export curbs"
    url: "https://www.scmp.com/tech/tech-war/article/3376194/china-telecom-trains-ai-model-huawei-chips-us-tightens-export-curbs"
    publisher: "South China Morning Post, 29 November 2026 (paywalled; read only in part)"
---

## What happened

China Telecom's Xingchen AGI Lab posted a paper to arXiv on 17 November 2026 (revised on 23 November) titled "TeleChat to Xing4: Advancing Frontier Agentic Models on Domestic Chips and Frameworks". It describes a new model series, Xing 4, that extends the company's TeleChat line. On 29 November 2026 the South China Morning Post reported on the work under the headline "China Telecom trains AI model on Huawei chips as US tightens export curbs". We read the arXiv abstract page; the SCMP article is behind a paywall and we read only part of it.

## Key details

- **Scale, as stated in the paper's abstract:** pretraining of a 285-billion-parameter model on 8,192 Huawei Ascend 910C cards, using Huawei's MindSpore HyperParallel framework.
- **Post-training:** the paper says it used TeleGym, a platform for running agent tasks, during post-training.
- **SCMP's account (partly read):** the newspaper calls the model "Xing4.1-Preview", describes it as a 285B mixture-of-experts model, says it was trained "entirely" on Huawei Ascend hardware and describes it as open-weight. These are China Telecom's claims as relayed by SCMP.
- **Not confirmed on the primary page:** the name "4.1-Preview", the licence, any link to downloadable weights, and benchmark results. We did not find or read a model card, so we give no performance figures.
- **Timing:** the paper is from 17 and 23 November; the 29 November news is the press coverage, not a new release we could verify.

## Why it matters

If the paper's description holds, it is a documented case of a 285B-parameter model pretrained on domestic Chinese accelerators and software, which matters to anyone tracking how much frontier-scale training can happen without Nvidia hardware. The claim of exclusive Ascend training and the open-weight status come from the company and a partly read news report, so treat both as unverified until weights, a licence and a model card are public. We will update this article if they appear.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Statements about the model are China Telecom's, attributed as such; the arXiv abstract page was read on 29 November 2026 and the SCMP article only in part.
