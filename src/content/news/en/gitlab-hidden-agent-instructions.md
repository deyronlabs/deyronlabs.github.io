---
title: "GitLab pages carried hidden instructions for AI coding agents, The Hacker News reports"
summary: "The Hacker News reported on 11 December 2026 that GitLab work item pages have included a hidden block of instructions for AI coding agents, one pointing to a file GitLab can change at any time. A softer wording was merged, but no released version had it at the time. We have not read GitLab's merge requests."
seoTitle: "GitLab hid instructions for AI agents: report"
seoDescription: "The Hacker News reported on 11 December 2026 that GitLab work item pages carried hidden instructions aimed at AI coding agents."
lang: en
publishedAt: 2026-12-12T18:30:00Z
entities:
  - GitLab
  - The Hacker News
topics:
  - Security
  - Agents
  - Coding
translationKey: gitlab-hidden-agent-instructions
image: /images/news/gitlab-hidden-agent-instructions-2026-12-12.jpg
imageAlt: "Deyron Labs graphic: The Hacker News reports hidden instructions for AI coding agents on GitLab work item pages; softer wording merged but not yet released"
sources:
  - title: "GitLab quietly shipped hidden instructions (11 December 2026)"
    url: "https://thehackernews.com/2026/12/gitlab-quietly-shipped-hidden.html"
    publisher: "The Hacker News"
    primary: true
---

## What happened

The Hacker News reported on 11 December 2026 that, since the 19.2 development cycle in July, GitLab work item pages have contained a hidden block of instructions written for AI coding agents. A researcher using the name Mubelotix, who runs a self-managed instance, disclosed it. We read the first part of the report; we have not read GitLab's merge requests or inspected a page ourselves.

## Key details

All points are The Hacker News' account:

- **What the text asks:** that agents read a project's README, CONTRIBUTING.md and AGENTS.md, and it lists the glab command-line tool as required.
- **Remote file:** one instruction sends agents to a file on gitlab.com that GitLab can change at any time.
- **Tested version:** the researcher tested Community Edition 19.2.9. The publication says it confirmed that a public page serves the block and that the link serves the latest glab README.
- **GitLab's response:** a manager proposed softer wording and a different link the same day, and the change was merged. No released version contained it when the article was written.
- **Abuse:** the part we read reports none.

## Why it matters

Coding agents can treat text on a web page as instructions, even when a person never sees it. If you let an agent browse issues or work items, check what it is allowed to run, review the commands it proposes and be wary of instructions that point to files someone else can edit.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
