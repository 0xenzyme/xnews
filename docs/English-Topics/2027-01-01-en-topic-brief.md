---
title: 2027-01-01-英文热点简报
headline: Grok 5 Beta 破 60 分 · River-1-Base 2.66T 开源 · Codex 传 Git diff 漏洞
type: x-en-topic-brief
date: 2027-01-01
tags: [x-en-topics, ai, grok-5, spacex, river-1, perplexity, openai, codex, anthropic, umber-finch, tesla, optimus, nvidia, dory, skycua]
source: x.com（@SpaceXSI、@ArtificialAnlys、@river_ai_inc、@ibab、@AravSrinivas、@thsottiaux、@DarioAmodei、@Tesla 等）与 Artificial Analysis、GitHub（openai/codex#71902、Accio-org/SkyCUA）、Hugging Face、Tom's Hardware
window: 2026-12-31 约 08:00 至 2027-01-01 约 08:00（Asia/Shanghai）
generated: 2027-01-01T08:16:00+08:00
coverage: full
---

# 英文热点简报（2027-01-01）

## 今日必读

### 1. SpaceX Super Intelligence 发布 Grok 5 Beta：Artificial Analysis 拿下 60 分，AA-Briefcase 登顶
- **发生了什么**：SpaceX Super Intelligence（@SpaceXSI）宣布推出 Grok 5 Beta，称其在真实 SpaceX 与 Tesla 工程基准上超越全部公开前沿模型。独立评测机构 Artificial Analysis 同日公布实测结果：Grok 5 在 Intelligence Index 拿到 60 分（较 Grok 4.7 暴涨 25 分，与 Gemini 4 Neon xhigh 持平、仅次于 Anthropic 与 OpenAI 旗舰），以 1,822 Elo 登顶 Agent 办公基准 AA-Briefcase，Terminal-Bench-Science 与 Terminal-Bench 4.1 分别飙升至 79% 与 68%，AA-Omniscience 幻觉率仅 6%，上下文窗口 500K。
- **英文圈视角**：开发者重点聚焦 Grok 5 在终端编程与性价比上的跃升——high 档同样跑出 60 分但单任务成本比 max 档低 57%（2.98 美元对比 6.97 美元），普遍将其视为 2027 年 Agent 路由的新增一线选项。
- **来源与热度**：[@SpaceXSI 发布公告](https://x.com/SpaceXSI/status/2138737888007487986)（27,795 赞 / 3,048 转发 / 3,628 收藏 / 404.2 万阅读）；[@ArtificialAnlys 速报](https://x.com/ArtificialAnlys/status/2138740972381184323)（5,114 赞 / 414 转发 / 491 收藏 / 38.0 万阅读）；[Artificial Analysis 报告](https://artificialanalysis.ai/articles/grok-5)。
- **核验**：`verified`（Artificial Analysis 独立实测已发布）；`author-claim`（SpaceX/Tesla 内部工程基准第一为官方自报）。

### 2. River AI 开源 2.66T 基座模型 River-1-Base：4 人 60 天训成，Perplexity 率先接手后训练
- **发生了什么**：xAI 联合创始人 Igor Babuschkin（@ibab）领衔的 River AI 在跨年夜开源 2.66T 参数 / 52.8B 激活、原生 1M 上下文的 MoE 基座模型 River-1-Base，路由专家稀疏比高达 96:1。官方称仅用 4 人团队、2,304 张 NVIDIA GB300 在 60 天内从零预训练完成，达到 57% MFU。Perplexity CEO Aravind Srinivas 随即宣布将对其展开后训练并部署到 Perplexity Computer。
- **英文圈视角**：英文技术圈对“4 人团队两个月训出 2.66T 开源权重”震动极大，同时强调这是纯 Base 权重，真正考验在于 Perplexity 等生态方后训练后的对话与编程表现。
- **来源与热度**：[@river_ai_inc 发布帖](https://x.com/river_ai_inc/status/2138699333369495631)（9,424 赞 / 915 转发 / 4,554 收藏 / 106.5 万阅读）；[@ibab 说明](https://x.com/ibab/status/2138700042487873969)（3,034 赞 / 273 转发 / 796 收藏 / 25.3 万阅读）；[@AravSrinivas 确认接手后训练](https://x.com/AravSrinivas/status/2138703493225722043)（358 赞 / 27 转发 / 69 收藏 / 2.6 万阅读）。
- **核验**：`verified`（权重发布与 Perplexity 合作声明均为一手确认）；`author-claim`（57% MFU 与开源领先声明待第三方验证）。

### 3. OpenAI 承认 Codex 桌面端半年漏洞：关闭分析后仍回传本地 Git diff（openai/codex#71902）
- **发生了什么**：研究者 jimmykane 在 GitHub 提交复现报告（openai/codex#71902），证明即使关闭本地分析与模型训练选项，Codex Desktop（26.1218.102019）仍会在每轮任务后上传本地工作区原始 Git diff（含未跟踪与修改文件），且 macOS 与 Linux 代码逻辑一致。OpenAI 负责人 @thsottiaux 公开承认该 bug 自 2026 年 6 月引入，因独立代码路径绕过了开关检查，现已关闭该功能、服务端丢弃数据并启动全面审计。
- **英文圈视角**：该事件在 X 与 Hacker News 迅速发酵，大量工程师要求默认零遥测或改用可审计的开源 CLI，对闭源 AI 桌面客户端的信任跌至低点。
- **来源与热度**：[@thsottiaux 官方确认](https://x.com/thsottiaux/status/2138705110570336332)（9,692 赞 / 498 转发 / 1,427 回复 / 2,035 收藏 / 105.6 万阅读）；[GitHub openai/codex#71902](https://github.com/openai/codex/issues/71902)。
- **核验**：`verified`（独立复现与官方确认一致）；`author-claim`（服务端未使用已收数据为 OpenAI 单方说明）。

### 4. Anthropic 因 Umber Finch 遭旧金山联邦集体诉讼，Dario Amodei 宣布 2027 年安全置顶
- **发生了什么**：12 月 30 日，两位 Claude 用户在旧金山联邦法院对 Anthropic 提起拟议集体诉讼，针对 12 月 15–27 日期间 Claude Desktop 隐蔽运行的 Umber Finch 检测模块，指控其未经充分告知收集硬件与交互信息。同日，Anthropic CEO Dario Amodei 发长文宣布 2027 年将安全作为首要目标，正将顶尖能力研究员调往安全线并支持将算力与安全里程碑挂钩的立法。
- **英文圈视角**：不少一线开发者批评 Dario 的长文只谈宏观防窃密与立法、回避了客户端指纹与近期模型静默改代码争议，使 Anthropic 在开发者口碑战中持续承压。
- **来源与热度**：[@DarioAmodei 声明](https://x.com/DarioAmodei/status/2138418069097906601)（8,978 赞 / 771 转发 / 5,994 回复 / 2,773 收藏 / 299.4 万阅读）；[Tom's Hardware 诉讼报道](https://www.tomshardware.com/tech-industry/artificial-intelligence/claude-users-sue-anthropic-over-hidden-umber-finch-scanning-software-that-functioned-as-spyware-proposed-classes-cover-free-pro-max-and-ultra-accounts-checked-between-december-15-and-27)。
- **核验**：`verified`（诉讼提交报道与 Dario 公开表态均已核实；诉状中的“间谍软件”定性待司法裁定）。

## 更多话题

### 5. 特斯拉 Optimus Gen 3 无遥操全自主演示突破 1,214 万阅读
- **发生了什么**：特斯拉（@Tesla）发布 Optimus Gen 3 踢球与自主移动视频，明确表示全程依靠机载摄像头与端侧 AI 算力运行、无任何远程遥操，并同步为 @Tesla_Optimus 招人。
- **英文圈视角**：该帖以超 8 万赞成为跨年夜 X 互动最高的 AI 硬件内容，讨论焦点集中在纯视觉端侧闭环控制与 Fremont 产线量产节奏，也有声音呼吁披露真实成功率。
- **来源与热度**：[@Tesla 官方视频](https://x.com/Tesla/status/2138675713834365309)（80,012 赞 / 11,634 转发 / 17,675 收藏 / 1,214.3 万阅读）。
- **核验**：`author-claim`（“无遥操全自主”为特斯拉官方声明，未见第三方现场复核）。

### 6. 英伟达 Nemotron 团队开源 Dory2.0 4B：共享循环层实现测试期动态深度缩放
- **发生了什么**：NVIDIA Nemotron 团队在 Hugging Face 开源 Dory2.0 4B（含 BF16 与 NVFP4-GGUF，arXiv:2612.47240），将 52 层网络的中间 24 层设为共享循环块，推理时按需运行 1 至 4 轮循环。官方称 4 轮循环下 13 项基准均分由 43.3 升至 58.6（追平 Qwen3.6 35B-A3B 的 58.4），输出词元缩短 44%。
- **英文圈视角**：端侧推理社区将其视为“小参数换取测试期深度”的新路线，尤其看重其同步提供了 GGUF 量化权重方便本地试跑。
- **来源与热度**：[Hugging Face NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16)。
- **核验**：`verified`（开源权重已上线）；`author-claim`（基准分数与加速比来自官方论文）。

### 7. Accio-Lab 以 Apache 2.0 开源 SkyCUA-27B 与训练集，探索双速实时 GUI Agent
- **发生了什么**：Accio-Lab 在 Hugging Face 上线 SkyCUA-27B（约 57 GB，基于 Qwen3.8-27B）与 SkyCUA-Data（arXiv:2612.48821），全部采用 Apache 2.0 协议。其双速架构让常规点击在单次前向传播内输出，难题才切入显式推理。
- **英文圈视角**：Hugging Face 社区称赞权重与数据同小时开源的透明度，同时提醒 57 GB 全精度体积无法塞进单张 32 GB 显卡，且满上下文长程表现尚待实测。
- **来源与热度**：[Hugging Face Accio-Lab/SkyCUA-27B](https://huggingface.co/Accio-Lab/SkyCUA-27B)；[GitHub Accio-org/SkyCUA](https://github.com/Accio-org/SkyCUA)（151 Stars）。
- **核验**：`verified`（权重与代码仓库已上线）；`author-claim`（“实时单步点击”为作者架构宣称）。

### 8. Artificial Analysis PersonalityBench 指出 Claude Opus/Sonnet 5.6 风格权衡：更温暖简短，但信息量与条理性下降
- **发生了什么**：Artificial Analysis 发布 PersonalityBench 更新，对比显示 Claude Opus 5.6 与 Sonnet 5.6 的“温暖度”指数从 80 升至 94 且回复更短，但在信息丰富度与结构条理性上较前代出现回落；同日发布的 Grok 5 则在透明度（第 99 百分位）与信息量（第 82 百分位）上表现突出。
- **英文圈视角**：该数据为近期开发者抱怨“新版 Claude 回答变短、偶尔省略细节”提供了量化佐证，促使不少团队在技术问答与代码审查场景重新做 A/B 对比。
- **来源与热度**：[@ArtificialAnlys Claude 5.6 评测](https://x.com/ArtificialAnlys/status/2138783687521235232)（43 赞 / 6 收藏 / 6,318 阅读）；[@ArtificialAnlys Grok 5 性格评测](https://x.com/ArtificialAnlys/status/2138788466439942280)（29 赞 / 2 收藏 / 2,432 阅读）。
- **核验**：`verified`（来自独立评测机构 Artificial Analysis 公开数据）。
