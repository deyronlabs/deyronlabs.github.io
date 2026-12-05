---
title: "OpenEuroLLM releases Prelude, a 9B base model it says is fully open under Apache 2.0, from data to training logs"
summary: "OpenEuroLLM announced Prelude, a dense 9B text-only base model trained on about 10 trillion tokens across 35 languages on 1,024 GPUs of the Leonardo supercomputer. The project says the model, checkpoints, data, code, logs and evaluations are all under Apache 2.0, and that an instruct version will follow in a few weeks. It is not instruction-tuned."
seoTitle: "OpenEuroLLM Prelude: 9B base model, Apache 2.0"
seoDescription: "OpenEuroLLM announced Prelude, a 9B base model trained on ~10T tokens in 35 languages, with model, data, code and logs under Apache 2.0."
lang: en
publishedAt: 2026-12-05T00:25:00Z
entities:
  - OpenEuroLLM
  - Prelude
  - Leonardo
  - CINECA
  - Qwen 3
topics:
  - Models
  - Open weights
  - Europe
translationKey: openeurollm-prelude-9b-first-fully-open-model
image: /images/news/openeurollm-prelude-9b-first-fully-open-model-2026-12-05.jpg
imageAlt: "Deyron Labs graphic: OpenEuroLLM Prelude, a 9 billion parameter base model trained on about 10 trillion tokens in 35 languages on 1,024 GPUs, with model, data, code and logs under Apache 2.0"
sources:
  - title: "Prelude announcement"
    url: "https://openeurollm.eu/blog/prelude-announcement"
    publisher: "OpenEuroLLM"
    primary: true
---

## What happened

OpenEuroLLM, an EU-funded open-model project, announced Prelude, a 9B-parameter base model. The announcement page shows no date. We read it in a browser on 4 December 2026. Everything below is the project's own description; we have not run the model.

## Key details

- **Model (OpenEuroLLM):** a dense, text-only 9B base model that follows the Qwen 3 architecture (36 layers), with a 256k tokenizer and a context of 4K extended to 256k.
- **Training:** about 10 trillion tokens on 1,024 GPUs of the Leonardo supercomputer (CINECA), covering 35 languages, 80% of the data being English, mathematics and code.
- **Openness:** the project says everything is under Apache 2.0: the model, checkpoints, training data, code, logs and evaluations. An instruct version is promised "in the next few weeks".
- **Funding:** co-funded by the EU's Digital Europe Programme.
- **Limits stated by the project:** the model is not instruction-tuned, aligned or filtered, has no refusal behavior or chat ability, and is not meant for chatbots.
- **Benchmarks:** the project calls it "among the strongest of the open models evaluated", but the page gives no figures in the text, so this is a self-assessment.

## Why it matters

Releasing data, code, logs and evaluations along with weights makes it possible for outside researchers to reproduce and audit a training run, which most open-weight releases do not allow. The model is a base model, so it is a starting point for fine-tuning and research rather than a ready assistant, and its quality claim has no numbers behind it yet. The instruct release and independent evaluations will show how it compares.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Claims are OpenEuroLLM's own unless stated otherwise.
