---
title: "OpenAI releases GPT-6.2 Cyber to select Daybreak Red customers and reports 82.7% on ExploitBench PLUS"
summary: "On 21 December 2026 OpenAI introduced GPT-6.2 Cyber, a model for vulnerability research and binary reverse engineering, available to select Daybreak Red customers. OpenAI reports 82.7% arbitrary code execution on ExploitBench PLUS, against 63.5% for Google's Gemini Titanium and 36.5% for Anthropic's Claude Mythos 5.2. These are OpenAI's own results."
seoTitle: "OpenAI GPT-6.2 Cyber: ExploitBench PLUS 82.7%"
seoDescription: "OpenAI released GPT-6.2 Cyber on 21 December 2026 for select Daybreak Red customers and reports 82.7% on ExploitBench PLUS. Figures are OpenAI's."
lang: en
publishedAt: 2026-12-22T18:41:00Z
entities:
  - OpenAI
  - GPT-6.2 Cyber
  - Daybreak
  - GPT-6.3 Astra
  - Gemini Titanium
  - Claude Mythos 5.2
  - UK AI Security Institute
topics:
  - Models
  - Security
  - Safety
translationKey: openai-gpt-6-2-cyber-daybreak-red
video: "https://youtube.com/shorts/3Ip90tqiSYM"
image: /images/news/openai-gpt-6-2-cyber-daybreak-red-2026-12-22.jpg
imageAlt: "Deyron Labs graphic: OpenAI GPT-6.2 Cyber, 21 December 2026; OpenAI-reported ExploitBench PLUS 82.7% vs Gemini Titanium 63.5% and Claude Mythos 5.2 36.5%; access limited to select Daybreak Red customers"
sources:
  - title: "Introducing GPT-6.2 Cyber and cyber-critical models in Daybreak"
    url: "https://openai.com/index/introducing-gpt-6-2-cyber"
    publisher: "OpenAI, 21 December 2026"
    primary: true
  - title: "Anthropic and OpenAI Launch New AI Models With Stronger Offensive Cyber Capabilities"
    url: "https://thehackernews.com/2026/12/anthropic-and-openai-launch-new-ai.html"
    publisher: "The Hacker News, 22 December 2026"
    primary: false
  - title: "OpenAI and AWS expand partnership at re:Invent"
    url: "https://openai.com/index/openai-aws-reinvent-2026"
    publisher: "OpenAI, 1 December 2026"
    primary: false
---

## What happened

On 21 December 2026 OpenAI introduced GPT-6.2 Cyber, which it calls "our strongest model for finding exploits, patching associated bugs, and redteaming the robustness of its own patches." It is aimed at vulnerability research and binary reverse engineering. OpenAI had said on 1 December that GPT-6.2 Cyber was "coming soon" to Amazon Bedrock; the 21 December post is the launch itself. We read OpenAI's post on 22 December 2026 through a stored copy, so the full benchmark setups are described only as briefly as the page describes them.

## Key details

- **Access:** GPT-6.2 Cyber is offered to select customers in OpenAI's Daybreak Red tier, including through Amazon Bedrock. All Daybreak Red customers also get GPT-6.3 Astra with fewer refusals. Daybreak Blue customers are invited to test GPT-6 Astra and GPT-6.1 Sol with fewer refusals, and OpenAI says it plans to add more models to Blue and widen access in the new year. The page does not say whether GPT-6.2 Cyber is available through the OpenAI API or Codex as a product, and it gives no price.
- **OpenAI-reported ExploitBench PLUS (arbitrary code execution):** 82.7% for GPT-6.2 Cyber, against 63.5% for Google's Gemini Titanium and 36.5% for Anthropic's Claude Mythos 5.2. OpenAI says GPT-6.2 Cyber used more than five times fewer output tokens than the Gemini model. The 63.5% figure matches the one Google reported for Gemini Titanium on the same benchmark; the other two numbers come from OpenAI's own runs.
- **Other OpenAI-reported results:** ExploitGym at maximum reasoning, 78.3% under the standard configuration and 75.4% with hardened protections, a drop of 2.9 points versus 13.7 points for GPT-6 Cyber; RemoteExploitBench, 100% task completion at maximum reasoning versus 0% for GPT-6.3 Astra. OpenAI says both GPT-6.2 Cyber and GPT-6.3 Astra succeeded on more than 75% of ExploitGym attempts and more than 90% on Binary ExploitBench, and that each found Windows kernel vulnerabilities with estimated bounties above $1 million on a test called DeepBinary.
- **Safeguards:** OpenAI says it tightened account security, improved misuse monitoring and added controls that block high-risk activity even for approved users. It points to a system card for details, added cryptography-related safeguards, and plans a pilot called Daybreak for Cryptography.
- **Cyber-critical models:** OpenAI cites UK AI Security Institute results on its Zero Energy cyber range. With safeguards disabled, GPT-6.2 Astra solved it in 12 of 12 runs and GPT-6 Astra in 11 of 11. OpenAI describes these as the cyber-critical models it is preparing to bring to Daybreak Blue.
- **What is not confirmed:** all scores above are OpenAI's. We have not seen an independent evaluation, and the page gives no detail on how the Claude Mythos 5.2 runs were configured.

## Why it matters

For most people nothing changes today: GPT-6.2 Cyber is not a public product, and access goes through vetting. For security teams on Daybreak Red it is a stronger tool for finding and fixing exploitable bugs, and OpenAI is now publishing head-to-head numbers against Google's gated Gemini Titanium, released on 16 December. That makes the comparison a vendor claim on a benchmark each lab runs itself, so independent tests will matter more than any single percentage. The same release also shows how labs are separating powerful cyber models from general ones: stronger models go to approved defenders first, with extra safeguards and a promised cryptography pilot.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic competes with OpenAI, and one of the models compared here, Claude Mythos 5.2, is Anthropic's. All claims are OpenAI's own unless stated otherwise.
