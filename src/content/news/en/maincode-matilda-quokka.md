---
title: "Maincode publishes Matilda Quokka 1 40B, an Apache 2.0 text-and-image model built from layers of two Qwen models"
summary: "Maincode has published Matilda Quokka 1 40B on Hugging Face under Apache 2.0. The model takes text and images, has about 39.1 billion parameters plus a 0.46 billion vision part and a 262,144-token context, and was built from layers of two 27B Qwen models. Performance figures are Maincode's own."
seoTitle: "Matilda Quokka 1 40B: open Apache 2.0 model"
seoDescription: "Maincode's Matilda Quokka 1 40B is an Apache 2.0 text-and-image model with 262,144-token context; it reports 73.8% on SWE-bench Verified."
lang: en
publishedAt: 2026-12-21T07:30:00Z
entities:
  - "Maincode"
  - "Matilda Quokka 1 40B"
  - "Qwen"
  - "Hugging Face"
topics:
  - Models
  - Open weights
  - Coding
translationKey: maincode-matilda-quokka
image: /images/news/maincode-matilda-quokka-2026-12-17.jpg
imageAlt: "Deyron Labs graphic: Maincode Matilda Quokka 1 40B, Apache 2.0, 262,144-token context, 73.8% on SWE-bench Verified as reported by Maincode"
sources:
  - title: "Matilda-Quokka-1-40B model card (README)"
    url: "https://huggingface.co/Maincode/Matilda-Quokka-1-40B/blob/main/README.md"
    publisher: "Maincode on Hugging Face"
    primary: true
---
## What happened

Maincode has published Matilda Quokka 1 40B on Hugging Face, an open-weight model that accepts text and images. Its model card says it was built from the layers of two 27B Qwen models. The card we read gives no release date; the collection that holds it was updated around 17 December 2026.

## Key details

- **Size:** about 39.1 billion parameters, plus 0.46 billion for the image part.
- **Context:** 262,144 tokens.
- **License:** Apache 2.0.
- **Compute, as reported by Maincode:** about 8,800 GPU hours.
- **Scores reported by Maincode:** an average of 88.1 across 24 benchmarks, 73.8% on SWE-bench Verified and 71.2% on Terminal-Bench 2.1.
- **Not stated:** the card offers no independent evaluation.

We checked these figures against the model card on 21 December 2026. We have not run the model.

## Why it matters

Building a larger model from the layers of existing open models is a much smaller job than training one from scratch, if the reported results hold up. The Apache 2.0 license allows commercial use and modification.

A model of this size needs a high-memory GPU or a quantized build to run locally. Test it on your own tasks before trusting the averages.


> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
