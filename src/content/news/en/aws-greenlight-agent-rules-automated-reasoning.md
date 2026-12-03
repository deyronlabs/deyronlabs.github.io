---
title: "AWS launches Greenlight in preview, a service that turns plain-language agent rules into deterministic checks"
summary: "AWS announced Greenlight on 1 December 2026, a preview service that uses automated reasoning to turn natural-language rules into deterministic rules for AI agents. The rules run in an enforcement engine outside the agent. AWS says it works as a power for Kiro and as a plugin for Claude Code and Codex. Pricing, regions and a general-availability date were not stated."
seoTitle: "AWS Greenlight: rules for AI agents (preview)"
seoDescription: "AWS announced Greenlight in preview on 1 December 2026: automated reasoning turns plain-language rules into checks enforced outside the AI agent."
lang: en
publishedAt: 2026-12-03T02:10:00Z
entities:
  - AWS
  - Greenlight
  - Strands Box
  - Kiro
  - Claude Code
  - Codex
topics:
  - Agents
  - Safety
  - Products
translationKey: aws-greenlight-agent-rules-automated-reasoning
image: /images/news/aws-greenlight-agent-rules-automated-reasoning-2026-12-03.jpg
imageAlt: "Deyron Labs graphic: AWS Greenlight in preview turns plain-language rules into deterministic checks enforced outside the AI agent, with plugins for Claude Code, Codex and Kiro"
sources:
  - title: "AWS Greenlight: automated reasoning for AI agents"
    url: "https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents"
    publisher: "Amazon"
    primary: true
---

## What happened

On 1 December 2026 AWS announced Greenlight, an automated-reasoning service, in preview, that converts rules written in natural language into deterministic rules for AI agents. We read AWS's announcement in a browser on 2 December 2026. Everything below is AWS's own description; we have not tested the service.

## Key details

- **How it works (AWS):** the rules run in an enforcement engine outside the agent. AWS names Strands Box, an open-source sandbox, as that engine.
- **Where the rules come from:** Greenlight can generate rules from documents, procedures, runbooks, AWS Context and earlier agent traces, and it proposes new rules after deployment.
- **How to use it:** AWS says it is available as a "power" for Kiro and as a plugin for Claude Code and Codex.
- **Named partners and plans:** AWS lists Delta Air Lines, LoanLogics, Datadog, Paylocity, ServiceNow, Accenture and Salesforce (Agentforce), among others. Multi-agent support and the AWS Context integration are described as coming later.
- **Not stated:** pricing, regions, a general-availability date, and limits on what the guarantees cover. Wording about mathematical certainty is AWS's own, and any guarantee depends on the rules and assumptions behind it.

## Why it matters

Many agent guardrails are instructions inside a prompt, which a model can ignore or misread. Greenlight moves the check outside the model and makes it deterministic, which is easier to audit but only as good as the rules it is given. Because it is a preview with no pricing or independent testing, teams building agents should treat it as something to try on low-risk workflows first.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Claude Code, made by Anthropic, is one of the tools Greenlight supports. All claims are AWS's own unless stated otherwise.
