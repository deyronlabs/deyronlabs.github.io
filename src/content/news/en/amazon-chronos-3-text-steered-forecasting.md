---
title: "Amazon releases Chronos-3, open-weight forecasting models that can be steered with plain-language context"
summary: "Amazon Science introduced Chronos-3 on 4 December 2026, a family of time-series forecasting models in five sizes with open weights under Apache 2.0. Users can describe upcoming events in plain language to adjust a forecast. Amazon reports first place on three forecasting benchmarks; the results are its own."
seoTitle: "Amazon Chronos-3: forecasts steered by text"
seoDescription: "Amazon's Chronos-3 forecasting models, released 4 December 2026 under Apache 2.0, accept plain-language context about upcoming events."
lang: en
publishedAt: 2026-12-08T07:00:00Z
entities:
  - Amazon
  - Chronos-3
  - Amazon Bedrock
  - Hugging Face
topics:
  - Models
  - Open weights
translationKey: amazon-chronos-3-text-steered-forecasting
image: /images/news/amazon-chronos-3-text-steered-forecasting-2026-12-08.jpg
imageAlt: "Deyron Labs graphic: Amazon Chronos-3, five model sizes, Apache 2.0 open weights, Amazon-reported error about 30% lower with text context on its own fev-text benchmark"
sources:
  - title: "Introducing Chronos-3: Steering forecasts with natural language"
    url: "https://www.amazon.science/blog/introducing-chronos-3-steering-forecasts-with-natural-language"
    publisher: "Amazon Science"
    primary: true
  - title: "amazon/chronos-3-base model card"
    url: "https://huggingface.co/amazon/chronos-3-base"
    publisher: "Hugging Face"
    primary: true
---

## What happened

Amazon Science introduced **Chronos-3** on 4 December 2026. It forecasts time series such as demand or electricity load, and can take a written description of an upcoming event into account.

## Key details

The results below are Amazon's and have not been independently checked by us.

- **Sizes and license:** Tiny, Mini, Small, Base and Large, with open weights under Apache 2.0.
- **Benchmarks:** Chronos-3 Large ranks first on fev-bench, GIFT-Eval and TIME. Base beats Chronos-2 on 90% of benchmark tasks.
- **Text context:** about 30% lower forecast error on average on fev-text, a benchmark the authors built themselves.
- **Cost example:** about 27 dollars per 1,000 forecasts when Claude Opus 5.5 translates the text, against about 1,120 dollars when Opus 5.5 revises the forecast itself, at December 2026 Bedrock prices.
- **What the model card adds:** a GPU is required, fine-tuning is not yet available and training data ends on 15 January 2025. Text steering needs an extra package, AWS credentials and access to Claude on Amazon Bedrock.

## Why it matters

The forecasting weights are free to download, but the headline feature is not fully self-contained: steering with text, as documented, calls a paid model on Amazon Bedrock. If your data cannot leave your own systems, plan on using the numeric forecasting alone or check what the translation step sends.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. The steering step described by Amazon uses Anthropic's models.
