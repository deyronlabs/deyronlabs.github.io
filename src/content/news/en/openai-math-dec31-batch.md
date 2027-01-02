---
title: "OpenAI adds a 31 December batch to its math repository: four families, 45 listed papers, none independently reviewed"
summary: "OpenAI's public math repository was updated on 31 December 2026 with new manuscripts and Lean formalizations. The repository's history file lists 45 new papers in four families, including claimed blow-up results for 3D Navier-Stokes. Press reports of 55 papers do not match that list, and OpenAI gives no independent review."
seoTitle: "OpenAI math repo adds 45 listed papers"
seoDescription: "OpenAI's math repository added four paper families on 31 Dec 2026, 45 listed by its history file; OpenAI's claims are not independently reviewed."
lang: en
publishedAt: 2027-01-02T07:53:00Z
entities:
  - OpenAI
  - openai/math
  - Lean
  - Navier-Stokes equations
topics:
  - Research
  - Mathematics
translationKey: openai-math-dec31-batch
image: /images/news/openai-math-dec31-batch-2027-01-02.jpg
imageAlt: "Deyron Labs graphic: OpenAI's math repository on 2 January 2027 lists 821 manuscripts in 386 families, about 42% formalized in Lean; the 31 December batch lists 45 papers, press says 55"
sources:
  - title: "openai/math (README)"
    url: "https://github.com/openai/math"
    publisher: "GitHub, OpenAI (read 2 January 2027)"
    primary: true
  - title: "openai/math, history.md"
    url: "https://github.com/openai/math/blob/main/history.md"
    publisher: "GitHub, OpenAI (read 2 January 2027)"
    primary: true
  - title: "openai/math, commit history"
    url: "https://github.com/openai/math/commits/main"
    publisher: "GitHub, OpenAI (read 2 January 2027)"
    primary: true
---

## What happened

OpenAI added a new batch of mathematics manuscripts and Lean formalizations to its public `openai/math` repository on 31 December 2026; the commit history shows it as a pull request titled "Add December 31 mathematics manuscripts and Lean formalizations". The repository's README says the catalogue now holds 821 manuscripts in 386 families, all produced by what it calls an unnamed internal OpenAI model. We read the README, the commit history and the repository's `history.md` file on 2 January 2027.

Some press coverage describes the batch as 55 papers. The repository's own history file for 31 December lists 45, so we use that number and could not confirm 55 from the primary source. Every claim below is OpenAI's own; we found no independent review and no reaction from outside mathematicians on the pages we read.

## Key details

- **Four new families (from `history.md`, 31 December):** family 388, "Robust blowup in unforced 3D Navier-Stokes", five papers, described as stable finite-time blow-up on R^3 at every positive viscosity; family 391, Newtonian blow-up results including "Simon's conjecture", five papers; family 390, cosmic censorship in vacuum, six papers, which state that "both forms of cosmic censorship fail" for an open set of data; family 389, an "arithmetic tensor curve" series of 29 papers, which the file describes as proving the Grand Riemann Hypothesis and the Generalized Ramanujan Conjecture for unitary cuspidal representations of GL(n). That adds up to 45.
- **Scale of the catalogue (README):** 821 manuscripts in 386 families. About 42% of the top-line results are formalized in Lean, a language in which a computer checks each proof step.
- **What OpenAI says about quality:** the README says some unformalized results "could have issues" and that the manuscripts are raw research data, not polished academic papers. OpenAI says it defers completely to the mathematics community on credit and precedence, and adds that proofs of some results "have also been established elsewhere" and that it makes no priority claim.
- **Effort figures (README):** OpenAI says an average result took about three hours of ChatGPT Pro thinking compute and that roughly 4,000 problems were put to the model.
- **Not stated on these pages:** the model's name, any independent verification, or whether the Lean statements match what mathematicians mean by each claim.

## Why it matters

The claims are large: one family asserts results on Navier-Stokes blow-up, a central open problem, and another asserts generalized Riemann-type statements. A claim of that size needs outside scrutiny, and the repository itself says part of the work is unformalized and may contain errors. Where a Lean proof exists, a reader can check that it follows from its stated assumptions, but not that the formal statement captures the intended theorem.

This batch continues a pattern we have covered: [OpenAI's first release of results](/en/news/openai-publishes-math-results/), [the 12 December manuscripts claiming Riemann-type results](/en/news/openai-riemann-abc-manuscripts/) and [the Birch and Swinnerton-Dyer claim](/en/news/openai-birch-swinnerton-dyer-rank-claim/). For now the useful signal to watch is whether independent mathematicians confirm, narrow or refute any of these families. Until then, treat each result as an unreviewed claim by the lab that produced it.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic is a competitor of OpenAI. Claims about the results are OpenAI's own unless stated otherwise; we read the repository pages but did not check any proof.
