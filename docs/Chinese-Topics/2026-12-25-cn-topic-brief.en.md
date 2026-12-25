---
title: 2026-12-25-X Chinese AI Topic Brief
headline: Tencent & Ant open-weight drops · Alma MIT release · INTACT-Zero debate
type: x-cn-topic-brief
date: 2026-12-25
tags: [x-cn-topics, ai, tencent, hy4-1-flash, ant-group, agent-venus, alma, yetone, intact-zero, jepa, minimax, bunny, harness, deepseek, kimi, gsc-mcp]
source: x.com (@TencentHunyuan, @TencentAI_News, @yetone, @dotey, @xulijian1994, @c16888, @TiagerBao, @stan_info, @Edison_aware, @VedaAI00, @shawnancy1015, @rustybrick, @Aetherius521, etc.) and Hugging Face
window: ~2026-12-24 08:00 to ~2026-12-25 08:00 (Asia/Shanghai)
generated: 2026-12-25T08:15:00+08:00
coverage: full
---
# X Chinese AI Topic Brief (2026-12-25)

## Today's must-reads

### 1. Tencent Hunyuan Open-Weights Hy4.1 Flash: 220B/12B Active Multimodal MoE, 74.9% OSWorld 2.1, Day-0 vLLM/SGLang
- **What happened**: Tencent Hunyuan open-weighted Hy4.1 Flash (BF16 and INT4) on Hugging Face: 220B total / 12B active parameters, text+image input, and a 1M-token context window. Incorporating the WorkBuddy harness into RL, Tencent reports major gains in slides/docs/spreadsheets, single-prompt frontend generation (SVGs, 2D animations, Code2Img), and computer use (74.9% on OSWorld 2.1, +6.8 points over Hy4 Flash). API access went live at $0.07/M input and $0.281/M output on OpenRouter, OpenCode, Hermes Agent, and Tencent Cloud TokenHub, with day-0 vLLM and SGLang support.
- **Audience angle**: Chinese builders are weighing the strong cost-efficiency of a 12B-active computer-use model with official INT4 weights against Tencent's lower community mindshare compared to Alibaba/DeepSeek/Kimi, as well as the Tencent Hy License terms for large-scale MaaS.
- **Heat & engagement**: Official posts [@TencentHunyuan](https://x.com/TencentHunyuan/status/2135963306020180200) (2.81K likes / 159.5K views), [@TencentAI_News](https://x.com/TencentAI_News/status/2135956130430157126) (1.47K likes / 132K views); CN technical breakdown [@TiagerBao](https://x.com/TiagerBao/status/2136246705876279417); weights [Hugging Face: tencent/Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash)
- **Verification**: `verified` (Hugging Face repo and vLLM/SGLang day-0 support confirmed); OSWorld 2.1 score and architecture commentary are `author-claim`.

### 2. Ant Group inclusionAI Open-Weights Agent-Venus Series (35B/A3B Apache 2.0 + 125B/A6B)
- **What happened**: Ant Group's inclusionAI released two open-weight agent models on Hugging Face: `Agent-Venus-35BA3B` (35B total / 3B active, Apache 2.0, runs on a single GPU in vLLM with 256K context and auto tool choice) and a larger 125B/6B model targeting tools, files, browsers, and desktop apps (claiming #1 on 17 of 20 benchmarks, under a community license with a 4-GPU example). The team also dropped `Uni-Merge-Qwen3.5-0.8B-General-10in1` under Apache 2.0.
- **Audience angle**: Coming right after Z.AI's GLM-5.4 and alongside Tencent's Hy4.1 Flash, Christmas Eve turned into a coordinated Chinese open-weight wave. For indie builders, the single-GPU Apache 2.0 35B/3B model is far more immediately usable than the 4-GPU 125B tier.
- **Heat & engagement**: CN developer reviews [@c16888](https://x.com/c16888/status/2136061232050516362), [@imalankai](https://x.com/imalankai/status/2136056764928004201), [@chenYijl](https://x.com/chenYijl/status/2136223964985008636); repo [Hugging Face: inclusionAI/Agent-Venus-35BA3B](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)
- **Verification**: `verified` (Hugging Face repo for `Agent-Venus-35BA3B` verified live); 125B benchmark claims are `author-claim`.

### 3. yetone Open-Sources Alma Under MIT: Local-First Cross-Platform AI Agent Workbench
- **What happened**: Indie developer `@yetone` (creator of Magpie) open-sourced the entire Alma stack under the MIT license—desktop (Go), iOS (Swift), Android (Kotlin), and server (Go). Community users describe Alma as a local-first workbench combining multi-model management, Claude Code / Codex-style execution, multi-agent Swarm collaboration, and mobile remote control.
- **Audience angle**: Widely celebrated in the Chinese indie-builder community as a standout MIT-licensed reference architecture for cross-device personal AI agents that developers can self-host or fork immediately.
- **Heat & engagement**: Launch post [@yetone](https://x.com/yetone/status/2136138336209432857) (1.77K likes / 157 reposts / 98.6K views); CN shares [@xulijian1994](https://x.com/xulijian1994/status/2136146586988351848) (87 likes / 9.4K views), [@dotey](https://x.com/dotey/status/2136169009112404176) (65 likes / 11.6K views)
- **Verification**: `verified` (author post and community shares confirmed); full cross-platform build experience is not yet independently tested here.

### 4. Zhejiang Univ. RoboParty Lab Releases 18M-Param INTACT-Zero Robot Policy Amid JEPA Replication Debate
- **What happened**: PhD student Junhan Sun from Zhejiang University's RoboParty Lab released INTACT-Zero, an 18M-parameter manipulation policy trained purely in simulation that performs contact-rich real-world tasks (marker insertion, closing AirPods cases, bimanual Rubik's cube manipulation). While early CN posts praised its low edge-hardware cost, independent code replication by `@stan_info` concluded that although the numbers are real, the training recipe is fragile and JEPA's actual role is far narrower than "solved," echoed by CN robotics commentators questioning how much credit belongs to JEPA versus the team's prior RoboRAS work.
- **Audience angle**: Embodied AI demos frequently swing between viral clips and brittle reproductions; having a same-day independent code replication gives Chinese robotics engineers a grounded reality check.
- **Heat & engagement**: CN discussion [@zhang_baoqing](https://x.com/zhang_baoqing/status/2135895464398782795) (30 likes / 75.5K views), [@VedaAI00](https://x.com/VedaAI00/status/2135914450821779819) (26 likes); replication [@stan_info](https://x.com/stan_info/status/2135976592228884958) (49 likes / 9K views); critique [@Edison_aware](https://x.com/Edison_aware/status/2135994766290801082) (12 likes / 4.5K views)
- **Verification**: `author-claim` (demo claims, replication findings, and critiques all come from individual posts pending broader hardware verification).

## More topics

- **MiniMax Bunny Always-On Agent Harness Deep Dive**: `@dotey` recommended a math-heavy engineering post from MiniMax sharing lessons from building its always-on AI work assistant Bunny, suggesting readers study it alongside Anthropic's *Building always-on agents* (227 likes / 47 reposts / 13K views, `verified` post, `author-claim` engineering results, source: [@dotey](https://x.com/dotey/status/2136185308425142331)).
- **Kimi K3.2 Flash vs. DeepSeek V4.1 Flash Eval Cross-Check**: CN community notes showed Kimi K3.2 Flash scoring 45.50 median on logic (below DeepSeek V4.1 Flash 1214's 59.07) while ranking #6 globally on Arena frontend—just as English-side manual patch audits questioned DeepSeek V4.1 Flash's DeepSWE 1.1 headline score (20 likes / 4.2K views, `author-claim`, sources: [@xulijian1994](https://x.com/xulijian1994/status/2136130965374444016), [@abeirami](https://x.com/abeirami/status/2136190397881979235)).
- **Google Search Console Official MCP Spotted, Then Flagged for Takedown**: CN overseas-SEO developer `@shawnancy1015` verified a live 200 MCP handshake on Google's unannounced Search Console MCP endpoint, shortly before `@rustybrick` reported Google's John Mueller implied it is not officially ready and will be taken down soon (`verified` discovery & report, takedown timing `unverified`, sources: [@shawnancy1015](https://x.com/shawnancy1015/status/2136031635518751128), [@rustybrick](https://x.com/rustybrick/status/2136204139575001532)).
- **Microsoft Rewrites Win11 Photos Frontend with AI on WebView2**: CN developers debated Microsoft's disclosure that most of Windows 11's built-in Photos app frontend was rapidly written with AI starting from a hackathon while remaining on WebView2 (`author-claim`, source: [@Aetherius521](https://x.com/Aetherius521/status/2136243252835864875)).
