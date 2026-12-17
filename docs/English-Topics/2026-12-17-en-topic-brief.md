---
title: 2026-12-17-英文热点话题简报
headline: 谷歌发布网络安全模型 Gemini Titanium · Perplexity 开源 Hydra · Replit 收购 Cline
type: x-en-topic-brief
date: 2026-12-17
tags: [x-en, topic-brief, google, gemini-titanium, gemini-live, gemini-mac, perplexity, hydra, guardian, replit, cline, anthropic, claude, codex, meta, muse, trace-act, factorio-bench]
source: x.com（@GoogleDeepMind、@GoogleAI、@GoogleAIStudio、@GeminiApp、@demishassabis、@ArtificialAnlys、@perplexity_ai、@AravSrinivas、@ValsAI、@pirroh、@Replit、@Techmeme、@claudeai、@ClaudeDevs、@OpenAIDevs、@AIatMeta、@NVIDIAAI、@ns123abc 等）
window: 2026-12-16 约 08:00 至 2026-12-17 约 08:00（Asia/Shanghai）
generated: 2026-12-17T09:00:00+08:00
coverage: full
---
# 英文热点话题简报（2026-12-17）

英文 AI 圈周三的发布集中在 Google、Perplexity 和开发工具：Google 发布仅向审核通过的合作伙伴开放的网络安全模型 Gemini Titanium，以及两个实时语音模型 Gemini Live Duplex 1 和 Gemini Live 1；Perplexity 以 MIT 许可开放 321B 的研究模型 Hydra 1 Flash，并推出安全检测决策模型 Guardian 1 Decider。开发工具方面，Replit 收购开源编程智能体 Cline，Anthropic 让 Claude for Outlook 全面可用并发布 Rust SDK 公测版，OpenAI 把 Codex 桌面版的默认审批改为"Approve for me"。互动量最高的一条是 Claude for Outlook 的发布帖。此外，Meta 发布 Muse Video 2 和 Muse Image 2，反对 TRACE 法案的公开信继续传播。

## 今日必读

### Google 发布 Gemini Titanium，前沿网络安全模型仅向审核通过的合作伙伴开放

[@GoogleDeepMind](https://x.com/GoogleDeepMind/status/2133231054593167371) 在 12 月 17 日 00:01（上海时间）发布 Gemini Titanium，称它是用于防御自动化攻击的前沿网络安全模型，在 CWE-Bench v2（修补代码漏洞）和 WebExploitBench v1.2（渗透测试）等外部基准上达到领先水平。[@GoogleAI](https://x.com/GoogleAI/status/2133231268032651678) 称，Google 先在部分内部安全和基础设施团队中部署，并向领先的防御方提供早期访问。据 [Google 官方博客](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/)，Titanium 通过新设的 Fairwind Beacon 层级提供给审核通过的合作伙伴，包括关键基础设施运营方、盟友政府和经授权的红队与安全研究机构；博客称 Chrome 安全团队用它发现了 140 个此前未知的漏洞，早期测试中的五组安全研究者在 48 小时内借助它发现并报告了 100 多个零日漏洞。

- 原帖与互动：GoogleDeepMind 约 72.7 万曝光、1.0 万赞；GoogleAI 约 21.0 万曝光；DeepMind CEO [@demishassabis](https://x.com/demishassabis/status/2133243450736730354) 约 6.7 万曝光。
- 核验：发布与访问限制 **verified**（官方账号原帖与 Google 官方博客）；漏洞数量和基准结果为 Google 自述 **author-claim**。

### Perplexity 以 MIT 许可开放 321B 研究模型 Hydra 1 Flash

[@perplexity_ai](https://x.com/perplexity_ai/status/2133248476440117552) 在 12 月 17 日 01:10（上海时间）发布开放权重的研究模型 Hydra 1 Flash，称它用异步多智能体强化学习训练，未经额外训练即可迁移到法律研究，在 Legal Research Bench v2 的开放权重模型中排名第一。CEO [@AravSrinivas](https://x.com/AravSrinivas/status/2133260772281352227) 称 Hydra 学会了以并行智能体团队的方式做研究，在 WANDR 上与 Claude Opus 5.5 相当，成本不到五分之一。[Hugging Face 模型卡](https://huggingface.co/perplexity-ai/hydra-1-flash)显示，它是 321B 参数的 MoE 模型，基于智谱的 GLM-5.3-Flash 做纯强化学习后训练，MIT 许可；配套的运行框架以 Apache 2.0 开源。[@ValsAI](https://x.com/ValsAI/status/2133256389409820761) 称它在该基准的开放权重模型中第一、总榜第十，每任务 0.09 美元。也有开发者提出保留意见：[@julian_inada](https://x.com/julian_inada/status/2133279287142957212) 指出，即便本地推理，Hydra 的运行框架仍通过 Perplexity 自家 API 做网页搜索。

- 原帖与互动：perplexity_ai 约 9.8 万曝光、810 赞；ValsAI 约 2.4 万曝光；AravSrinivas 约 1.8 万曝光。
- 核验：发布、许可证与底座 **verified**（官方账号原帖与 Hugging Face 模型卡）；排名和成本对比为 Perplexity 及 Vals AI 口径 **author-claim**。

### Google 发布 Gemini Live Duplex 1 和 Gemini Live 1

[@GoogleAIStudio](https://x.com/GoogleAIStudio/status/2133291717407494608) 在 12 月 17 日 04:02（上海时间）发布两个 Gemini Live 模型：Gemini Live Duplex 1 是全双工协作模型，能同时看、插话和说话；Gemini Live 1 面向生产环境的语音智能体，支持 70 多种语言。据 [Google 官方博客](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/)，两者都可在 Google AI Studio 试用，并通过 Live Interactions API 构建应用；Gemini Live 1 也在 Gemini 手机应用中上线。全双工模型可以在用户说话时给出"嗯""对"之类的回应，也可以中途插话纠正或反驳。

- 原帖与互动：GoogleAIStudio 约 13.1 万曝光；[@GoogleDeepMind](https://x.com/GoogleDeepMind/status/2133291643482599751) 约 9.9 万曝光；[@ArtificialAnlys](https://x.com/ArtificialAnlys/status/2133291149771334036) 称 Gemini Live Duplex 1（Medium）以 90.9 分登上其 Speech to Speech Index 第一，Gemini Live 1（High）以 89.6 分排第三，价格分别为每小时 8.12 美元和 3.59 美元，约 1.9 万曝光。
- 核验：发布 **verified**（官方账号原帖与 Google 官方博客）；排名与价格为第三方评测 **author-claim**。

### Replit 收购开源编程智能体 Cline

Replit CEO [@pirroh](https://x.com/pirroh/status/2133232238393503949) 在 12 月 17 日 00:06（上海时间）宣布 Replit 收购 Cline，称这是 Replit 迄今最大的一笔收购：Cline 是下载量超过 1,500 万、日活开发者超过 10 万的开源编程智能体，Cline 继续以 Apache 2.0 开源，整个团队当天加入 Replit。[@Replit](https://x.com/Replit/status/2133233042080883161) 称，合并后企业可以在云端或本地部署智能体，使用闭源或开放权重模型。据 [Cline 官方说明](https://docs.cline.bot/joining-replit)，Cline 的付费积分和 ClinePass 订阅将于 2027 年 1 月 15 日结束。

- 原帖与互动：pirroh 约 5.0 万曝光、434 赞；Replit 约 1.9 万曝光；[@Techmeme](https://x.com/Techmeme/status/2133218359441498212) 转述 The Information 报道称交易价格接近 Cline 1.1 亿美元的估值，约 7,286 曝光。
- 核验：收购与继续开源 **verified**（Replit 与 Cline 官方说明）；交易金额来自媒体援引消息人士 **author-claim**。

## 更多话题

### Claude for Outlook 全面可用，Anthropic 发布 Rust SDK 公测版

[@claudeai](https://x.com/claudeai/status/2133249367868092649) 在 12 月 17 日 01:14（上海时间）宣布 Claude for Outlook 全面可用，与 Claude for Excel、PowerPoint 和 Word 一起面向所有付费计划，同时在 Word 中加入修订（redlining）能力，并加快 PowerPoint 中的演示文稿生成。[@ClaudeDevs](https://x.com/ClaudeDevs/status/2133275978743087178) 发布 Anthropic Rust SDK 公测版，可在 Rust 中使用完整的 Messages API 和 Claude Managed Agents；[ClaudeDevs](https://x.com/ClaudeDevs/status/2133260745257234890) 宣布 Claude Platform 的 OpenTelemetry 追踪全面可用。

- 原帖与互动：claudeai 约 110 万曝光、7,347 赞；Rust SDK 约 22.3 万曝光、3,588 赞；OpenTelemetry 约 13.9 万曝光。
- 核验：各项更新 **verified**（官方账号原帖）。

### Codex 桌面版默认使用"Approve for me"；NVIDIA 开源 AutoFA

[@OpenAIDevs](https://x.com/OpenAIDevs/status/2133268232807358505) 称，从当天起，Codex 桌面应用的默认审批设置改为"Approve for me"；如果用户或管理员已经选择过审批设置，则保持不变；使用 ChatGPT 登录时，自动审查不计入用量。[@NVIDIAAI](https://x.com/NVIDIAAI/status/2133238377638146380) 发布开源研究预览版 AutoFA，用于分析智能体运行轨迹、找出反复出现的失败模式，并把它们转化为修复后可重新运行的检查。

- 原帖与互动：OpenAIDevs 约 11.2 万曝光、1,729 赞；NVIDIAAI 约 6.2 万曝光、1,212 收藏。
- 核验：两项更新 **verified**（官方账号原帖）。

### Gemini Mac 应用的电脑操作功能免费开放，Windows 版加入迷你对话

[@GeminiApp](https://x.com/GeminiApp/status/2133238511910396355) 在 12 月 17 日 00:31（上海时间）发布 Mac 版 Gemini 应用的三项更新，第一条是电脑操作（computer use）免费开放：可以把点击、输入和填表等操作交给 Gemini，在文件、应用和网页之间完成，并在后台运行。[The Verge](https://www.theverge.com/ai-artificial-intelligence/1057060/google-gemini-mac-computer-use-free) 报道该功能在 Mac 上免费。Windows 方面，[GeminiApp](https://x.com/GeminiApp/status/2133248076739661946) 称 Windows 版 Gemini 应用可以按 Alt+G 在任意应用上方调出迷你对话、共享窗口获取帮助，并连接本地文件夹来整理和编辑文件。

- 原帖与互动：Mac 更新帖约 67.8 万曝光、4,271 赞、2,345 收藏；Windows 更新帖约 14.8 万曝光。
- 核验：更新 **verified**（官方账号原帖与 The Verge 报道）；可用地区和账户限制以官方说明为准。

### Meta 发布 Muse Video 2 和 Muse Image 2

[@AIatMeta](https://x.com/AIatMeta/status/2133323393197887676) 在 12 月 17 日 06:08（上海时间）发布 Muse Video 2 和 Muse Image 2：Muse Video 2 支持多镜头生成、无缝延长和用自然语言进行视频到视频编辑，并带同步的原生音频；Muse Image 2 提升文生图真实感、单图精确编辑和多轮编辑中的身份保持。据 [Meta 官方博客](https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/)，单个片段最长 30 秒，开发者可通过 Meta Model API 和 Muse Code 使用。

- 原帖与互动：约 7.6 万曝光、582 赞。
- 核验：发布 **verified**（官方账号原帖与 Meta 官方博客）。

### Perplexity 发布安全检测决策模型 Guardian 1 Decider

[@perplexity_ai](https://x.com/perplexity_ai/status/2133285745096085539) 发布 Guardian 1 Decider，称它是用于安全检测的决策模型，一次前向计算即可筛查日志和智能体运行记录，在 Perplexity 自建的 SecDetect 基准上 AUPRC 为 0.923，每百万输入 token 0.02 美元；[@AravSrinivas](https://x.com/AravSrinivas/status/2133294632452886784) 称它已在 OpenRouter 上线。

- 原帖与互动：perplexity_ai 约 3.3 万曝光、269 赞。
- 核验：发布 **verified**（官方账号原帖）；检测效果为 Perplexity 自评 **author-claim**。

### 反对 TRACE 法案的公开信继续传播

Open Intelligence Foundation 发起的公开信呼吁美国国会否决 TRACE 法案（H.R. 11301），该法案据报道要求平台登记上传或下载指定外国来源模型及其衍生模型的用户身份。[@ns123abc](https://x.com/ns123abc/status/2133235678435484051) 称签署者包括 Jeff Dean、Yann LeCun、Andrew Ng、a16z、Hugging Face、DHH 等；[@ClewlightAI](https://x.com/ClewlightAI/status/2133192573493649832) 称 Yann LeCun、Clem Delangue 和 Jeff Dean 已在签署者之列。

- 原帖与互动：ns123abc 约 11.8 万曝光、5,483 赞。
- 核验：公开信存在 **verified**（[公开信页面](https://openintelligence.foundation/petition/)）；签署者名单来自用户转述 **author-claim**。

### Olam Labs 发布开源基准 FactorioBench

Olam Labs 发布开源基准 [FactorioBench](https://olamlabs.ai/research/factorio-bench)，把模型放进 41 个出问题的 Factorio 工厂，通过 Linux 环境下的电脑操作来修复，考察系统思维、空间推理和技术创造力；前沿模型中 GPT-6.3 Astra 以 79.3% 的通过率领先。

- 原帖与互动：互动数据暂缺。
- 核验：基准发布 **verified**（Olam Labs 项目页与 GitHub 仓库）；领先成绩来自项目页 **author-claim**。
