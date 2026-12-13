---
title: 2026-12-05-X 英文热点简报
headline: Qwen4-35B-A3B 开源 · Juice-1 设计模型 · Anthropic 训练损失曲线
type: x-en-topic-brief
date: 2026-12-05
tags: [x-en-topic-brief, ai, qwen, qwen4, juice-1, magicpath, anthropic, loss-curve, gemini-decisions-api]
source: x.com（@Alibaba_Qwen、@skirano、@AnthropicAI、@GoogleAIStudio、@arena、@testingcatalog 等）
window: 2026-12-04 08:00 至 2026-12-05 08:00（Asia/Shanghai）
generated: 2026-12-13T22:30:00+08:00
coverage: partial
---
# X 英文热点简报（2026-12-05）

英文时间线这一天有三件可直接引用的事：阿里开源 Qwen4-35B-A3B（主帖约 378 万曝光），MagicPath CEO Pietro Schirano 发布自称「首个设计品味模型」的 Juice-1（约 497 万曝光、5.1 万收藏），Anthropic 首席科学家 Jared Kaplan 公开 Anthropic 自己的预训练损失曲线（约 830 万曝光）。Google AI Studio 同日发了 Gemini Decisions API 入门指南。

## 今日必读

1. **Qwen4-35B-A3B 以 Apache 2.0 开源权重。** [@Alibaba_Qwen 主帖](https://x.com/Alibaba_Qwen/status/2128672205282435077)（上海 12 月 4 日 10:06）称：原生多模态 MoE，总参 350 亿、每 token 激活 30 亿，原生 100 万 token 上下文；官方称优于稠密的 Qwen3.8-27B，并以约 1/3 体量对齐 Qwen3.8-Flash-Next；强化长文档分析、企业知识库、边缘部署等 agentic 场景；量化后可在单张 GPU 上运行。随后官方连续致谢 [@vLLM](https://x.com/Alibaba_Qwen/status/2128692155116143073)、Ollama、Hugging Face、Unsloth、SGLang 等 Day-0 支持。热度：主帖约 378 万曝光、24,041 赞、8,316 收藏。核验：发布与规格 **verified**（官方主帖）；能力对比是官方自述。

2. **MagicPath 发布 Juice-1「设计品味模型」。** [@skirano](https://x.com/skirano/status/2128907172826288167)（上海 12 月 5 日 01:39）称 Juice 被训练成「像设计师一样推理和工作」，并称在自家基准上「持续优于 Opus、Fable、Astra 和 Gemini 4」。二手梳理 [@ClewlightAI](https://x.com/ClewlightAI/status/2129238810470875547) 补充：Schirano 称模型约 270 亿参数，以研究预览网页、API 和编码代理插件/技能形式提供，按预付积分计费；基准名为 Slop Off，是公司内部基准，裁判模型未公开供他人复跑，未找到公开权重下载。英文角度：互动极高，但胜出结论来自厂商自评。热度：发布帖约 497 万曝光、41,305 赞、51,350 收藏。核验：发布 **verified**（作者本人发帖）；「优于前沿模型」**author-claim**。

3. **Anthropic 公开自家预训练损失曲线。** [@AnthropicAI](https://x.com/AnthropicAI/status/2128932614069444731)（上海 12 月 5 日 03:21）称，在 OpenAI 的 @merettm 分享其模型预训练损失趋势之后，Anthropic 首席科学家 Jared Kaplan 也公开了 Anthropic 的曲线，并讨论把损失当作衡量前沿进度指标的优点和缺点。热度：约 830 万曝光、20,212 赞、6,936 收藏。核验：帖文 **verified**。

## 更多话题

- **Qwen 转述 Artificial Analysis：「150B 以下最智能」。** [致谢帖](https://x.com/Alibaba_Qwen/status/2128689014370918506) 约 9.2 万曝光、1,598 赞。核验：致谢帖 **verified**；排名说法是 Qwen 转述 AA，本期未打开 AA 原文。
- **Arena：Qwen4-35B-A3B 在开源模型的 Code / Agent Arena 帕累托前沿上。** [@arena](https://x.com/arena/status/2128919828627144938) 称在 Code Arena: WebDev 上比 GPT-5.6 Luna 高 43 分、比 Claude Haiku 4.5 高 233 分，在 Agent Arena Index 上比 GPT-5.6 Luna 高 37 分，且成本更低（约 2,302 曝光）。另一条 [Arena 详情帖](https://x.com/arena/status/2128919833559654436) 称 Qwen Cloud 定价为每百万输入 token $0.06、输出 $0.48。核验：Arena 官方账号 **verified**。
- **DesignArena 上架演示。** [@Intelligence_ai](https://x.com/Intelligence_ai/status/2128771120832922106)（约 2.35 万曝光、283 赞）称给 Qwen4-35B-A3B 与 Qwen3.6-35B-A3B 同一提示做一个阿马尔菲海岸滑板车游戏，新模型不到 2 分钟做出可玩版本，并称本次成本低 1.4 倍、速度快 1.1 倍。核验：**author-claim**（平台方演示）。
- **Design Creativity Bench。** [@Kombaico](https://x.com/Kombaico/status/2128851826481180677) 称 Qwen4-35B-A3B 在该榜领跑所有开源权重模型，比 Kimi K3.1 Pro 便宜 97%、快 3.3 倍（约 607 曝光）。核验：**author-claim**。
- **Gemini Decisions API 入门指南。** [@GoogleAIStudio](https://x.com/GoogleAIStudio/status/2128941754313269431)（约 64.3 万曝光、3,477 赞、3,094 收藏）称可做校准的是/否、选择和评分量表打分（每次最多 1,000 个），计算 50–100 毫秒，输入 $0.10/百万 token、输出免费，支持文本、图像、音频、视频和 PDF。核验：**verified**。
- **日报汇总：OpenAI 年化收入停滞。** [@testingcatalog 12 月 4 日日报](https://x.com/testingcatalog/status/2128774525080719472)（约 3.56 万曝光、119 赞）引 WSJ 称 OpenAI 年化收入 11 月停在约 500 亿美元，比内部 Q4 目标低约 20%；还列了 MiniMax M4（2.74 万亿参数 MoE、660 亿激活、权重稍后放出）等。核验：日报转述 **author-claim**。
