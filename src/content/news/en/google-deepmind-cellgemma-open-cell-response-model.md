---
title: "Google DeepMind releases CellGemma, an Apache 2.0 model that predicts how human cells respond to drugs"
summary: "Google DeepMind released CellGemma, an open model that predicts how human cells respond to drugs, cytokines and genetic perturbations. It is trained on more than 564 million cell states, runs on a single workstation GPU, and is released under Apache 2.0. Google reports it beat the population average on all 32 benchmark evaluations."
seoTitle: "Google DeepMind CellGemma: open cell model"
seoDescription: "Google DeepMind's CellGemma, released under Apache 2.0, predicts cell responses to drugs and was trained on 564 million cell states, Google says."
lang: en
publishedAt: 2026-12-03T01:30:00Z
updatedAt: 2026-12-03T02:05:00Z
entities:
  - Google DeepMind
  - CellGemma
  - Gemma 4
topics:
  - Science
  - Open-weight
translationKey: google-deepmind-cellgemma-open-cell-response-model
image: /images/news/google-deepmind-cellgemma-open-cell-response-model-2026-12-03.jpg
imageAlt: "Deyron Labs graphic: Google DeepMind CellGemma, Apache 2.0, trained on 564 million cell states, beat the population average on all 32 benchmark evaluations, figures reported by Google"
sources:
  - title: "CellGemma: Predicting cell responses to help accelerate cancer research"
    url: "https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/"
    publisher: "Google"
    primary: true
---

## What happened

Google DeepMind published CellGemma, an open foundation model for predicting how human cells respond to candidate treatments such as drugs, cytokines and genetic perturbations. Google's blog post is dated 1 December 2026. We read it on 3 December 2026 and re-checked the key figures on the page in a browser. All results below are Google's own, and the lab results come from a preprint that we have not seen peer-reviewed.

## Key details

- **Size and design:** Google gives no parameter count; it says CellGemma is built on the Gemma 4 E4B architecture and is one-sixth the size of its 27B model from last year. It has nearly 20,000 dedicated gene tokens, so each human gene is one token.
- **Training data:** more than 564 million cell states covering small-molecule drugs, cytokines, CRISPR genetic perturbations and real-world treatments from patient tumour datasets.
- **Licence and availability:** Apache 2.0. Weights are on Hugging Face, and it can be tried on Hugging Face, Google Colab or Google AI Studio. A scientific preprint is available, and Google is seeking a small number of research partners.
- **Benchmarks (Google's figures):** it captures nearly 50% more true biological signal than a simple statistical average and is the only model in the study to beat the population average on all 32 evaluations.
- **Lab check:** Google ran over a million virtual simulations screening nearly 20,000 genes and 15,000 drugs. The prioritised drugs raised GPNMB expression in thyroid cancer cell lines, and pretreated tumour cells were eliminated by GPNMB CAR T cells, which could not clear them alone.
- **Not stated:** parameter count, independent replication and peer review of the preprint. Google presents this as research, not as medical advice or a clinical tool.

## Why it matters

A model that runs on one workstation GPU and carries an Apache 2.0 licence is something university labs can run themselves, which is the main practical difference from closed research systems. The results are early and come from Google's own study and cell-line experiments, not clinical trials. What to watch is whether outside groups reproduce the benchmark and the GPNMB result.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. All claims are Google's own unless stated otherwise.
