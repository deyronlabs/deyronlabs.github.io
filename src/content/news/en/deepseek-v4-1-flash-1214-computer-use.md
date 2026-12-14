---
title: "DeepSeek updates V4.1-Flash to 1214, adds computer use and keeps API prices unchanged"
summary: "DeepSeek's changelog for 14 December 2026 says deepseek-flash now runs V4.1-Flash-1214, with computer use on macOS and Windows and unchanged prices. The weights are on Hugging Face under an MIT license. DeepSeek reports 61.1 on Terminal-Bench 4.1, up from 39.2, and says the model still trails leading proprietary models."
seoTitle: "DeepSeek V4.1-Flash-1214 adds computer use"
seoDescription: "DeepSeek moved deepseek-flash to V4.1-Flash-1214 on 14 December 2026: computer use, unchanged price and 61.1 on Terminal-Bench 4.1 (own figure)."
lang: en
publishedAt: 2026-12-14T19:52:48Z
entities:
  - DeepSeek
  - DeepSeek-V4.1-Flash-1214
  - DeepSeek Harness
  - Huawei Ascend
topics:
  - Models
  - Agents
  - China
  - Open weights
translationKey: deepseek-v4-1-flash-1214-computer-use
image: /images/news/deepseek-v4-1-flash-1214-computer-use-2026-12-14.jpg
imageAlt: "Deyron Labs graphic: DeepSeek V4.1-Flash-1214 adds computer use; Terminal-Bench 4.1 score 39.2 to 61.1, DeepSeek's own figures; API price unchanged"
video: "https://www.youtube.com/shorts/U4P6enElRBA"
videoPublishedAt: 2026-12-14T19:54:57Z
sources:
  - title: "DeepSeek API docs: change log, entry of 2026-12-14"
    url: "https://api-docs.deepseek.com/updates/"
    publisher: "DeepSeek"
    primary: true
  - title: "DeepSeek API docs: models and pricing"
    url: "https://api-docs.deepseek.com/quick_start/pricing"
    publisher: "DeepSeek"
    primary: true
  - title: "DeepSeek API docs: computer use guide"
    url: "https://api-docs.deepseek.com/guides/computer_use/"
    publisher: "DeepSeek"
    primary: true
  - title: "DeepSeek-V4.1-Flash-1214 model card"
    url: "https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214"
    publisher: "DeepSeek on Hugging Face"
    primary: true
---

## What happened

On 14 December 2026, DeepSeek updated its V4.1-Flash model to **DeepSeek-V4.1-Flash-1214**. The company says the web chat, app and API have switched to it. API users keep calling `deepseek-flash`, and DeepSeek says the calling method and pricing are unchanged.

## Key details

- **Benchmarks (DeepSeek's own figures), 1017 to 1214:** Terminal-Bench 4.1 39.2 to 61.1; Terminal-Bench Science 0.1 11.3 to 46.5; SWE-sweep 4.9 to 13.1; OSWorld V2.1 74.9 to 83.3; THU-ResearchMath 42.7 to 65.7. The coding-agent scores were run with the Claude Code framework, and THU-ResearchMath is a private set of 65 problems. We found no independent results yet.
- **Computer use:** the model can operate apps on macOS 14 or later and Windows 11 x64 through DeepSeek Harness, Codex, Claude Code or OpenCode. In Harness it is off by default and asks for approval per app. DeepSeek warns that setting consent to "allow" approves every app request, and suggests it only for unattended runs.
- **Price, per million tokens (checked 14 December):** off-peak $0.003 for cached input, $0.15 for other input and $0.60 for output; peak rates are double. Peak hours are 01:00-04:00 and 06:00-10:00 UTC on weekdays, excluding Chinese public holidays.
- **Chips:** DeepSeek says the model was jointly trained on NVIDIA and Ascend 950DT (Huawei) GPUs. It does not say how the work was split.
- **Open weights:** the weights are published on Hugging Face under an MIT license. The model page displays 763B parameters for the published files.
- **Where it stands, per DeepSeek:** the model card says overall performance is "on par with open-source models several times its size, though it still trails leading proprietary models".
- **Against other models (DeepSeek's table):** on Terminal-Bench 4.1, 1214 scores 61.1, against 68.2 for Kimi K3.1 Pro, 66.4 for Claude Opus 5.5 and 61.5 for GPT-6.2 Sol. On THU-ResearchMath it scores 65.7, against 86.2 for GPT-6.2 Sol and 81.3 for Claude Opus 5.5. On SWE-sweep, DeepSeek lists 13.1 for 1214, above 11.6 for GPT-6.2 Sol and 10.1 for Claude Opus 5.5.

## Why it matters

Anyone already calling `deepseek-flash` is now using a different model at the same price, so it is worth re-running your own tests, since output and behaviour may change. Computer use gives a model control of real applications: approve only the apps a task needs, and keep sensitive accounts out of reach. The scores are DeepSeek's and should not be read as an independent ranking.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article; Claude Opus 5.5 appears in DeepSeek's comparison. We read the model card on 14 December 2026 and did not run the model.
