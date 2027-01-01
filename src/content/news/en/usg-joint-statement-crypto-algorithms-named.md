---
title: "US agencies name the cryptography to retire first: DSA, deprecated Diffie-Hellman groups and pairing-based schemes are 'most vulnerable'"
summary: "On 30 December 2026 ODNI, ONCD, NSA, CISA and NIST issued a follow-up joint statement that names the algorithms to move to post-quantum cryptography fastest. DSA, deprecated Diffie-Hellman groups and pairing-based cryptography are called the most vulnerable and should be mitigated immediately; some elliptic-curve schemes are listed too. The release gives no numeric deadlines."
seoTitle: "US agencies name crypto algorithms to replace first"
seoDescription: "A 30 Dec 2026 US joint statement names DSA, deprecated Diffie-Hellman groups and pairing-based crypto as most vulnerable and urges faster migration."
lang: en
publishedAt: 2027-01-01T18:00:00Z
entities:
  - ODNI
  - ONCD
  - NSA
  - CISA
  - NIST
  - Executive Order 14412
  - CNSA 2.0
topics:
  - Security
  - Policy
translationKey: usg-joint-statement-crypto-algorithms-named
image: /images/news/usg-joint-statement-crypto-algorithms-named-2026-12-30.jpg
imageAlt: "Deyron Labs graphic: US joint statement of 30 December 2026 names DSA, deprecated Diffie-Hellman groups and pairing-based cryptography as most vulnerable; elliptic-curve schemes such as P-256 and Ed25519 also listed for faster post-quantum migration"
sources:
  - title: "USG Follow-Up Joint Statement on Post-Quantum Cryptography"
    url: "https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/"
    publisher: "ODNI, ONCD, NSA, CISA and NIST, press release of 30 December 2026"
    primary: true
  - title: "Joint Statement from ONCD, NSA and CISA on recent advances in cryptographic and related research"
    url: "https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/"
    publisher: "ONCD, NSA and CISA, 2 December 2026"
    primary: true
---

## What happened

On 30 December 2026 the US Office of the Director of National Intelligence (ODNI), the Office of the National Cyber Director (ONCD), the NSA, CISA and NIST published a follow-up to their 2 December joint statement on post-quantum cryptography (PQC). The new statement says the government's assessment has not changed: mathematical discoveries by US frontier SI labs pose a risk to some traditional public-key cryptography, and organisations should migrate to PQC with more urgency. Its main addition is a list of the algorithms it wants replaced first.

## Key details

- **Named for accelerated migration:** DSA; deprecated Diffie-Hellman groups, for example IKE groups 22, 23 and 24; elliptic-curve pairing-based cryptography; and prime-field elliptic-curve cryptography other than P-384 and P-521, for example EC DH P-256, EC DSA P-256 and Ed25519.
- **Called "most vulnerable":** DSA, the deprecated Diffie-Hellman groups and pairing-based cryptography. For these the statement says to mitigate immediately, by switching to approved cryptography, adding compensating controls that remove the exposure, or adding protective layers until a full update is possible. Elliptic-curve schemes are listed separately, to be transitioned quickly.
- **Where to move:** to the NIST PQC standards; as an interim step, to algorithms still approved in NIST's revised cryptographic guidelines. National security systems should move to CNSA 2.0, or to CNSA 1.0 until CNSA 2.0 is feasible in their environment.
- **How to prioritise:** high-value assets first when algorithm and exposure are otherwise equal. The release also lists algorithm brittleness, system value, confidentiality risk for long-lived sensitive data, keys that underpin trust and authentication, exposure (internet-facing or internal) and time to transition.
- **References:** Executive Order 14412, "Securing the Nation Against Advanced Cryptographic Attacks" (June 2026); CNSA 1.0 and 2.0; and an NSA advisory, "Immediate Actions to Push Toward Post-Quantum", which we have not read.
- **Not in the release:** numeric deadlines (it uses "immediately", "quickly" and "accelerated"), a description of the discoveries, and the names of the labs. Any dates you see attributed to NIST in press coverage are not on this page, and we do not repeat them here.
- **Possible link to lab announcements:** on 5 December OpenAI and Anthropic said unreleased models had found weaknesses in some internet cryptography (see [our report](/en/news/openai-anthropic-cryptography-statement/)). The 30 December release does not name either company, and we are not asserting that this is the same finding. Our earlier coverage of the first statement is [here](/en/news/nsa-post-quantum-immediate-transition/).

## Why it matters

Until now the public guidance said "migrate faster" without saying what to migrate first. This statement puts specific algorithms on the list, and DSA, old Diffie-Hellman groups and pairing-based schemes are the ones it wants handled immediately. Teams that use them in VPNs, certificates, signing or identity systems can now check their inventories against a named list. The inclusion of P-256 and Ed25519 in the accelerated group is broader than many deployments expect. The statement still gives no deadline and does not say what was found, so it is direction on priority, not evidence that any of these schemes has been broken in practice.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Anthropic was among the companies that backed the 2 December industry statement on post-quantum cryptography, and Deyron Labs uses Claude, which is a conflict of interest. We read the 30 December press release on 31 December 2026 and 1 January 2027; the assessments are those of the agencies named, and we did not independently verify them.
