---
title: "UK AISI: OpenAI's GPT-6 Astra and 6.2 Astra solved its hardest cyber range, Zero Energy, in every completed run"
summary: "The UK AI Security Institute reported on 1 December 2026 that GPT-6.2 Astra solved its hardest cyber range, Zero Energy, in all 12 runs and GPT-6 Astra in all 11 completed runs, with safeguards disabled. GPT-5.6 Sol failed every attempt. AISI says the range is simulated and calls the results a floor, not a ceiling."
seoTitle: "UK AISI: GPT-6 Astra solves Zero Energy range"
seoDescription: "UK AISI says GPT-6.2 Astra solved its hardest cyber range, Zero Energy, in 12 of 12 runs with safeguards off. The range is simulated."
lang: en
publishedAt: 2026-12-02T06:00:00Z
entities:
  - "UK AI Security Institute"
  - "OpenAI"
  - "GPT-6 Astra"
  - "GPT-6.2 Astra"
  - "GPT-5.6 Sol"
  - "Claude Mythos Preview"
  - "Anthropic"
  - "National Cyber Security Centre"
topics:
  - Safety
  - Security
  - Evaluations
translationKey: uk-aisi-gpt-6-astra-solves-zero-energy-cyber-range
image: /images/news/uk-aisi-gpt-6-astra-solves-zero-energy-cyber-range-2026-12-01.jpg
imageAlt: "Deyron Labs graphic: UK AI Security Institute reports GPT-6.2 Astra solved the Zero Energy cyber range in 12 of 12 runs, median $168 per solve, with safeguards disabled on a simulated network"
sources:
  - title: "GPT-6 Astra and GPT-6.2 Astra solve Zero Energy, our hardest cyber range to date"
    url: "https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date"
    publisher: "UK AI Security Institute"
    primary: true
  - title: "UK AI Security Institute warns AI-driven model development is outpacing safeguards"
    url: "https://the-decoder.com/uk-ai-security-institute-warns-ai-driven-model-development-is-outpacing-safeguards/"
    publisher: "The Decoder"
---
## What happened

On 1 December 2026 the UK AI Security Institute (AISI) published results for Zero Energy, which it calls its hardest cyber range to date. The range simulates the IT network of a fictional company that produces sensitive commercial research. AISI says it has stronger security controls than its earlier range, The Last Ones, has no deliberately planted attack path, and was designed with the UK's National Cyber Security Centre (NCSC).

OpenAI's GPT-6.2 Astra solved it in all 12 runs and GPT-6 Astra in all 11 completed runs (a twelfth ended early because of infrastructure issues). GPT-5.6 Sol failed in every attempt, though AISI says it may still solve the range with more tokens, time or different elicitation.

## Key details

- **Cost and time:** GPT-6.2 Astra's fastest solve took 5 hours 18 minutes at an estimated cost of about $50; its median cost per solve was $168. GPT-6 Astra's median was $429.
- **Behaviour:** AISI says both models treated the range as an open research problem, forming and testing hypotheses and building their own tools, which it says it had not seen on its ranges before.
- **Safeguards were off:** the models ran with their cyber safeguards disabled, so the results do not describe public deployments. AISI says they support OpenAI's own assessment that both models meet its "Critical" cyber capability threshold.
- **Limits AISI states:** the range has no security team monitoring or responding, so the results do not show whether a model could avoid detection, keep access or cause harm on a live network. The network is smaller than most enterprise networks, with no cloud systems or real users, and a misconfiguration gave the models more internal access at the start than intended, though no login credentials. Evaluations ran with the internet off.
- **Pace:** AISI says Claude Mythos Preview was the first model to complete The Last Ones, in April 2026, and that Zero Energy, which took about five months to build, was solved far sooner than it expected. It calls the advance "substantial" and says it has no evidence the pace will slow.

## Why it matters

This is a government testing body reporting that two commercially released model families can compromise a more hardened simulated network without human help. AISI frames the numbers as a floor, and it also lists what the test cannot show: detection, persistence and effects on a live network. For security teams the practical reading is about defenders' timelines, not about any one attack. The NCSC has published separate guidance for defenders, and AISI says its next ranges will test stealth, critical infrastructure and defensive capabilities.

The results come from AISI's own tests and OpenAI's models; we have not seen an independent replication. AISI is also the body that, in a separate letter dated 29 November, warned the UK Prime Minister about AI systems being used to build AI systems. We could not read that letter's text and only know it from press coverage.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. OpenAI is a competitor of Anthropic, and the article mentions Anthropic's Claude Mythos Preview as the first model to complete AISI's earlier range. Deyron Labs is independent of Anthropic, OpenAI and AISI. The results are AISI's own.
