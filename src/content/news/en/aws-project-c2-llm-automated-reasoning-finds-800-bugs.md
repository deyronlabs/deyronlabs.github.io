---
title: "AWS says Project C2 pairs language models with automated reasoning and found over 800 bugs in 22 open source projects"
summary: "AWS announced Project Code Confidence (C2), which combines language models with automated reasoning, including the Lean proof assistant, to find subtle concurrency and distributed-systems bugs. AWS says it found over 800 bugs across 22 popular open source projects. Access is limited to a small number of customers, and no price was stated."
seoTitle: "AWS Project C2 finds 800+ bugs, AWS says"
seoDescription: "AWS says Project C2, which combines LLMs with automated reasoning, found over 800 bugs in 22 open source projects; access is limited and no price is given."
lang: en
publishedAt: 2026-12-02T18:00:00Z
entities:
  - Amazon Web Services
  - Project C2
topics:
  - Coding
  - Security
translationKey: aws-project-c2-llm-automated-reasoning-finds-800-bugs
image: /images/news/aws-project-c2-llm-automated-reasoning-finds-800-bugs-2026-12-02.jpg
imageAlt: "Deyron Labs graphic: AWS Project C2 combines language models with automated reasoning; AWS says it found over 800 bugs in 22 open source projects; limited customer access"
sources:
  - title: "Project C2: AWS finds rare bugs that AI models miss"
    url: "https://www.aboutamazon.com/news/aws/aws-project-c2-finds-bugs-ai-models-miss"
    publisher: "Amazon"
    primary: true
---

## What happened

Amazon Web Services described Project Code Confidence, called C2, in a post published during AWS re:Invent 2026. The text of the page we read on 2 December 2026 did not show a publication date. C2 combines language models with automated reasoning, including the Lean proof assistant, to look for subtle concurrency and distributed-systems bugs that language models alone tend to miss. All figures below are AWS's own; we have not seen an independent evaluation.

## Key details

- **Results claimed:** AWS says C2 found "over 800 bugs across 22 popular open source projects". It also says that when run on hundreds of codebases it found similar bugs in nearly all of them.
- **Internal use:** AWS says it also applied the approach to its own services, naming Aurora, DynamoDB and EBS.
- **Examples:** AWS gives two cases: a missing fsync error flag in an open source in-memory database, and a time-of-check-to-time-of-use bug in lease handling in a distributed key-value store built on Raft.
- **Reports to maintainers:** for the bugs it reported, AWS says it included reproductions and tested patches.
- **Availability:** access is for "a limited number of customers" through a sign-up form, with wider availability planned. No price is stated.
- **Not stated:** the names of the affected projects, a list of the bugs, a price, or any independent assessment.

## Why it matters

Open source maintainers already report being overwhelmed by AI-generated bug reports. AWS's claim is that C2 differs because each report comes with a reproduction and a tested patch, which is the part that decides whether a finding helps or adds work for a maintainer. That claim cannot be checked until the affected projects are named. For developers, the product is not generally available yet, so the practical step is to watch the sign-up and see whether independent results appear.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. All claims are Amazon's own unless stated otherwise.
