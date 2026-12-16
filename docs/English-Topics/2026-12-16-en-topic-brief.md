---
title: 2026-12-16-英文热点话题简报
headline: 谷歌英伟达发布决策模型 · Sakana 开源编程智能体 · Claude Code 语音对话
type: x-en-topic-brief
date: 2026-12-16
tags: [x-en, topic-brief, gemini-decision, nemotron, claude-code, anthropic, sakana, deepseek, openai, math, beal, lyria, pixverse, dust, openpilot, soniox, dots]
source: x.com（@GoogleAIStudio、@joshwoodward、@NVIDIAAI、@ArtificialAnlys、@SakanaAILabs、@ClaudeDevs、@AnthropicAI、@danintheory、@sama、@GoogleDeepMind、@PixVerse、@ThiboNeveu、@comma_ai、@soniox_ai、@ChatGPT、@bot、@OpenAI、@OpenAIDevs 等）
window: 2026-12-15 约 08:00 至 2026-12-16 约 08:00（Asia/Shanghai）
generated: 2026-12-16T08:40:00+08:00
coverage: full
---
# 英文热点话题简报（2026-12-16）

英文 AI 圈周二的产品发布集中在智能体的"决策层"和开发工具：Google 发布 Gemini Decision 2，NVIDIA 开源 8B 决策模型 Nemotron 3.5 Decision，两者都在一次前向计算中给出选项概率；Sakana AI 开源编程智能体 Sakana Code；Anthropic 为 Claude Code 推出语音对话和 /eval-builder，并披露内部智能体团队的规模。互动量最高的一条是 OpenAI 研究员 Dan Roberts 所说的数学仓库"小幅更新"，其中包含声称证明 Beal 猜想的手稿。生成媒体方面，Google DeepMind 发布 Lyria 4，PixVerse V7 登顶带音频文生视频榜，Sandflow 开源小型 3D 模型 Dust。

## 今日必读

### Google 发布 Gemini Decision 2，NVIDIA 开源 Nemotron 3.5 Decision

[@GoogleAIStudio](https://x.com/GoogleAIStudio/status/2132956308865523830) 在 12 月 16 日 05:49（上海时间）发布 Gemini Decision 2，通过 AI Studio 中的 Decisions API 提供，称延迟 120–170 毫秒，在 Artificial Analysis 决策指数上比 Decision 1 高 13 分，支持更强的 256K 上下文和多模态判断，价格不变：每百万输入 token 0.10 美元，输出免费。[另一条帖子](https://x.com/GoogleAIStudio/status/2132965473541029939)举例可以在一秒内扫描 100 份 PDF，或直接从原始音频给客服来电分流。Google 产品负责人 [@joshwoodward](https://x.com/joshwoodward/status/2132967719947633087) 称，它不必再用自定义分类器和慢速大模型去给文字、音频或 PDF 打分，一次处理即可完成。NVIDIA 方面，[@NVIDIAAI](https://x.com/NVIDIAAI/status/2132869189526512018) 发布开放的 8B 模型 Nemotron 3.5 Decision，用于智能体内部的决策，如路由请求、检查动作、给工单排序，一次前向计算返回所给选项的概率。

- 原帖与互动：GoogleAIStudio 发布帖约 4.9 万曝光、983 赞；NVIDIAAI 约 7.8 万曝光、1,131 赞；[@ArtificialAnlys](https://x.com/ArtificialAnlys/status/2132957138096152716) 称 Gemini Decision 2 在其决策指数上并列第一，得 79 分，约 3.6 万曝光；AA [另一条](https://x.com/ArtificialAnlys/status/2132873911616626956)称 Nemotron 3.5 Decision 得 66 分，在 10B 以下开放权重决策模型中并列第一，平均每任务 98 毫秒，约 3.8 万曝光。
- 核验：两项发布 **verified**（官方账号原帖）；排名和延迟为第三方评测及官方口径 **author-claim**。

### Sakana AI 开源编程智能体 Sakana Code，发布 Fugu Max v2

[@SakanaAILabs](https://x.com/SakanaAILabs/status/2132653434994331760) 在 12 月 15 日 09:46（上海时间）发布开源（Apache 2.0）编程智能体 Sakana Code 和编排模型 Fugu Max v2。Sakana Code 提供 macOS 桌面应用和 macOS、Linux 命令行，会根据提示分析代码或文件、提出修改并在用户批准后执行命令，也能根据文档、表格和选定的 Google Drive 文件生成带出处的报告和图表；核心引擎和 CLI 在 GitHub 开源，可查看和改写系统提示词，用插件或 WebAssembly 中间件扩展。默认模型 Fugu Max v2 把任务分配给多个开放、闭源或自有模型，出现故障时可在回复中途切换。开发者 [@realsuperai](https://x.com/realsuperai/status/2132856160197792043) 认为，控制循环、工具、中间件乃至系统提示词都可以替换，是它最值得关注的地方。

- 原帖与互动：日文发布帖约 204 万曝光、5,146 赞、4,179 收藏；[英文发布帖](https://x.com/SakanaAILabs/status/2132652765755359386)约 36.4 万曝光；[基准帖](https://x.com/SakanaAILabs/status/2132852932701991311)称 Terminal-Bench 4.0 第一，72.2%，每任务 1.53 美元。
- 核验：发布与开源 **verified**（官方账号原帖）；基准与成本为 Sakana 自评 **author-claim**。

### Claude Code 语音对话与 /eval-builder，Anthropic 披露内部智能体团队

[@ClaudeDevs](https://x.com/ClaudeDevs/status/2132951643415367772) 宣布 Claude Code 支持语音对话：按下声波按钮说出想构建或修改的内容，Claude 口头回答并交给当前会话，面向 Pro、Max、Ultra 和 Team 计划在桌面端和网页端测试。12 月 15 日 08:34（上海时间），[ClaudeDevs](https://x.com/ClaudeDevs/status/2132635379463537078) 发布 /eval-builder，把过去的 PR 变成代码审查评测，对已知有 bug 的 PR 运行 /code-review，显示发现和漏掉的 bug。此外，[ClaudeDevs](https://x.com/ClaudeDevs/status/2132911536733602047) 称桌面应用的 Broadcast 模式进入测试，隐藏屏幕上的邮箱、IP、账单和 API key。研究方面，[@AnthropicAI](https://x.com/AnthropicAI/status/2132907661876142081) 发布报告称，自 2025 年底以来内部 AI 智能体工作时长增长约 500 倍，中位数研究员同时与多达 10 个智能体协作，99% 的公开内部消息是发给智能体或由智能体写出。

- 原帖与互动：语音对话约 30.2 万曝光、6,378 赞；/eval-builder 约 101 万曝光、9,301 赞、8,926 收藏；Broadcast 模式约 52.8 万曝光、4,799 赞；Anthropic 报告约 57.0 万曝光、3,383 赞。
- 核验：产品更新与报告发布 **verified**（官方账号原帖）；内部数据为 Anthropic 自述 **author-claim**。

### OpenAI 数学仓库"小幅更新"：声称证明 Beal 猜想

OpenAI 研究员 Dan Roberts 在 12 月 15 日 15:46（上海时间）发帖 "[We made a marginal update to our math repo.](https://x.com/danintheory/status/2132744117432033454)"。[openai/math 更新记录](https://github.com/openai/math/blob/main/history.md#december-14-2026)显示，12 月 14 日新增四篇手稿，称证明了 Beal 猜想，由此得到费马大定理的新证明，并解决了 Erdős–Mollin–Walsh 猜想。Sam Altman [转发](https://x.com/sama/status/2132863679729144211)："Come for the math updates, stay for Dan's adjective choices"。讨论中的疑问集中在验证：[PokeBenchTV](https://x.com/PokeBenchTV/status/2132746396767793401) 指出 Lean 形式化的证明与论文不同；[@Greshamtrade](https://x.com/Greshamtrade/status/2132868003335204930) 称 Polymarket 上"AI 实验室在 2026 年宣布解决 Beal"的市场在十分钟内从 4% 升到 84%，但该市场按"宣布"结算，并不代表数学结论已被确认。

- 原帖与互动：Dan Roberts 原帖约 90.2 万曝光、3,121 赞、567 收藏；Altman 转发约 43.0 万曝光、4,985 赞。
- 核验：仓库更新 **verified**（GitHub 更新记录）；证明成立与否 **unverified**，尚无同行评审。

## 更多话题

### DeepSeek-V4.1-Flash-1214 后续：Artificial Analysis 给出 41 分

Artificial Analysis 在 12 月 16 日 05:11（上海时间）公布 DeepSeek-V4.1-Flash-1214 的评测（[@ArtificialAnlys](https://x.com/ArtificialAnlys/status/2132946751778955542)）：智能指数 41 分，高于 10 月版本的 32 分，是仅次于 Kimi K3.1 Pro 的第二名开放权重模型，提升几乎全部来自智能体任务。代价是输出 token 增加 50%，单任务成本从 0.60 美元升到 0.86 美元。部分英文用户认为分数低于预期（[@valthvn](https://x.com/valthvn/status/2132888844148285567)）。

- 原帖与互动：约 7.1 万曝光、721 赞。
- 核验：AA 分数 **verified**（Artificial Analysis 原帖）。

### Google DeepMind 发布音乐模型 Lyria 4

[@GoogleDeepMind](https://x.com/GoogleDeepMind/status/2132898781733761348) 发布 Lyria 4，称它根据用户自己的录音规划整首歌，可以只修改段落、风格或分轨。[@GoogleAIStudio](https://x.com/GoogleAIStudio/status/2132899664890343450) 补充：可生成和延长最长 5 分钟的 48kHz 歌曲，改成新曲风，跨语言翻译歌词并保留旋律，通过 Gemini API 和 AI Studio 提供；API 目前不支持上传带人声的音频。

- 原帖与互动：GoogleDeepMind 约 27.0 万曝光、3,214 赞；GoogleAIStudio 约 20.9 万曝光、4,441 赞。
- 核验：发布 **verified**（官方账号原帖）。

### PixVerse V7：一次生成最长 60 秒，带音频文生视频榜第一

[@PixVerse](https://x.com/PixVerse/status/2132823350875771162) 宣布 PixVerse V7 上线，一次生成最长 60 秒连续镜头，带原生音频。[@ArtificialAnlys](https://x.com/ArtificialAnlys/status/2132718248575881410) 称，此前以"Kung Fu Santa Preview"出现的模型就是 V7，它在带音频文生视频榜 AA-Video-T2V v2.1 排名第一，超过阿里 HappyWan、Seedance 2.5 和 MiniMax H3；图生视频排名第二；最多可接受 40 个参考图像、视频和音频片段；1080p 每分钟视频约 8.45 美元。

- 原帖与互动：PixVerse 约 6.8 万曝光；ArtificialAnlys 约 3.1 万曝光、159 赞。
- 核验：发布 **verified**（官方账号原帖）；排名与价格为第三方评测 **author-claim**。

### Sandflow 开源 Dust：小型 3D 代码生成模型

Sandflow 联合创始人 [@ThiboNeveu](https://x.com/ThiboNeveu/status/2132813383783141429) 发布 2B、4B、9B 三个开放权重模型 Dust，把图片或文字转成以代码写成的 3D 资产，输出为可编辑的 Python 文件，包含部件清单、真实尺寸和材质；同时提供 ComfyUI 量化版本、预印本和 11.6 万个程序的训练语料。[@Sandflow_ai](https://x.com/Sandflow_ai/status/2132808165926285680) 称 Dust 9B 一次生成即达到 Opus 5.5 在 3D 基准上水平的 98%。

- 原帖与互动：ThiboNeveu 约 14.0 万曝光、3,052 赞、3,308 收藏；Sandflow_ai 约 12.8 万曝光、2,913 赞。
- 核验：发布 **verified**（发布方原帖）；性能为官方自评 **author-claim**。

### comma.ai 发布 openpilot 1.0 端到端驾驶模型

comma 在首届 Autonomy Day 发布 openpilot 1.0。新闻稿（由 [@DavidMoss](https://x.com/DavidMoss/status/2132898887514169733) 转述）称，1.0 首次让转向、油门和刹车全部来自同一个驾驶模型，从 1,000 万分钟人类驾驶数据中端到端学习。[@comma_ai](https://x.com/comma_ai/status/2132906145828458784) 发布活动视频。

- 原帖与互动：comma_ai 约 2.7 万曝光、213 赞；DavidMoss 约 1.8 万曝光、206 赞。
- 核验：发布 **verified**（官方账号与新闻稿转述）。

### Soniox 发布实时交互模型 Omnio

[@soniox_ai](https://x.com/soniox_ai/status/2132814546972663924) 发布 Omnio，称其为新型"交互模型"：把语音、文字、屏幕上下文、应用状态和事件整合进同一个连续交互，用户可随时说话、打字、点击或打断，应用可以对话回应、展示信息或调用工具，面向语音智能体、应用内助手和游戏角色。

- 原帖与互动：约 21.8 万曝光、312 赞。
- 核验：发布 **verified**（官方账号原帖）。

### ChatGPT 的 dot 获得专属邮箱；Grok Bot 例行任务改为可复用脚本

[@ChatGPT](https://x.com/ChatGPT/status/2132955232338424057) 宣布 Plus 用户可以为自己的 dot 设置专属邮箱地址；Plus、Pro 和 Business 用户可以让 dot 代发邮件，dot 也能接收他人邮件，但只会在用户许可或按事先指示时行动或回复，并默认抄送用户。另一边，[@bot](https://x.com/bot/status/2132945446033133958) 称 Grok Bot 通过 code mode 把例行任务转成可复用脚本，例行任务运行速度翻倍，复杂任务少用 30% token；马斯克转发称 "Grok @Bot upgrades"（[elonmusk](https://x.com/elonmusk/status/2132974018571681861)）。

- 原帖与互动：ChatGPT 约 19.5 万曝光、2,822 赞；bot 约 64.3 万曝光、9,437 赞。
- 核验：两项更新 **verified**（官方账号原帖）；速度与 token 节省为官方口径 **author-claim**。

### OpenAI：插件超过 2.5 万个，企业报告称领先公司更常用电脑操作智能体

[@OpenAIDevs](https://x.com/OpenAIDevs/status/2132935810953728406) 称，开发者社区和合作伙伴已为 ChatGPT 和 Codex 构建超过 2.5 万个插件，两个月前约为 5,000 个，并推出插件分析功能，更新插件扩展、发布和审核流程。[@OpenAI](https://x.com/OpenAI/status/2132901997800239446) 发布 Enterprise Signals 报告，称领先企业的团队经常使用浏览器或电脑操作智能体的比例是普通企业的 7 倍。

- 原帖与互动：OpenAIDevs 约 6.4 万曝光、745 赞；OpenAI 约 25.8 万曝光、2,641 赞。
- 核验：发布 **verified**（官方账号原帖）；统计数字为 OpenAI 自述 **author-claim**。
