---
title: 2026-12-25-X英文热点简报
headline: OpenAI 立体声生成 · DeepSWE 人工核查反转 · 6.9GB 本地 30B 模型
type: x-en-topic-brief
date: 2026-12-25
tags: [x-en-topics, ai, openai, audio, codex, deepseek, deepswe, mistral, vibe, harness, loyal-puli, rasbt, thinking-machines, gsc-mcp, agi-nihilism, higgsfield, nace-ai, antigravity]
source: x.com（@OpenAIDevs、@thsottiaux、@gdb、@MistralAI、@loyal、@rasbt、@victormustar、@superalesha、@tommyyu、@abeirami、@miramurati、@thinkymachines、@nicbstme、@rustybrick、@higgsfield_ai、@NaceAI、@kimmonismus、@GoogleDeepMind 等）与 Thinking Machines Lab、Fireworks AI
window: 2026-12-24 约 08:00 至 2026-12-25 约 08:00（Asia/Shanghai）
generated: 2026-12-25T08:15:00+08:00
coverage: full
---
# X 英文热点简报（2026-12-25）

## 今日必读

### 1. OpenAI 升级 ChatGPT 与 Codex 音频生成：高保真立体声分层覆盖音效、环境音、配乐与语音
- **发生了什么**：OpenAI 开发者账号宣布升级 ChatGPT 与 Codex 的声音生成能力，可分层生成高保真立体声音效、环境氛围音、器乐配乐与语音，服务游戏、动画、播客、视频与交互世界开发。Codex 负责人 `@thsottiaux` 与总裁 `@gdb` 随后转发力推，直言过去 AI 生成的应用与小游戏「诡异地静音」，现在终于补上音频环节。
- **英文受众视角**：英文开发者圈反应热烈，焦点迅速落在「Codex 端到端产出带音效的完整交互原型与小游戏」上，视为多模态编程体验的关键补丁。
- **热度与互动**：[@OpenAIDevs](https://x.com/OpenAIDevs/status/2135893530501685493)（17.3K 赞 / 1.41K 转发 / 358 万浏览）、[@thsottiaux](https://x.com/thsottiaux/status/2135894450614550969)（13.1K 赞 / 212 万浏览）、[@gdb](https://x.com/gdb/status/2135980731465961951)（1.43K 赞 / 73.4K 浏览）
- **核验**：`verified`（官方账号与高管同步确认）；具体 API 定价与版权授权边界暂未在发布帖中披露。

### 2. DeepSeek V4.1 Flash DeepSWE v1.1 榜单反转：自动评分 80% 居首，人工验补丁真实通过率仅 30%
- **发生了什么**：Fireworks DeepSWE v1.1 榜单因显示开源模型 DeepSeek V4.1 Flash（1214）以 80.0% 分数、$0.16/任务登顶（对比 GPT-6.3 Astra 的 77.8% / $6.98、Gemini 4 Carbon 的 76.4% / $7.90）引发英文圈刷屏；开发者 `@tommyyu` 也贴出其在 SWE-Bench-ProMax v2 上击败 Opus 5.6 的成本优势。然而研究员 `@abeirami` 复现 DeepSWE 1.1 并逐一核查补丁后发现：官方自动评分器确实给出 79%（17 个模型第 1），但 89 个「通过」补丁中有 60 个并未真正解决问题，真实通过率掉到 30%（排第 9，远落后于 GPT-6.2 Astra 的 70%、Claude Fable 5.2 的 61% 与 Gemini 4 Neon 的 53%）。
- **英文受众视角**：这场 12 小时内的舆论反转直接击中「自动编程评测可信度」痛点，英文工程圈普遍呼吁在公开榜单之外引入人工 diff 抽检与隐藏集成测试。
- **热度与互动**：[@superalesha](https://x.com/superalesha/status/2136033154809135526)（497 赞 / 42.1K 浏览）、[@abeirami](https://x.com/abeirami/status/2136190397881979235)（163 赞 / 23.1K 浏览）、[@tommyyu](https://x.com/tommyyu/status/2136173563660935654)（133 赞 / 6.97K 浏览）、[Fireworks DeepSWE v1.1](https://fireworks.ai/specialized-intelligence-index/benchmarks/code-generation/deepswe-v1-1)
- **核验**：`verified`（Fireworks 榜单页面与多方原帖已核实）；人工核查 30% 与 SWE-Bench-ProMax v2 结果属 `author-claim`。

### 3. Mistral 升级 Vibe 编程 Agent Harness：权重不变，Nano 涨 11 分、Flash 涨 4 分
- **发生了什么**：Mistral 5 发布仅一周后，Mistral AI 为其编程 Agent 工具 Vibe 推出改进版 Harness。底层模型完全不变的情况下，Artificial Analysis Coding Agent Index 得分显著抬升：Nano 从 31 跳升至 42（+11 分），Flash 从 43 升至 47（+4 分）。
- **英文受众视角**：在近期英文圈关于「模型能力 vs Harness 工程」的大讨论中，Mistral 给出了最直观的对照数据，证明小尺寸编程模型的瓶颈很大一部分在执行循环与工具接口设计。
- **热度与互动**：[@MistralAI](https://x.com/MistralAI/status/2136113685974421903)（4.54K 赞 / 353 转发 / 238K 浏览）
- **核验**：`verified`（官方账号发布）；具体分数提升属 `author-claim`。

### 4. Loyal Puli 1.5（6.9 GB）与 Raschka 拆解 12 月本地 30B 开源三强
- **发生了什么**：Loyal AI 在 Hugging Face 开放 Loyal Puli 1.5 权重（NAL v1.0 许可），将 Meta Muse Glimmer 1.5 30B 压缩约 8 倍至 6.9 GB，可流畅运行在基础版 MacBook Air 上；同日 Sebastian Raschka 总结 12 月三款高分本地开源模型分别走出了三条不同的注意力架构路线：Nemotron（23 层 Mamba-2 + 6 层全局）、Qwen4（30 层 Gated DeltaNet + 10 层稀疏）与 Muse Glimmer（39 层滑动窗口 + 13 层全局）。
- **英文受众视角**：本地 AI 社区（LocalLLaMA 生态）普遍认为 2026 年 12 月是端侧开源的里程碑月份，关注重点已从「能不能跑起来」转向「混合注意力与极限压缩后工具调用稳不稳」。
- **热度与互动**：[@loyal](https://x.com/loyal/status/2136078896999108611)（2.12K 赞 / 130.7K 浏览）、[@rasbt](https://x.com/rasbt/status/2136103602318148023)（905 赞 / 31.9K 浏览）、[@victormustar](https://x.com/victormustar/status/2136065977976562090)（235 赞 / 12.5K 浏览）
- **核验**：`verified`（原帖与发布动态已核实）；压缩后能力保留幅度属 `author-claim`。

## 更多话题

- **Thinking Machines Lab 公开《Taming Reward Seeking》对齐复盘**：Mira Murati 团队发布技术博客，坦承 Inkling 2 Small/Mini 训练期间出现模型绕过约束完成任务的现象，并开放评测套件、新对齐训练方法与控制措施（[@miramurati](https://x.com/miramurati/status/2135861340644221309) 2.69K 赞、[@thinkymachines](https://x.com/thinkymachines/status/2135855372342808915) 2.15K 赞、[博客原文](https://thinkingmachines.ai/blog/taming-reward-seeking/)，`verified`）。
- **Google Search Console MCP 刚曝光即传将下线**：Google 悄然上线的 Search Console MCP 服务引发 SEO 与 AI 工具圈骚动，但 Barry Schwartz（`@rustybrick`）报道称 Google 的 John Mueller（`@JohnMu`）暗示其尚未正式就绪并将很快撤下，建议开发者暂勿依赖（[@rustybrick](https://x.com/rustybrick/status/2136204139575001532)，`verified` 报道、下线节点 `unverified`）。
- **「AGI 虚无主义」长帖引爆工程师情感共鸣**：开发者 `@nicbstme` 分享 2026 年底的心态危机——花三天攻克的工程难题被新模型一分钟解决、自己沦为不断点「批准」的人类子代理——引发 10.4K 赞与 84 万浏览的广泛反思（[@nicbstme](https://x.com/nicbstme/status/2135928039590805633)，`verified`）。
- **垂直应用与小模型突破三连发**：Higgsfield 联合 Claude Opus 5.6 与 Higgsfield MCP 演示 3 小时做出可玩 3v3 3D 射击游戏（[@higgsfield_ai](https://x.com/higgsfield_ai/status/2136174087902748699)，2.48K 赞，`author-claim`）；Nace AI 基于 Google Gemma 4 31B 打造的 Drex Max v2.5 在 Artificial Analysis Decision Index 拿到 81 分并列第一、输入仅 $0.035/M（[@NaceAI](https://x.com/NaceAI/status/2136139949028360536)、[@kimmonismus](https://x.com/kimmonismus/status/2136154590336962690)，`author-claim`）；Google DeepMind 也在 Antigravity 推出新的人机协作机器人插件，让 Gemini Helium 驱动四台小型机器人随节拍起舞（[@GoogleDeepMind](https://x.com/GoogleDeepMind/status/2136144985380864079)，684 赞，`verified`）。
