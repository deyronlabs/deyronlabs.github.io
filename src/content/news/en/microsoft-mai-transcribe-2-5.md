---
title: "Microsoft AI releases MAI Transcribe 2.5, a speech-to-text model priced at $0.10 per hour of audio"
summary: "On 3 December 2026 Microsoft AI released MAI Transcribe 2.5, a speech recognition model that Microsoft says covers 65 languages, processes an hour of audio in under 6 seconds and costs $0.10 per hour. Microsoft reports a 4.5% average word error rate on FLEURS; the benchmark and speed claims are Microsoft's."
seoTitle: "MAI Transcribe 2.5: $0.10 per audio hour"
seoDescription: "Microsoft AI released MAI Transcribe 2.5 on 3 Dec 2026: 65 languages, under 6 s per hour of audio, $0.10 per hour; benchmark claims are Microsoft's."
lang: en
publishedAt: 2026-12-03T23:11:00Z
entities:
  - Microsoft AI
  - MAI Transcribe 2.5
  - Microsoft Foundry
  - OpenRouter
  - Vercel
topics:
  - Models
  - Pricing
  - Products
translationKey: microsoft-mai-transcribe-2-5
image: /images/news/microsoft-mai-transcribe-2-5-2026-12-04.jpg
imageAlt: "Deyron Labs graphic: Microsoft AI releases MAI Transcribe 2.5 on 3 December 2026; 65 languages, $0.10 per hour of audio, under 6 seconds to process an hour, 4.5% average word error rate on FLEURS reported by Microsoft"
sources:
  - title: "MAI Transcribe 2.5: The new frontier of speech recognition"
    url: "https://microsoft.ai/news/mai-transcribe-2-5/"
    publisher: "Microsoft AI, 3 December 2026"
    primary: true
---

## What happened

On 3 December 2026 Microsoft AI published "MAI Transcribe 2.5: The new frontier of speech recognition". Microsoft says the model beats MAI Transcribe 2 on speed, transcription accuracy and diarization, which is attributing words to speakers.

## Key details

- **Price and speed (Microsoft):** $0.10 per hour of audio; an hour of audio is processed in under 6 seconds. Microsoft says its speed comparisons use Artificial Analysis speed factors and its own measurements: 7.5x faster than Scribe v3, 8.7x faster than GPT-Transcribe and 3.7x faster than Gemini 3.5 Transcribe.
- **Languages and keywords (Microsoft):** 65 languages with automatic language detection; up to 10,000 keywords per request, which Microsoft says is ten times more than most competing models.
- **Accuracy (Microsoft):** a 23% relative reduction in word error rate (WER) over MAI Transcribe 2 across the 60 languages it supported before. On FLEURS it ranks first across 64 languages with a 4.5% average WER (Serbian excluded because models output different scripts), ahead of Scribe v3, Gemini 3.5 Transcribe and GPT-Transcribe. Microsoft also says it ranks first on the David AI leaderboard for real, unscripted conversations in 21 languages and has the lowest error rate on the WildASR benchmark.
- **Diarization (Microsoft):** a 66% reduction in Word Diarization Error Rate versus MAI Transcribe 2 in complex meetings; on the David AI benchmark it is among the leaders on Diarization Error Rate and the top model on concatenated minimum-permutation WER (cpWER).
- **Where to get it:** Microsoft Foundry, OpenRouter, Microsoft Labs and Vercel.
- **What we did not verify:** we did not run the model, and all benchmark and speed figures come from Microsoft's own post.

## Why it matters

Transcription is a cost-sensitive workload, and a stated $0.10 per hour with fast processing and multi-language support would make bulk transcription and meeting analysis cheaper. Because the comparisons were chosen and reported by Microsoft, the claims of first place across benchmarks need independent evaluation, especially on accents, noisy audio and the diarization results.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. We read Microsoft AI's post on 4 December 2026 and did not test the model; all claims are Microsoft's.
