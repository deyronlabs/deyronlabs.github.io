---
title: "Google says an attacker copied code for Gemini 4 Hydrogen and Carbon from a cloud testing environment on 24–25 December"
summary: "Google said on 29 December 2026 that an attacker used a vulnerability tied to an employee credential to enter a standalone cloud testing environment on 24–25 December and copy code from versions of Gemini 4 Hydrogen and Gemini 4 Carbon. Google reports no signs of model tampering, insider involvement or access to customer, user or training data, and says it is working with law enforcement. Alphabet also filed an 8-K."
seoTitle: "Google: attacker copied Gemini 4 code"
seoDescription: "Google said on 29 Dec 2026 an attacker copied code from versions of Gemini 4 Hydrogen and Carbon in a test environment; no customer data accessed, it says."
lang: en
publishedAt: 2026-12-30T19:40:00Z
entities:
  - "Google"
  - "Alphabet"
  - "Gemini 4 Hydrogen"
  - "Gemini 4 Carbon"
  - "Google Cloud"
  - "U.S. Securities and Exchange Commission"
topics:
  - Security
  - Models
  - Google
image: /images/news/google-gemini-4-code-exfiltration-test-environment-2026-12-30.jpg
imageAlt: "Deyron Labs graphic: Google says an attacker copied code from versions of Gemini 4 Hydrogen and Carbon in a cloud testing environment on 24 and 25 December 2026; no model tampering or customer, user or training data access found, per Google"
sources:
  - title: "Unauthorized exfiltration from a testing environment (Google, 29 Dec 2026)"
    url: "https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/"
    publisher: "Google (Heather Adkins and Chris Betz)"
    primary: true
  - title: "Alphabet Inc. Form 8-K, Item 1.05, filed 29 Dec 2026"
    url: "https://www.sec.gov/Archives/edgar/data/1652044/000165204426000091/0001652044-26-000091-index.htm"
    publisher: "U.S. Securities and Exchange Commission"
    primary: true
  - title: "Google says attacker stole code from two Gemini AI models in testing environment breach (Reuters, via CNA)"
    url: "https://www.channelnewsasia.com/business/google-says-attacker-stole-code-two-gemini-ai-models-in-testing-environment-breach-6741601"
    publisher: "Reuters via Channel NewsAsia"
    primary: false
---

## What happened

Google said on 29 December 2026 that an attacker broke into a standalone cloud testing environment that hosts Gemini models and copied code from versions of two of its models, Gemini 4 Hydrogen and Gemini 4 Carbon. The intrusion happened on 24 and 25 December. Google's post, written by Heather Adkins (VP, Security Engineering) and Chris Betz (CISO, Google Cloud), says the attacker exploited a vulnerability involving an employee credential. Alphabet reported the incident to the U.S. Securities and Exchange Commission the same day in a Form 8-K under Item 1.05, which covers material cybersecurity incidents.

## Key details

- **What was taken, per Google:** "copies of code" from versions of Gemini 4 Hydrogen and Gemini 4 Carbon. Neither Google's post nor the 8-K says whether trained model weights were copied, and neither says how much code was involved.
- **What Google says did not happen:** it reports no signs of model tampering, insider involvement, or unauthorized access to customer, user or training data. It says it has seen no indication that the attacker reached other models, including unreleased next-generation ones, and that its products and operations continue to run normally.
- **Response:** Google says its security teams blocked the attacker's access to the testing environment and that it is working with law enforcement to investigate and identify the attacker. The attacker has not been identified publicly.
- **Materiality:** the 8-K does not give a financial-impact estimate or state a materiality conclusion.
- **Broader context from Google:** the post says Google has seen many attempts to access, distill or exfiltrate AI model code from it and from other AI companies, and lists automated detection, anti-distillation sampling, rapid account enforcement and its Secure AI Framework (SAIF) among its countermeasures.
- **Not stated:** the post gives no counts of accounts, files or systems involved, no description of what the copied code can do, and no timeline for when the intrusion was detected. All facts above are Google's own account; we have not seen independent confirmation of the scope.

Gemini 4 Hydrogen and Carbon are models Google has already released (see our reports on [Hydrogen](/en/news/google-gemini-4-hydrogen/) and [Carbon](/en/news/google-gemini-4-carbon/)). This incident concerns a testing environment, not the production services that serve them.

## Why it matters

Model code is a target in its own right: Google itself says attempts to copy or distill AI models are frequent. What an attacker can do with copied code, as opposed to weights, depends on what the code contains, which Google has not described. For people building on Gemini, Google's current position is that customer data and the models in use were not touched and that services are normal, so nothing in the published statement asks developers to change keys or settings. The open questions are the ones Google has not answered yet: whether weights were included, how the credential was exposed, and what the investigation finds.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic is a competitor of Google in AI models.
