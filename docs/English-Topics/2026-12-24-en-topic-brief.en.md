---
title: 2026-12-24-X English AI Topic Brief
headline: Altman's federal agency push · Agent M&A & APIs · Formal math & backlash
type: x-en-topic-brief
date: 2026-12-24
tags: [x-en-topics, ai, sam-altman, openai, agents-api, factory, compositeai, cognition, devin, anthropic, lean, antinuous, vllm, cloudflare, tepd, prime-intellect, claude, mistral, epoch-ai]
source: x.com (@sama, @OpenAI, @OpenAIDevs, @AnthropicAI, @claudeai, @antinuous_, @cognition, @factory, @KicksCharlie, @vllm_project, @michellechen, @MistralAI, @PrimeIntellect, @GoogleAI, @perplexity_ai, @EpochAIResearch, etc.), Anthropic Research, Cloudflare Blog, and vLLM Blog
window: ~2026-12-23 08:00 to ~2026-12-24 08:00 (Asia/Shanghai)
generated: 2026-12-24T08:15:00+08:00
coverage: full
---
# X English AI Topic Brief (2026-12-24)

## Today's must-reads

### 1. Sam Altman Proposes a U.S. Federal AI Agency with Capability Caps and Lab Inspection Authority
- **What happened**: OpenAI CEO Sam Altman published a five-principle proposal on X calling for a dedicated U.S. federal agency with a dual mandate to prevent catastrophic harms while preserving broad public access. Stating that models are now smarter than people in important ways and claiming OpenAI has substantially slowed its own capability pace to focus on safety, Altman outlined five pillars: regulate only the handful of labs building systems capable of catastrophic harm; set common capability limits backed by safety cases and neutral inspections; eventually cap AI intelligence relative to humans; favor a unified federal framework over state-by-state rules; and lead international standards for superintelligence.
- **Audience angle**: English tech and policy timelines immediately lit up over federal preemption versus California/state bills, and whether "only a handful of labs" would truly shield open-weight developers or morph into regulatory capture.
- **Heat & engagement**: Full post [@sama](https://x.com/sama/status/2135841878721589325) (21.3K likes / 2.4K reposts / 3.44M views)
- **Verification**: `verified` (principles directly verified from Altman's post; OpenAI's self-reported slowdown is `author-claim`)

### 2. Antinuous Cancels Its Anthropic Contract and Bundles OpenAI Astra Credits Amid Research Backlash
- **What happened**: Scientific AI platform Antinuous announced it is terminating its Anthropic contract for both internal and external use, dropping Claude models because it refuses to support a company it accuses of seeking to monopolize scientific research. Alongside the exit, Antinuous partnered with OpenAI to give $5,000 in Astra credits to the next 200 Ultra subscribers and $1,000 to the next 200 Max subscribers.
- **Audience angle**: Following days of pushback over Anthropic's scientific patent and usage clauses, the move resonated across English science-AI circles as a concrete commercial defection—and showed OpenAI moving aggressively with compute subsidies to capture switching demand.
- **Heat & engagement**: Announcement [@antinuous_](https://x.com/antinuous_/status/2135465421289726115) (10.8K likes / 946 reposts / 479K views)
- **Verification**: `verified` (published directly by the official account)

### 3. Engineering Agent Triple-Header: OpenAI Agents API Templates, Factory Acquires CompositeAI, Free Devin for ChatGPT Users
- **What happened**: Three builder-facing coding-agent announcements dropped in tandem: (1) OpenAI Developers brought its internal PR-review and flaky-test agents into the Agents API beta as three customizable prebuilt agents for CI diagnosis, code review, and security review; (2) Factory acquired computer-use startup CompositeAI (bringing co-founder Charlie Deane aboard) to extend Factory Droids beyond codebases to full desktop/browser control; and (3) Cognition launched a holiday offer giving ChatGPT users up to a Devin Max plan's worth of GPT-powered usage free for 30 days if redeemed by January 3.
- **Audience angle**: English developer circles read the trio as proof that coding agents are graduating from IDE chat into automated CI pipelines, cross-app desktop execution, and account-level distribution plays.
- **Heat & engagement**: [@cognition](https://x.com/cognition/status/2135827449904861296) (1.75K likes / 229K views), [@OpenAIDevs](https://x.com/OpenAIDevs/status/2135824420178682339) (756 likes / 61.5K views), [@factory](https://x.com/factory/status/2135783016031265175) (279 likes / 28.5K views), [@KicksCharlie](https://x.com/KicksCharlie/status/2135783249930535009) (212 likes / 26.2K views)
- **Verification**: `verified` (all three announced by official accounts)

### 4. Cloudflare Ships TEPD Disaggregation on vLLM (-51.9% p95 TTFT); vLLM Adds 16% Ergo Sparsity Speedup
- **What happened**: Cloudflare's Workers AI team detailed production TEPD (Tokenize, Encode, Prefill, Decode) disaggregation built atop vLLM for DeepSeek-V4.1-Flash-1214, scaling CPU tokenization and multimodal vision encoding independently from prefill/decode pods while using KV-cache-aware routing and skipping redundant image preprocessing on cached hits—cutting p95 TTFT by 51.9% and boosting prompt throughput by 24.2%. Separately, vLLM published a ReLU² activation-sparsity kernel for Amazon Ergo that skips zero-activation weight loads for up to 16% faster decode on Hopper and Blackwell GPUs.
- **Audience angle**: Infra engineers praised TEPD as the logical next step after Prefill-Decode disaggregation as natively multimodal open weights dominate production serverless endpoints.
- **Heat & engagement**: [@vllm_project](https://x.com/vllm_project/status/2135842894741451023) (53 likes), [@michellechen](https://x.com/michellechen/status/2135836649556681213) (68 likes / 6.9K views), [@vllm_project](https://x.com/vllm_project/status/2135535037777088755) (167 likes / 15.7K views); [Cloudflare Blog](https://blog.cloudflare.com/tepd-disaggregation/) & [vLLM Blog](https://vllm.ai/blog/2026-12-22-ergo-activation-sparsity)
- **Verification**: `verified` (official blogs and posts confirmed; benchmark speedups are `author-claim`)

### 5. Anthropic Formalizes Quantum Topology in Lean Alongside Google AI's Lean 4 Quantum Memory Work
- **What happened**: Anthropic published a guest post by mathematician David Jordan detailing a joint toolkit for building, testing, and auditing formal mathematics at scale in Lean, formalizing foundational quantum topology—including the cobordism hypothesis (15,661 lines of Lean just to state) and geometric Langlands. On the same day, Google AI highlighted scientists using Gemini in Antigravity to improve AlphaFold 3 protein mapping and produce a Lean 4-verified proof of 3D self-protecting quantum memory.
- **Audience angle**: Math and AI-for-science builders view large-scale Lean definition libraries and auditing toolkits as the essential guardrail against hallucinated proofs, shifting focus from one-off theorem demos to reusable formal foundations.
- **Heat & engagement**: [@AnthropicAI](https://x.com/AnthropicAI/status/2135847190467641383) (1.57K likes / 132K views), [Anthropic Research](https://www.anthropic.com/research/tools-for-a-golden-library), [@GoogleAI](https://x.com/GoogleAI/status/2135783414573801548) (619 likes / 39.3K views)
- **Verification**: `verified` (official research post and lab announcements confirmed)

## More topics

- **Claude mobile widgets & Mistral Max plan**: Anthropic rolled out customizable iOS/Android widgets styled by Claude Opus 5.6 (supporting Lock Screen, Control Center, and Action button), while Mistral AI launched its Max subscription tier. Source: [@claudeai](https://x.com/claudeai/status/2135828725987987575) (4.85K likes / 334K views), [@MistralAI](https://x.com/MistralAI/status/2135646884492714155) (2.14K likes / 104K views). Verification: `verified`.
- **OpenAI showcases GPT-Ada collaborative 3D worlds**: OpenAI released a video and blog post showing interactive worlds built collaboratively between humans and its Voyager-program model GPT-Ada. Source: [@OpenAI](https://x.com/OpenAI/status/2135793003688288338) (11.7K likes / 1.26M views), [OpenAI Blog](https://openai.com/index/animating-worlds/). Verification: `verified`.
- **Prime Intellect releases full INTELLECT-4 technical report on alphaXiv**: Full PDF now public for open-research and distributed-training builders. Source: [@PrimeIntellect](https://x.com/PrimeIntellect/status/2135767386313920833) (523 likes / 23.1K views), [alphaXiv PDF](https://www.alphaxiv.org/pdf/2612.intellect-4-technical-report). Verification: `verified`.
- **Post-quantum security wave: Perplexity Cryptography Engineer & `anthropics/crypto-notes`**: Perplexity Teammates launched an agent auditing GitHub, Wiz, and Cloudflare against NIST/NSA post-quantum guidance, while security researchers examined Anthropic's public `anthropics/crypto-notes` GitHub repo of Claude-authored cryptography notes. Source: [@perplexity_ai](https://x.com/perplexity_ai/status/2135842641875284434) (75 likes / 16.3K views), [@zachorsomthin](https://x.com/zachorsomthin/status/2135457966015062200) (17 likes / 7.9K views), [GitHub](https://github.com/anthropics/crypto-notes). Verification: `verified`.
- **Epoch AI: vulnerability surge hasn't raised major internet outages**: Citing Cloudflare data, Epoch AI noted 106 major internet outages through December 22, 2026, with no month topping 2022–2024 peaks despite AI-driven vulnerability disclosures. Source: [@EpochAIResearch](https://x.com/EpochAIResearch/status/2135857738601332942) (44 likes / 4.0K views). Verification: `verified`.
