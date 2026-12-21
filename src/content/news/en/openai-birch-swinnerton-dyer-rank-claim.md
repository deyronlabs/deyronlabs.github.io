---
title: "OpenAI publishes a claimed proof of the Birch and Swinnerton-Dyer rank conjecture that has not been peer reviewed"
summary: "OpenAI has posted a preprint, dated 19 December 2026, claiming that for every elliptic curve over the rationals the rank equals the order of vanishing of its L-function. The repository does not say the work has been peer reviewed, the argument relies on two companion preprints, and the leading coefficient is left undetermined in general."
seoTitle: "OpenAI claims a BSD rank conjecture proof"
seoDescription: "OpenAI's preprint dated 19 Dec 2026 claims the Birch and Swinnerton-Dyer rank conjecture; no independent peer review has been reported."
lang: en
publishedAt: 2026-12-21T06:00:00Z
entities:
  - "OpenAI"
  - "Birch and Swinnerton-Dyer conjecture"
  - "Lean"
  - "Clay Mathematics Institute"
topics:
  - Research
  - OpenAI
translationKey: openai-birch-swinnerton-dyer-rank-claim
image: /images/news/openai-birch-swinnerton-dyer-rank-claim-2026-12-19.jpg
imageAlt: "Deyron Labs graphic: OpenAI claims a proof of the BSD rank conjecture in a preprint dated 19 December 2026; not peer reviewed"
sources:
  - title: "On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q (preprint README)"
    url: "https://github.com/openai/math/blob/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026/README.md"
    publisher: "OpenAI on GitHub"
    primary: true
  - title: "OpenAI says its AI proved the Birch and Swinnerton-Dyer rank conjecture"
    url: "https://thenextweb.com/news/openai-birch-swinnerton-dyer-rank-conjecture-proof"
    publisher: "The Next Web"
---
## What happened

OpenAI has added a preprint to its public math repository claiming a proof of the rank part of the Birch and Swinnerton-Dyer conjecture, one of the Clay Mathematics Institute's Millennium Prize problems. The edition is dated 19 December 2026. The Next Web reports that the work came from an unreleased internal model.

A claim is not an accepted proof. Nothing we read says that mathematicians outside the company have checked it.

## Key details

- **What is claimed:** for every elliptic curve E over the rational numbers, the rank of its group of rational points equals the order of vanishing of L(E,s) at s = 1.
- **What is not claimed in general:** the repository page says the leading coefficient of the L-function is undetermined in general.
- **Dependencies:** the argument relies on two other preprints in the same release, on symmetric powers and on Tate–Shafarevich groups. If either fails, the result is affected.
- **Formal checking, as reported by The Next Web:** OpenAI released 23,600 Lean files covering the rank and finiteness results, among others, but not higher symmetric powers. An OpenAI staff member said the main theorem statements matched reference versions, and also said they had not run Lean locally.
- **Length:** the main manuscript is about 900 pages, according to The Verge as cited by The Next Web.
- **Prize:** The Next Web notes that Clay requires publication and at least two years of scrutiny with general acceptance.

We read the repository page for the preprint on 21 December 2026, not the manuscript or the Lean files.

## Why it matters

If the result holds, it would settle a central open question in number theory with work produced by an AI system. That is a big "if": very long manuscripts can hide gaps, and formal verification only helps once others confirm that the formal statements say what mathematicians mean and that the code compiles.

The practical lesson for anyone using AI for research is the same at a smaller scale: a confident, detailed output still needs an independent check.


> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
