---
title: "Z.ai announces GLM-5.4, its first flagship built as a Loop Transformer that reruns 28 layers twice"
summary: "Z.ai (Zhipu) announced GLM-5.4 on 23 November 2026, a model that reruns 28 layers of its GLM-5 base for two passes with shared weights. Z.ai says its intelligence is comparable to 2T-3T-parameter models. Updated 24 December: the weights are now public on Hugging Face (754B parameters) under a license with a condition for very large service providers."
seoTitle: "Z.ai GLM-5.4: first Loop Transformer flagship"
seoDescription: "Z.ai announced GLM-5.4, a Loop Transformer that reruns 28 layers twice, on 23 Nov 2026; by 24 Dec its 754B weights were public on Hugging Face."
lang: en
publishedAt: 2026-11-23T13:12:00Z
updatedAt: 2026-12-25T07:40:00Z
entities:
  - Z.ai
  - Zhipu
  - GLM-5.4
  - GLM-5
  - Loop Transformer
  - ZCode
topics:
  - Models
  - Research
  - Coding
  - China
translationKey: glm-5-4-loop-transformer
video: https://youtube.com/shorts/GLncP1snefo
image: /images/news/glm-5-4-loop-transformer-2026-11-23.jpg
imageAlt: "Deyron Labs graphic: Z.ai GLM-5.4, first Loop Transformer flagship, 23 Nov 2026; 28 layers looped for 2 passes; up to 200 tokens/s off-peak per Z.ai; API coming soon, weights planned; claims are Z.ai's own"
sources:
  - title: "zai-org/GLM-5.4 (model repository and GLM-5.4 License)"
    url: "https://huggingface.co/zai-org/GLM-5.4"
    publisher: "Hugging Face, read 24 December 2026"
    primary: true
  - title: "GLM-5.4 (Z.ai developer guide)"
    url: "https://docs.z.ai/guides/llm/glm-5.4"
    publisher: "Z.ai docs, read 24 December 2026"
    primary: true
  - title: "GLM-5.4: Toward Generalized Coding with Our First Loop Transformer"
    url: "https://z.ai/blog/glm-5.4"
    publisher: "Z.ai blog, 23 November 2026"
    primary: true
  - title: "GLM Coding Plan overview (Z.ai developer docs; lists GLM-5.4 credit rates, plan prices and the Vision Understanding tool)"
    url: "https://docs.z.ai/devpack/overview"
    publisher: "Z.ai docs"
    primary: true
  - title: "Zhipu rolls out GLM-5.4 with vision and million-token context (reports the vision, 1M-token context and +50% quota claims; Z.ai's docs page does not show them)"
    url: "https://technode.com/2026/11/23/zhipu-rolls-out-glm-5-4-with-vision-and-million-token-context/"
    publisher: "TechNode, 23 November 2026"
    primary: false
  - title: "Hacker News discussion of the GLM-5.4 post"
    url: "https://news.ycombinator.com/item?id=50609685"
    publisher: "Hacker News"
    primary: false
---

## What happened

On 23 November 2026 Z.ai, the company also known as Zhipu, published a blog post announcing GLM-5.4, which it calls its first flagship model built on a Loop Transformer. In a Loop Transformer, a group of layers with shared weights runs more than once, so the model gets more depth without more parameters. We read the post on the Z.ai site on 23 November 2026; we have not used the model, and the post is the only primary source we found.

According to Z.ai, GLM-5.4 loops 28 layers of its GLM-5 base for two iterations, at a scale of 750B parameters. Z.ai says the result reaches "intelligence levels comparable to 2T-3T parameter models". That comparison is Z.ai's own and the post does not back it with a flagship benchmark table.

Update, 24 December 2026: Z.ai has since published the GLM-5.4 weights. The Hugging Face repository `zai-org/GLM-5.4` is public and lists 754B parameters; the model's collection page was updated on 23 December 2026 at 15:46 UTC, and the license file had been changed about 16 hours before we read it on 24 December. The license is not a standard MIT or Apache one (see Key details). We read the repository, the license and Z.ai's developer guide in a browser on 24 December; we have not run the model.

Update, 23 November 2026 (evening): Z.ai's developer documentation for the GLM Coding Plan now lists GLM-5.4, and TechNode reported that the plan menu shows vision support and a 1 million-token context window for it. The details are in the update bullets below. The 1M-token window is TechNode's report: we did not find it on Z.ai's docs page.

## Key details

Everything below is Z.ai's description unless noted. None of it has been independently evaluated.

- **Architecture:** a Loop Transformer built from an already pre-trained base through continued training, not trained from scratch. Z.ai lists three changes: Gated Progressive Updates, a Hybrid KV Cache (global sharing plus an independent sliding window) and Sparse Attention Index Reuse, where the second pass reuses the indices chosen in the first.
- **Evidence shown:** a controlled ablation on a 30B model with the same architecture. Z.ai says that with about 10% more total training compute the looped version shows gains, and average output length falls by 10-14% on most benchmarks, such as GPQA-Diamond and MMLU-Pro. The results appear as a chart image in the post; the post has no score table for the 750B-scale flagship.
- **Speed:** up to 200 tokens per second during off-peak hours and 70-80 tokens per second at peak.
- **Known weakness:** Z.ai says the model can fall into long "marathon thinking" loops.
- **Update, Coding Plan (Z.ai docs, read 23 November):** all plans support GLM-5.4, GLM-5.3 and GLM-5.3-Flash. Plans start at 18 USD per month. The page lists credit rates for GLM-5.4 of 4.6 (input), 1.1 (cached input) and 16 (output), and an off-peak rate of 50%; we did not record the unit of those credits. Vision Understanding is listed as an MCP tool included with the plan.
- **Update, reported by TechNode, not on Z.ai's docs page:** TechNode says the GLM-5.4 entry in the Coding Plan menu shows vision support and a 1 million-token context window, and that V2, V3 and team subscribers get 50% more GLM-5.4 usage quota (model name `glm-5.4`). TechNode cites the Chinese site IT Home, which we did not read. Z.ai has published no technical write-up of vision or the 1M-token window, and we could not confirm either on its docs.
- **Availability (original post, 23 November):** Z.ai Chat, the GLM Coding Plan and ZCode. The API was listed as "Coming Soon", and Z.ai wrote that it planned "to open-source the model weights responsibly after completing necessary safety hardening", with no date. We found no GLM-5.4 repository on the Z.ai Hugging Face organization on 23 November.
- **Update, open weights (Hugging Face, read 24 December):** the `zai-org/GLM-5.4` repository lists 754B parameters in BF16, F8_E4M3 and F32 tensors, English and Chinese, in `transformers` and safetensors format, with the `glm_loop` tag. The page shows six inference providers through OpenRouter and, among derived models, 19 quantizations and 8 fine-tunes. The exact date the repository opened is not shown.
- **Update, license:** the file is titled "GLM-5.4 License" (Copyright 2026 Z.AI), and Hugging Face labels it "other". It grants broad rights to use, copy, modify, distribute, sublicense, sell and fine-tune the model and make derivatives, similar in spirit to MIT. It adds one condition: if the licensee or its affiliates run a "Model as a Service" business whose combined revenue exceeds 1 billion USD in 12 consecutive months, they must pass a Z.AI security review before any commercial use. Z.AI gives glmlicense@z.ai as the contact. It is therefore not plain MIT or Apache; readers should read the text before relying on it.
- **Update, Z.ai developer guide (read 24 December):** model code `glm-5.4`; input of text, image, video and files with text output; 1M-token context and up to 128K output tokens; speed of up to 200 tokens per second off-peak and 70-80 at peak, which are Z.ai's figures; available to all GLM Coding Plan users with a weekly quota 1.5 times that of GLM-5.3. This confirms the 1M-token context that TechNode had reported.
- **Not stated:** the pages we read give no API price (a price quoted in a newsletter digest is not confirmed by us), no new benchmark results, and no active-parameter count.
- **Next model:** Z.ai says a "significantly larger" model "will be ready soon". We have no further detail.

## Why it matters

Looping layers is a way to spend more compute per token on reasoning without growing the parameter count, which matters for anyone paying for memory and serving costs. The design also has a visible trade-off in Z.ai's own account: the model can overthink, and the speed figures depend on time of day.

With the weights public, Z.ai's "2T-3T-parameter" comparison can now be tested by anyone with the hardware, and independent benchmark results are the thing to watch. A 754B-parameter model is still far beyond most local setups, so for most developers the practical routes are hosted providers or Z.ai's own plan. The license allows commercial use for most organizations, but companies running very large model-as-a-service businesses face a review condition that other open-weight licenses do not have.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. Z.ai is not affiliated with Deyron Labs. All performance and speed figures are Z.ai's own.
