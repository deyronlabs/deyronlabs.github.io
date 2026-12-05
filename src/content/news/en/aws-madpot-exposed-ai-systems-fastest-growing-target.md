---
title: "AWS says attacks on exposed AI systems are its fastest-growing threat, with exploit attempts up about 800% in 2026"
summary: "An AWS report on its MadPot honeypot network says exploitation attempts on AI software CVEs rose from about 680,000 in Q1 to 6.2 million in Q3 2026, roughly +800% against about +80% for other technologies. AWS also describes an AI agent that completed an intrusion on a decoy in 12.7 minutes. The data covers Q1-Q3 2026 and is AWS's own."
seoTitle: "AWS MadPot: AI system attacks up ~800% in 2026"
seoDescription: "AWS's MadPot report says exploit attempts on AI software rose from ~680,000 to 6.2 million between Q1 and Q3 2026, ~+800%; the data is AWS's own."
lang: en
publishedAt: 2026-12-05T01:00:00Z
entities:
  - AWS
  - Amazon
  - MadPot
  - GuardDuty
  - MCP
topics:
  - Security
  - Agents
  - Research
translationKey: aws-madpot-exposed-ai-systems-fastest-growing-target
image: /images/news/aws-madpot-exposed-ai-systems-fastest-growing-target-2026-12-05.jpg
imageAlt: "Deyron Labs graphic: AWS MadPot report, exploitation attempts on AI software rose about 800 percent from roughly 680,000 in Q1 to 6.2 million in Q3 2026; an AI agent completed an intrusion on a decoy in 12.7 minutes"
sources:
  - title: "AWS MadPot findings: Exposed AI systems are a top target for attackers"
    url: "https://www.aboutamazon.com/news/aws/aws-madpot-ai-threat-intelligence"
    publisher: "Amazon"
    primary: true
---

## What happened

AWS published "AWS MadPot findings: Exposed AI systems are a top target for attackers" on the Amazon news site. MadPot is AWS's threat-intelligence honeypot network, which AWS describes as tens of thousands of sensors handling about 2 billion interactions a day. The page itself carries no clear publication date (it appears in a section about re:Invent 2026); the data covers the first three quarters of 2026. We read the page in a browser on 4 December 2026. The figures below are AWS's own and have not been independently verified.

## Key details

- **Growth in attacks (AWS):** attempts to exploit CVEs in AI software rose from about 680,000 in Q1 to 6.2 million in Q3 2026, roughly +800%, compared with roughly +80% for other technologies.
- **Novelty (AWS):** more than 70% of the exploits aimed at AI in 2026 had not appeared before, and nearly half targeted vulnerabilities disclosed in 2026.
- **Speed (AWS):** the median time to a first contact with a new sensor fell from 19.5 hours in 2024 to 107 minutes in 2026; the fastest first contact was 87 seconds.
- **Agent activity (AWS):** in one case, which AWS rates "moderate confidence", an AI agent carried out an intrusion on an MCP decoy in 12.7 minutes, with 94 actions and the first correct tool found in 348 ms. In August 2026 an attempt was made to plant hidden instructions in MCP tool definitions, and one operator coordinated a team of agents against an LLM honeypot.
- **Conflict of interest:** AWS sells security services, including GuardDuty and WAF, and the report promotes them. The dataset is AWS's own.

## Why it matters

The report suggests that AI infrastructure exposed to the internet, including agent and MCP servers, is being probed within minutes of appearing. Because the numbers come from AWS's own honeypots and AWS has a commercial interest in the topic, they show a trend rather than a measured share of all attacks. Teams running AI services should treat default-open endpoints and unreviewed tool definitions as risks to close first.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Claims are AWS's own unless stated otherwise.
