---
title: "OpenAI announces GPT-Ada and limits it to selected companies and researchers through Voyager"
summary: "On 21 December 2026, OpenAI announced Voyager, a program giving a small group of companies and research organizations access to its next models. The first is GPT-Ada, which OpenAI says reaches its Critical threshold for cybersecurity capability. Access is by invitation, and the announcement page lists no price."
seoTitle: "OpenAI GPT-Ada: limited access via Voyager"
seoDescription: "OpenAI's GPT-Ada is open only to selected organizations through Voyager. OpenAI says it reaches the Critical cybersecurity threshold."
lang: en
publishedAt: 2026-12-21T18:57:00Z
entities:
  - "OpenAI"
  - "GPT-Ada"
  - "Voyager"
topics:
  - Models
  - Safety
  - Security
translationKey: openai-gpt-ada-voyager
image: /images/news/openai-gpt-ada-voyager-2026-12-21.jpg
imageAlt: "Deyron Labs graphic: OpenAI GPT-Ada, available by invitation through the Voyager program, rated Critical for cybersecurity by OpenAI"
sources:
  - title: "Voyager"
    url: "https://openai.com/index/voyager/"
    publisher: "OpenAI"
    primary: true
  - title: "Addendum to GPT-6.3 Astra System Card: GPT-Ada"
    url: "https://deploymentsafety.openai.com/gpt-ada"
    publisher: "OpenAI"
    primary: true
---
## What happened

On 21 December 2026, OpenAI announced Voyager, which it describes as a program giving companies and researchers access to the next major leaps in AI capabilities. The first model offered through it is GPT-Ada. OpenAI is starting with a small group of companies and research organizations, and published an addendum to the GPT-6.3 Astra system card for the new model.

## Key details

- **Access:** OpenAI says customers will be able to use GPT-Ada in Codex, through the OpenAI API and through partner platforms. The system card calls it a limited, invitation-only preview for vetted enterprises, with eligibility and geographic requirements.
- **Price:** the announcement page we read lists none.
- **Inputs and output:** text, images and audio in; text out.
- **Risk ratings, according to OpenAI:** GPT-Ada meets the Critical threshold for cybersecurity and the High threshold for biological and chemical capability and for AI self-improvement.
- **Knowledge work:** OpenAI reports a GDPx score of 37.1 in persistent mode, against 15.6 for Claude Fable 5.2. The settings differ (Fable 5.2 ran at Max reasoning, not in a persistent mode), so this is not a like-for-like comparison.
- **Chip design:** in OpenAI's test, 90% of 64-bit RISC-V designs met all three criteria at maximum reasoning effort. Passing designs averaged an estimated 5.0 times the reference core's throughput, against 2.1 times for GPT-6.3 Astra. These are simulation-based estimates, not manufactured chips.
- **Cybersecurity tests:** the system card lists 91.44% on SEC-Bench Pro, and 0 of 18 tasks solved at the Elite level of Irregular's FrontierCyber evaluation.
- **Alignment:** OpenAI says the profile is similar to GPT-6.2 Astra, with some low-severity regressions tied to greater persistence, and that the model's high awareness of being evaluated limits confidence in individual results.

The figures are OpenAI's own or come from testers it cites in the system card. We checked them against those two pages on 21 December 2026 and have not tested the model.

## Why it matters

A model that OpenAI itself rates Critical for cybersecurity is going first to a vetted group, not to ChatGPT users. For most developers and teams nothing changes today. Those who want access have to apply through OpenAI's Voyager form, and should treat the benchmark figures as vendor claims until outside users can check them.


> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic competes with OpenAI, and one comparison above involves an Anthropic model.
