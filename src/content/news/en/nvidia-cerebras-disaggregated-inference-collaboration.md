---
title: "NVIDIA and Cerebras announce a multiyear collaboration: GB300 NVL72 for prefill, CS-3 for decode"
summary: "NVIDIA and Cerebras announced on 1 December 2026 a multiyear collaboration on disaggregated inference for AI agents. NVIDIA GB300 NVL72 systems handle prompt processing and Cerebras CS-3 systems handle token generation, coordinated by NVIDIA Dynamo. The companies give no benchmark figures."
seoTitle: "NVIDIA and Cerebras split inference: GPU + CS-3"
seoDescription: "NVIDIA and Cerebras announced a multiyear inference collaboration: GB300 NVL72 for prefill, CS-3 for decode, via Dynamo. No benchmarks were published."
lang: en
publishedAt: 2026-12-02T02:42:00Z
entities:
  - "NVIDIA"
  - "Cerebras"
  - "GB300 NVL72"
  - "CS-3"
  - "NVIDIA Dynamo"
  - "Vera Rubin NVL72"
topics:
  - Hardware
  - Inference
  - Partnerships
translationKey: nvidia-cerebras-disaggregated-inference-collaboration
sources:
  - title: "Cerebras and NVIDIA Collaborate to Accelerate Agentic Inference"
    url: "https://nvidianews.nvidia.com/news/cerebras-and-nvidia-collaborate-to-accelerate-agentic-inference"
    publisher: "NVIDIA"
    primary: true
---
## What happened

On 1 December 2026, at GTC Washington, D.C., Cerebras Systems and NVIDIA announced a multiyear strategic collaboration on running AI agent workloads with disaggregated inference, meaning the two stages of generating text run on different hardware. The announcement is on NVIDIA's newsroom.

## Key details

- **The split:** NVIDIA GB300 NVL72 systems handle prompt processing (prefill) and Cerebras CS-3 systems built on its Wafer Scale Engine handle token generation (decode).
- **Coordination:** NVIDIA Dynamo, an open-source inference framework, coordinates both stages through cache-aware routing, cache tiering and request scheduling. Cerebras KVPortal, running on NVIDIA GPUs, moves the KV cache between the systems over RDMA on RoCE.
- **Claims:** the companies say the split gives more throughput per megawatt and more responsive agents. They publish no benchmark figures.
- **Reference design:** operators can place NVIDIA GPUs and Cerebras systems in one cluster and reallocate the GPUs to other workloads as demand changes.
- **Timing:** the solution is expected in Cerebras Cloud this year, and customer-data-center deployments have begun. In 2027 the design is to extend to Vera Rubin NVL72 and Cerebras CS-4 and CS-5, and the companies are exploring NVLink Fusion and attention-FFN disaggregation.

## Why it matters

The announcement is an agreement on architecture from two hardware makers that usually compete for the same inference budget. It shows how inference for agents is being split by workload: GPUs for reading long prompts, wafer-scale chips for fast output. With no measured results published, the efficiency claims stay claims. Watch for third-party benchmarks of the Cerebras Cloud offering before using the throughput-per-megawatt wording as a fact.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. NVIDIA and Cerebras are not affiliated with Deyron Labs; all claims are the companies' own.
