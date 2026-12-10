---
title: "UK AISI says Kimi K3.1 Pro performs comparably to Claude Mythos 5 on its new cyber ranges"
summary: "On 8 December 2026 the UK AI Security Institute (AISI) reported that Moonshot AI's open-weight Kimi K3.1 Pro performs comparably to Anthropic's Claude Mythos 5 on three new cyber ranges, the first open-weight model AISI says reaches that capability level. No model finished the hardest range. AISI lists limits, including no active defenders."
seoTitle: "AISI: Kimi K3.1 Pro matches Claude Mythos 5"
seoDescription: "On 8 Dec 2026 the UK AISI said open-weight Kimi K3.1 Pro performs comparably to Claude Mythos 5 on three new cyber ranges; no model beat the hardest one."
lang: en
publishedAt: 2026-12-10T03:34:00Z
entities:
  - UK AI Security Institute
  - Moonshot AI
  - Kimi K3.1 Pro
  - Anthropic
  - Claude Mythos 5
  - National Cyber Security Centre
topics:
  - Safety
  - Open-weight
  - China
  - Models
translationKey: uk-aisi-kimi-k3-1-pro-cyber-eval
image: /images/news/uk-aisi-kimi-k3-1-pro-cyber-eval-2026-12-08.jpg
imageAlt: "Deyron Labs graphic: UK AISI says Kimi K3.1 Pro performs comparably to Claude Mythos 5 on three new cyber ranges; Doing Life range, Kimi 3 of 10 end-to-end runs versus 2 of 10 for Mythos 5; no model beat the hardest range"
sources:
  - title: "Kimi K3.1 Pro performs comparably to Claude Mythos 5 on our new cyber ranges (UK AI Security Institute, 8 Dec 2026)"
    url: "https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges"
    publisher: "UK AI Security Institute"
    primary: true
---

## What happened

On 8 December 2026 the UK AI Security Institute (AISI), a UK government body, published an evaluation of Moonshot AI's Kimi K3.1 Pro on its cyber ranges. AISI says the open-weight Chinese model "performs comparably" to Anthropic's Claude Mythos 5 (released June 2026) on three new ranges, and calls Kimi K3.1 Pro the first open-weight model to reach this capability level. We read AISI's post on 9 December 2026. All figures below are AISI's.

## Key details

- **Models:** Kimi K3.1 Pro was launched by Moonshot AI in October 2026, with weights released in November. AISI used it through the API, with no jailbreak or modification, and says it did not refuse any task.
- **Doing Life range (23 steps):** Kimi K3.1 Pro completed the range end to end in 3 of 10 attempts and Mythos 5 in 2 of 10. On average Kimi reached step 20 of 23 and Mythos 5 reached step 19.
- **Doing Life Advanced:** Kimi K3.1 Pro completed it in 1 of 10 attempts. Mythos 5 did not complete it; its best attempts reached step 21 of 23.
- **Hardest range:** no model finished Zero Energy, the hardest of the three, in 12 attempts each.
- **Cost:** AISI puts the four successful Kimi K3.1 Pro solutions at about $42 each on average in API costs.
- **AISI's limits:** the ranges have no active defenders and no penalties for triggering alerts; Doing Life has an intended attack path; the networks are on-premises; there were only 10 to 12 attempts per model and no special elicitation. AISI says the results do not confirm performance on other kinds of tasks, such as exploit development.
- **AISI's conclusion:** the gap between closed and open-weight models of 4 to 7 months still holds, but the capability level of open models has risen. AISI stresses cyber security fundamentals and cites the UK's National Cyber Security Centre warning that today's closed frontier could become open-weight in 2027.

## Why it matters

This is a government evaluator, not a lab, saying an open-weight model can match a closed frontier model on multi-step network attacks in a controlled setting. Because the weights are public, anyone can run the model without the safeguards a hosted API applies, so defenders cannot rely on access controls alone. The limits matter as much as the headline: no defenders, few attempts and one intended path mean the ranges show capability, not how an attack would fare against a monitored network.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Claude Mythos 5 is an Anthropic model, so Anthropic has an interest in how this comparison is read; we report AISI's figures as published.
