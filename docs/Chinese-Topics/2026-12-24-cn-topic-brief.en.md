---
title: 2026-12-24-X Chinese AI Topic Brief
headline: GLM-5.4 Loop weights · Model vs Harness debate · Ascend 950DT cluster
type: x-cn-topic-brief
date: 2026-12-24
tags: [x-cn-topics, ai, zhipu, glm-5-4, loop-transformer, harness, dotey, ascend-950dt, antinuous, opendesign, kimi, deepseek]
source: x.com (@Zai_org, @dotey, @btcmos, @Aetherius521, @tech101guide, @Gorden_Sun, @XiaoM17, @idoubaody, @tuturetom, @xulijian1994, etc.) and Hugging Face
window: ~2026-12-23 08:00 to ~2026-12-24 08:00 (Asia/Shanghai)
generated: 2026-12-24T08:15:00+08:00
coverage: full
---
# X Chinese AI Topic Brief (2026-12-24)

## Today's must-reads

### 1. Z.AI Drops GLM-5.4 Open Weights: "78 Stored Layers, 106 Computed" Loop Architecture and $1B MaaS Clause Spark CN Dev Buzz
- **What happened**: Z.AI (Zhipu) open-weighted its flagship GLM-5.4 model (`GlmLoopForConditionalGeneration`, 1M context, 256 routed experts with 8 active per token) on Hugging Face and ModelScope, with Day-0 serving support in vLLM (NVIDIA, AMD, Ascend), SGLang, TokenSpeed, and Transformers. Chinese developers immediately zeroed in on two angles: first, the Loop Transformer architecture stores 78 physical layers while looping its middle 28 shared-weight layers to target Z.AI's claimed 2T–3T-class capability without inflating parameter storage; second, Clause 2 of the custom license grants free commercial use to individuals and SMBs while requiring a Z.AI security review for MaaS providers exceeding $1 billion in trailing 12-month revenue.
- **Audience angle**: Landing right after Kimi K3.2 Flash, GLM-5.4 countered daytime complaints on Chinese X that domestic flagship releases had stalled. Self-hosting teams are focused on real throughput and VRAM math for looped layers, as well as the emerging licensing pattern of free SMB commercial use paired with hyperscaler MaaS gates.
- **Heat & engagement**: Official release [@Zai_org](https://x.com/Zai_org/status/2135764857261838341) (7.96K likes / 255K views); CN technical teardowns [@Aetherius521](https://x.com/Aetherius521/status/2135881134701760574), [@tech101guide](https://x.com/tech101guide/status/2135830062209409265), [@Gorden_Sun](https://x.com/Gorden_Sun/status/2135776831538422254); [Hugging Face: zai-org/GLM-5.4](https://huggingface.co/zai-org/GLM-5.4)
- **Verification**: `verified` (weights, 78-layer config, vLLM support, and $1B MaaS license clause directly verified; 2T–3T parity and internal win rates are `author-claim`)

### 2. @dotey Sparks "Model vs. Harness" Debate and Distills Anthropic's Four Product Rules for Next-Gen Models
- **What happened**: Prominent Chinese AI builder @dotey weighed in on a recurring developer debate—"which matters more, the model or the harness?"—arguing firmly that the model dominates. He contrasted Codex (a widely copied, polished harness that still loses users when its underlying GPT model falls behind) against Antigravity (a rough harness that developers gladly tolerate once Gemini models get strong). In a companion thread, @dotey summarized four product lessons from Anthropic CSO Jared Kaplan and product lead Dianne Penn: build 3–6 months ahead of current capabilities without getting prematurely boxed in by token costs, and spend less time polishing static UIs than reading real user transcripts and model reasoning traces.
- **Audience angle**: With many Chinese indie builders investing heavily in agent shells, CLI wrappers, and workflow orchestration, the post hit a nerve around whether engineering polish can ever compensate for model capability gaps.
- **Heat & engagement**: Model vs. harness post [@dotey](https://x.com/dotey/status/2135676036016669092) (440 likes / 16 reposts / 104K views); Anthropic product notes [@dotey](https://x.com/dotey/status/2135869240821317978) (30 likes / 7 reposts / 5.1K views)
- **Verification**: `author-claim` (practitioner opinion and interview summary)

### 3. Wuxi Launches First Huawei Ascend 950DT Compute Cluster with Pre-Verified DeepSeek and Kimi Support
- **What happened**: Citing Science and Technology Innovation Board Daily (STAR Market Daily), Chinese X accounts reported the launch of Wuxi's first Huawei Ascend 950DT AI compute cluster at Liangxi Science & Technology City. Built on Huawei Atlas 650E servers (8 Ascend 950DT chips per node) for LLM training, enterprise agents, long-context workloads, and code generation, the cluster has already completed adaptation verification for leading domestic models including DeepSeek and Kimi.
- **Audience angle**: Coming alongside Kimi K3.2 Flash's lossless Ascend 950DT adaptation and vLLM's Day-0 Ascend support for GLM-5.4, Chinese industry commentators noted domestic compute infrastructure is shifting from selling bare hardware to turnkey, model-pre-validated deployments that cut integration friction for enterprise tenants.
- **Heat & engagement**: News repost [@XiaoM17](https://x.com/XiaoM17/status/2135718104001097753) (9 likes / 4.7K views); industry take [@idoubaody](https://x.com/idoubaody/status/2135731759199473869) (5 likes)
- **Verification**: `author-claim` (secondary trade-press summary; total cluster chip count and benchmark throughput were not disclosed)

### 4. "Have Chinese Labs Slowed Down?" Viral Debate Collides with Z.AI's Late-Night Release
- **What happened**: A viral Chinese post asking why domestic flagship labs (DeepSeek, Kimi, Qwen, Zhipu) seemed quiet for nearly five months while GPT and Claude shipped repeated flagships drew over 206K views and 422 likes. Hours later, Z.AI dropped GLM-5.4's open weights—turning the thread's broader conversation into a debate over whether Chinese labs are competing via open-weight architectural efficiency and Flash-tier economics rather than matching Western closed-frontier release cadences.
- **Audience angle**: Captures both Chinese builders' high expectations for domestic labs and the visibility gap between open-weight infrastructure releases and closed consumer flagship launches.
- **Heat & engagement**: Original discussion [@btcmos](https://x.com/btcmos/status/2135624505624309775) (422 likes / 8 reposts / 206K views)
- **Verification**: `author-claim` (community sentiment and ecosystem commentary)

## More topics

- **Antinuous cancels Anthropic contract, offers OpenAI Astra credits**: Chinese tech commentators highlighted scientific AI platform Antinuous dropping Claude over monopoly/patent concerns and bundling $5K/$1K Astra credits on Ultra/Max plans, prompting discussion of vendor lock-in and research IP clauses. Source: [@Gorden_Sun](https://x.com/Gorden_Sun/status/2135676895463420294) (8 likes / 3.3K views), [@antinuous_](https://x.com/antinuous_/status/2135465421289726115) (10.8K likes / 479K views). Verification: `verified`.
- **OpenDesign launches web-based creative Super Agent & Game Studio**: Developer @tuturetom promoted OpenDesign's web launch spanning game, video, ad, and design studios, pitching an open-source creative layer that lets any model build 3D games without gated access to Opus 5.6 or GPT-Ada. Source: [@tuturetom](https://x.com/tuturetom/status/2135690716693360668) (24 likes / 20K views), [@tuturetom](https://x.com/tuturetom/status/2135726205823521000) (24 likes). Verification: `author-claim` (star counts and publishing claims unverified independently).
- **OpenAI Christmas gift watch & "GPT-6.4 Astra in 30 days" banter**: Chinese X users recapped OpenAI's past holiday drops (2024 unlimited Sora/o3, 2025 doubled Codex quotas) and circulated Sam Altman's tongue-in-cheek reply to a user demanding GPT-6.4 Astra within 30 days. Source: [@xulijian1994](https://x.com/xulijian1994/status/2135731508967350735) (37 likes / 17.5K views), [@NFT_Chen](https://x.com/NFT_Chen/status/2135857492689293726) (14 likes / 7.3K views). Verification: `unverified` (community speculation and banter, not an official release commitment).
- **Kling 4.5 + GPT-6.3 Astra prompt reverse-engineering & iris-360 Dev**: @Gorden_Sun shared hands-on findings that GPT-6.3 Astra outperforms Gemini at reverse-engineering video prompts for Kling 4.5, alongside a pointer to the open-source FLUX.2[klein]9B fine-tune iris-360 Dev for 360-degree skybox generation. Source: [@Gorden_Sun](https://x.com/Gorden_Sun/status/2135782599566258304) (8 likes), [@Gorden_Sun](https://x.com/Gorden_Sun/status/2135785649055858790) (9 likes). Verification: `author-claim`.
