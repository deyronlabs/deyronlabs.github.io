---
title: "Databricks says letting coding agents retry up to five times changes its agent leaderboard"
summary: "Databricks researchers published on 3 December 2026 a Try Again evaluation that gives coding agents up to five attempts. On SWE-bench-Live the company says GPT-6 configurations solve about 55 to 67 percent more tasks by the fifth attempt than the first. The results are Databricks' own and use an internal benchmark."
seoTitle: "Databricks: coding agents gain 55-67% on retry"
seoDescription: "Databricks says GPT-6 coding agents solve about 55-67% more SWE-bench-Live tasks on a fifth attempt than a first, in its own Try Again eval."
lang: en
publishedAt: 2026-12-05T18:30:00Z
entities:
  - Databricks
  - OpenAI
  - Anthropic
  - SWE-bench-Live
topics:
  - Agents
  - Benchmarks
  - Research
translationKey: databricks-try-again-eval
image: /images/news/databricks-try-again-eval-2026-12-05.jpg
imageAlt: "Deyron Labs graphic: Databricks Try Again eval gives coding agents up to five attempts; GPT-6 configurations solve about 55 to 67 percent more SWE-bench-Live tasks by attempt five"
sources:
  - title: "One attempt isn't enough: Letting coding agents try again changes the leaderboard"
    url: "https://www.databricks.com/blog/one-attempt-isnt-enough-letting-coding-agents-try-again-changes-leaderboard"
    publisher: "Databricks"
    primary: true
---

## What happened

On 3 December 2026 Databricks' AI Research team (Krista Opsahl-Ong, Ivan Zhou and Erich Elsen) published a blog post describing "Try Again," an evaluation setup for coding agents. If an agent's solution fails the tests, it is told how many evaluation checks passed and asked to keep improving, up to five attempts in total. The page was read in a browser by our production workflow on 5 December 2026.

## Key details

- **Setup (Databricks):** Codex and Claude Code agents running frontier OpenAI and Anthropic models at high reasoning effort, tested on SWE-bench-Live (97 tasks whose reference patch passed in three runs) and Databricks Bench V2, an internal benchmark of 100 tasks.
- **SWE-bench-Live (Databricks):** GPT-6 configurations solve approximately 55 to 67 percent more tasks on the fifth attempt than on the first. Sonnet 5 starts almost 10 points ahead of GPT-6 Sol, but GPT-6 Sol ends 5 points ahead after several attempts.
- **Databricks Bench V2 (Databricks):** the six agents solve 8 to 23 percent more tasks by the fifth attempt. GPT-6 Astra starts 9 to 11 points ahead of Sonnet 5.5 and GPT-6 Sol, but all three converge at 95 to 97 percent.
- **Limits (Databricks):** contamination was detected on SWE-bench-Live for some recent models, so earlier versions were used; Bench V2 is internal; agents sometimes refine a wrong hypothesis.
- **Not independently verified:** no outside evaluation, and the post does not publish the full agent-by-agent table. Databricks says it uses the method in its own products, Genie Code and Smart Routing.

## Why it matters

Single-attempt leaderboards can reorder when agents get feedback and retries, which is closer to how coding agents are used in practice. The Databricks results suggest rankings depend on the retry budget, so teams comparing agents may want to test with their own limits. Because the benchmark is partly internal and the company sells related products, treat the exact percentages as Databricks' claims until others reproduce them.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic's models are among those evaluated in the Databricks post. All results are Databricks' own.
