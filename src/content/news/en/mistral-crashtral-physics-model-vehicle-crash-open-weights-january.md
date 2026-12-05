---
title: "Mistral previews Crashtral, a physics model for vehicle crash deformation, with open weights due in January"
summary: "Mistral AI announced Crashtral, the first physics model in its \"Forged\" family, which it says predicts vehicle deformation in a frontal crash in seconds. It was pre-trained on 40,000 finite-element simulations of eight vehicles; the largest version has 1.5 billion parameters. This is an early preview, with open weights on Hugging Face promised for January 2027."
seoTitle: "Mistral Crashtral: crash physics model preview"
seoDescription: "Mistral previewed Crashtral, a physics model that predicts frontal-crash deformation in seconds, with open weights promised for January 2027."
lang: en
publishedAt: 2026-12-05T00:28:00Z
entities:
  - Mistral AI
  - Crashtral
  - Mistral Forge
  - Hugging Face
topics:
  - Models
  - Science
  - Europe
translationKey: mistral-crashtral-physics-model-vehicle-crash-open-weights-january
image: /images/news/mistral-crashtral-physics-model-vehicle-crash-open-weights-january-2026-12-05.jpg
imageAlt: "Deyron Labs graphic: Mistral Crashtral, a physics model pre-trained on 40,000 finite-element simulations of eight vehicles, largest version 1.5 billion parameters, open weights promised for January 2027"
sources:
  - title: "Mistral Crash Dynamics"
    url: "https://mistral.ai/news/mistral-crash-dynamics/"
    publisher: "Mistral AI"
    primary: true
---

## What happened

Mistral AI published "Mistral Crash Dynamics" on its news page, presenting Crashtral, which it calls the first physics model in its "Forged" family. The page shows no date. We read it in a browser on 4 December 2026. The claims below are Mistral's own; we have not tested the model.

## Key details

- **What it does (Mistral):** predicts, in seconds, how a vehicle deforms in a frontal crash.
- **Training (Mistral):** pre-trained on 40,000 finite-element analysis (FEA) simulations of eight vehicles. The largest version has 1.5 billion parameters. Mistral says it needed 18x less data on a finer mesh and handles meshes of more than 20 million nodes.
- **Accuracy claim:** Mistral says the model reaches "millimeter-scale accuracy"; the page gives no benchmark against the simulations or physical crash tests in the text we read.
- **Availability:** an early preview; Mistral says open weights will be published on Hugging Face in January 2027, and that fine-tuning is offered through Mistral Forge.

## Why it matters

Crash simulations by finite-element methods can take hours or days, so a model that gives an estimate in seconds could speed up early design checks, if its accuracy holds. The accuracy claim is Mistral's own, and a model trained on eight vehicles may not generalize to others. The weights are not yet available, so outside engineers cannot test it until January.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Claims are Mistral's own unless stated otherwise.
