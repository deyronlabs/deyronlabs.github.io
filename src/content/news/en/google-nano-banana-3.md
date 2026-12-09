---
title: "Google launches Nano Banana 3 with object-level image editing, layered SVG output and up to 8K upscaling"
summary: "Google launched Nano Banana 3 on 8 December 2026. It edits single objects without redrawing the rest, outputs transparent backgrounds and, through the API or Flow, layered SVG files. Google says it is available to Gemini users 18 and older, with limits that vary by subscription."
seoTitle: "Nano Banana 3: object editing, layers, 8K"
seoDescription: "Google launched Nano Banana 3 on 8 Dec 2026 with object-level editing, transparent backgrounds, layered SVG output and images up to 8K."
lang: en
publishedAt: 2026-12-08T17:00:00Z
updatedAt: 2026-12-09T01:00:00Z
entities:
  - Google
  - Google DeepMind
  - Nano Banana 3
  - Gemini
  - Google AI Studio
  - Google Flow
topics:
  - Models
  - Image generation
  - Products
translationKey: google-nano-banana-3
image: /images/news/google-nano-banana-3-2026-12-08.jpg
imageAlt: "Deyron Labs graphic: Nano Banana 3 edits one object at a time, exports layered SVG and goes up to 8K; Google reports a Precise Edit Score of 0.824"
sources:
  - title: "Introducing Nano Banana 3 and a fresh new image experience in Gemini"
    url: "https://blog.google/innovation-and-ai/products/gemini-app/nano-banana-3-gemini-app/"
    publisher: "Google"
    primary: true
  - title: "Nano Banana 3 announcement"
    url: "https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/"
    publisher: "Google"
    primary: true
  - title: "Gemini Nano Banana 3 model page and API pricing"
    url: "https://aistudio.google.com/docs/models/gemini-nano-banana-3"
    publisher: "Google"
    primary: true
  - title: "Nano Banana 3 model card"
    url: "https://deepmind.google/models/model-cards/nano-banana-3/"
    publisher: "Google DeepMind"
    primary: true
  - title: "Nano Banana 3"
    url: "https://deepmind.google/models/nano-banana/nano-banana-3/"
    publisher: "Google DeepMind"
    primary: true
  - title: "Google's new image model Nano Banana 3 brings non-destructive editing chops with support for layers"
    url: "https://techcrunch.com/2026/12/08/googles-new-image-model-nano-banana-3-brings-non-destructive-editing-chops-with-support-for-layers/"
    publisher: "TechCrunch"
---

## What happened

Google launched Nano Banana 3, its newest image generation and editing model, on 8 December 2026, and began rolling it out in the Gemini app the same day. The focus is editing: changing one thing in a picture while leaving the rest alone.

## Key details

- **Object-level editing (Google):** you can change a single object in an image instead of regenerating the whole picture.
- **Transparent backgrounds and layers:** Google says the model outputs transparent backgrounds. Google DeepMind says layered SVG output is available through the API or Google Flow. TechCrunch reports that it can split an image into layers.
- **Resolution (Google):** native output at 1K and 2K, upscaled to 4K and 8K.
- **Layers:** 3 to 6 raster layers per request, plus layered SVG.
- **In the Gemini app:** a new template gallery, and custom styles built from your own reference images, colors and fonts that you can call with an @mention. You can generate up to four images at once, or up to 10 with Google AI Pro and Ultra.
- **Who gets it:** Google says all Gemini users 18 and older have access, with limits that vary by subscription.
- **Developers:** the model ID is `gemini-nano-banana-3`, with up to 131,072 input tokens and 65,536 output tokens.
- **API price (Google):** no free tier. Per million tokens, 1.50 dollars for input, 7.50 for text output and 30 for image output. Per image that is 0.0336 dollars at 1K, 0.0504 at 2K, 0.113 at 4K and 0.3402 at 8K. Batch requests cost half.
- **Search grounding:** 5,000 free searches a month, then 14 dollars per 1,000.
- **Score reported by Google:** on Google DeepMind's page, Nano Banana 3 gets a Precise Edit Score of 0.824, against 0.794 for GPT-Image-2.5 Sunburst and 0.701 for Nano Banana 2.1 (Thinking). We found no independent evaluation.
- **Where it trails, in Google's model card:** on Color Control it has an Elo of 1033 against 1146 for GPT-Image-2.5 Sunburst, and on Font Control 1034 against 1045.
- **Limits listed in the model card:** unclear small text, character consistency, masked edits that are only partly applied, and left-right confusion.
- **Provenance:** images carry Google's invisible SynthID watermark and C2PA Content Credentials.

## Why it matters

The usual frustration with AI image editors is that asking for one change quietly alters other things. If object-level editing holds up in practice, product shots, thumbnails and ads can be fixed in place. Transparent backgrounds and layered SVG files also make the output easier to finish in a normal design tool.

The numbers need caution. The edit score is Google's own, and the gap to GPT-Image-2.5 Sunburst is small (0.030). Test your own images: edit one object, then compare the untouched areas before and after, especially faces, logos and small text.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Performance claims are Google's own unless stated otherwise.
