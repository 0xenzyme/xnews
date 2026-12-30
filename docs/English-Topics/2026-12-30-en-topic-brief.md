---
title: 2026-12-30-英文热点简报
headline: Mundus 开源 3D 世界模型 · Gemini 4 代码被复制 · 转笔任务 365 字节
type: x-en-topic-brief
date: 2026-12-30
tags: [x-en-topics, ai, mundus, gemini-4, minicpm, heuristic-learning, nemotron, openai, hypa]
source: x.com（@speridlabs、@Polymarket、@OpenBMB、@Trinkle23897、@QadmiriOmar、@Kalshi_Finance、@unusual_whales、@TencentHunyuan 等）与 Hugging Face、Alphabet 8-K
window: 2026-12-29 约 08:00 至 2026-12-30 约 08:00（Asia/Shanghai）
generated: 2026-12-30T08:25:00+08:00
coverage: full
---
# 英文热点简报（2026-12-30）

## 今日必读

### 1. Sperid Labs 发布 Mundus，并开源可在本地运行的 Mundus Dev
- **发生了什么**：12 月 29 日，Sperid Labs 发布 3D 世界模型 Mundus，同时放出 Mundus Dev。官方称它能从文本、照片、全景或 3D 输入生成或重建可探索场景，约 5 分钟做出 8K 场景，并称比对照方案更快、分辨率更高、成本更低。Mundus Dev 的模型页写明：文本生成场景，1 到 4 张照片可补全镜头外的空间，360° 全景可重建为 3D。官方称 Dev 完全开放，可在单张消费级 GPU 上本地运行。
- **读者视角**：英文开发者把它当作可本地试用的 3D 世界模型。速度、分辨率和成本对比来自发布方演示，许可证在 Hugging Face 接口中记为 other，不宜自行改写成某个常见开源协议。
- **热度与来源**：[@speridlabs](https://x.com/speridlabs/status/2137957621554364627)（1,715 赞 / 257 转发 / 2,130 收藏 / 125.8 万阅读）；[Mundus Dev 说明](https://x.com/speridlabs/status/2137957625148936427)（72 赞 / 82 收藏）；[@chema_garabito](https://x.com/chema_garabito/status/2137959699177701490)（101 赞 / 61 收藏 / 4,518 阅读）；[Hugging Face](https://huggingface.co/speridlabs/mundus-dev)。
- **核验**：`author-claim`（发布和 Dev 页面可确认；“全球首个”、8K、5 分钟和单卡运行是发布方说法）。

### 2. Google 披露圣诞期间测试环境遭入侵，Gemini 4 Hydrogen 与 Carbon 的代码被复制
- **发生了什么**：Alphabet 12 月 29 日向 SEC 提交 8-K。文件称 12 月 24 日至 25 日，一个存放 Gemini 模型的独立云测试环境被入侵，攻击者利用与员工凭证有关的漏洞，获得了 Gemini 4 Hydrogen 与 Gemini 4 Carbon 若干版本的代码副本。文件称这两款是 widely available AI models。Polymarket 的快讯写成 stole source code，传播面很大。8-K 摘录没有说权重被拿走。
- **读者视角**：英文信息流里的标题比文件更满。选型或安全判断应回到 8-K：确认的是代码副本，不是已证实的权重泄露。
- **热度与来源**：[@Polymarket](https://x.com/Polymarket/status/2137950229207064802)（11,470 赞 / 1,081 收藏 / 68.5 万阅读）；[@thurrott](https://x.com/thurrott/status/2137957324644073508)；[@LotusDecoder](https://x.com/LotusDecoder/status/2137955763360551061)（84 赞 / 2.1 万阅读）；[Alphabet 8-K 摘要](https://tickdelta.com/company/GOOGL/filing/0001652044-26-000091)。
- **核验**：`verified`（时间、测试环境和代码副本有 8-K。权重、参数和训练数据是否被带走没有官方确认）。

### 3. OpenBMB 开源 MiniCPM-o 5.5，全双工全模态 Agent 放出 Apache 2.0 权重
- **发生了什么**：OpenBMB 在 12 月 29 日宣布 MiniCPM-o 5.5 开源。这是 35B-A3B MoE，官方称能在持续的音视频交互中同时说话、思考和调用工具。LES 2.0 被官方称为把内存从 42.4 GiB 降到 7.58 GiB，并把 P95 帧级决策延迟从 2.28 秒降到 0.88 秒。Hugging Face 写明权重和代码为 Apache 2.0。vLLM、SGLang-Omni 和 llama.cpp 被官方列为可运行环境。
- **读者视角**：对做实时多模态 Agent 的英文开发者，这是从 API 试用转向可下载、可商用权重的节点。效率数字仍需自己复测。
- **热度与来源**：[@OpenBMB](https://x.com/OpenBMB/status/2137930266375340216)（1,504 赞 / 195 转发 / 1,152 收藏 / 48.0 万阅读）；[Hugging Face](https://huggingface.co/openbmb/MiniCPM-o-5_5)。
- **核验**：`verified`（开源和许可证可核对；内存、延迟和榜单是官方自报）。

### 4. Jiayi Weng 称用 365 字节 Python 完成宇树转笔任务
- **发生了什么**：12 月 29 日，OpenAI 研究员 Jiayi Weng 发帖称，不用神经网络、不用人类示范、不用外部奖励，只用 365 字节 Python（含权重）完成了宇树的转笔任务，并称仍有泛化能力。他将方法称为 Heuristic Learning，并写明用 Astra 6.3（max）找到该控制器。宇树此前开源的 Dex5-S 转笔技能采用强化学习。
- **读者视角**：高互动集中在“短代码策略能否替代神经网络策略”。作者还说该方法可用于其他机器人任务，这一点尚未被独立验证。
- **热度与来源**：[@Trinkle23897](https://x.com/Trinkle23897/status/2137789994047852852)（3,122 赞 / 355 转发 / 2,093 收藏 / 57.0 万阅读）；[@peterfrizon](https://x.com/peterfrizon/status/2137990938966347827)。
- **核验**：`author-claim`（代码形态、方法名和演示来自作者）。

## 更多话题

### 5. 网传 Nemotron 4 在内部基准上全面超过 Claude Fable 5.2
- **发生了什么**：一条 12 月 29 日的帖子称，Nvidia 开放权重模型 Nemotron 4 据报在所有内部基准上超过 Claude Fable 5.2。跟帖很多，但没有基准表、模型卡或 Nvidia 官方公告。部分转述自己标注了 rumor 或 unverified。
- **读者视角**：互动很高，但目前只能当作传闻，不能当作排名。
- **热度与来源**：[@QadmiriOmar](https://x.com/QadmiriOmar/status/2137953039151755546)（13,773 赞 / 1,634 收藏 / 55.4 万阅读）。
- **核验**：`unverified`。

### 6. 市场账号称 OpenAI 距离其 2027 年收入目标还差约 440 亿美元
- **发生了什么**：Kalshi Finance 在 12 月 28 日发帖称，OpenAI 距离其承诺的 2027 年收入还差 440 亿美元，并称投资者对约 1 万亿美元的 IPO 估值持保留态度。帖子本身没有附上财报或公司文件。X 上的新闻摘要把它概括为：公司曾希望把约 350 亿美元的年收入做到三倍，但 11 月增速放缓，按当前趋势到 2027 年底可能只到约 610 亿美元。这些推算不是 OpenAI 当天的官方公告。
- **读者视角**：这是融资和收入预期的市场讨论，会影响对前沿实验室投入节奏的判断，但数字来源需要和公司披露分开看。
- **热度与来源**：[@Kalshi_Finance](https://x.com/Kalshi_Finance/status/2137671936045900041)（740 赞 / 79 收藏 / 51.7 万阅读）。
- **核验**：`unverified`（高传播的市场帖，未见 OpenAI 对“差 440 亿美元”的直接确认）。

### 7. Sam Altman 被引述提出 universal basic compute，用算力份额替代现金式基本收入
- **发生了什么**：Unusual Whales 12 月 29 日发帖称，Sam Altman 提出 “universal basic compute”：不发现金，而是让每个人分到一份全球 AI 算力，可以自用、出售或交易。帖子引用他的说法是 “Everybody gets a slice of the world's AI capacity”。这是对一次表态的转述，不是新产品发布。
- **读者视角**：讨论的是 AI 收益如何分配，不是开发者当天能接入的接口。
- **热度与来源**：[@unusual_whales](https://x.com/unusual_whales/status/2137925859528855570)（1,203 赞 / 139 收藏 / 34.4 万阅读）。
- **核验**：`author-claim`（引语来自转述账号，未见同期官方全文）。

### 8. 腾讯混元 Hypa：复用编程智能体框架做机器人控制
- **发生了什么**：腾讯混元介绍 Hypa，称复用编程智能体 harness，只加 5 个机器人工具。官方数字是 RoboDojo-Sim 与 RoboTwin 2.0 上从 34.0% 到 64.7%，未见过的机器人上从 23% 到 46%。帖子发布于 12 月 28 日 UTC，讨论延续到 29 日。
- **读者视角**：Agent harness 被复用到物理任务，值得关注接口设计；成绩是实验室基准。
- **热度与来源**：[@TencentHunyuan](https://x.com/TencentHunyuan/status/2137539261385826754)（584 赞 / 223 收藏 / 7.4 万阅读）。
- **核验**：`author-claim`。
