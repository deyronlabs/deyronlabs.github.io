---
title: "Microsoft moves its post-quantum cryptography deadline for critical products from 2029 to the end of 2027"
summary: "In a post dated 18 December 2026, Microsoft said it is accelerating its post-quantum cryptography timeline, moving the target for critical products and services to hybrid cryptography from 2029 to the end of 2027. Microsoft cites findings from frontier AI labs that AI is speeding up research into the mathematics behind today's cryptography."
seoTitle: "Microsoft pulls post-quantum deadline to 2027"
seoDescription: "Microsoft said on 18 Dec 2026 it will move critical products to post-quantum hybrid cryptography by end-2027, two years earlier than planned."
lang: en
publishedAt: 2026-12-20T21:00:00Z
entities:
  - Microsoft
  - Mark Russinovich
  - Post-Quantum Cryptography Alliance
topics:
  - Security
  - Policy
  - Research
translationKey: microsoft-pqc-deadline-2027
image: /images/news/microsoft-pqc-deadline-2027-2026-12-18.jpg
imageAlt: "Deyron Labs graphic: Microsoft moved its post-quantum cryptography target for critical products and services from 2029 to the end of 2027, citing AI progress on the mathematics behind cryptography"
sources:
  - title: "Microsoft responds to AI advances with an accelerated post-quantum cryptography timeline"
    url: "https://news.microsoft.com/microsoft-responds/2026/12/18/microsoft-responds-to-ai-advances-with-an-accelerated-post-quantum-cryptography-timeline/"
    publisher: "Microsoft, 18 December 2026"
    primary: true
---

## What happened

On 18 December 2026 Microsoft published "Microsoft responds to AI advances with an accelerated post-quantum cryptography timeline". It says the company is moving its target for transitioning critical products and services to hybrid cryptography with post-quantum algorithms (PQC) from 2029 to the end of 2027.

Microsoft gives the reason as "findings from frontier AI labs" showing that AI is accelerating research into the mathematics behind current cryptography. The announcement links to a longer security-blog post by Mark Russinovich and to Windows-specific PQC material; we could not read the Russinovich post, because its page loaded different content when we opened it.

## Key details

- **The change:** hybrid PQC for critical products and services by the end of 2027, instead of 2029, per Microsoft.
- **What the announcement does not say:** it does not list which products are covered, and it does not describe the AI-lab findings it refers to.
- **Context, from secondary reporting:** TNW, citing Bloomberg and Reuters, reports that Russinovich said no one knows of an AI-discovered flaw that has "broken" classical cryptography, and that Microsoft is joining the Post-Quantum Cryptography Alliance run under the Linux Foundation. We have not verified those details against a primary document. TNW also links the move to statements from OpenAI and Anthropic earlier in December; we have not verified that link either.
- **Related coverage on this site:** [Anthropic's four lattice papers and CIRG's assessment](/en/news/anthropic-lattice-quantum-algorithm-four-papers/), [the OpenAI and Anthropic cryptography statement](/en/news/openai-anthropic-cryptography-statement/), and [the NSA's call for an immediate post-quantum transition](/en/news/nsa-post-quantum-immediate-transition/).

We read Microsoft's announcement on 20 December 2026.

## Why it matters

Microsoft's products sit underneath a great deal of enterprise identity, email and cloud infrastructure, so a two-year shift in its own deadline changes the planning horizon for customers who follow its roadmap. The stated trigger is also notable: a large vendor is citing AI progress, not only progress in quantum hardware, as a reason to move faster.

The announcement is a statement of intent, not a technical finding. Until Microsoft says which products are covered and what the AI-lab findings are, organisations can reasonably take the date as a signal to start their own PQC inventory rather than as a spec to plan against.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Dates and commitments are Microsoft's own; secondary details are attributed to their sources.
