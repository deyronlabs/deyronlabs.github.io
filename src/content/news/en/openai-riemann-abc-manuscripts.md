---
title: "OpenAI posts AI-written manuscripts claiming proofs of the Riemann hypothesis and the abc conjecture"
summary: "On 12 December 2026 OpenAI added twelve manuscripts with Lean formalizations to its public math repository. They claim, among other results, the extended Riemann hypothesis, an explicit abc conjecture bound and Schanuel's conjecture. None has been peer reviewed."
seoTitle: "OpenAI claims Riemann and abc proofs"
seoDescription: "OpenAI added 12 AI-written math manuscripts on 12 December 2026 claiming the Riemann hypothesis and abc. None is peer reviewed yet."
lang: en
publishedAt: 2026-12-13T18:41:00Z
video: "https://www.youtube.com/shorts/gU8HXTT4aas"
videoPublishedAt: 2026-12-13T18:41:00Z
entities:
  - OpenAI
  - Riemann hypothesis
  - abc conjecture
  - Schanuel's conjecture
  - Lean
topics:
  - Research
  - Models
translationKey: openai-riemann-abc-manuscripts
image: /images/news/openai-riemann-abc-manuscripts-2026-12-13.jpg
imageAlt: "Deyron Labs graphic: OpenAI added 12 manuscripts on 12 December 2026 claiming the Riemann hypothesis, abc and Schanuel's conjecture; not peer reviewed"
sources:
  - title: "openai/math release history, 12 December 2026 entry"
    url: "https://github.com/openai/math/blob/main/history.md"
    publisher: "OpenAI on GitHub"
    primary: true
  - title: "openai/math repository README"
    url: "https://github.com/openai/math"
    publisher: "OpenAI on GitHub"
    primary: true
  - title: "Lean scope notes for the extended Riemann hypothesis (lean/docs/384.md)"
    url: "https://github.com/openai/math/blob/main/lean/docs/384.md"
    publisher: "OpenAI on GitHub"
    primary: true
  - title: "Lean scope notes for the Diophantine results (lean/docs/383.md)"
    url: "https://github.com/openai/math/blob/main/lean/docs/383.md"
    publisher: "OpenAI on GitHub"
    primary: true
  - title: "Math professor calls OpenAI's new extended Riemann hypothesis proof \"a psychedelic dream conjured up by a superhuman AI\""
    url: "https://the-decoder.com/math-professor-calls-openais-new-extended-riemann-hypothesis-proof-a-psychedelic-dream-conjured-up-by-a-superhuman-ai/"
    publisher: "The Decoder, 13 December 2026"
    primary: false
---

## What happened

On 12 December 2026 OpenAI added twelve new manuscripts, with accompanying Lean formalizations, to its public **openai/math** repository. They claim results on some of the best-known open problems in mathematics, including the **Riemann hypothesis** and the **abc conjecture**.

These are claims, not accepted theorems. The repository describes its contents as raw research data rather than polished academic papers, and we know of no peer review of the new manuscripts.

## Key details

The repository's release history groups the twelve manuscripts into three families:

- **Extended Riemann hypothesis (one manuscript):** claims that the nontrivial zeros of every Dedekind zeta function lie on the critical line, for every number field. The case of the rational numbers is the classical Riemann hypothesis.
- **Diophantine problems (three manuscripts):** an explicit bound for the abc conjecture, an effective form of Vojta's inequality with applications to the strong Bombieri–Lang conjecture, and effective results on Zilber–Pink.
- **Transcendence (eight manuscripts):** including Schanuel's conjecture, the Mumford–Tate conjecture for abelian varieties, and the Leopoldt and Gross–Kuz'min conjectures.

About how the work was produced and checked:

- **Model:** the repository says most of its results come from an unreleased internal OpenAI model. It gives an average of about three hours of ChatGPT Pro thinking compute per result across the collection.
- **Size of the collection:** 748 manuscripts in 379 families, with about 42% of top-line results formalized in Lean, a proof-checking language. These figures cover the whole repository, not only the new release.
- **OpenAI's own caveat:** some of the unformalized results could have issues.
- **What Lean states:** the scope notes for the Riemann family say the formalization covers the Dedekind zeta result and also the classical Riemann hypothesis. The notes for the Diophantine family list limits, for example that the finiteness statement gives no bound for curves in terms of genus and number field alone.
- **Related claim:** the release history notes that on 7 December Levent Alpöge announced that he and a colleague had used Claude to obtain results in the Diophantine and Riemann families. See our [earlier article on his Riemann claim](/en/news/anthropic-mathematician-riemann-hypothesis-claim/).

Early outside reaction, as reported by The Decoder:

- MIT mathematician Andrew Sutherland used Claude Code to check OpenAI's Lean proofs. The extended Riemann hypothesis proof passed every test he ran, and several versions of the abc conjecture passed too. Such tests check the statements as written in Lean, not whether they match what the manuscripts claim.
- Mathematics professor Abhishek Saha described the Riemann proof as "a psychedelic dream conjured up by a superhuman AI, bearing little resemblance to recognisable human mathematics", and noted that it relies heavily on two other long AI-generated papers.

We did not read the manuscripts themselves or run the Lean code.

## Why it matters

If these results hold up, a single AI release would settle several questions that mathematicians have worked on for decades, the Riemann hypothesis among them. That is a very large claim, and the checks reported so far are only part of the job. A proof checker can confirm that a proof matches a formal statement. People still have to confirm that each statement is the right one, and many will want an argument they can follow.

For anyone using AI for technical work, the pattern is worth noting: the output can now arrive faster than experts can review it. Watch for independent reviews of the formal definitions, readable write-ups, and any corrections to the repository. OpenAI first published this collection [in October](/en/news/openai-publishes-math-results/).

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic competes with OpenAI, and Claude also appears in this story. The claims are OpenAI's; we read the repository pages on 13 December 2026 and did not verify the mathematics.
