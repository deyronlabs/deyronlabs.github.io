---
title: "Anthropic adds async tools so Claude can keep working while a long tool call runs"
summary: "Anthropic made async tools generally available in the Claude Messages API on 9 December 2026, with a public beta in Claude Managed Agents. Claude can continue other work while a slow tool call, such as a long test suite, is still running."
seoTitle: "Claude async tools: no more waiting on calls"
seoDescription: "Anthropic's async tools, announced 9 December 2026, let Claude keep working while a long-running tool call finishes in the background."
lang: en
publishedAt: 2026-12-11T20:23:00Z
entities:
  - "Anthropic"
  - "Claude"
  - "Claude Managed Agents"
topics:
  - Agents
  - Coding
  - Products
translationKey: anthropic-claude-async-tools
image: /images/news/anthropic-claude-async-tools.jpg
imageAlt: "Deyron Labs graphic: Anthropic async tools, generally available in the Messages API, let Claude keep working during long tool calls"
sources:
  - title: "Async tools"
    url: "https://claude.com/resources/articles/async-tools"
    publisher: "Anthropic"
    primary: true
  - title: "Async tools: keep Claude working"
    url: "https://claude.com/changelog/async-tools-keep-claude-working"
    publisher: "Anthropic"
    primary: false
  - title: "Async tools documentation"
    url: "https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tools"
    publisher: "Anthropic"
    primary: false
---

## What happened

On 9 December 2026 Anthropic announced async tools for Claude. Until now an agent typically stopped and waited for each tool result. With async tools, the application can say a call is still running and send the result later.

## Key details

- **Messages API:** generally available. The app answers a tool call with a tool result marked as running, then sends the final result when ready. A `wait_20261101` tool lets Claude wait when there is nothing else to do.
- **Managed Agents:** public beta. The agent writes scripts that call tools.
- **Models:** Claude Opus 4.8 and newer.
- **Limits:** not available for batch requests, and not for some organizations and platforms. Check Anthropic's documentation for the list that applies to you.
- **Data handling:** Anthropic says the Messages API feature is eligible for zero data retention (covered models excluded) and is not HIPAA eligible.
- **Timeouts:** no server-side timeout, according to Anthropic. Its example is a test suite that takes 20 minutes.

## Why it matters

Long builds, tests and searches are where coding agents lose the most time. Letting the model continue in the meantime can shorten tasks, but developers have to handle late and failed results in their own code, and should measure the gain on their own workloads.

> Disclosure: this article is about Anthropic, the company that makes Claude, one of the AI tools used to research and draft it. Treat our choice of emphasis with that conflict of interest in mind.
