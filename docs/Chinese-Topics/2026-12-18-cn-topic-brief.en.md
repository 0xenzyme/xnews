---
title: 2026-12-18-X Chinese Topic Brief
headline: Hunyuan Hy Image 3.5 · Zhang Tao on Manus · H200 China shipments
type: x-cn-topic-brief
date: 2026-12-18
tags: [x-cn, topic-brief, hunyuan, tencent, manus, minimax, opentv, h200, nvidia, gpt-6-3-astra, google, sergey-brin, codex, anthropic]
source: x.com (@TencentHunyuan, @dotey, @tuturetom, @fxtrader, @RJDAIGOGO, @AlchainHust, @Gorden_Sun, @Without0thought, @sao_hui_, @LinheZ19192 and others)
window: ~2026-12-17 08:00 to ~2026-12-18 08:00 (Asia/Shanghai)
generated: 2026-12-18T08:15:00+08:00
coverage: full
---
# X Chinese Topic Brief (2026-12-18)

Over the past 24 hours, the Chinese AI timeline focused on multimodal model releases, AI product playbooks, low-VRAM local video deployment, and US–China compute policy. Tencent Hunyuan released Hy Image 3.5 with native transparent PNGs and visual-pointing edits; a full transcript of Zhang Tao's Peking University talk on building Manus circulated widely among product builders; OpenTV drew attention by claiming unquantized local MiniMax H3 inference on 6 GB VRAM; and congressional testimony citing ~127,000 H200 chips sold to China alongside scrutiny of remote US data-center rentals drove policy discussion.

## Today's must-reads

1. **Tencent Hunyuan releases Hy Image 3.5 with native alpha PNGs and agent asset-splitting workflows**
   Tencent Hunyuan launched Hy Image 3.5 featuring native transparent PNG generation with alpha channels, cohesive series generation, visual pointing for targeted edits, and 10+ language support at $0.032 per 2K image across Workbuddy, Miora, OnSolo, LAP, and Tencent Cloud TokenHub API. A companion demo showed an agent splitting a single illustration into scene, character, and lighting assets to build an interactive relightable web page.
   - **Audience angle**: Practical drop-in upgrade for e-commerce creative, game art, and cross-border content pipelines.
   - **Heat & source**: [@TencentHunyuan launch](https://x.com/TencentHunyuan/status/2133395826034794800) (♥530, ↻47, 💬40, 👁27.6K); [@TencentHunyuan workflow demo](https://x.com/TencentHunyuan/status/2133550234609561866) (♥94, ↻6, 👁6.1K).
   - **Verification**: `verified` (official Tencent Hunyuan posts).

2. **Zhang Tao's two-hour Peking University talk dissecting Manus and AI product innovation**
   @dotey published a full transcript of Zhang Tao's Peking University lecture on the making of Manus, four product principles, and startup lessons for the AI era, urging builders to read the full text or watch the two-hour video rather than relying on short summaries.
   - **Audience angle**: High-signal reference for founders and PMs building production agent products.
   - **Heat & source**: [@dotey post](https://x.com/dotey/status/2133664125670875445) (♥132, ↻26, 💬16, 👁9,506; [transcript](https://openartifacts.net/a/4xogouj0nrwkjvf971bq)).
   - **Verification**: `verified` (public lecture transcript; lessons reflect the speaker's perspective).

3. **OpenTV update claims unquantized local MiniMax H3 video generation on 6 GB VRAM**
   Chinese builder feeds circulated an OpenTV low-VRAM engine update claiming users can run unquantized MiniMax H3 locally on 4 GB RAM + 6 GB VRAM across NVIDIA, AMD, Intel, and Mac hardware without installing Python or CUDA, pitched at zero-cost short-drama and e-commerce video production.
   - **Audience angle**: Strong interest from indie video creators, though real-world throughput, quality, and peak memory usage still need independent checks.
   - **Heat & source**: [@tuturetom post](https://x.com/tuturetom/status/2133584758127124632) (♥185, ↻28, 💬6, 👁14.5K).
   - **Verification**: `author-claim` (creator-reported hardware requirements without independent benchmarks).

4. **US Commerce Secretary cites ~127,000 H200s sold to China as remote cloud-compute access draws scrutiny**
   Chinese finance and tech accounts highlighted US Commerce Secretary Howard Lutnick's congressional testimony stating roughly 127,000 H200 chips were sold to China under export licenses, alongside Senator Warren's questioning on overseas data centers selling compute access to Chinese clients and relayed Reuters reports on US House lawmakers seeking to close remote-access loopholes.
   - **Audience angle**: Directly shapes training compute supply and cross-border cloud compliance for Chinese AI labs.
   - **Heat & source**: [@RJDAIGOGO hearing clip](https://x.com/RJDAIGOGO/status/2133580562854265012) (♥81, ↻10, 👁46.3K); [@fxtrader brief](https://x.com/fxtrader/status/2133589262960619909) (♥45, ↻2, 👁17.8K); [@Without0thought Reuters relay](https://x.com/Without0thought/status/2133460391107694976) (♥6, 👁254).
   - **Verification**: `unverified` (Chinese-language relays on X; primary congressional transcript and Reuters article were not opened directly).

## More topics

- **FT investigation on Sergey Brin steering Google AI chip allocation**: @dotey summarized the Dec 17 Financial Times report detailing how Brin's informal control over GPU allocation preceded departures including Noam Shazeer (to OpenAI) and John Jumper (to Anthropic), while @Gorden_Sun argued the reallocation secured Gemini 4's launch. Angle: big-tech compute governance; heat: [@dotey](https://x.com/dotey/status/2133698032470286766) (♥35, 👁10.9K), [@Gorden_Sun](https://x.com/Gorden_Sun/status/2133604073001881792) (♥11, 👁2,144); verification: `unverified` (secondary summary of FT article not read in full).
- **GPT-6.3 Astra hands-on demos and security warnings**: @dotey shared a key-duplication demo going from a photo to Blender modeling and 3D printing (♥46, 👁8,241, [post](https://x.com/dotey/status/2133631736068108639)), while @AlchainHust posted handwriting-restoration tests comparing Astra favorably against Opus 5.5 (♥11, [post](https://x.com/AlchainHust/status/2133397293982425212)). Angle: practical multimodal capability and physical-security implications; verification: `author-claim`.
- **Anthropic life-sciences podcast on wet-lab bottlenecks**: @dotey recapped the *Inside Anthropic* episode with Eric Kauderer-Abrams, Matt Durrant, and Nick Perry alongside Anthropic's $100M Claude Conjectures grants, highlighting how lab validation is now the main constraint. Heat: [@dotey](https://x.com/dotey/status/2133701472441237612) (♥19, 👁3,985); verification: `verified`.
- **Official OpenAI Codex plugin repo `openai/plugins` & domestic AI ARR/compute estimates**: Chinese developers began sharing guides to OpenAI's official Codex plugin examples for Figma and Notion ([@LinheZ19192](https://x.com/LinheZ19192/status/2133715792562884729)), while commentary posts circulated informal ARR tiers and GPU fleet estimates across Chinese labs ([@sao_hui_](https://x.com/sao_hui_/status/2133351479419322597) ♥8, 👁2,603; [@Asehunyoyo](https://x.com/Asehunyoyo/status/2133585514649301382) ♥4, 👁1,268). Angle: tooling adoption and competitive landscape; verification: `unverified` (ARR and GPU counts are unofficial community estimates).
