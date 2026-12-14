---
title: "Google puts TensorFlow into maintenance mode with version 2.22, points new work to Keras 3 and JAX"
summary: "In a 9 December 2026 blog post on TensorFlow 2.22, Google says it will now focus exclusively on fixing critical bugs and updating dependencies. It recommends Keras 3, JAX and TorchTPU for new generative AI work, and LiteRT in place of TensorFlow Lite."
seoTitle: "TensorFlow 2.22 enters maintenance mode"
seoDescription: "Google says TensorFlow is now in maintenance mode as of version 2.22: critical bug fixes and dependency updates only, per a 9 December 2026 post."
lang: en
publishedAt: 2026-12-14T06:45:00Z
entities:
  - Google
  - TensorFlow
  - Keras
  - JAX
  - LiteRT
topics:
  - Coding
  - Products
translationKey: google-tensorflow-2-22-maintenance-mode
image: /images/news/google-tensorflow-2-22-maintenance-mode-2026-12-14.jpg
imageAlt: "Deyron Labs graphic: Google says TensorFlow 2.22 moves the library into maintenance mode, limited to critical bug fixes and dependency updates"
sources:
  - title: "What's new in TensorFlow 2.22"
    url: "https://developers.googleblog.com/whats-new-in-tensorflow-222/"
    publisher: "Google Developers Blog (Rodney Witcher), 9 December 2026"
    primary: true
---

## What happened

Google announced on 9 December 2026, in its post on **TensorFlow 2.22**, that the library is moving into maintenance mode. For this and future releases, the team says it will "focus our resources exclusively towards fixing critical bugs and updating dependencies".

## Key details

- **Still maintained.** Security vulnerabilities and critical bugs will be addressed, with minor or patch releases as needed.
- **Dependencies.** Minor releases will cover dependency changes, including new Python versions.
- **Community.** Critical bug fixes from open source contributors will still be reviewed and accepted where relevant.
- **For new generative AI work**, Google points to **Keras 3, JAX and TorchTPU**. It says TensorFlow still provides stability for production.
- **On devices**, it recommends moving from TensorFlow Lite to **LiteRT**.

## Why it matters

Teams running TensorFlow in production do not have to migrate immediately, but should not expect new features. It is a good moment to decide which models will be rebuilt on another framework and to test dependency upgrades before they are forced.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. We read Google's post on 14 December 2026.
