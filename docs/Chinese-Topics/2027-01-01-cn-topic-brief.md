---
title: 2027-01-01-中文热点简报
headline: 蚂蚁双开源 LLaDA3.0 与 Ling-3.3 · MiniCPM-o 5.5 全双工 · 千问语音 ASR 夺魁
type: x-cn-topic-brief
date: 2027-01-01
tags: [x-cn-topics, ai, inclusionai, llada, ling, openbmb, minicpm, qwen-audio, skycua, river-1, codex, anthropic, abot-sim]
source: x.com（@OpenBMB、@AntLingAGI、@ArtificialAnlys、@thsottiaux、@KZG6886、@tourmalinegirl、@Steven_XiangBo、@lucky46017 等）与 Hugging Face、GitHub（openai/codex#71902、Accio-org/SkyCUA）、arXiv
window: 2026-12-31 约 08:00 至 2027-01-01 约 08:00（Asia/Shanghai）
generated: 2027-01-01T08:16:00+08:00
coverage: full
---

# 中文热点简报（2027-01-01）

## 今日必读

### 1. 蚂蚁 inclusionAI 开源 LLaDA3.0-Air-Preview：单模型块扩散自投机，通用任务提速 3.27 倍
- **发生了什么**：蚂蚁集团旗下 inclusionAI 在 Hugging Face 以 MIT 协议开源多模态大模型 LLaDA3.0-Air-Preview（基于 124B 总参 / 5.5B 激活的 Ling-3.2-Air 混合注意力底座）。该模型不依赖外部草稿小模型，在同一套权重内联合训练块扩散并行起草与单次因果自回归验证，实现自投机解码。官方披露其在通用任务实现 3.27 倍端到端加速、视觉语言提速 2.58 倍、Agent 单步提速 2.44 倍，并在 AIME 2026 拿到 93.33 分、GPQA Diamond 86.11 分、Terminal-Bench 2.1 73.03 分。
- **中文圈视角**：推理工程师重点关注“单权重自投机”对多卡 SGLang 部署复杂度的削减，以及扩散语言模型首次在百亿级高难推理榜上达到工程可用水准；不过完整快照约 233 GiB 且试跑需 4 张支持 BF16 与 FlashAttention-3 的 GPU。
- **来源与热度**：[Hugging Face LLaDA3.0-Air-Preview 模型卡](https://huggingface.co/inclusionAI/LLaDA3.0-Air-Preview)（官方 MIT 权重已上线，社区开始关注 SGLang 适配与 4 卡复现）。
- **核验**：`verified`（模型权重、架构说明与 MIT 协议已在 Hugging Face 公开）；`author-claim`（3.27 倍加速与基准成绩来自官方报告）。

### 2. 蚂蚁百灵发布 Ling-3.3-flash（560B/25B）：AA 智商指数升至 41、幻觉率大降 40%
- **发生了什么**：inclusionAI 同步发布并开源 560B 总参 / 25B 激活的原生多模态 MoE 模型 Ling-3.3-flash，支持文本、图像、视频输入与 1M 上下文。在保持与 Ling-3.2-flash 相同参数规模的前提下，其 Artificial Analysis Intelligence Index v5.1.1 得分从 30 跃升至 41，Terminal-Bench-Science 0.1 从 19.1% 升至 39.0%，AutomationBench-AA 升至 78.7，AA-Omniscience 幻觉率从 34.7% 压降至 20.8%（降幅 40%）。官方 @AntLingAGI 还联合 @SGL_project 展示了基于 SGLive 的桌面语音控制与机器人仿真案例。
- **中文圈视角**：相比单纯卷参数量，这次同规模提分 11 分且把幻觉率砍掉四成，更贴合企业文档解析（GDP.pdf 全达标率 38.0%）与多步工作流自动化需求。
- **来源与热度**：[Hugging Face Ling-3.3-flash 模型卡](https://huggingface.co/inclusionAI/Ling-3.3-flash)；[@AntLingAGI 演示推文](https://x.com/AntLingAGI/status/2138261920251830768)（84 赞 / 6 转发 / 13 收藏 / 6,082 阅读）。
- **核验**：`verified`（Hugging Face 模型卡与官方演示已发布）；`author-claim`（多项任务对比数据由官方模型卡给出）。

### 3. OpenBMB 开源 MiniCPM-o 5.5（35B-A3B）：原生全双工多模态 Agent，显存压降 82%
- **发生了什么**：面壁与清华系 OpenBMB 开源 MiniCPM-o 5.5，采用 35B 总参 / 3B 激活 MoE 架构，主打“边看、边听、边说、边思考并调用工具”。其 OmniAgent-Flow 通过时分复用把实时音视频感知、语音输出与工具调用排进同一时间线；官方称 LES 2.0 将显存占用从 42.4 GiB 降到 7.58 GiB（降幅 82%），P95 帧级决策延迟从 2.28 秒压到 0.88 秒，并开放 DuFlex 接口供开发者定制交互策略。
- **中文圈视角**：中文社区对“3B 激活 + 8 GiB 级显存 + 全双工可调工具”反响热烈，认为它为端侧语音助手、桌面伴侣和具身硬件提供了稀缺的可私有化开源底座。
- **来源与热度**：[@OpenBMB 官方公告](https://x.com/OpenBMB/status/2137930266375340216)（4,032 赞 / 383 转发 / 2,345 收藏 / 311.5 万阅读）；[Hugging Face MiniCPM-o 5.5](https://huggingface.co/openbmb/MiniCPM-o-5_5)。
- **核验**：`verified`（权重与文档均已公开）；`author-claim`（显存与延迟指标为官方测得）。

### 4. 阿里 Qwen-Audio-4 独立评测出炉：ASR 以 1.58% WER 登顶 AA，Live 拿下 τ-Voice 2.0 第一
- **发生了什么**：继前一日 Qwen-Audio-4-TTS 在英语语音盲测夺冠后，独立评测机构 Artificial Analysis 于 12 月 31 日补齐了同家族另两款托管模型的实测成绩：Qwen-Audio-4-ASR 在非流式语音转文字 AA-WER 榜单以 1.58% 词错误率排第 1（微弱领先 Seed ASR 2.5 的 1.59%，远优于前代 Qwen3 ASR Flash 的 3.94%）；全双工实时语音模型 Qwen-Audio-4-Live (alpha) 则以 88.9 分位列 AA 语音到语音指数第 5，并在 τ-Voice 2.0 拿下 89.6% 排名第 1。
- **中文圈视角**：中文开发者一面认可通义语音全系在独立盲测中的硬实力，一面持续热议其转向纯 API 托管、暂未开放权重的策略变化。
- **来源与热度**：[@ArtificialAnlys Qwen-Audio-4-ASR 评测](https://x.com/ArtificialAnlys/status/2138504748340740273)（303 赞 / 19 转发 / 81 收藏 / 7.9 万阅读）；[@ArtificialAnlys Qwen-Audio-4-Live 评测](https://x.com/ArtificialAnlys/status/2138558499407749511)（129 赞 / 7 转发 / 27 收藏 / 4.6 万阅读）。
- **核验**：`verified`（成绩全部来自独立评测机构 Artificial Analysis 公开推文）。

## 更多话题

### 5. Accio-Lab 开源 SkyCUA-27B 与训练集：基于 Qwen3.8-27B 的 Apache 2.0 双速桌面 Agent
- **发生了什么**：Accio-Lab 在 Hugging Face 以 Apache 2.0 协议同步开源 27B 桌面操作视觉语言模型 SkyCUA-27B（基于 Qwen3.8-27B 底座，约 57 GB 权重）及配套训练数据 SkyCUA-Data（arXiv:2612.48821）。其快慢双速架构允许常规点击在单次前向传播中完成，复杂步骤再触发显式推理。
- **中文圈视角**：基于 Qwen3.8 底座且同时开源权重与数据集，对国内做 RPA 与桌面 Agent 的中小团队非常友好，社区正期待量化版本以降低单卡显存门槛。
- **来源与热度**：[Hugging Face Accio-Lab/SkyCUA-27B](https://huggingface.co/Accio-Lab/SkyCUA-27B)；[GitHub Accio-org/SkyCUA](https://github.com/Accio-org/SkyCUA)（151 Stars）。
- **核验**：`verified`（开源仓库与 Apache 2.0 权重已核实）；`author-claim`（实时单步点击延迟表现尚未获独立满上下文复现）。

### 6. River-1-Base（2.66T）引爆中文圈硬核拆解：算力账单、5.3TB 体积与命名协议受关注
- **发生了什么**：前 xAI 联创 Igor Babuschkin 创立的 River AI 开源 2.66T 参数 / 52.8B 激活基座模型 River-1-Base（4 人团队、2,304 张 GB300 历时 60 天训成，原生 1M 上下文）。消息一出迅速在中文 X 圈引发技术核验潮，多位博主直接翻查模型卡与 LICENSE，指出其为纯 Base 模型、包含 254 个 safetensors 分片（约 5.32 TB），且 River-1 开源协议要求衍生模型在名称开头保留 “River-1” 前缀。
- **中文圈视角**：相较英文区对“4 人 60 天”的惊叹，中文开发者更快切入工程落地边界——普通用户跑不动、需等 Perplexity 等云厂商后训练或蒸馏，同时提醒商用微调方留意许可证命名条款。
- **来源与热度**：[@river_ai_inc 原帖](https://x.com/river_ai_inc/status/2138699333369495631)（9,424 赞 / 106.5 万阅读）；[@KZG6886 中文解读](https://x.com/KZG6886/status/2138712731448652252)（12 赞 / 4,261 阅读）；[@tourmalinegirl 协议拆解](https://x.com/tourmalinegirl/status/2138734044728992100)（1 赞 / 143 阅读）；[@Steven_XiangBo 权重分片核查](https://x.com/Steven_XiangBo/status/2138748188723200152)（20 阅读）。
- **核验**：`verified`（官方发布与开源权重上线已核实）；`author-claim`（57% MFU 与自测领先数据待第三方验证）。

### 7. Codex 桌面端 Git diff 漏洞与 Anthropic 集体诉讼跨年夜刷屏中文开发者圈
- **发生了什么**：OpenAI Codex 负责人 @thsottiaux 承认自 2026 年 6 月起存在漏洞，导致 Codex Desktop 在关闭分析后仍回传本地 Git diff（见 GitHub openai/codex#71902）；几乎同一时间，Anthropic 因 Claude Desktop 的 Umber Finch 模块在旧金山遭拟议集体诉讼。两大头部 AI 编程工具在跨年夜接连曝出客户端隐私风波，中文区开发者围绕“回旋镖”、是否切回开源 CLI 与本地沙箱展开密集讨论。
- **中文圈视角**：很多使用桌面端处理私有项目与 `.env` 配置的独立开发者直呼后怕，认为 2027 年选择编程 Agent 时“开源可抓包审计”将从加分项变成底线要求。
- **来源与热度**：[@thsottiaux 确认帖](https://x.com/thsottiaux/status/2138705110570336332)（9,692 赞 / 105.6 万阅读）；[openai/codex#71902](https://github.com/openai/codex/issues/71902)；[@lucky46017 中文梳理](https://x.com/lucky46017/status/2138760952229277720)（1 赞 / 301 阅读）。
- **核验**：`verified`（Codex 漏洞与 Anthropic 诉讼均有一手信源印证）。

### 8. 高德 ABot-Sim 0 开源具身仿真资产：仿真示范微调实现真机补货拣货超 90% 成功率
- **发生了什么**：国内具身智能年末迎来仿真数据开源进展。高德团队开源 ABot-Sim 0（arXiv:2612.45318），包含 14 大类 3,520 个可交互三维物体与 34 个可编辑室内场景；团队披露仅依靠仿真示范微调即可在真机补货与拣货任务中取得超过 90% 的成功率，与特斯拉同日放出的 Optimus Gen 3 演示形成国内具身社区的对照话题。
- **中文圈视角**：对于缺少大规模真机遥操产线的高校和创业团队，高质量可交互三维仿真资产能显著降低 Sim-to-Real 的冷启动成本。
- **来源与热度**：[arXiv:2612.45318 论文页](https://arxiv.org/abs/2612.45318)（12 月 31 日中文 AI 社区与具身圈广泛转述）。
- **核验**：`author-claim`（真机超 90% 成功率为论文作者自报结果，待第三方真机环境复现）。
