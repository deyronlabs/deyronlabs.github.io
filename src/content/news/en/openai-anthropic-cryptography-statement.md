---
title: "OpenAI and Anthropic say unreleased AI models found weaknesses in some internet cryptography"
summary: "In a joint statement dated 5 December 2026, OpenAI and Anthropic say their researchers separately found weaknesses in some of the cryptography that protects the internet while testing unreleased models. They say the findings do not affect NIST's post-quantum standards and are not an immediate threat to the public."
seoTitle: "OpenAI, Anthropic: AI found crypto weaknesses"
seoDescription: "OpenAI and Anthropic said on 5 December 2026 that unreleased models found cryptography weaknesses; they report no immediate threat to the public."
lang: en
publishedAt: 2026-12-07T06:50:00Z
entities:
  - OpenAI
  - Anthropic
  - NIST
  - NSA
topics:
  - Security
  - Research
  - Policy
translationKey: openai-anthropic-cryptography-statement
image: /images/news/openai-anthropic-cryptography-statement-2026-12-07.jpg
imageAlt: "Deyron Labs graphic: OpenAI and Anthropic say AI found weaknesses in some internet cryptography; no immediate public threat according to the companies; methods and affected algorithms not published"
sources:
  - title: "Joint statement from OpenAI and Anthropic on recent advances in cryptography"
    url: "https://openai.com/index/joint-statement-recent-advances-cryptography/"
    publisher: "OpenAI, 5 December 2026"
    primary: true
  - title: "Joint statement from Anthropic and OpenAI on recent advances in cryptography"
    url: "https://www.anthropic.com/news/joint-statement-cryptography"
    publisher: "Anthropic, 5 December 2026"
    primary: true
  - title: "Google, OpenAI and Anthropic reportedly froze AI encryption research at the NSA's request"
    url: "https://www.coindesk.com/tech/2026/12/07/google-openai-and-anthropic-reportedly-froze-ai-encryption-research-at-the-nsa-s-request"
    publisher: "CoinDesk, summarising Reuters"
    primary: false
---

## What happened

On 5 December 2026 OpenAI and Anthropic published a joint statement saying their researchers, while testing unreleased models, separately found weaknesses in some of the cryptography that protects the internet. The companies say the weaknesses are in the underlying mathematics and have existed all along. They say they reported them to the US government, which referred to the discoveries in its [2 December announcement](/en/news/nsa-post-quantum-immediate-transition/).

## Key details

All points in this list come from the two companies' statement.

- **Risk:** the findings "do not affect NIST's post-quantum standards and they aren't an immediate threat to the public".
- **Not the lattice papers:** the weaknesses are unrelated to Anthropic's recent papers on lattice cryptography.
- **Restricted:** the companies say access to the findings is restricted, and they are not publishing their methods or exact discovery timelines.
- **Safeguards:** both say they are adding safeguards to commercial and internal models so they do not help develop new attacks on widely used cryptography.
- **Own migration:** they are bringing forward the move of their own systems to post-quantum cryptography to the first half of 2027, with critical systems finishing earlier.
- **Not stated:** which algorithms or protocols are affected, which models made the findings, and how serious a practical attack would be.

**Reported, not confirmed:** on 6 December, Reuters reported, citing unnamed sources, that the NSA is weighing restrictions on AI-powered cryptography work and that Anthropic, Google and OpenAI had paused some of that research. We read this in CoinDesk's summary, not in the Reuters article, and we found no official confirmation.

## Why it matters

Two competing labs are saying that their models can now turn up weaknesses in cryptography that is in use. The statement does not ask ordinary users to take any specific action, and the details needed to judge the severity are withheld. For organisations, the practical step the government and the companies point to is the same: find out where public-key cryptography is used and plan the move to the NIST post-quantum standards. Outside researchers cannot yet check the claims.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic is a party to this story and Deyron Labs uses Claude, which is a conflict of interest. The findings are OpenAI's and Anthropic's; we did not independently verify them.
