---
title: "Mistral puts four Voxtral 3.1 audio models in public preview, from $0.0035 per minute for transcription"
summary: "Mistral AI's 21 December 2026 release notes list four Voxtral 3.1 models in public preview on its API: three transcription models and a text-to-speech model with 43 preset voices. Transcription costs $0.0035 to $0.008 per minute and speech costs $13 per million characters. The notes give no licence or benchmark figures."
seoTitle: "Mistral Voxtral 3.1: four audio models, preview"
seoDescription: "Mistral put four Voxtral 3.1 audio models in public preview on 21 Dec 2026: transcription from $0.0035/min and TTS at $13 per million characters."
lang: en
publishedAt: 2026-12-27T21:24:00Z
entities:
  - "Mistral AI"
  - "Voxtral 3.1"
  - "ElevenLabs"
topics:
  - Models
  - Pricing
  - Products
  - Europe
translationKey: mistral-voxtral-3-1-audio-public-preview
image: /images/news/mistral-voxtral-3-1-audio-public-preview-2026-12-21.jpg
imageAlt: "Deyron Labs graphic: Mistral Voxtral 3.1 public preview, four audio models, transcription from $0.0035 per minute in 54 languages, text-to-speech at $13 per million characters"
sources:
  - title: "Voxtral 3.1 audio model family in Public Preview (release notes, 21 December 2026)"
    url: "https://docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family"
    publisher: "Mistral AI documentation"
    primary: true
  - title: "Mistral's Voxtral 3.1 beats ElevenLabs at one-sixth the price"
    url: "https://alphasignal.ai/news/mistral-s-voxtral-3-1-beats-elevenlabs-at-one-sixth-the-price"
    publisher: "AlphaSignal"
  - title: "Mistral launches Voxtral 3.1 transcription and voice models"
    url: "https://www.testingcatalog.com/mistral-launches-voxtral-3-1-transcription-and-voice-models/"
    publisher: "TestingCatalog"
---

## What happened

Mistral AI published release notes on 21 December 2026 announcing the Voxtral 3.1 audio family in public preview. The four models are hosted by Mistral on its API and in AI Studio. They follow [Voxtral 3](/en/news/mistral-voxtral-3-voice-agent-sdk/), which Mistral posted in October.

## Key details

- **Voxtral Mini Transcribe 3.1:** offline transcription and speaker separation (diarization) in 54 languages, $0.0035 per minute (Mistral).
- **Voxtral Small Transcribe 3.1:** the same tasks in 54 languages, $0.004 per minute. The notes call it state of the art for accuracy without giving a source for the claim.
- **Voxtral Mini Transcribe Realtime 3.1:** streaming transcription in 46 languages and dialects, $0.008 per minute.
- **Voxtral Mini TTS 3.1:** text-to-speech in 39 languages and more than 50 dialects, with 43 preset voices, $13 per million characters.
- **Status:** public preview, which Mistral does not define on the page we read.
- **Comparisons reported by others:** AlphaSignal's summary says Mistral reports 37% fewer errors than ElevenLabs Scribe v3 for the Small model, and a tie with ElevenLabs Eleven v4 on Voice Arena for the TTS model at about one-sixth the price. Those figures were not on the release notes we read, and we could not see the test sets or who ran the arena comparison, so treat them as Mistral's unverified claims.
- **Not stated in the release notes:** a licence, whether weights are published, and any benchmark figures with attribution.

## Why it matters

For teams that transcribe audio in volume, a per-minute price below one cent is the practical number, and it is the same order as the earlier Voxtral 3 pricing. What would change a decision is independent testing on your own recordings, because the accuracy and voice-quality claims so far come from the vendor or from summaries of it.

A preview label means terms and behaviour can still change. Anyone planning to build on the text-to-speech model should wait for a licence or a stated stability policy before depending on it.

> Disclosure: Claude, made by Anthropic, was used to research and draft this article. Deyron Labs also uses ElevenLabs, a company named in the comparisons above, for the voice in its videos. All performance figures are Mistral's own or secondhand.
