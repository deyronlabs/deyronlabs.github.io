---
title: "ChatGPT Desktop sent code diffs with analytics off, a researcher says; OpenAI confirms a June bug, says data went unused"
summary: "A researcher reports that ChatGPT Desktop's Codex sent uncommitted code changes to OpenAI servers even with analytics and training switched off, up to 1 MiB per turn in his tests. OpenAI says a bug shipped in June, the feature is now disabled, the server discards those events, and the data was not used for training."
seoTitle: "ChatGPT Desktop sent code diffs, analytics off"
seoDescription: "A researcher says ChatGPT Desktop's Codex uploaded code diffs with analytics off; OpenAI confirmed a June bug on 31 Dec 2026 and says the data went unused."
lang: en
publishedAt: 2027-01-01T19:37:00Z
entities:
  - OpenAI
  - ChatGPT Desktop
  - Codex
  - Mooth
topics:
  - Privacy
  - Safety
  - Developer tools
translationKey: chatgpt-desktop-codex-diff-upload
image: /images/news/chatgpt-desktop-codex-diff-upload-2027-01-01.jpg
imageAlt: "Deyron Labs graphic: a researcher reports ChatGPT Desktop sent up to 1 MiB of code diffs per turn with analytics off; OpenAI confirms a June bug and says the data was not used for training"
sources:
  - title: "OpenAI Codex post by Tibo (@thsottiaux), 31 December 2026 20:33"
    url: "https://x.com/thsottiaux/status/2138705110570336332"
    publisher: "OpenAI (post on X, read 1 January 2027)"
    primary: true
  - title: "ChatGPT Desktop privacy switch bypass"
    url: "https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass"
    publisher: "Mooth, Clark Holton (31 December 2026; read 1 January 2027)"
    primary: false
---

## What happened

On 31 December 2026, security researcher Clark Holton of Mooth published an analysis saying the ChatGPT Desktop app kept sending source-code changes to OpenAI after he had turned off training and analytics. The same evening an OpenAI Codex post on X acknowledged a bug that shipped in June, said the feature has been disabled and said the data "goes unused." We read both the Mooth analysis and the OpenAI post on 1 January 2027; we could not confirm the findings ourselves.

## Key details

- **The researcher's test (Mooth's claims):** ChatGPT Desktop 26.1218.102019 for macOS (Apple silicon), bundling codex-cli 0.180.0-alpha.5.1, was tested in an isolated virtual machine with synthetic files. With all training switches off and `[analytics] enabled = false` in `~/.codex/config.toml`, the app still sent an event called `codex_turn_diff_event` to a ChatGPT analytics endpoint.
- **What the event carried (Mooth):** up to 1 MiB (1,048,576 bytes) of plain-text diffs per turn, including uncommitted changes and untracked files not excluded by `.gitignore`, such as a synthetic `.env.local`, up to 256 files. Mooth reports no filtering by file name and no secret redaction, and says the event fired even when the prompt was just "hi". The server replied HTTP 200 with one event accepted and none skipped.
- **Who is affected (Mooth):** Free, Plus, Pro and Team accounts that do not use zero data retention. Not affected, per Mooth: Enterprise with zero data retention, the standalone Codex CLI, and Desktop used with an API key or a custom endpoint.
- **What OpenAI says:** the post states that if training is off in Codex, OpenAI does not use the data to train its models and enforces this on the server, and that this held here. It says a bug shipped in the Codex app in June that sent local code changes after a turn even with analytics off, because the code for Git diffs took a different path and skipped the checks. The feature is disabled, and a server-side change now discards these events. OpenAI also says it is refactoring the settings, running an audit and publishing a list of what analytics collect when the setting is on. The post links to a GitHub issue on the openai/codex repository; we did not read it.
- **What the sources do not say:** how long OpenAI kept the data, how many accounts were affected, whether any person or other system accessed it, or whether OpenAI has a help-center or blog correction. Mooth's author notes that his capture shows what the client sent, not what the server kept or did with it. The 1 MiB figure comes only from Mooth.
- **Mitigations Mooth suggests:** use the Codex CLI or API-key mode, check `.gitignore` for secret files, and delete `~/.codex/turn-diff-snapshots/checkpoints/`.

## Why it matters

Developers switch analytics off partly so that unfinished code and local secrets stay on their machine, and this report says the switch did not cover one code path, which OpenAI dates to a June release. OpenAI's account, that the server discards the events and the data was never used for training, is a statement we cannot check, and the questions of retention and scope are still open. Anyone who ran the desktop app on a private repository while the bug was live may want to review what sat in their working tree and rotate any credentials stored in untracked files.

> Disclosure: Claude, made by Anthropic, is one of the AI tools Deyron Labs uses to research and draft articles, including this one. Anthropic is a competitor of OpenAI, and Deyron Labs also reports on an Anthropic privacy incident. Claims about the test come from Mooth; statements about the fix and data use are OpenAI's own, as read on 1 January 2027.
