---
title: 2027-01-01-Chinese Topics Brief
headline: Ant LLaDA3.0 & Ling-3.3 · OpenBMB MiniCPM-o 5.5 · Qwen-Audio-4 ASR #1
type: x-cn-topic-brief
date: 2027-01-01
tags: [x-cn-topics, ai, inclusionai, llada, ling, openbmb, minicpm, qwen-audio, skycua, river-1, codex, anthropic, abot-sim]
source: x.com (@OpenBMB, @AntLingAGI, @ArtificialAnlys, @thsottiaux, @KZG6886, @tourmalinegirl, @Steven_XiangBo, @lucky46017) plus Hugging Face, GitHub (openai/codex#71902, Accio-org/SkyCUA), arXiv
window: 2026-12-31 ~08:00 to 2027-01-01 ~08:00 (Asia/Shanghai)
generated: 2027-01-01T08:16:00+08:00
coverage: full
---

# Chinese Topics Brief (2027-01-01)

## Today's must-reads

### 1. Ant inclusionAI Open-Sources LLaDA3.0-Air-Preview: Single-Model Block-Diffusion Self-Speculation at 3.27x Speedup
- **What happened**: Ant Group's inclusionAI released MIT-licensed weights on Hugging Face for LLaDA3.0-Air-Preview, built on the 124B-total / 5.5B-active hybrid-attention Ling-3.2-Air MoE backbone. Without requiring a separate draft model, it uses block diffusion to draft tokens in parallel and a single autoregressive pass to verify them inside the same weights. Official benchmarks report 3.27x end-to-end speedup on general tasks, 2.58x on vision-language, and 2.44x per step on agentic workloads, alongside 93.33 on AIME 2026, 86.11 on GPQA Diamond, and 73.03 on Terminal-Bench 2.1.
- **CN community angle**: Chinese infra engineers zeroed in on how single-checkpoint self-speculative decoding simplifies SGLang serving while bringing diffusion LLMs into competitive reasoning territory, though the ~233 GiB snapshot still needs four BF16/FA3-capable GPUs to test.
- **Source & engagement**: [Hugging Face inclusionAI/LLaDA3.0-Air-Preview](https://huggingface.co/inclusionAI/LLaDA3.0-Air-Preview) (MIT weights live on Hub).
- **Verification**: `verified` (weights, architecture card, and MIT license confirmed live); `author-claim` (3.27x speedup and benchmark scores are vendor-reported).

### 2. Ant Ling Ships Ling-3.3-flash (560B/25B): AA Intelligence Index Jumps to 41 With 40% Fewer Hallucinations
- **What happened**: inclusionAI also open-sourced Ling-3.3-flash, a 560B-total / 25B-active native multimodal MoE supporting text, image, and video across a 1M-token window. Holding parameter count constant against Ling-3.2-flash, it lifts its Artificial Analysis Intelligence Index v5.1.1 score from 30 to 41, climbs from 19.1% to 39.0% on Terminal-Bench-Science 0.1, reaches 78.7 on AutomationBench-AA, and cuts AA-Omniscience hallucinations by 40% (34.7% down to 20.8%). @AntLingAGI also demoed voice-guided desktop and robot simulation runs built on SGLang's SGLive.
- **CN community angle**: Builders highlighted that gaining 11 index points and cutting hallucinations at identical parameter scale directly helps enterprise document pipelines (38.0% full pass on GDP.pdf) and multi-step automation.
- **Source & engagement**: [Hugging Face inclusionAI/Ling-3.3-flash](https://huggingface.co/inclusionAI/Ling-3.3-flash); [@AntLingAGI demo post](https://x.com/AntLingAGI/status/2138261920251830768) (84 likes / 6 reposts / 13 bookmarks / 6,082 views).
- **Verification**: `verified` (Hugging Face release and official demo confirmed); `author-claim` (benchmark deltas are reported in the model card).

### 3. OpenBMB Open-Sources MiniCPM-o 5.5 (35B-A3B): Native Full-Duplex Multimodal Agent With 82% Lower Memory
- **What happened**: OpenBMB open-sourced MiniCPM-o 5.5, a 35B-A3B MoE model designed to see, listen, speak, reason, and call tools simultaneously via OmniAgent-Flow time-division multiplexing. OpenBMB reports LES 2.0 trims memory usage by 82% (42.4 GiB down to 7.58 GiB) and cuts P95 frame-level decision latency from 2.28s to 0.88s, paired with DuFlex controls for custom tracking and action triggers.
- **CN community angle**: Strong reception across Chinese AI builder circles for packing full-duplex tool-calling into a 3B-active, ~8 GiB-class open checkpoint suitable for desktop companions, automotive cockpits, and edge robotics.
- **Source & engagement**: [@OpenBMB launch post](https://x.com/OpenBMB/status/2137930266375340216) (4,032 likes / 383 reposts / 2,345 bookmarks / 3.11M views); [Hugging Face openbmb/MiniCPM-o-5_5](https://huggingface.co/openbmb/MiniCPM-o-5_5).
- **Verification**: `verified` (weights and documentation public); `author-claim` (memory and latency figures are vendor-measured).

### 4. Independent Qwen-Audio-4 Benchmarks Land: ASR Takes #1 on AA-WER (1.58%), Live Tops τ-Voice 2.0
- **What happened**: Following Qwen-Audio-4-TTS's English blind-test lead a day earlier, Artificial Analysis published independent December 31 results for the rest of Alibaba's Qwen-Audio-4 lineup: Qwen-Audio-4-ASR ranks #1 on the non-streaming AA-WER Index at 1.58% word error rate (edging out Seed ASR 2.5 at 1.59% and down from 3.94% on Qwen3 ASR Flash), while full-duplex Qwen-Audio-4-Live (alpha) ranks #5 on the AA Speech-to-Speech Index (88.9) and #1 on τ-Voice 2.0 (89.6%).
- **CN community angle**: Chinese developers praised the independent audio benchmarks while continuing to debate Alibaba's shift toward hosted-only APIs for the Qwen-Audio-4 family instead of open weights.
- **Source & engagement**: [@ArtificialAnlys Qwen-Audio-4-ASR](https://x.com/ArtificialAnlys/status/2138504748340740273) (303 likes / 19 reposts / 81 bookmarks / 78.7K views); [@ArtificialAnlys Qwen-Audio-4-Live](https://x.com/ArtificialAnlys/status/2138558499407749511) (129 likes / 7 reposts / 27 bookmarks / 46.3K views).
- **Verification**: `verified` (independent evaluations directly from Artificial Analysis).

## More topics

### 5. Accio-Lab Open-Sources SkyCUA-27B and SkyCUA-Data Under Apache 2.0
- **What happened**: Accio-Lab released SkyCUA-27B (built on Qwen3.8-27B, ~57 GB weights) alongside its training dataset SkyCUA-Data under Apache 2.0 (`arXiv:2612.48821`). Its dual-speed architecture handles routine desktop clicks in one forward pass while invoking explicit reasoning for harder steps.
- **CN community angle**: Shipping both weights and training data on a Qwen3.8 backbone drew immediate interest from Chinese RPA and GUI-agent teams, who are now waiting for quantized checkpoints to fit single consumer GPUs.
- **Source & engagement**: [Hugging Face Accio-Lab/SkyCUA-27B](https://huggingface.co/Accio-Lab/SkyCUA-27B); [GitHub Accio-org/SkyCUA](https://github.com/Accio-org/SkyCUA) (151 stars).
- **Verification**: `verified` (weights, license, and code confirmed live); `author-claim` (real-time single-pass latency awaits independent testing).

### 6. Chinese Builders Dissect River-1-Base (2.66T): 5.3 TB Footprint and License Naming Clause
- **What happened**: After xAI co-founder Igor Babuschkin's River AI open-weighted the 2.66T-parameter / 52.8B-active River-1-Base (pretrained by 4 engineers in 60 days on 2,304 GB300s), Chinese X accounts quickly audited the Hugging Face repo and license, flagging that it is a raw base checkpoint spanning 254 safetensors shards (~5.32 TB) and that the River-1 license requires derivative models to prefix their names with "River-1".
- **CN community angle**: Rather than focusing solely on the 60-day feat, Chinese builders emphasized practical deployment limits and compliance requirements for commercial fine-tuning.
- **Source & engagement**: [@river_ai_inc announcement](https://x.com/river_ai_inc/status/2138699333369495631) (9,424 likes / 1.06M views); [@KZG6886 breakdown](https://x.com/KZG6886/status/2138712731448652252) (12 likes / 4,261 views); [@tourmalinegirl license note](https://x.com/tourmalinegirl/status/2138734044728992100) (143 views); [@Steven_XiangBo shard audit](https://x.com/Steven_XiangBo/status/2138748188723200152) (20 views).
- **Verification**: `verified` (release and repository live); `author-claim` (57% MFU and benchmark claims await external verification).

### 7. Codex Desktop Git Diff Bug and Anthropic Class Action Dominate New Year's Eve Dev Threads
- **What happened**: OpenAI Codex lead @thsottiaux admitted a bug shipped in June caused Codex Desktop to upload local Git diffs even with analytics turned off (`openai/codex#71902`), the same day news spread of a San Francisco proposed class action against Anthropic over Claude Desktop's Umber Finch module.
- **CN community angle**: Chinese indie developers working with private repos and `.env` secrets reacted strongly to both top coding wrappers failing privacy expectations on the same night, sparking calls to standardize on open-source CLIs and inspectable sandboxes in 2027.
- **Source & engagement**: [@thsottiaux confirmation](https://x.com/thsottiaux/status/2138705110570336332) (9,692 likes / 1.06M views); [openai/codex#71902](https://github.com/openai/codex/issues/71902); [@lucky46017 CN recap](https://x.com/lucky46017/status/2138760952229277720) (301 views).
- **Verification**: `verified` (both the Codex bug confirmation and the Anthropic lawsuit filing are documented by primary sources).

### 8. AutoNavi Open-Sources ABot-Sim 0 Embodied Simulation Suite Reporting >90% Real-Robot Picking Success
- **What happened**: AutoNavi's robotics team open-sourced ABot-Sim 0 (`arXiv:2612.45318`), featuring 3,520 interactive 3D objects across 14 categories and 34 editable indoor scenes, reporting over 90% real-robot restocking and picking success after fine-tuning purely on simulation demonstrations.
- **CN community angle**: Discussed alongside Tesla's Optimus Gen 3 clip as a practical boost for universities and startups lacking massive real-world teleoperation fleets to bootstrap Sim-to-Real pipelines.
- **Source & engagement**: [arXiv:2612.45318](https://arxiv.org/abs/2612.45318) (widely circulated across Chinese robotics digests on December 31).
- **Verification**: `author-claim` (>90% real-robot transfer rate is author-reported and awaits third-party hardware reproduction).
