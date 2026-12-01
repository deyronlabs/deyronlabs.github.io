---
title: "Anthropic publishes a quantum algorithm for module lattices; CIRG says it is far from practical against ML-KEM, ML-DSA"
summary: "On 30 November 2026 Anthropic released four lattice-cryptography papers, including a quantum quasi-polynomial-time algorithm for certain module-lattice problems. The Cryptography Incident Review Group (CIRG) calls the attack \"galactic\": against ML-KEM and ML-DSA it needs vastly more computation than the best known attacks, though CIRG expects it to be improved."
seoTitle: "Anthropic quantum lattice attack: ML-KEM, ML-DSA"
seoDescription: "Anthropic published four lattice papers on 30 Nov 2026, incl. a quantum algorithm; CIRG says it is not practical against ML-KEM or ML-DSA."
lang: en
publishedAt: 2026-12-01T19:30:00Z
entities:
  - Anthropic
  - Claude
  - Cryptography Incident Review Group
  - ML-KEM
  - ML-DSA
  - NIST
topics:
  - Research
  - Security
translationKey: anthropic-lattice-quantum-algorithm-four-papers
image: /images/news/anthropic-lattice-quantum-algorithm-four-papers-2026-12-01.jpg
imageAlt: "Deyron Labs graphic: Anthropic publishes four lattice-cryptography papers on 30 November 2026; quantum algorithm for module lattices; CIRG calls it galactic and not practical against ML-KEM and ML-DSA; no classical attack improved"
sources:
  - title: "Initial Assessment of Anthropic's Findings on Lattice Cryptography"
    url: "https://cirg.org/statements/1/"
    publisher: "Cryptography Incident Review Group (CIRG), 30 November 2026"
    primary: true
  - title: "Four papers on lattices: a Lean 4 formalization (anthropics/formal-math)"
    url: "https://github.com/anthropics/formal-math/tree/main/lattices"
    publisher: "Anthropic, GitHub, 30 November 2026 (not opened by us: our fetch tool was blocked by robots.txt)"
    primary: true
  - title: "Anthropic says Claude found theoretical attack on post-quantum encryption"
    url: "https://thenextweb.com/news/anthropic-claude-theoretical-attack-post-quantum-encryption"
    publisher: "The Next Web, 1 December 2026"
    primary: false
  - title: "Anthropic publishes Claude's \"galactic\" quantum attack on lattice cryptography"
    url: "https://steamdb.com/en/ai/anthropic-lattice-quantum-algorithm"
    publisher: "SteamDB AI, 1 December 2026"
    primary: false
---

## What happened

On 30 November 2026 (a Monday) Anthropic published four research papers on lattice cryptography in a public GitHub repository and announced them on X. According to the Cryptography Incident Review Group (CIRG), which reviewed them, the headline result is a quantum algorithm that runs in quasi-polynomial time on certain module-lattice problems, including some versions of Ring-LWE and Module-LWE. Module lattices underlie ML-KEM and ML-DSA, the post-quantum standards NIST finalised in August 2024. CIRG published its own assessment the same day.

## Key details

- **What was found (CIRG's description):** a quantum, quasi-polynomial-time algorithm for certain module-lattice problems. CIRG says Anthropic found no improvement in classical (non-quantum) attacks on any mainstream lattice cryptosystem, and none in quantum attacks on unstructured lattices. Other findings in Anthropic's report strengthen the theoretical foundation of unstructured-lattice systems, which CIRG calls meaningful evidence for their post-quantum security.
- **Not practical today (CIRG):** applied to ML-KEM and ML-DSA as they are standardised, the algorithm "requires vastly more computation than the best previously known attacks", which CIRG describes as "galactic". CIRG says an enormous number of quantum operations would still be far below its cost for the smallest parameter sets, ML-KEM-512 and ML-DSA-44. The speedup grows with the ring degree n; ML-KEM and ML-DSA keep n at 256 and raise the rank instead (CIRG). Anthropic says the results do not have practical, real-world consequences for today's security systems, according to The Next Web and SteamDB; we could not open Anthropic's own repository to confirm the wording.
- **Anthropic's own reading (as reported):** the results lower its "long-term confidence in structured lattices", while the other three papers raise its confidence in unstructured lattices (SteamDB, summarising the repository). The discovery came from an internal Claude research model, per Anthropic as reported by The Next Web and SteamDB.
- **Verification (as reported by SteamDB):** the repository includes a Lean 4 formalization of the results, written by AI models, with 132 main statements and 190 further ones; whether the formal statements match the papers is left to the reader.
- **Open question (CIRG):** CIRG says it is reasonable to expect the attack will be improved in the near future, and that the key question is whether improvements would reduce the cost of breaking the NIST standards or other practical structured-lattice systems. CIRG received Anthropic's results on 16 November.
- **What the sources do not say:** none of the sources we read ties the results to RSA or elliptic-curve cryptography, and none of them mentions Falcon, which earlier rumours had named alongside ML-KEM and ML-DSA.
- **Recommendations (CIRG):** continue the move to post-quantum cryptography, since delay prolongs reliance on existing systems; choose the highest available security level; use hybrid and replaceable ("agile") designs; standardise more diverse public-key systems; and have frontier AI labs share what they tried, which systems resisted and how much effort they spent.

## Why it matters

This is one of the first cases of an AI lab publishing a new theoretical attack on the mathematics behind the post-quantum standards, and both Anthropic and the independent reviewers frame it as a signal about long-term assumptions, not an attack that works on today's systems. For anyone planning a post-quantum migration, the practical message in the sources is to keep going and to design for replaceable algorithms. For everyone else, nothing about current encryption changes today; the open question is whether follow-up work shrinks the gap.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article, and Anthropic is the developer of the results discussed here, which creates a conflict of interest. We did not independently verify the mathematics. We could not open Anthropic's repository or X post (our fetch tool was blocked by robots.txt), so Anthropic's claims are reported as described by CIRG, The Next Web and SteamDB; the CIRG statement was read on 1 December 2026.
