---
title: "NSA urges national security systems to speed up post-quantum cryptography, citing discoveries from frontier AI companies"
summary: "On 2 December 2026 the NSA advised owners, operators and vendors of national security systems to immediately accelerate their transition to post-quantum cryptography, citing recent discoveries that frontier AI companies disclosed to the US government. A joint ONCD, NSA and CISA statement says those advances do not present an immediate and widespread threat."
seoTitle: "NSA urges faster post-quantum cryptography move"
seoDescription: "NSA told national security system owners on 2 Dec 2026 to accelerate post-quantum migration; a joint ONCD, NSA and CISA statement sees no immediate threat."
lang: en
publishedAt: 2026-12-03T23:11:00Z
updatedAt: 2026-12-07T06:52:00Z
entities:
  - NSA
  - ONCD
  - CISA
  - NIST
  - Anthropic
  - Amazon
  - Apple
  - Cloudflare
  - Google
  - Meta
  - Microsoft
  - OpenAI
  - Oracle
topics:
  - Security
  - Policy
translationKey: nsa-post-quantum-immediate-transition
image: /images/news/nsa-post-quantum-immediate-transition-2026-12-03.jpg
imageAlt: "Deyron Labs graphic: NSA advises immediate acceleration of the transition to post-quantum cryptography on 2 December 2026; joint ONCD, NSA and CISA statement says no immediate and widespread threat; nine companies back the NIST standards"
sources:
  - title: "NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect Nation"
    url: "https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/"
    publisher: "National Security Agency, 2 December 2026"
    primary: true
  - title: "Joint Statement from ONCD, NSA and CISA on recent advances in cryptographic and related research"
    url: "https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/"
    publisher: "ONCD, NSA and CISA, 2 December 2026"
    primary: true
  - title: "Joint statement on post-quantum cryptography"
    url: "https://www.anthropic.com/news/joint-statement-post-quantum-cryptography"
    publisher: "Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI and Oracle, 2 December 2026"
    primary: true
---

## What happened

On 2 December 2026 the US National Security Agency published a press release advising owners, operators and vendors of National Security Systems (NSS) to "immediately accelerate the transition to post-quantum cryptography (PQC)". The NSA says "Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use." The same day, the White House Office of the National Cyber Director (ONCD), the NSA and the Cybersecurity and Infrastructure Security Agency (CISA) issued a joint statement saying their current assessment is that these advances "do not present an immediate and widespread threat" to that cryptography.

## Key details

- **What the NSA asks for:** NSS owners, operators and vendors should prioritise the CNSA 2.0 migration, take an inventory of their cryptographic dependencies, move firmware and hardware roots-of-trust signatures, and build cryptographic agility so algorithms can be replaced (NSA press release).
- **Why now, in the NSA's words:** the release says adversaries are "already collecting encrypted information to decrypt once the capabilities become available", the usual "harvest now, decrypt later" concern.
- **The joint statement:** ONCD, NSA and CISA say they assessed the advances "in consultation with these technology companies" and that the advances do not present an immediate and widespread threat. The statement says frontier models have "solved some of the most complex and previously unsolved problems in the field of mathematics" and refers to Executive Order 14412, "Securing the Nation Against Advanced Cryptographic Attacks", signed in June.
- **Industry backing:** Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI and Oracle issued a joint statement saying they "strongly support the guidance issued by the U.S. government urging organizations to move to the algorithms in the NIST PQC standards and to accelerate the migration".
- **What the pages we read do not say:** they do not name which cryptographic algorithms are affected, do not describe the discoveries, and do not say which companies disclosed them. We also did not find CNSA 2.0 deadlines on the pages we read. The NSA release refers to a separate advisory, "Immediate Actions to Push Toward Post-Quantum", which we have not read.
- **Possible link to Anthropic's lattice papers:** on 30 November 2026 Anthropic published four lattice-cryptography papers (see our earlier report). The NSA pages do not say whether the two are connected, and we are not asserting that they are.

**Correction (7 December 2026):** an earlier version listed eight signatories of the industry statement and left out Meta. There are nine.

## Why it matters

This is a US intelligence agency, not a vendor, telling operators of the government's most sensitive systems to speed up a migration that was already planned, and linking the urgency to what AI labs have found. At the same time, the government's own joint statement says there is no immediate and widespread threat, so the practical reading is a call to accelerate, not evidence that current encryption has been broken. Organisations outside national security can take the same cue the agencies give: know where cryptography is used, and be able to swap algorithms. Until the affected systems and the discoveries are described publicly, outside experts cannot assess how much the timeline has changed.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic is one of the nine companies that signed the joint industry statement, and Deyron Labs uses Claude, which is a conflict of interest. We read the two NSA pages and Anthropic's statement page on 3 and 4 December 2026; the findings and assessments are those of the NSA, ONCD, CISA and the companies named, and we did not independently verify them.
