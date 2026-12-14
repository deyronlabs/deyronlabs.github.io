---
title: "Researcher says Tencent and Alibaba models also carry Nvidia Blackwell fingerprints, estimates mainland clusters"
summary: "Unemployment Labs, in a report dated 12 December 2026, says Tencent's Hy4-flash and Alibaba's Qwen4-35B-A3B match the chip layout of Nvidia's GB200 or GB300, bringing its count to six Chinese AI labs. Its estimate of 27,000 to 40,000 Blackwell GPUs on the mainland is unverified."
seoTitle: "Tencent, Alibaba models show Blackwell traces"
seoDescription: "A 12 December 2026 independent report says six Chinese AI labs' models show Nvidia Blackwell traces. The findings are not confirmed by the companies."
lang: en
publishedAt: 2026-12-14T06:45:00Z
entities:
  - Nvidia
  - Tencent
  - Alibaba
  - Unemployment Labs
  - Will DePue
topics:
  - Hardware
  - Policy
  - China
translationKey: unemployment-labs-blackwell-tencent-alibaba
image: /images/news/unemployment-labs-blackwell-tencent-alibaba-2026-12-14.jpg
imageAlt: "Deyron Labs graphic: a 12 December 2026 independent report says Tencent and Alibaba models bring to six the Chinese AI labs showing Nvidia Blackwell fingerprints; unverified"
sources:
  - title: "Checkpoint Forensics 2: Mainland Blackwell Clusters, Disguised B300s, and Six Chinese AI Labs"
    url: "https://unemploymentlabs.com/checkpoint-forensics-2"
    publisher: "Unemployment Labs (Will DePue), 12 December 2026"
    primary: true
---

## What happened

Researcher **Will DePue** of **Unemployment Labs** published a second report on 12 December 2026 about traces that training hardware can leave in published model weights. He says **Tencent's Hy4-flash** and **Alibaba's Qwen4-35B-A3B** match the layout of Nvidia's **GB200 or GB300**, chips that are subject to US export controls. With DeepSeek, Moonshot AI, MiniMax and Ant Group, named in the November report, that makes six Chinese AI labs.

## Key details

- **Method.** The number of processing units on a chip affects the spacing of random values in a model's starting weights. The report matches that spacing against known chip layouts.
- **Location clues.** Worker names in Alibaba's performance logs contain codes the author reads as Ulanqab and Shanghai. Such names suggest regions but do not prove where hardware sits.
- **Estimate.** The report puts the number of datacenter Blackwell GPUs usable by Chinese operators worldwide at about 126,000 (10th to 90th percentile: 105,000 to 150,500), with 27,000 to 40,000 on the mainland. The author writes that he is not confident in these estimates.
- **Limits.** A fingerprint points to the hardware that created a model's initial weights, not necessarily the hardware that trained it. The records do not show how any chips were obtained. The page does not say whether the companies were asked to comment.
- **Not covered.** For DeepSeek-V4.1-Flash, the author says the test identifies Nvidia arithmetic but not a chip generation, so that model is excluded from the Blackwell count.

## Why it matters

If the method holds up, open model releases could become a way to check which hardware developers used, which matters for enforcing export controls. For now this is one researcher's analysis, not reproduced by us and not confirmed by the companies or by any government. It does not by itself show that any law was broken.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. We read the report on 14 December 2026 and did not reproduce its analysis. Our earlier article on the November claim was based on press reporting.
