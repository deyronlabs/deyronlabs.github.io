---
title: "MiniMax says its MFlashKV engine moves most of the KV cache to SSD and raises output throughput 39%"
summary: "On 7 December 2026 MiniMax said MFlashKV, a key-value cache engine, moves most of the cache to SSD storage. In a replay of its M4 workload, the company says output throughput was 39% higher than with the whole cache in high-bandwidth memory. MiniMax says it has open-sourced the code; we have not read the repository, so the licence is unknown to us."
seoTitle: "MiniMax MFlashKV: KV cache on SSD"
seoDescription: "MiniMax said on 7 December 2026 that MFlashKV puts most KV cache on SSD and gave 39% higher output throughput in its own M4 replay."
lang: en
publishedAt: 2026-12-09T01:06:00Z
entities:
  - "MiniMax"
  - "MFlashKV"
  - "MiniMax M4"
topics:
  - Research
  - Hardware
translationKey: minimax-mflashkv
image: /images/news/minimax-mflashkv-2026-12-07.jpg
imageAlt: "Deyron Labs graphic: MiniMax MFlashKV moves most of the KV cache to SSD; 39 percent higher output throughput in MiniMax's own M4 replay; licence not checked"
sources:
  - title: "MiniMax post on MFlashKV"
    url: "https://x.com/MiniMax_AI/status/2129781908368441380"
    publisher: "MiniMax on X, 7 December 2026"
    primary: true
---

## What happened

MiniMax announced MFlashKV in a post on X on 7 December 2026.

## Key details

- **Idea:** move most of the key-value (KV) cache, the working memory a model keeps while generating, from high-bandwidth memory (HBM) to SSD.
- **Result (MiniMax's claim):** 39% higher output throughput than keeping the whole cache in HBM, in a replay of an M4 workload.
- **Code:** MiniMax says it is open source, at github.com/MiniMax-AI/MFlashKV.
- **Not checked:** we have not read the repository, so we do not know the licence or the hardware requirements.

## Why it matters

HBM is scarce and expensive, so serving more tokens by using ordinary SSDs would matter to anyone running long-context models. The number comes from one workload replayed by the vendor. Check the licence and test on your own traffic.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article.
