---
title: "FBI warns attackers are using AI agent frameworks such as ARTEX to automate intrusions"
summary: "In a public service announcement dated 5 December 2026, the FBI says threat actors use AI frameworks, including ARTEX, to automate intrusions from reconnaissance to data theft. It says campaigns since at least October 2026 have targeted organisations worldwide, including government and law enforcement."
seoTitle: "FBI warns of AI-automated attacks with ARTEX"
seoDescription: "The FBI said on 5 December 2026 that AI agent frameworks such as ARTEX automate intrusions, and listed 102 IP addresses as indicators."
lang: en
publishedAt: 2026-12-07T22:08:00Z
entities:
  - FBI
  - IC3
  - ARTEX
topics:
  - Security
  - Agents
  - Policy
translationKey: fbi-psa-agentic-attacks-artex
image: /images/news/fbi-psa-agentic-attacks-artex-2026-12-07.jpg
imageAlt: "Deyron Labs graphic: FBI announcement of 5 December 2026 on AI frameworks such as ARTEX automating intrusions, activity since at least October, 102 IP addresses listed"
sources:
  - title: "Cyber Actors Use Super Intelligence to Automate Attacks Against US Government and Private Sector"
    url: "https://www.ic3.gov/PSA/2026/PSA261205"
    publisher: "FBI Internet Crime Complaint Center, 5 December 2026"
    primary: true
---

## What happened

On 5 December 2026 the FBI published public service announcement I-120526-PSA through its Internet Crime Complaint Center. It says threat actors are using AI ("Super Intelligence", in the wording of the announcement) to run agentic attacks with ARTEX and other frameworks. It follows an FBI threat overview of ARTEX dated 13 November and [CISA's alert on agentic offensive frameworks](/en/news/cisa-agentic-offensive-frameworks-alert/).

## Key details

All points in this list are the FBI's.

- **What is automated:** phases of an intrusion from reconnaissance through data exfiltration.
- **Who is targeted:** organisations worldwide in several critical infrastructure sectors, including government and law enforcement, since at least October 2026.
- **Behaviour to watch:** very fast decisions, quick retries of failed requests, immediate use of newly found credentials, accounts created within seconds, and user agents containing "artex". Attackers may also change user agents to look authorised.
- **Indicators:** 102 IP addresses are listed. The FBI says to check them against current telemetry before acting, because addresses can be reassigned.
- **Defences:** shrink the internet-facing attack surface, apply least privilege to applications, rate-limit high-impact APIs, use short-lived tokens for machine credentials, and automate containment with human review.
- **Not stated:** the number of victims or incidents.

## Why it matters

The advice is aimed at defenders, and most of it is ordinary security hygiene applied with more urgency. Teams with public login pages or APIs have a concrete thing to do: search logs for the listed behaviour and review rate limits and long-lived credentials. The announcement does not measure how often these attacks succeed.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. All claims are the FBI's; we did not independently verify them.
