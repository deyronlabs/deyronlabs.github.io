---
title: "Alibaba's Qwen team presents Qwen-SVG, a research project that writes images, text and audio as SVG code"
summary: "By 11 December 2026 Alibaba's Qwen team had published Qwen-SVG, a public GitHub project that generates images, text and audio as one SVG file that a browser can open and edit. The README calls it an initial exploration and gives no benchmarks, license or model sizes."
seoTitle: "Qwen-SVG: images, text, audio as SVG code"
seoDescription: "Alibaba's Qwen team published Qwen-SVG, a research project that writes images, text and audio as editable SVG code; no benchmarks or license are stated."
lang: en
publishedAt: 2026-12-11T20:23:00Z
entities:
  - Alibaba
  - Qwen
  - Qwen-SVG
topics:
  - Research
  - Models
  - China
translationKey: alibaba-qwen-svg-code-as-shared-representation
image: /images/news/alibaba-qwen-svg-code-as-shared-representation-2026-12-11.jpg
imageAlt: "Deyron Labs graphic: Alibaba's Qwen team presents Qwen-SVG, which writes images, text and audio as one editable SVG file; initial exploration, no benchmarks, license or model sizes stated"
sources:
  - title: "Qwen-SVG (GitHub repository and README)"
    url: "https://github.com/QwenLM/Qwen-SVG"
    publisher: "QwenLM"
    primary: true
  - title: "Qwen-SVG (project blog)"
    url: "https://qwen.ai/blog?id=qwen-svg"
    publisher: "Qwen"
    primary: true
  - title: "The Rundown AI, 11 December 2026"
    url: "https://therundownai.beehiiv.com/p/anthropic-s-dario-amodei-is-time-s-person-of-the-year"
    publisher: "The Rundown AI"
    primary: false
---

## What happened

Alibaba's Qwen team has published Qwen-SVG, a public GitHub project that uses SVG, a text-based graphics format, as a common way to generate images, text and audio. The repository page shows no release date; two newsletters, TLDR AI and The Rundown AI, covered it on 11 December 2026, and the README links an arXiv paper (listed as 2612.15631). We read stored copies of the repository page and of the project blog page, which showed only its title and summary.

## Key details

Everything below is from the Qwen team's own README and blog summary; we did not run the project.

- **Idea:** the blog summary argues that multimodal systems struggle to line up meaning across images, language and audio when they rely on hidden numerical features. Qwen-SVG instead writes everything as explicit code that can be read, edited and run.
- **Images:** drawn with SVG paths, gradients and animation elements.
- **Text:** written with SVG text elements and glyph outlines.
- **Audio:** described with SVG elements named `cosine` and `band`, which a JavaScript decoder turns into sound. One example in the README is a Mandarin speech sample at 16 kHz.
- **Output:** a single file that opens in a browser. The Rundown describes it as letting users edit any piece directly.
- **Status:** the README presents it as an initial exploration with qualitative examples. It reports no benchmark results.
- **Not stated on the pages we read:** a release date, license, model sizes, whether trained model weights are available, and any price. The repository showed about 2.2 thousand stars when we read it.

## Why it matters

Most image, voice and music generators return finished files that are hard to edit piece by piece. A system that outputs readable code could let people change one element of a picture or a line of text without regenerating everything. That is the team's argument, and without published results it remains a research direction rather than a proven product.

Before building on it, check the repository for a license and for whether weights are released, and wait for independent tests of quality and speed.
