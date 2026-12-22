---
title: "Anthropic reports a 14-day \"speed limit\" pilot that held a new model off capabilities research"
summary: "In a post dated 21 December 2026, Anthropic says it kept a new internal model out of capabilities research for 14 days after training finished. It reports that about 0.3% of the model's compute went to that work, versus roughly 12% for its predecessor, and calls the test small and preliminary."
seoTitle: "Anthropic's 14-day AI self-improvement pause pilot"
seoDescription: "Anthropic's 21 Dec 2026 post reports a 14-day pilot that kept a new model off capabilities research: about 0.3% of compute versus roughly 12%."
lang: en
publishedAt: 2026-12-22T07:45:00Z
entities:
  - "Anthropic"
topics:
  - Safety
  - Policy
  - Research
translationKey: anthropic-speed-limit-ai-self-improvement-pilot
image: /images/news/anthropic-speed-limit-ai-self-improvement-pilot-2026-12-22.jpg
imageAlt: "Deyron Labs graphic: Anthropic's 14-day speed limit pilot on AI self-improvement; about 0.3% of compute went to capabilities work versus roughly 12% for the prior model, as reported by Anthropic"
sources:
  - title: "Piloting a speed limit on AI self-improvement"
    url: "https://www.anthropic.com/news/piloting-a-speed-limit"
    publisher: "Anthropic, 21 December 2026"
    primary: true
  - title: "Expanding our safeguards on AI research"
    url: "https://www.anthropic.com/news/expanding-safeguards-ai-research"
    publisher: "Anthropic, 18 December 2026"
    primary: false
---

## What happened

On 21 December 2026 Anthropic published results from a pilot it calls a "speed limit" on AI self-improvement. Under the pilot, a newly trained frontier model could be used for safety work but not for capabilities research during a 14-day waiting period. The post says the pilot was announced on 30 November.

## Key details

- **The model and timing:** the post refers to an internal model it calls Model 8. Training finished on 3 December, the 14 days were counted from that date, and the internal policy took effect on 4 December.
- **What was paused:** research on compute multipliers, speeding up training (for example kernels and optimizations), building environments and data mainly meant to advance capabilities, and directing other models to do that work.
- **What stayed allowed:** math and science research, fixing security issues, building products and evaluating Model 8. Borderline work, including fixing reward hacks, code review and interpretability research, was also allowed.
- **Anthropic-reported results (preliminary):** about 0.3% of the model's usage, measured by compute, went to capabilities work, against roughly 12% for Model 7 in its first 14 days, which the post calls "a reduction of roughly 98%." The 95% confidence intervals are 0.1% to 1.1% for Model 8 and 11% to 14% for Model 7. Violations found were "generally minor and unintentional."
- **Caveats Anthropic lists:** the estimate leaves out some tools and restricted projects and excludes training and evaluation compute; early evaluations may underestimate a model; gray areas would matter more with longer waits or bigger capability jumps; and a rule keeping math and science results out of training was lifted after the wait because it could not be reliably enforced. The main cost was the delay itself, which disrupted normal operations.
- **Framing:** Anthropic describes this as "a small first test" under rules it wrote and interpreted itself.

## Why it matters

The pilot is one of the first published attempts by a lab to measure whether a pause on using a new model for AI research can be enforced in practice. The numbers are Anthropic's own and were not independently checked. A 14-day delay is also short compared with the larger waits critics have discussed, and Anthropic itself says the results would be harder to hold with bigger capability jumps. It sits alongside the company's 18 December announcement that its next Opus model would block LLM pretraining research, which drew criticism from open-research advocates.

> Disclosure: this article is about Anthropic, the company that makes Claude, one of the AI tools used to research and draft it. Treat our choice of emphasis with that conflict of interest in mind.
