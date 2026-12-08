---
title: "Cohere releases Transcribe 2 and Transcribe 2 Nano, open speech-to-text models under Apache 2.0"
summary: "On 7 December 2026 Cohere released two open-weight speech recognition models, Transcribe 2 (2 billion parameters) and Transcribe 2 Nano (450 million), both under Apache 2.0 and covering 14 languages. Cohere reports 30% fewer English errors than its March model. The accuracy and speed figures are Cohere's own."
seoTitle: "Cohere Transcribe 2: open speech-to-text"
seoDescription: "Cohere released Transcribe 2 and Nano on 7 December 2026: Apache 2.0 speech-to-text in 14 languages, with word timestamps and a free rate-limited API."
lang: en
publishedAt: 2026-12-08T07:00:00Z
entities:
  - Cohere
  - Cohere Transcribe 2
  - Cohere Transcribe 2 Nano
  - Hugging Face
  - vLLM
topics:
  - Models
  - Open weights
translationKey: cohere-transcribe-2-open-speech-models
image: /images/news/cohere-transcribe-2-open-speech-models-2026-12-08.jpg
imageAlt: "Deyron Labs graphic: Cohere Transcribe 2, 2B and 450M parameter open speech models, 14 languages, Apache 2.0, Cohere-reported 4.97% average English word error rate"
sources:
  - title: "Announcing Cohere Transcribe 2 and Transcribe 2 Nano"
    url: "https://docs.cohere.com/changelog/transcribe-2"
    publisher: "Cohere"
    primary: true
  - title: "CohereLabs/cohere-transcribe-2.0 model card"
    url: "https://huggingface.co/CohereLabs/cohere-transcribe-2.0"
    publisher: "Hugging Face"
    primary: true
---

## What happened

Cohere released **Transcribe 2** and **Transcribe 2 Nano** on 7 December 2026. Both are open-weight speech recognition models under the Apache 2.0 license, with weights on Hugging Face that run with Transformers and vLLM.

## Key details

The figures below come from Cohere's changelog and model card. We have not tested the models.

- **Size:** 2 billion parameters for Transcribe 2, 450 million for Nano.
- **Languages:** the same 14 for both, including English, French, German, Spanish, Chinese (Mandarin), Japanese, Korean and Arabic.
- **Features:** word-level timestamps, automatic language detection, and a choice between verbatim and clean transcripts.
- **Accuracy:** 4.97% average English word error rate across the nine Open ASR Leaderboard sets, against 6.72% for the March 2026 model. Cohere describes this as 30% fewer English errors.
- **Speed:** more than 8,700 times real time for Transcribe 2 and more than 20,000 times for Nano.
- **Access:** free, rate-limited use through Cohere's API; per-minute pricing on OpenRouter is listed as coming soon.
- **Limits stated on the model card:** no native streaming, no speaker diarization, no custom vocabulary or free-form prompts. Word timing was evaluated only on English, French and Dutch, and clips under 4 seconds can have more errors with automatic language detection.

## Why it matters

If you transcribe recordings and want to keep audio on your own hardware, you can download these models and use them commercially under Apache 2.0. Check the gaps first: a meeting transcript that needs to say who spoke will still need a separate diarization tool.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Performance figures are Cohere's own.
