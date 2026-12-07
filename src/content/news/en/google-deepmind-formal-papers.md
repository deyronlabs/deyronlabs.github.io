---
title: "Google DeepMind opens Formal Papers, AI-generated Lean 4 formalizations of math and computer science papers"
summary: "Google DeepMind has published Formal Papers on GitHub, a collection of mathematics and computer science papers formalized in Lean 4 autonomously by AI, with a shared library called PaperLib. The code and documentation are under Apache 2.0, and the team says it expects mistakes in the formalizations."
seoTitle: "DeepMind opens AI-written Lean formalizations"
seoDescription: "Google DeepMind's Formal Papers repository holds AI-generated Lean 4 formalizations under Apache 2.0, with a warning to expect mistakes."
lang: en
publishedAt: 2026-12-07T22:16:00Z
entities:
  - Google DeepMind
  - Lean 4
  - Formal Papers
  - PaperLib
topics:
  - Research
  - Science
translationKey: google-deepmind-formal-papers
image: /images/news/google-deepmind-formal-papers-2026-12-07.jpg
imageAlt: "Deyron Labs graphic: Google DeepMind Formal Papers, AI-generated Lean 4 formalizations with the shared PaperLib library, Apache 2.0, mistakes expected"
sources:
  - title: "google-deepmind/formal-papers repository"
    url: "https://github.com/google-deepmind/formal-papers"
    publisher: "Google DeepMind on GitHub"
    primary: true
---

## What happened

Google DeepMind has published a repository called **Formal Papers** on GitHub. It is an open collection of mathematics and computer science papers rewritten in Lean 4, a language in which a computer can check proofs. The formalizations were generated autonomously by AI. The earliest commit we saw is dated 4 December 2026, with further commits up to 7 December.

## Key details

All points are from the repository.

- **Shared library:** the project includes PaperLib, a common library used across formalizations.
- **License:** Apache 2.0 for code and documentation. Only papers with permissive licenses are included.
- **Expected errors:** the team writes that "we expect mistakes in our formalizations".
- **"Megatheorems":** some results from the literature that are not proved here are introduced as axioms. Anything built on them is only as sound as those assumptions.
- **Support:** it is "not an officially supported Google product".
- **Not stated:** how many papers are included, or which AI system produced the work.

## Why it matters

Machine-checked versions of papers could help researchers find gaps and reuse results. Before relying on one, check two things: whether the formal statement matches the paper's theorem, and which axioms the proof depends on.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic competes with Google in AI. Claims are from Google DeepMind's repository, read on 7 December 2026.
