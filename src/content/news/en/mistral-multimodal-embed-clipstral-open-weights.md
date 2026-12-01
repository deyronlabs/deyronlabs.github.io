---
title: "Mistral releases Multimodal Embed (Clipstral), a 1.2B open-weight embedding model for images, video and text"
summary: "Mistral AI released Mistral Multimodal Embed, nicknamed Clipstral, on 30 November 2026: a 1.24B-parameter embedding model that maps images, video and multilingual text into one shared space. Weights and inference code are on Hugging Face under Apache 2.0. Benchmark figures are Mistral's own; the API price was not stated on the page we read."
seoTitle: "Mistral Multimodal Embed: 1.2B, Apache 2.0"
seoDescription: "Mistral released Multimodal Embed (Clipstral) on 30 Nov 2026: a 1.2B open-weight image, video and text embedding model under Apache 2.0."
lang: en
publishedAt: 2026-12-01T07:00:00Z
entities:
  - Mistral AI
  - Mistral Multimodal Embed
  - Clipstral
  - Hugging Face
topics:
  - Models
  - Open-weight
  - Embeddings
translationKey: mistral-multimodal-embed-clipstral-open-weights
image: /images/news/mistral-multimodal-embed-clipstral-2026-12-01.jpg
imageAlt: "Deyron Labs graphic: Mistral Multimodal Embed (Clipstral), 1.24B parameters, Apache 2.0, image retrieval 80.2 mean R@1 and video retrieval 64.0 as reported by Mistral"
sources:
  - title: "Mistral Multimodal Embed, aka Clipstral"
    url: "https://mistral.ai/news/mistral-multimodal-embed/"
    publisher: "Mistral AI, 30 November 2026"
    primary: true
  - title: "Mistral-Multimodal-Embed model page"
    url: "https://huggingface.co/mistralai/Mistral-Multimodal-Embed"
    publisher: "Hugging Face (link given by Mistral; not opened by us)"
    primary: false
---

## What happened

Mistral AI announced Mistral Multimodal Embed on 30 November 2026. It is an embedding model, not a chat model: it turns images, video and multilingual text into vectors in a single shared space, so a text query can be matched against pictures or clips and the other way round. Mistral nicknames it Clipstral.

## Key details

- **Size and design:** 1.24B parameters in total, per Mistral's table: a 409M vision transformer, a 50M spatio-temporal encoder for video and a 783M text encoder. Embedding dimension is 1024.
- **License and availability:** Mistral says the weights are released under Apache 2.0, with inference code, on Hugging Face. It says the model runs on a single NVIDIA H100 or H200, on-premises or in a private cloud.
- **Reported results (Mistral's own numbers, averaged over 37 benchmarks against 14 open-weight encoders, not independently verified):** 80.2 mean R@1 for image retrieval; 79.2% for image classification, where Mistral's text says PE-Core-G scores higher at 81.6%; 64.0 for video retrieval against 61.9 for Qwen3-VL-Emb-2B; 57.0 for video classification, where Qwen3-VL-Emb-2B scores higher at 57.8. On the multilingual XM3600 retrieval benchmark Mistral reports 59.7 R@1 across all languages.
- **Mistral's claim:** "No smaller open model scores higher on both image and video retrieval and classification." We have not checked this comparison.
- **Not stated:** the page we read gives no API price (it links to Mistral's pricing page, which we did not open). We also did not open the technical report or the model page on docs.mistral.ai.

## Why it matters

Embedding models sit behind search, recommendations and retrieval for AI assistants. An open-weight model that handles text, images and video together, and fits on one data-center GPU, lets teams build multimodal search on their own infrastructure instead of sending data to an API. Because the benchmark numbers come from Mistral and the model is mixed against stronger rivals on some tasks, test it on your own data before relying on it.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. The announcement was read on mistral.ai on 1 December 2026.
