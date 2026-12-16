---
title: "OpenAI launches Skydive, a ChatGPT mode for Mac that sees your screen live and runs apps by voice"
summary: "OpenAI announced Skydive on 14 December 2026, a macOS ChatGPT mode that watches the desktop as live video and takes spoken or typed instructions. OpenAI says it reacts up to 26 times faster than its earlier computer use. It is rolling out to Pro users outside the EEA, UK and Switzerland, and to Business Premium users worldwide."
seoTitle: "OpenAI Skydive: live computer use on Mac"
seoDescription: "OpenAI launched Skydive on 14 December 2026: ChatGPT sees a Mac screen as live video and operates apps by voice, for Pro and Business Premium."
lang: en
publishedAt: 2026-12-16T05:28:00Z
updatedAt: 2026-12-15T18:23:00Z
entities:
  - OpenAI
  - Skydive
  - ChatGPT
  - GPT-6.1 Terra
  - macOS
topics:
  - Agents
  - Products
  - OpenAI
translationKey: openai-skydive-mac-computer-use
video: "https://www.youtube.com/shorts/Wn37XCrlG_o"
videoPublishedAt: 2026-12-16T07:05:00Z
image: /images/news/openai-skydive-mac-computer-use-2026-12-15.jpg
imageAlt: "Deyron Labs graphic: OpenAI Skydive, announced 14 December 2026, lets ChatGPT see a Mac screen live; OpenAI reports 17x to 26x faster response and about 2 minutes per task versus 11"
sources:
  - title: "Meet Skydive"
    url: "https://openai.com/index/meet-skydive/"
    publisher: "OpenAI"
    primary: true
  - title: "Skydive appendix, Addendum to GPT-6 Astra System Card: GPT-6.1 Terra"
    url: "https://deploymentsafety.openai.com/gpt-6-1-terra/skydive"
    publisher: "OpenAI"
    primary: true
  - title: "OpenAI's Skydive runs your computer by voice"
    url: "https://therundownai.beehiiv.com/p/openai-skydive-runs-your-computer-by-voice"
    publisher: "The Rundown AI"
    primary: false
---

## What happened

On 14 December 2026, OpenAI announced **Skydive**, a new mode in the ChatGPT desktop app for macOS. You tell ChatGPT what to do by typing or speaking, and it operates your Mac while you watch. You can interrupt or redirect it mid-task, and it can draw overlays on your screen, for example to point at where to click. OpenAI says Skydive runs on the GPT-6 model family. It is rolling out now to all Pro users outside the European Economic Area, Switzerland and the U.K., and to all Business Premium users worldwide.

## Key details

- **How it differs from earlier computer use:** OpenAI says older tools asked for a screenshot, acted, then asked for another. Skydive instead streams the desktop to the model as continuous live video and sends your voice as audio tokens, so the model keeps seeing the screen while it acts.
- **Speed, as reported by OpenAI:** OpenAI says it is "over 10×" faster than ChatGPT's existing computer use. In its test of how long the model takes to see something change and click, it reports 17× faster on Default speed and 26× on Fastest, compared with GPT-6.1 Terra on the Fast tier. On the OSWorld 2.1 benchmark, OpenAI reports about 2 minutes per task versus 11 minutes, with similar accuracy to the existing feature. It gives no accuracy percentages on the page.
- **Where it runs:** macOS only, through the ChatGPT desktop app. OpenAI says Windows is coming "soon", with no date. It says it is working to bring Skydive to Pro users in the EEA, Switzerland and the U.K., also with no date. The page does not mention Plus, Enterprise, Edu or Free plans.
- **No separate price:** Skydive draws on existing ChatGPT and Codex usage limits. If a whole weekly allowance were spent on it, OpenAI lists a maximum of 5 hours on Pro 100, 10 hours on Pro 200, 25 hours on Pro 500 at Default speed (2.7 hours at Fastest speed), and 5 hours on Business Premium. Fastest speed is only for Pro 500 and costs more.
- **Privacy, per OpenAI:** screen images, video and microphone audio are not saved during use. OpenAI may keep a transcript, a text summary of the screen and a record of actions, but only if a safety check flags a concern.
- **Safeguards, per OpenAI:** real-time checks can block a response or stop an action before it happens, Skydive pauses for a few seconds before actions such as sending messages or permanently deleting files, and your mouse input always takes priority over the agent. OpenAI's Skydive appendix to the GPT-6.1 Terra system card (published 14 December 2026) adds that Skydive runs on GPT-6.1 Terra, which OpenAI treats as High capability in biology and chemistry and Critical in cybersecurity under its Preparedness Framework. Its safeguards run in two tiers, with fast checks that escalate to a slower reasoning check, and they run synchronously so they can stop a flagged response or action before it continues. For red teaming, OpenAI reports about 130,000 A100-equivalent GPU hours of automated attacks (six campaigns, 4,598 candidate attacks) and 18 human red teamers working about 400 hours; it says it mitigated all critical-severity jailbreaks found and identified no new class of successful jailbreak, with results limited to the tasks and configurations tested. The part of the appendix we read does not mention data retention or usage limits, so those points rest on the announcement alone.
- **Limits OpenAI names:** speed is bounded by how fast apps and websites respond, and some apps may cap how quickly they can be operated.

OpenAI's earlier computer-use model is covered in our article on [GPT-6.1 Terra](https://deyronlabs.com/en/news/openai-gpt-6-1-terra-computer-use-half-price/). All performance and safety figures above come from OpenAI's own announcement and system card appendix; we have not seen independent tests.

## Why it matters

Computer use has been held back by lag: a model that waits for screenshots cannot keep up with a person pointing and talking. If OpenAI's figures hold up outside its own tests, the gap between telling an assistant what to do and doing it yourself narrows noticeably, at least on a Mac and for the Pro and Business Premium plans that get it first. It also hands an AI broad control of your screen. The safeguards OpenAI describes (a pause before sending or deleting, and your mouse taking priority) matter in practice. With the underlying model rated Critical for cybersecurity by its own maker, it is worth trying Skydive first on low-risk tasks and checking what it is allowed to open. Readers in the EEA, Switzerland and the U.K. should not expect it yet, and Windows users have no date.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
