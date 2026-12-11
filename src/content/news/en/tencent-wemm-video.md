---
title: "Tencent releases WeMM-Video, open-weight audio-video understanding models in 9B and 35B-A3B sizes under Apache 2.0"
summary: "Tencent published the WeMM-Video model family on Hugging Face, with a 9B model and a 35B mixture-of-experts model that activates 3B parameters. The weights are under Apache 2.0. Benchmark claims are Tencent's own and we could not read the figures."
seoTitle: "Tencent WeMM-Video: open 9B and 35B models"
seoDescription: "Tencent's WeMM-Video, updated on Hugging Face on 8 Dec 2026, understands video with sound; 9B and 35B-A3B models under Apache 2.0."
lang: en
publishedAt: 2026-12-11T20:25:00Z
entities:
  - Tencent
  - WeMM-Video
  - Hugging Face
topics:
  - Models
  - Open weights
translationKey: tencent-wemm-video
image: /images/news/tencent-wemm-video-2026-12-08.jpg
imageAlt: "Deyron Labs graphic: Tencent WeMM-Video, bilingual audio-video understanding models, 9B and 35B-A3B (3B active), Apache 2.0, benchmark claims are Tencent's own"
sources:
  - title: "WeMM-Video-35B-A3B model card (Tencent, Hugging Face)"
    url: "https://huggingface.co/tencent/WeMM-Video-35BA3B"
    publisher: "Tencent"
    primary: true
  - title: "WeMM-Video-35B-A3B-FP8 model card (Tencent, Hugging Face)"
    url: "https://huggingface.co/tencent/WeMM-Video-35BA3B-FP8"
    publisher: "Tencent"
    primary: true
---

## What happened

Tencent has published WeMM-Video on Hugging Face, a family of Chinese-English models that understand video together with its soundtrack. The model repository was last modified on 8 December 2026; the model card gives no official release date. We read the model cards on 11 December 2026.

## Key details

- **What it does:** takes text, images, audio and video as input and answers in text, combining video frames with the audio track.
- **Sizes:** WeMM-Video-35B-A3B is a mixture-of-experts model with 35B parameters in total and 3B active. A WeMM-Video-9B also exists. The 35B-A3B BF16 weights are 67.39 GiB; an FP8 variant is 36.09 GiB, and AWQ, GGUF and NVFP4 variants are listed.
- **Training:** Tencent says pre-training used about 1.2 trillion multimodal tokens.
- **License:** Apache 2.0, with third-party components keeping their own terms.
- **Benchmarks (reported by Tencent):** the model card claims a new open-source state of the art in omni-modal video understanding, ahead of Qwen3.5-Omni-Flash and Seed2.0-Mini-0428 and closer to Gemini-3.0-Flash. The figures are in an image we could not read, and we found no independent evaluation.
- **Hardware:** the BF16 serving examples use two GPUs.
- **Also published:** a technical report (arXiv 2611.26409) and code at github.com/Tencent/WeMM-Video, both cited on the model card and not read by us.

## Why it matters

An Apache 2.0 model that handles video and its sound, in a size that activates only 3B parameters, is something developers can run and test themselves. The performance claims should be treated as Tencent's until independent evaluations appear. For now this is a niche open-weight release with no press coverage we could find.
