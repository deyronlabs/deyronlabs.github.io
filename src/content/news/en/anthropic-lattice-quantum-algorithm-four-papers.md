---
title: "Anthropic publishes a quantum algorithm for module lattices; CIRG says it is far from practical against ML-KEM, ML-DSA"
summary: "On 30 November 2026 Anthropic released four lattice-cryptography papers, including a quantum quasi-polynomial-time algorithm for certain module-lattice problems. Anthropic says the results have no practical, real-world consequences; the Cryptography Incident Review Group (CIRG) calls the attack \"galactic\" and expects it to be improved."
seoTitle: "Anthropic quantum lattice attack: ML-KEM, ML-DSA"
seoDescription: "Anthropic published four lattice papers on 30 Nov 2026, incl. a quantum algorithm; Anthropic and CIRG say it is not practical against ML-KEM or ML-DSA."
lang: en
publishedAt: 2026-12-01T11:32:00Z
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
video: "https://www.youtube.com/shorts/9BiglIn4gN4"
image: /images/news/anthropic-lattice-quantum-algorithm-four-papers-2026-12-01.jpg
imageAlt: "Deyron Labs graphic: Anthropic publishes four lattice-cryptography papers on 30 November 2026; quantum algorithm for module lattices; CIRG calls it galactic and not practical against ML-KEM and ML-DSA; no classical attack improved"
sources:
  - title: "Four papers on lattices: a Lean 4 formalization (anthropics/formal-math)"
    url: "https://github.com/anthropics/formal-math/tree/main/lattices"
    publisher: "Anthropic, GitHub, 30 November 2026"
    primary: true
  - title: "Anthropic announcement of the four lattice papers (X post)"
    url: "https://x.com/AnthropicAI/status/2127538548119339339"
    publisher: "Anthropic on X, posted late on 30 November 2026 UTC (stamped 1:01 AM, 1 December, in the viewer's time zone)"
    primary: true
  - title: "Initial Assessment of Anthropic's Findings on Lattice Cryptography"
    url: "https://cirg.org/statements/1/"
    publisher: "Cryptography Incident Review Group (CIRG), 30 November 2026"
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

On 30 November 2026 (a Monday) Anthropic published four research papers on lattice cryptography in a public GitHub repository and announced them on X. Anthropic's repository says the results "were discovered by an internal research Claude model" and that the formalization was written by AI models. According to the Cryptography Incident Review Group (CIRG), which reviewed them, the headline result is a quantum algorithm that runs in quasi-polynomial time on certain module-lattice problems, including some versions of Ring-LWE and Module-LWE. Module lattices underlie ML-KEM and ML-DSA, the post-quantum standards NIST finalised in August 2024. CIRG published its own assessment the same day.

## Key details

- **The four papers (Anthropic's repository):** (1) "Galactic quasi-polynomial quantum algorithms for integral and module lattices"; (2) "Approximate search SVP reduces to SIS and SIVP and, quantumly, to LWE and GapSVP"; (3) "A converse of the dual attack, and a quantum equivalence of SIVP and LWE at small noise rates"; (4) "Public-key encryption from GapSVP within Õ(n), classically: an adaptive reduction to decision LWE in dimension kn with exponential modulus". The repository describes itself as a research artifact that is not maintained and not accepting contributions.
- **What was found:** a quantum algorithm for certain module-lattice problems that Anthropic says is asymptotically faster, but "only for very large key sizes". The repository says the results are asymptotic and the algorithms are not practical for the parameter sets of ML-KEM and ML-DSA. CIRG says Anthropic found no improvement in classical (non-quantum) attacks on any mainstream lattice cryptosystem, and none in quantum attacks on unstructured lattices.
- **Not practical today (Anthropic and CIRG):** on X, Anthropic says the results "do not have practical, real-world consequences" and that for real-world key sizes the method is "still dramatically slower". CIRG says that applied to ML-KEM and ML-DSA as standardised, the algorithm "requires vastly more computation than the best previously known attacks", which it calls "galactic"; a footnote in the CIRG statement gives the figure as 2^1000 quantum operations, still far below the algorithm's cost for the smallest parameter sets, ML-KEM-512 and ML-DSA-44. The speedup grows with the ring degree n; ML-KEM and ML-DSA keep n at 256 and raise the rank instead (CIRG).
- **Anthropic's own reading:** the structured-lattice result lowers its "long-term confidence in structured lattices", while the other three papers "raise our overall confidence in unstructured lattices". The results were found with Claude models that have not been released, and were shared in draft with outside cryptographers and the US government before publication, according to Anthropic's X post.
- **Verification:** the repository includes a Lean 4 formalization of the results, with 132 main statements plus 190 supporting details and 63 machine-generated ones (counts as listed in the repository). Whether the formal statements match the papers is left to the reader; we did not check them, and we did not open the PDF papers.
- **Open question (CIRG):** CIRG says it is reasonable to expect the attack will be improved in the near future, and that the key question is whether improvements would reduce the cost of breaking the NIST standards or other practical structured-lattice systems. CIRG received Anthropic's results on 16 November.
- **What the sources do not say:** none of the sources we read ties the results to RSA or elliptic-curve cryptography, and none mentions Falcon, which earlier rumours had named alongside ML-KEM and ML-DSA.
- **Recommendations:** Anthropic recommends continuing the transition to post-quantum cryptography, with hybrid designs and cryptographic agility. CIRG adds: choose the highest available security level, standardise more diverse public-key systems, and have frontier AI labs share what they tried, which systems resisted and how much effort they spent.

## Why it matters

This is one of the first cases of an AI lab publishing a new theoretical attack on the mathematics behind the post-quantum standards, and both Anthropic and the independent reviewers frame it as a signal about long-term assumptions, not an attack that works on today's systems. For anyone planning a post-quantum migration, the practical message in the sources is to keep going and to design for replaceable algorithms. For everyone else, nothing about current encryption changes today; the open question is whether follow-up work shrinks the gap.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article, and Anthropic is the developer of the results discussed here, which creates a conflict of interest. We did not independently verify the mathematics. We read Anthropic's repository page and X post and the CIRG statement on 1 December 2026; we did not open the PDF papers, and Anthropic's claims are reported as Anthropic's.
