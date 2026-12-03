---
title: "NVIDIA and AWS make Vera Rubin generally available on Amazon EC2, with P7 instances up to 2.6x the GPU compute"
summary: "On 1 December 2026 NVIDIA and AWS said Amazon EC2 P7 UltraServers and instances powered by NVIDIA Vera Rubin are generally available. They report 2.3x the GPU compute of P6e-GB300 UltraServers and 2.6x that of P6-B300 instances. Regions and pricing were not stated."
seoTitle: "AWS EC2 P7 Vera Rubin now generally available"
seoDescription: "NVIDIA and AWS said on 1 December 2026 that EC2 P7 instances with Vera Rubin are generally available, with 2.3x to 2.6x the GPU compute they report."
lang: en
publishedAt: 2026-12-03T02:05:00Z
entities:
  - NVIDIA
  - Amazon Web Services
  - Vera Rubin
  - Amazon EC2 P7
topics:
  - Hardware
  - Infrastructure
translationKey: nvidia-aws-vera-rubin-generally-available-ec2-p7
image: /images/news/nvidia-aws-vera-rubin-generally-available-ec2-p7-2026-12-03.jpg
imageAlt: "Deyron Labs graphic: NVIDIA and AWS, Vera Rubin generally available on Amazon EC2 P7 on 1 December 2026, 2.3x and 2.6x GPU compute versus earlier generations, figures reported by NVIDIA and AWS"
sources:
  - title: "NVIDIA and AWS Bring Vera Rubin to General Availability on Amazon EC2, Advancing Agentic and Physical AI"
    url: "https://blogs.nvidia.com/blog/aws-vera-rubin-general-availability-amazon-ec2-agentic-physical-ai/"
    publisher: "NVIDIA"
    primary: true
---

## What happened

On 1 December 2026 NVIDIA published a post saying that Amazon EC2 P7 UltraServers and instances powered by NVIDIA Vera Rubin, including Vera Rubin NVL72 systems, are generally available on AWS. We read the post on 3 December 2026. The performance figures are NVIDIA's and AWS's own.

## Key details

- **P7-VeraRubin UltraServers:** 2.3x the GPU compute of the previous-generation P6e-GB300 UltraServers.
- **P7-Rubin instances:** 2.6x the GPU compute of the previous-generation P6-B300 instances, and they support models of up to about 1 trillion parameters.
- **Vera CPU:** AWS and NVIDIA are working to bring Vera CPU-based infrastructure to AWS; it is not yet available.
- **Software:** the post says Nemotron 3.5 Super VL is available through Amazon SageMaker JumpStart, and that NVIDIA's initial benchmarks show Amazon's Ergo model running 10x faster on Vera Rubin than on GB300.
- **Scale:** the companies earlier announced plans for 2 million additional NVIDIA GPUs across AWS infrastructure in 2027-2028.
- **Not stated:** the regions for P7 instances and any pricing.

## Why it matters

General availability means customers can rent the hardware rather than waiting for a preview, which is the step that decides when new models are trained and served on it. The compute multipliers are vendor figures against specific earlier instance types, so actual cost per task depends on pricing that has not been published. Developers should check regional availability before planning a migration.

> Disclosure: Claude, made by Anthropic, was one of the AI tools used to research and draft this article. All claims are NVIDIA's and AWS's own unless stated otherwise.
