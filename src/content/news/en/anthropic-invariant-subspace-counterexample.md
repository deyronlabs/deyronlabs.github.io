---
title: "Anthropic says a Claude model found a counterexample to the invariant subspace problem; no independent check yet"
summary: "Anthropic's formal-math repository on GitHub claims a bounded operator on l^2 with no nontrivial closed invariant subspaces, which would answer the invariant subspace problem in the negative. The README says an internal Claude research model found it and that the paper and Lean 4 formalization were also written by Claude; the claim has not been independently verified."
seoTitle: "Anthropic: Claude counterexample claim"
seoDescription: "Anthropic's GitHub repo claims a Claude model found a counterexample to the invariant subspace problem on l^2, with a Lean 4 proof; unverified."
lang: en
publishedAt: 2026-12-03T23:11:00Z
entities:
  - Anthropic
  - Claude
  - Lean 4
  - Mathlib
topics:
  - Research
  - Models
translationKey: anthropic-invariant-subspace-counterexample
image: /images/news/anthropic-invariant-subspace-counterexample-2026-12-04.jpg
imageAlt: "Deyron Labs graphic: Anthropic's repository claims a Claude model found a bounded operator on l^2 with no nontrivial closed invariant subspace; paper and Lean 4 formalization also written by Claude; no independent verification"
sources:
  - title: "anthropics/formal-math: isp-hilbert-spaces (README)"
    url: "https://github.com/anthropics/formal-math/tree/main/isp-hilbert-spaces"
    publisher: "Anthropic, GitHub (Apache 2.0 repository; read 3 December 2026)"
    primary: true
---

## What happened

Anthropic published a directory called `isp-hilbert-spaces` in its `anthropics/formal-math` GitHub repository. The README claims there is a bounded operator T on the Hilbert space l^2 whose only closed invariant subspaces are {0} and l^2 itself. If correct, that would settle the invariant subspace problem for Hilbert spaces in the negative. We found no matching announcement on Anthropic's news page when we checked, so the README is the only primary source we read.

## Key details

- **The claim (Anthropic):** a bounded operator on l^2 with no nontrivial closed invariant subspaces. The README describes T as a contraction that is a norm limit of extensions of nilpotent operators.
- **Who did the work (Anthropic):** the README says the counterexample was "discovered by an internal Claude research model". The paper, titled "A counterexample to the invariant subspace problem on l^2, by Claude (Anthropic)", and the Lean 4 formalization were also written by a Claude model. Anthropic researchers "read and confirmed the argument and worked with Claude on the presentation".
- **Status of the paper (Anthropic):** the README links to the paper as "to appear". We did not read the paper itself.
- **Lean formalization (Anthropic):** the repository uses Lean 4.34.1 with Mathlib v4.34.1. `Statement.lean` depends only on Mathlib and `Challenge.lean` contains intentional `sorry` placeholders. The README says only the axioms propext, Classical.choice and Quot.sound are permitted, and that continuous integration runs the Comparator and nanoda checkers. A `DEVIATIONS.md` file lists differences from the paper. The README also notes that no system automatically checks that `Statement.lean` says what the paper says.
- **Label:** the README calls it a "research artifact" that is "not maintained".
- **What we did not do:** we did not build the Lean project, did not read the paper, and found no independent review by mathematicians outside Anthropic.

## Why it matters

The invariant subspace problem is a long-standing open question in operator theory, so a credible negative answer would be significant, and one found by an AI model would be a notable research claim. For now it is Anthropic's claim only: the machine-checked Lean proof is a strong signal if the formal statement matches the mathematical one, which is exactly the step the README says is not automatically checked. Independent review of the paper and the formal statement is what will decide whether it stands.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article, and Anthropic is the source of the claim, which creates a conflict of interest. We read the GitHub README on 3 December 2026; all statements about the result are Anthropic's and we did not independently verify them.
