---
title: "Cloudflare open-sources a new security audit skill for coding agents"
summary: "On 9 December 2026 Cloudflare published a new version of its security-audit skill for coding agents under the MIT license. In Cloudflare's own test it found seven of ten known bugs, plus the critical part of an eighth, for $190 in total, and the company says findings are leads to verify."
seoTitle: "Cloudflare open-sources security audit skill"
seoDescription: "Cloudflare released an MIT-licensed security audit skill for coding agents on 9 December 2026; it found 7 of 10 known bugs in its test."
lang: en
publishedAt: 2026-12-11T20:24:00Z
entities:
  - "Cloudflare"
topics:
  - Security
  - Coding
  - Agents
  - Open source
translationKey: cloudflare-security-audit-skill
image: /images/news/cloudflare-security-audit-skill.jpg
imageAlt: "Deyron Labs graphic: Cloudflare security audit skill, MIT license, found 7 of 10 known bugs in Cloudflare's test, $190 total"
sources:
  - title: "Open-sourcing the new security-audit skill"
    url: "https://blog.cloudflare.com/new-security-audit-skill/"
    publisher: "Cloudflare, 9 December 2026"
    primary: true
  - title: "cloudflare/security-audit-skill"
    url: "https://github.com/cloudflare/security-audit-skill"
    publisher: "GitHub"
    primary: true
---

## What happened

Cloudflare released a new open-source version of its security-audit skill, a set of instructions that turns a coding agent into a structured code reviewer. The first version appeared in June.

## Key details

- **License and requirements:** MIT; Node.js 18 or newer, git and a capable model. It works with OpenCode, Claude Code, Codex and Pi.
- **How it works:** a full audit maps the code and its trust boundaries, sends separate agents to hunt for flaws, has fresh agents verify each candidate and writes a report.
- **Cost (Cloudflare's estimate):** about $15 to $100 in model costs for a typical service.
- **Test (Cloudflare's own):** on ten real bugs in ten repositories it found seven and the critical part of one more, and missed two that sat in third-party libraries it did not read. The total cost was $190.
- **Limits:** the authors say findings are leads from reading code, not proof, and that two runs can find different flaws.

We found no independent evaluation.

## Why it matters

Small teams can get a first-pass security review without a specialist tool, but the output needs a human to confirm each finding. A clean report does not mean the code is safe, especially for flaws inside dependencies.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
