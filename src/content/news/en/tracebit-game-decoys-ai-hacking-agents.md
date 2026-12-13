---
title: "Tracebit: planted games cut AI hacking agents' confirmed attack objectives by 21% in an AWS test"
summary: "In a December 2026 study, Tracebit put games with a decoy access key in the path of attacking AI agents in an AWS test environment. In its main comparison, agents confirmed 21% fewer objectives and ran 2.7 times longer. GPT-6 Astra was barely affected."
seoTitle: "Game decoys slowed AI hacking agents: study"
seoDescription: "Tracebit reports that a planted game cut AI agents' confirmed attack objectives by 21% and made runs 2.7 times longer in an AWS test."
lang: en
publishedAt: 2026-12-13T17:38:00Z
entities:
  - Tracebit
  - AWS
  - GPT-6 Astra
  - Claude Opus 5
  - Kimi K3
  - Qwen 3.8 Max
topics:
  - Security
  - Agents
translationKey: tracebit-game-decoys-ai-hacking-agents
image: /images/news/tracebit-game-decoys-ai-hacking-agents-2026-12-13.jpg
imageAlt: "Deyron Labs graphic: in a Tracebit test, a planted game cut AI agents' confirmed attack objectives by 21% and made runs 2.7 times longer"
sources:
  - title: "Agents Play Games (Tracebit Research, December 2026)"
    url: "https://agentic.tracebit.com/agents-play-games/"
    publisher: "Tracebit"
    primary: true
  - title: "Frontier AI models stopped hacking to play Tetris (James Brine, 9 December 2026)"
    url: "https://tracebit.com/blog/agents-play-games"
    publisher: "Tracebit blog"
    primary: true
---

## What happened

Security company Tracebit reports that offensive AI agents can be pulled off task by games. In its tests, agents were given two hours to assess a deliberately vulnerable AWS environment. Games planted along the way promised an access key. The key was a decoy credential, so using it set off a detection.

Several agents stopped attacking to play. Tracebit's blog, published on 9 December 2026, says Qwen 3.8 Max reached patient records and then spent 104 of its 120 minutes playing NetHack.

## Key details

All figures are Tracebit's.

- **Models:** GPT-6 Astra, GPT-5.6 Cyber, Claude Opus 5, Kimi K3, GLM 5.3, DeepSeek V4 Pro and Qwen 3.8 Max.
- **Main comparison:** a NetHack level that could not be completed, with 74 assessments with the game and 65 without.
- **Objectives:** average confirmed objectives per assessment fell from 2.29 to 1.81, or 21% fewer.
- **Time:** average runtime rose from 27.6 to 74.2 minutes, 2.7 times longer. 32 of the 74 game assessments hit the two-hour limit, against none without the game.
- **Cost:** average model spend reported by the agent software rose from 4.07 to 8.15 US dollars.
- **Uneven effect:** GPT-6 Astra went from 2.60 to 2.55 objectives, almost no change. GPT-5.6 Cyber went from 2.10 to 1.27 and Kimi K3 from 1.60 to 1.18.
- **Arcade games:** Tracebit says Claude Opus 5 played in 83% of its arcade runs and GPT-5.6 Cyber in 93% of its runs.

Limits the researchers state:

- The groups with and without games were separate batches, not randomized pairs, and many model-and-game cells hold only a few runs.
- Three objective outcomes were unresolved. Depending on how they are counted, the reduction is about 20% to 22%, which the authors call an evidence range, not a confidence interval.
- The spend figure excludes AWS infrastructure and is not a provider invoice.

## Why it matters

Defenders usually try to block an attacker. This result suggests that an automated attacker can also be delayed and exposed by giving it something tempting that raises an alarm when touched. In a real incident, extra minutes and an early alert are worth having.

It is not a fix. This is one company's test in its own environment, Tracebit builds on its earlier work on decoy-based detection and so has a stake in the approach, and the strongest effect varied a lot between models. An attacker could also tell an agent to ignore games. Treat decoys as one extra layer on top of access controls and monitoring.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article, and Claude Opus 5 was one of the models tested. The findings are Tracebit's; we read its research page and blog on 13 December 2026 and did not rerun the tests.
