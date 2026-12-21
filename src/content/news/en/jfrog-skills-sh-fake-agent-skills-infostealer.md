---
title: "JFrog reports thousands of fake agent skills on skills.sh that deliver a Windows infostealer"
summary: "In research published on 21 December 2026, security company JFrog describes an ongoing campaign that placed fake agent skills on skills.sh to install malware on Windows machines. It counts at least 4,980 campaign skills. The malware steals browser passwords, cookies and crypto wallet data."
seoTitle: "JFrog: fake agent skills on skills.sh"
seoDescription: "JFrog counts at least 4,980 campaign skills on skills.sh delivering a Windows infostealer. The campaign was ongoing on 21 December."
lang: en
publishedAt: 2026-12-21T17:35:00Z
entities:
  - "JFrog"
  - "skills.sh"
topics:
  - Security
  - Agents
  - Coding
translationKey: jfrog-skills-sh-fake-agent-skills-infostealer
image: /images/news/jfrog-skills-sh-fake-agent-skills-infostealer-2026-12-21.jpg
imageAlt: "Deyron Labs graphic: JFrog counts at least 4,980 fake agent skills on skills.sh delivering a Windows infostealer"
sources:
  - title: "LeaderboardCoup: a skills.sh campaign delivering a Windows infostealer"
    url: "https://research.jfrog.com/post/leaderboardcoup-skills-sh-campaign-windows-infostealer/"
    publisher: "JFrog Security Research"
    primary: true
---
## What happened

JFrog, a software security company, published research on 21 December 2026 about a campaign that uses fake agent skills listed on skills.sh. It describes the attack as still ongoing.

## Key details

- **Scale, according to JFrog:** 3,778 fake skills on 33 surge.sh sites, which it calls a floor, and at least 4,980 campaign skills once GitHub repositories are counted.
- **Visibility:** about 29% of the 9,844 skills on the Hot list, in one snapshot, matched the campaign.
- **Install counts:** about 101 million in total. JFrog says the figures look artificial but cannot prove it.
- **Who is affected:** Windows. The payload does nothing on macOS or ordinary Linux, but can run on Linux with a mounted Windows drive, such as under WSL.
- **What it steals:** browser passwords and cookies, wallet extension data, and Steam and Roblox sessions.
- **Scans:** most campaign skills were unscanned, and audits on skills.sh passed nearly all of the scanned ones.
- **Takedown:** JFrog says it reported the campaign to skills.sh and surge.sh. Its post does not say whether anything was removed.

## Why it matters

A skill is a set of instructions your coding agent may follow, so installing one deserves the same care as running a stranger's program. Read the SKILL.md first. If you ran a suspicious skill on Windows, JFrog advises assuming the stealer ran: isolate the machine, then change passwords and end sessions from a clean device.


> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
