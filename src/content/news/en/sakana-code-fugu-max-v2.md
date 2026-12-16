---
title: "Sakana AI releases Sakana Code, an open-source coding agent, and Fugu Max v2 at $1 and $4.50 per million tokens"
summary: "Sakana AI released Sakana Code and Fugu Max v2 on 15 December 2026. The coding agent's engine and command line are under Apache 2.0, with a Mac app and a macOS and Linux CLI. Fugu Max v2 costs $1 per million input and $4.50 per million output tokens. The benchmark scores are Sakana's own runs."
seoTitle: "Sakana Code: open-source agent, Fugu Max v2"
seoDescription: "Sakana AI released Sakana Code (Apache 2.0) and Fugu Max v2 on 15 Dec 2026 at $1 input and $4.50 output per million tokens; scores are Sakana's own."
lang: en
publishedAt: 2026-12-16T05:28:00Z
entities:
  - Sakana AI
  - Sakana Code
  - Fugu Max v2
topics:
  - Agents
  - Models
  - Coding
translationKey: sakana-code-fugu-max-v2
image: /images/news/sakana-code-fugu-max-v2-2026-12-15.jpg
imageAlt: "Deyron Labs graphic: Sakana AI releases Sakana Code, an Apache 2.0 coding agent, with Fugu Max v2 at $1 input and $4.50 output per million tokens, on 15 December 2026"
sources:
  - title: "Sakana Code and Fugu Max v2: Closing the Loop for Evolving Agents"
    url: "https://sakana.ai/sakana-code-release/"
    publisher: "Sakana AI"
    primary: true
---

## What happened

On 15 December 2026, Tokyo-based Sakana AI released **Sakana Code**, a coding agent, together with **Fugu Max v2**, an orchestration model that is the agent's default. Sakana says the core engine and command-line tool of Sakana Code are open source under the Apache 2.0 license on GitHub. Fugu Max v2 is also available directly through Sakana's API.

## Key details

- **Where it runs:** a desktop app for macOS and a command-line tool for macOS and Linux. Sakana says Windows support will be announced when it is ready.
- **API price for Fugu Max v2:** $1.0 per million input tokens, $4.5 per million output tokens and $0.1 per million cached input tokens. New users get $10 in credits until 31 January 2027, which Sakana describes as a limited-time offer.
- **Who ran the tests:** Sakana says the Fugu Max v2 scores are from its own runs, averaged over three repetitions of each task. Scores and costs for other models come from published third-party evaluations that the page names (OpenRouter, Artificial Analysis and Zapier's AutomationBench leaderboard).
- **Sakana's reported results (score, cost per task):**
  - Terminal-Bench 4.0: 72.2 at the highest effort setting ("xhigh") at $1.53, against 68.8 at $3.90 for Kimi K3.1 Pro.
  - DeepSWE: 85.0 at $0.56, against 79.6 at $6.15 for Gemini 4 Carbon.
  - MMMU-Pro (vision): 89.0 at $0.03, against 81.8 for Claude Opus 5.5 and for Kimi K3.1 Pro.
  - Terminal-Bench-Science 0.1: 69.0 at $1.48, below the 78.6 that Sakana lists for GPT-6.2 Astra at $6.27. Sakana says Fugu is within a few points of Gemini 4 Neon and Claude Fable 5.2 there.
  - Agent harness comparison: Sakana Code with Fugu Max v2 averaged 75.4 at $0.57 per task, the top entry among the combinations Sakana tested.
- **Limits Sakana names:** one benchmark it excludes from the average (SWE-PolyBench Verified) did not isolate the agent's network, and some agents downloaded the task's reference fix. Terminal-Bench 4.0 scores in the harness comparison differ from the model-level table because each harness runs the benchmark itself.

We have not seen independent tests of either release. Sakana's earlier work with Hitachi is covered in [our article on the alliance](https://deyronlabs.com/en/news/sakana-ai-hitachi-alliance/).

## Why it matters

A coding agent whose engine and command line are open under Apache 2.0 can be inspected and changed, which is uncommon among agents tied to a company's own model. The reported numbers pair scores with a cost per task, which is the figure that decides whether an agent is practical for daily use, but the comparison mixes Sakana's runs with other labs' published numbers, so it is a starting point for your own test rather than a ranking. It is available now on Mac and Linux; Windows users have no date.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. The article mentions Claude models only as comparison results reported by Sakana.
