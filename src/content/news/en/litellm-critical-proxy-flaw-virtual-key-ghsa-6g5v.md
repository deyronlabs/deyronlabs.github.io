---
title: "LiteLLM fixes a critical flaw that let any virtual key read the proxy's credentials"
summary: "LiteLLM published a critical security advisory on 18 December 2026, rated 9.9 out of 10. A form Content-Type header written in mixed case let the holder of any valid virtual key bypass request checks and reach the proxy's secrets, including the master key. Patched versions are available."
seoTitle: "LiteLLM critical flaw: update your proxy"
seoDescription: "A 9.9 severity LiteLLM flaw let any virtual key read proxy credentials. Update to 1.108.33, 1.112.9, 1.113.7 or 1.114.1."
lang: en
publishedAt: 2026-12-21T17:35:00Z
entities:
  - "LiteLLM"
  - "BerriAI"
topics:
  - Security
  - Coding
translationKey: litellm-critical-proxy-flaw-virtual-key-ghsa-6g5v
image: /images/news/litellm-critical-proxy-flaw-virtual-key-ghsa-6g5v-2026-12-21.jpg
imageAlt: "Deyron Labs graphic: LiteLLM critical advisory rated 9.9, patched in versions 1.108.33, 1.112.9, 1.113.7 and 1.114.1"
sources:
  - title: "GHSA-6g5v-v6mm-qqfv: Mixed-case form Content-Type header lets any virtual key bypass request body checks"
    url: "https://github.com/BerriAI/litellm/security/advisories/GHSA-6g5v-v6mm-qqfv"
    publisher: "BerriAI / LiteLLM"
    primary: true
---
## What happened

On 18 December 2026, the maintainers of LiteLLM, a widely used proxy for calling AI model APIs, published advisory GHSA-6g5v-v6mm-qqfv, rated critical with a CVSS score of 9.9. No CVE was listed.

## Key details

- **Cause:** the proxy read the request body twice, and a mixed-case form Content-Type made the security check see an empty body while the handler parsed JSON.
- **Who can exploit it:** anyone holding a valid virtual key, even one limited to a single model.
- **What is exposed:** provider API keys, internal hosts, and environment variables including the master key, database URL and cloud credentials.
- **Patched versions:** 1.108.33, 1.112.9, 1.113.7 and 1.114.1.
- **Workaround:** reject, at a reverse proxy, requests whose Content-Type media type is not all lowercase.
- **Exploitation:** the advisory does not say whether the flaw has been used in attacks.

## Why it matters

Many teams hand out virtual keys precisely so that users cannot reach the real credentials. Update to a patched version, and if untrusted people held keys on an affected proxy, consider rotating the secrets stored in its environment.


> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
