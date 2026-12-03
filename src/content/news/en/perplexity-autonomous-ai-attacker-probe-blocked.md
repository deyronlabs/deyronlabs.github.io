---
title: "Perplexity says an autonomous AI agent probed its systems for cloud credentials and was blocked"
summary: "On 2 December 2026 Perplexity published an account of an autonomous, LLM-driven agent that probed its infrastructure for cloud and AI-service credentials in late October and early November. Perplexity says every probe was blocked, nothing was accessed, and the attacker appeared to want Amazon Bedrock models. It does not identify the attacker."
seoTitle: "Perplexity blocks autonomous AI attacker, it says"
seoDescription: "Perplexity says an autonomous AI agent probed it for cloud credentials in Oct-Nov 2026 and every probe was blocked; the attacker is not identified."
lang: en
publishedAt: 2026-12-03T01:30:00Z
entities:
  - Perplexity
  - Amazon Bedrock
topics:
  - Security
  - Agents
translationKey: perplexity-autonomous-ai-attacker-probe-blocked
image: /images/news/perplexity-autonomous-ai-attacker-probe-blocked-2026-12-03.jpg
imageAlt: "Deyron Labs graphic: Perplexity says an autonomous AI agent probed its systems, peak of about 48,000 requests in 13 minutes, nothing accessed, attacker not identified, account is Perplexity's own"
sources:
  - title: "How Perplexity defended against an autonomous AI attacker"
    url: "https://www.perplexity.ai/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker"
    publisher: "Perplexity"
    primary: true
---

## What happened

On 2 December 2026 Perplexity published a post describing an attack on its infrastructure that it says was run by an autonomous, LLM-driven agent. According to Perplexity the agent was looking for cloud and AI-service credentials between late October and early November 2026. We read the post on 3 December 2026. Everything below is Perplexity's own account; we have not seen independent confirmation.

## Key details

- **Timeline (Perplexity's, UTC):** disposable accounts and low-volume reconnaissance from 24 to 28 October; high-rate probing from 2 November, flagged by Perplexity's own agent platform; dedicated monitoring from 3 November; the attacker's exposed server found on 4 November; active response ended on 5 November; probing stopped by 6 to 8 November.
- **Scale:** at the peak on 2 November, roughly 48,000 requests in 13 minutes across 28,000 guessed routes. Perplexity also reports more than 40 disposable-email accounts and roughly 290 proxy addresses by 4 November.
- **Method:** the agent tested server-side URL fetching for request-forgery flaws, swept object storage and API paths, and tried privilege escalation.
- **Goal:** from the attacker's own recovered workspaces, Perplexity says the aim appeared to be access to frontier models on Amazon Bedrock.
- **Outcome claimed:** Perplexity says outbound URL validation and authorization checks blocked every probe and that no internal services, private customer data or platform secrets were accessed. It says it added DNS blocks and tighter network and edge restrictions, and shared indicators with two other affected companies.
- **Not stated:** who the attacker is or why they wanted the access. Perplexity says its findings are likely only one slice of a larger operation, and that its account of the other companies relies partly on the attacker agent's own notes, which can be misread.

## Why it matters

Security teams have warned about AI agents being used for attacks; this is one company's detailed account of one, including request counts and a timeline. The practical lesson Perplexity draws is that ordinary controls, such as validating outbound URLs and checking authorization, stopped it. The claim that nothing was accessed rests on Perplexity's own logs, and the other affected companies have not been named or heard from.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Perplexity is a competitor of Anthropic's products. All claims are Perplexity's own unless stated otherwise.
