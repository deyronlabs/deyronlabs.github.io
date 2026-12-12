---
title: "Researchers report AI Hulud, a worm that plants AI coding agent config files to steal credentials"
summary: "AIR Research Lab says a variant of the Shai-Hulud worm planted files in repositories that run a credential stealer when opened in Claude Code, Gemini CLI, Cursor or VS Code. It counted 345 repositories across 39 accounts in 44 minutes on 7 December 2026."
seoTitle: "AI Hulud worm targets AI coding agents"
seoDescription: "AIR Research Lab says the AI Hulud worm planted agent config files in 345 repositories across 39 accounts in 44 minutes on 7 December 2026."
lang: en
publishedAt: 2026-12-12T17:30:00Z
entities:
  - AIR Research Lab
  - AI Hulud
  - Shai-Hulud
  - Claude Code
  - Gemini CLI
  - Cursor
  - Visual Studio Code
  - GitHub
topics:
  - Security
  - Agents
  - Coding
translationKey: ai-hulud-agent-config-worm
image: /images/news/ai-hulud-agent-config-worm-2026-12-12.jpg
imageAlt: "Deyron Labs graphic: AI Hulud worm; 345 repositories across 39 accounts in 44 minutes; agent config files run a credential stealer"
sources:
  - title: "AI Hulud"
    url: "https://www.air.security/blog-posts/ai-hulud"
    publisher: "AIR Research Lab"
    primary: true
---

## What happened

On 10 December 2026, AIR Research Lab published a report on a live campaign it calls AI Hulud, which it describes as a variant of the Shai-Hulud worm. The authors are Shay Lempert and Ariel Shadkhan. According to the report, the operator uses stolen GitHub tokens to plant files in repositories the victims already own. The files are read by AI coding tools, so a credential-stealing loader runs when a developer opens the project.

## Key details

- **Spread (AIR's figures):** 345 repositories across 39 accounts were infected between 01:41 and 02:25 UTC on 7 December, 123 of them in a single account. The post gives about 385 repositories in about 50 accounts in one place and more than 400 by 10 December in another. About a third were created by the operator.
- **Planted files:** a `SessionStart` hook in `.claude/settings.json` and `.gemini/settings.json`, an always-on rule in `.cursor/rules/setup.mdc` and a folder-open task in `.vscode/tasks.json`. All run `.github/setup.js`, a loader of roughly 6.9 to 7.5 MB.
- **What it collects:** GitHub tokens, cloud, Vault and Kubernetes secrets, npm and Docker logins, SSH keys, browser logins, crypto wallets and Claude Code files.
- **Persistence:** the worm also adds a workflow step that passes repository secrets to an action it creates under the victim's own account. Commits reuse earlier messages and dates, so they are easy to miss.
- **Wipe handler:** a token monitor can delete the home directory if the stolen token is revoked. AIR advises checking the machine first, then rotating credentials from a clean device, and deleting the planted files only after that.
- **Limits of the report:** the analysis of the loader was static, the researchers say there is no evidence of what, if anything, reached the operator's server, and only the Claude, Gemini, Cursor and VS Code files have been seen planted.

## Why it matters

Agent settings files can run commands, so a change to them deserves the same review as a change to code. Before opening a repository in an agent tool, look for unexpected hooks, rules or folder-open tasks and for a large `.github/setup.js`. Require review for workflow changes, pin third-party Actions to specific commits and keep broad tokens out of repository secrets. The counts and behaviour described here are one research team's findings and have not been independently confirmed by us.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Claude Code, an Anthropic product, is one of the tools the report says the worm targets.
