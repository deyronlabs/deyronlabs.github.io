---
title: "Stripe launches Vault to store payment credentials for purchases made by people or AI agents"
summary: "On 18 December 2026, Stripe introduced Vault, storage for payment credentials used in human or agent-driven transactions, processed on Stripe or another processor. Stripe says agent developers can issue Visa and Mastercard agentic tokens, so the agent never sees the card number."
seoTitle: "Stripe Vault: card tokens for AI agents"
seoDescription: "Stripe Vault, announced 18 December 2026, stores payment credentials and lets agent developers issue Visa and Mastercard agentic tokens."
lang: en
publishedAt: 2026-12-21T18:50:00Z
entities:
  - "Stripe"
  - "Stripe Vault"
  - "Visa"
  - "Mastercard"
topics:
  - Agents
  - Products
translationKey: stripe-vault-ai-agents
image: /images/news/stripe-vault-ai-agents-2026-12-21.jpg
imageAlt: "Deyron Labs graphic: Stripe Vault stores payment credentials and issues Visa and Mastercard agentic tokens so agents do not see card numbers"
sources:
  - title: "Introducing Stripe Vault"
    url: "https://stripe.com/blog/introducing-stripe-vault"
    publisher: "Stripe"
    primary: true
---
## What happened

Stripe introduced Vault in a post dated 18 December 2026. It is storage for payment credentials used in transactions started by people or by AI agents, and Stripe says those payments can be processed on Stripe or with another processor.

## Key details

- **Scale:** Stripe says it stores more than 12 billion network tokens and is certified at PCI Level 1.
- **Agent tokens:** developers building agents can issue Visa and Mastercard agentic tokens, with other networks listed as coming soon. The agent does not see the card number.
- **Network programs:** Vault supports Visa Intelligent Commerce and Mastercard Agent Pay.
- **Authorization Boost:** Stripe reports 3.8% higher acceptance on average, and costs up to 3.3% lower. The cost figure applies only to custom interchange.
- **Not stated:** the post we read gives no price for Vault and no list of supported countries.

The figures are Stripe's own. We have not tested the product.

## Why it matters

An agent that buys things needs a way to pay without holding your card number. If you build one, tokens issued through a vault are a safer pattern than passing card details to the model. Check pricing and country availability with Stripe before planning around it.


> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
