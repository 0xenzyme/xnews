---
title: 2026-12-14-中文热点话题简报
headline: OpenAI 数学手稿中文讨论 · 旗舰开源窗口期 · 宇树 RobotSkills
type: x-cn-topic-brief
date: 2026-12-14
tags: [x-cn, topic-brief, openai, math, riemann, open-weights, deepseek, unitree, robotskills, minimax]
source: x.com（@gigitlm、@WWTLitee、@ruiwentest、@Mikewake2000、@wc8880、@Fomoooomi、@SolhawkGo、@VedaAI00、@klarkxy 等）
window: 2026-12-13 08:00 至 2026-12-14 约 08:10（Asia/Shanghai）
generated: 2026-12-14T08:20:00+08:00
coverage: full
---
# 中文热点话题简报（2026-12-14）

中文 AI 圈这 24 小时最热的话题，是 OpenAI 在 openai/math 仓库公开的 12 篇数学手稿，多个中文账号用长帖做了梳理。国产旗舰"先不开源、过段时间再放权重"的做法，以及 DeepSeek Harness、宇树机器人技能库等开发者工具，也有不少讨论。

## 今日必读

### OpenAI 数学手稿：中文圈梳理 ERH、abc 猜想与 Lean 验证结果

OpenAI 研究员 Dan Roberts 在 12 月 13 日凌晨发帖宣布 math 仓库"transcendent update"（[原帖](https://x.com/danintheory/status/2131803672946630736)，约 269 万曝光、7,281 赞）后，中文账号开始系统整理。[@gigitlm](https://x.com/gigitlm/status/2131982376561410332) 梳理说，OpenAI 当地时间 12 月 12 日在 GitHub 放出 12 篇数学手稿，出自一个未公开的内部模型，除扩展黎曼猜想外还有 abc 猜想、Schanuel 猜想；该帖转述 MIT 的 Andrew Sutherland 复核后的说法：扩展黎曼猜想和经典 abc 猜想的形式化证明都通过了机器检查，但机器只能确认 Lean 里写下的命题被推出来了，确认不了这些命题就是手稿声称的数学结论。[@WWTLitee](https://x.com/WWTLitee/status/2132025756033376550) 指出，这批手稿中最引人注目的是 abc 猜想的显式界和那篇 145 页的广义黎曼猜想论文，并强调它们是"提出证明主张的预印本，不是数学界已经盖章的定理"。[@ruiwentest](https://x.com/ruiwentest/status/2132152891519488093) 列出同批手稿还涉及 Vojta 猜想等难题，称 Sutherland 检查中扩展黎曼猜想相关证明全部通过，abc 猜想本身的形式化证明也通过了全部检查，只有一个附属结论在比对工具上报错，并提醒机器检查通过不等于数学界已正式认可。

- 原帖与互动：gigitlm 约 450 曝光；WWTLitee 约 861 曝光；ruiwentest 约 172 曝光。
- 核验：手稿公开 **verified**；Lean 检查结果为外部数学家的检查，经用户转述 **author-claim**；证明是否最终成立 **unverified**，尚无同行评审结论。

### 国产旗舰"先 API、后开源"：中文圈讨论开源节奏与 DeepSeek 例外

Artificial Analysis 12 月 11 日的分析（[原帖](https://x.com/ArtificialAnlys/status/2131416411432173963)，约 7.2 万曝光）统计，MiniMax-M4、Kimi K3.1 Pro、Qwen4 Max、Step 5、GLM-5.4 发布时都没有开放权重，之后 10 天到约 3.5 周才放出，许可证也在收紧，而 DeepSeek V4.1 Flash 以 MIT 协议发布。这条分析在 12 月 13 日引发中文讨论：[@Mikewake2000](https://x.com/Mikewake2000/status/2132052759612662034) 写道"一年前国产旗舰都在发布当天直接公开权重，现在只剩DeepSeek V4.1 Flash"；[@willwang_xx](https://x.com/willwang_xx/status/2132128414073069916) 用"院线窗口期"形容先收费 API、后开源权重的节奏；[@wc8880](https://x.com/wc8880/status/2132146895497957806) 和 [@gimcall](https://x.com/gimcall/status/2132135706512519637) 也转发讨论了这一趋势。

- 原帖与互动：Mikewake2000 约 1.9 万曝光、64 赞；wc8880 约 5,605 曝光；gimcall 约 4,601 曝光。
- 核验：AA 统计 **verified**（AA 官方账号）；中文解读 **author-claim**。

### 权重取证更新：六家中国实验室模型出现 Blackwell 指纹，中文圈转发并有质疑

前 OpenAI 研究员 willdepue 在 12 月 13 日清晨发布 checkpoint forensics 更新（[原帖](https://x.com/willdepue/status/2131865781931753511)，约 30.7 万曝光、1,532 赞），称在此前四家的基础上又发现两家，共六家中国 AI 实验室用受出口管制的 Blackwell 初始化模型，并称有 Blackwell 集群位于中国大陆的直接证据。中文转述 [@Fomoooomi](https://x.com/Fomoooomi/status/2132117083882193276) 列出 DeepSeek、月之暗面、MiniMax、蚂蚁、腾讯、阿里，并转述其估算：中国运营方可用的数据中心 Blackwell 约 12.6 万张，其中 2.7 万到 4 万张在大陆。[@MyDaebakCafe](https://x.com/MyDaebakCafe/status/2131894852887441435) 则发文质疑这种方法得不出它声称的结论。

- 原帖与互动：Fomoooomi 约 471 曝光。
- 核验：研究者自行发布的取证分析 **author-claim**，方法有争议。

## 更多话题

### DeepSeek Harness 0.3 候选版：后台 Computer Use、办公平台接入、Git 插件

DeepSeek Harness 放出 v0.3.0-rc.1 预发布。[@kris_zxw](https://x.com/kris_zxw/status/2131933103065293230) 称这次打通了后台键鼠、拖拽、跨桌面与窗口操作，接入 Linear、Notion、飞书、企业微信、钉钉，并新增代码审阅页面；[@linfeng733](https://x.com/linfeng733/status/2131984414091727355) 称插件可以直接从 Git 仓库安装，包括私有仓库，还提到 QQ、Telegram、飞书机器人接入。对想把智能体接进国内办公软件的开发者，这是值得关注的更新。

- 原帖与互动：kris_zxw 约 112 曝光、5 赞。
- 核验：功能描述来自用户转述，附官方更新页链接 **author-claim**。

### 宇树开源 RobotSkills：用 Codex / Claude Code 驱动机器人，真机验证仍有缺口

宇树 12 月 11 日开源 RobotSkills，开发者在 12 月 13 日继续讨论。按 [@VedaAI00](https://x.com/VedaAI00/status/2132078237039968368) 和 [@hippo_7213](https://x.com/hippo_7213/status/2132083122745249940) 的介绍，RobotSkills 把能力拆成带 SKILL.md 的技能文件夹，智能体读取技能说明后生成工具调用；Codex、Claude Code 等编程智能体可以驱动 R1-D、R1-7a、G1-D 等机型，采用 Apache 2.0 协议，仓库为 unitreerobotics/unitree_robotskills。[@JaywithyaJ](https://x.com/JaywithyaJ/status/2132080602715414756) 提醒，其中 6 项 R1-D 家庭生活技能仍待端到端真机验证。

- 原帖与互动：VedaAI00 约 815 曝光。
- 核验：开源事实与功能描述来自社区转述 **author-claim**；"待真机验证"的提醒同样来自用户帖。

### Google Harness² 在中文圈传播：不改模型，改 harness

[@SolhawkGo](https://x.com/SolhawkGo/status/2132211403616563703) 介绍，Google Research 的 Harness² 让智能体像训练模型一样调整自己的 harness：模型权重保持不变，智能体读取执行轨迹，改写系统提示词、记忆、工具说明、子智能体和 skills，再保留有效改动。帖子称在法律基准上 GLM-5 提升 11.8 分，项目已开源。

- 原帖与互动：SolhawkGo 约 379 曝光。
- 核验：机制与数字来自社区解读 **author-claim**。

### MiniMax 套餐接入 DeepSeek Flash，用户实测约官方 API 的 0.5 倍

[@klarkxy](https://x.com/klarkxy/status/2132132043870138403) 称 MiniMax 的套餐里加入了 DeepSeek Flash，自己实测每次调用消耗约为官方 API 的 0.5 倍，认为这是少见的"按半价算"。

- 原帖与互动：约 1.0 万曝光、54 赞。
- 核验：个人实测 **author-claim**，未与官方计价核对。

### 据称 GitHub PR 中出现 qwen4-air 参数表后被删除

[@OLDPANN](https://x.com/OLDPANN/status/2132127151897850268) 称，一个 GitHub PR 中出现了名为 qwen4-air 的模型参数表，之后被删除。没有官方确认。

- 原帖与互动：约 1,086 曝光。
- 核验：**unverified**。
