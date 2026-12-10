---
title: "Ideogram releases 4.6 Dev, a 9.3 billion parameter open-weight image editing model with a non-commercial license"
summary: "Ideogram published the weights of Ideogram 4.6 Dev on 9 December 2026 for editing images from a one-sentence instruction. The weights use a non-commercial license that allows commercial use only for companies under 1 million dollars in annual revenue."
seoTitle: "Ideogram 4.6 Dev: open-weight image editor"
seoDescription: "Ideogram released 4.6 Dev on 9 Dec 2026: 9.3B open weights for image editing; commercial use only under $1M annual revenue."
lang: en
publishedAt: 2026-12-10T06:30:00Z
entities:
  - Ideogram
  - Ideogram 4.6 Dev
  - Hugging Face
topics:
  - Image generation
  - Open weights
  - Models
translationKey: ideogram-4-6-dev-open-weights-image-editing
image: /images/news/ideogram-4-6-dev-open-weights-image-editing-2026-12-09.jpg
imageAlt: "Deyron Labs graphic: Ideogram 4.6 Dev, 9.3B open-weight image editor; non-commercial license with commercial use only under 1 million dollars revenue"
sources:
  - title: "Ideogram 4.6 Dev"
    url: "https://ideogram.ai/models/4.6-dev"
    publisher: "Ideogram"
    primary: true
---

## What happened

Ideogram released Ideogram 4.6 Dev, an open-weight model that edits images from a short instruction while keeping the rest unchanged, and also generates images from text.

## Key details

- **Size:** 9.3 billion parameters; output up to 4096 x 4096 pixels.
- **Downloads:** 38 GB in full precision (bf16), 21 GB in 8-bit (fp8) and 14 GB in 4-bit (nf4). Ideogram says the quantized versions fit on one 24 GB GPU.
- **License:** the weights use the Ideogram 4.6 Non-Commercial Model Agreement. Commercial use is allowed if total annual revenue, including affiliates, is under 1 million dollars. Offering it as an API or hosted service needs a separate agreement. The code is Apache-2.0.
- **Ranking:** Ideogram cites first place on Rapidata's multi-step image editing leaderboard, but that score is for its hosted Ideogram 4.6, which includes systems not in this release.

## Why it matters

A capable editor that runs on a single consumer-class workstation GPU is useful for people who cannot send images to a hosted service. Read the license before using it commercially: open weights here does not mean free for any business, and the headline benchmark is not a score for the downloadable model.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
