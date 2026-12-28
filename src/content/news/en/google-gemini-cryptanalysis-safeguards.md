---
title: "Google adds cryptanalysis safeguards to its newest Gemini models and bans using them to weaken widely used cryptography"
summary: "On 27 December 2026 Google DeepMind said it is updating its Generative AI Prohibited Use Policy to ban using its models to reduce the security of widely used cryptography, and rolling out safeguards on its latest Gemini models, Carbon and Neon. Google says defensive security work, teaching and proof-checking stay allowed, and that some requests may be refused unnecessarily."
seoTitle: "Google adds Gemini cryptanalysis safeguards"
seoDescription: "Google DeepMind said on 27 Dec 2026 that Gemini Carbon and Neon now block requests that break widely used cryptography, under an updated use policy."
lang: en
publishedAt: 2026-12-28T19:40:00Z
entities:
  - "Google DeepMind"
  - "Google"
  - "Gemini"
  - "Gemini Carbon"
  - "Gemini Neon"
  - "Generative AI Prohibited Use Policy"
topics:
  - Policy
  - Safety
  - Security
image: /images/news/google-gemini-cryptanalysis-safeguards-2026-12-28.jpg
imageAlt: "Deyron Labs graphic: Google DeepMind, 27 Dec 2026, bans using Gemini to weaken widely used cryptography and adds safeguards to Gemini Carbon and Neon; defensive work, teaching and proofs stay allowed"
sources:
  - title: "Dedicated cryptanalysis safeguards for Gemini (Google DeepMind, 27 Dec 2026)"
    url: "https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/"
    publisher: "Google DeepMind"
    primary: true
  - title: "Google says it's adding guardrails to prevent Gemini from weakening cryptography (TechCrunch, 27 Dec 2026)"
    url: "https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/"
    publisher: "TechCrunch"
    primary: false
---

## What happened

Google DeepMind published a post on 27 December 2026 saying Google is adding safeguards to its latest Gemini models so they cannot be used to weaken widely used cryptography. It is also changing its Generative AI Prohibited Use Policy to say so directly. The post's key line is: "using our models to reduce the security of widely used cryptography is prohibited." TechCrunch reported the change the same day.

## Key details

- **Which models:** Google says the safeguards are rolling out on its latest Gemini models, currently named Carbon and Neon.
- **What they target:** requests that break widely used cryptographic schemes, weaken the hardness assumptions cryptography rests on, or narrow the complexity-class gap in ways that affect cryptography.
- **What stays allowed, per Google:** defensive work such as porting code to post-quantum cryptography, using cryptographic libraries, security reviews and hardening; educational study of cryptography and cryptanalysis algorithms; and generating and checking mathematical proofs, including the formal verification of the Signal protocol with AlphaProof Code.
- **Expected reach:** Google says it expects the guardrails to affect "a limited number of very specific requests", and acknowledges they may sometimes cause unnecessary refusals while it works to reduce false positives.
- **Context Google cites:** a 2 December advisory from the NSA, CISA and the Office of the National Cyber Director urging faster migration to post-quantum encryption, which Google and other AI labs and internet companies pledged to support.
- **Not published:** the post gives no refusal rates, test results or list of blocked request types. We have not tested the safeguards, and every description above is Google's own.

## Why it matters

Google now has a written restriction on cryptanalysis work, joining Anthropic, whose Usage Policy added a similar ban earlier this month (see [our report](/en/news/anthropic-cryptography-usage-policy/)). For developers and researchers, the practical question is where "weakening" ends and defensive or educational work begins, since Google itself says some legitimate requests may be refused. Anyone using Gemini for post-quantum migration or cryptography coursework should expect occasional refusals and read the policy wording before relying on it for research.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic is mentioned as another company with a similar policy.
