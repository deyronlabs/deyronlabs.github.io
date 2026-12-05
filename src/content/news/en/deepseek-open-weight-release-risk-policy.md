---
title: "DeepSeek publishes a risk policy tying open-weight releases of its highest-risk models to a documented safety margin"
summary: "DeepSeek published a transparency document in December 2026 describing how it assesses model risk and decides whether to release weights. It says it remains committed to open-weight releases, but that a model rated at its highest risk tier (L3) may be released as open weights only if its red-line analysis documents a margin of safety. The document is DeepSeek's own policy; we found no model it has applied to yet."
seoTitle: "DeepSeek risk policy: open-weight safety margin"
seoDescription: "DeepSeek's December 2026 risk policy: top-tier (L3) models can be open-weighted only with a documented safety margin; it keeps its open-weight pledge."
lang: en
publishedAt: 2026-12-05T01:15:00Z
entities:
  - DeepSeek
topics:
  - Policy
  - Safety
  - Open-weight
  - China
translationKey: deepseek-open-weight-release-risk-policy
image: /images/news/deepseek-open-weight-release-risk-policy-2026-12-05.jpg
imageAlt: "Deyron Labs graphic: DeepSeek's risk policy, December 2026; open-weight release of an L3 model needs a documented margin of safety, DeepSeek says it stays committed to open weights"
sources:
  - title: "DeepSeek transparency document on model risk assessment and release (PDF)"
    url: "https://fe-static.deepseek.com/chat/transparency/b1175a43248a48eecf814aea5f31a97ee12a229b3f11fc782d68e3d89424752e.pdf"
    publisher: "DeepSeek, December 2026"
    primary: true
---

## What happened

In December 2026 DeepSeek published a policy document, hosted on its own static site, that sets out how it evaluates the risks of its models and how it decides whether and how to release them. The document is dated only "December 2026". Newsletters on 4 December pointed to it, framing it as a possible limit on future open-weight releases; the wording below comes from the document itself, which we read on 5 December 2026.

## Key details

- **Two release channels (DeepSeek):** open-weight release is treated as a separate channel with its own risk process. Service provision, such as an app or API, is decided first; the open-weight decision follows and uses evaluations run with safeguards removed.
- **Risk tiers (DeepSeek):** each risk domain is placed in one of three tiers, L1, L2 or L3. The tier determines the required treatment. The document says models are compared with other frontier models on safety, not on capability alone, and that aggregate benchmark rankings are not used to set tiers.
- **The key condition (DeepSeek):** for models rated L3, "open-weight release may not proceed unless the redline analysis concludes with an internally documented margin of safety." Where a red-line scenario may be reached, the model is treated as L3 regardless of how it ranks against the reference sets.
- **Commitment to open weights (DeepSeek):** the document says DeepSeek remains committed to open-weight release and describes the real question as through which channel and on what terms. It weighs marginal misuse risk against the defensive value of releasing.
- **Cyber (DeepSeek):** the document defines cyber-offense risk as large-scale, highly sophisticated attacks, including on critical systems. It treats cyber capability as dual-use and says that defensive benefits "disproportionately accrue to defenders", and that thresholds are re-baselined each assessment cycle. Cyber evaluations use public benchmarks plus internal datasets, and agentic tests include indirect prompt-injection testing.
- **What we did not verify:** the PDF names no specific model, release or date for a decision, and we did not see which of DeepSeek's models would be rated L3. Press reports that DeepSeek could limit its most powerful releases are interpretations; we read only the document, not those reports.

## Why it matters

DeepSeek is one of the main sources of open-weight frontier models, so a written rule for when it would hold weights back matters to developers who build on its releases. The policy keeps open-weight release as the default intention but adds a documented-safety-margin test for the highest tier, and it leaves the red lines and the internal analysis to DeepSeek. Until a future release shows how the policy is applied, it is a statement of process, not a change in what has been released.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. We read DeepSeek's document on 5 December 2026; all claims are DeepSeek's own.
