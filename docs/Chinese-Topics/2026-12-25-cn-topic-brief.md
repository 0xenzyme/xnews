---
title: 2026-12-25-X中文热点简报
headline: 腾讯混元与蚂蚁双开源 · Alma 全端开源 · 浙大 INTACT-Zero 争议
type: x-cn-topic-brief
date: 2026-12-25
tags: [x-cn-topics, ai, tencent, hy4-1-flash, ant-group, agent-venus, alma, yetone, intact-zero, jepa, minimax, bunny, harness, deepseek, kimi, gsc-mcp]
source: x.com（@TencentHunyuan、@TencentAI_News、@yetone、@dotey、@xulijian1994、@c16888、@TiagerBao、@stan_info、@Edison_aware、@VedaAI00、@shawnancy1015、@rustybrick、@Aetherius521 等）与 Hugging Face
window: 2026-12-24 约 08:00 至 2026-12-25 约 08:00（Asia/Shanghai）
generated: 2026-12-25T08:15:00+08:00
coverage: full
---
# X 中文热点简报（2026-12-25）

## 今日必读

### 1. 腾讯混元开源 Hy4.1 Flash：220B/12B 激活多模态 MoE、OSWorld 2.1 74.9%，vLLM / SGLang 首日适配
- **发生了什么**：腾讯混元在 Hugging Face 公开 Hy4.1 Flash 权重（含 BF16 与官方 INT4），总参数 220B、激活 12B，支持图文输入与 1M 上下文窗口。官方称其将 WorkBuddy 框架纳入强化学习闭环，大幅强化了 PPT/文档/表格编辑、单轮前端（SVG、2D 动效、Code2Img）以及电脑操作能力，在 OSWorld 2.1 达到 74.9%（较 Hy4 Flash 提升 6.8 个百分点）；API 同步登陆 OpenRouter、OpenCode、Hermes Agent 与腾讯云 TokenHub，定价 $0.07/M 输入、$0.281/M 输出，vLLM 与 SGLang 首日即提供支持。
- **中文受众视角**：中文开发者一面关注「12B 激活就能把控电脑打到 74.9%」的高性价比定位与自带 INT4 权重，一面也在讨论腾讯模型一贯「发得扎实但社区声量不如阿里/DeepSeek/Kimi」的传播落差，以及大型 MaaS 场景下的 Tencent Hy License 授权条款。
- **热度与互动**：官方发布 [@TencentHunyuan](https://x.com/TencentHunyuan/status/2135963306020180200)（2.81K 赞 / 159.5K 浏览）、[@TencentAI_News](https://x.com/TencentAI_News/status/2135956130430157126)（1.47K 赞 / 132K 浏览）；中文技术解读 [@TiagerBao](https://x.com/TiagerBao/status/2136246705876279417)；权重仓库 [Hugging Face: tencent/Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash)
- **核验**：`verified`（Hugging Face 权重仓与 vLLM/SGLang 适配已核实）；OSWorld 2.1 分数与架构细节解读属 `author-claim`。

### 2. 蚂蚁 inclusionAI 平安夜开源 Agent-Venus 系列（35B/A3B Apache 2.0 + 125B/A6B）
- **发生了什么**：蚂蚁 inclusionAI 团队同日放出两款开源智能体模型：较小尺寸的 `Agent-Venus-35BA3B`（总参 35B、激活 3B）采用 Apache 2.0 协议，官方 vLLM 示例单卡即可启动并支持 256K 上下文与自动工具调用；更大尺寸的 125B（激活 6B）版本主打工具、文件、浏览器与桌面操作，官方自评 20 项基准拿下 17 项第一，但采用社区许可且示例需要 4 卡部署。此外团队还同步发布了基于模型融合的 0.8B 轻量模型 `Uni-Merge-Qwen3.5-0.8B-General-10in1`（Apache 2.0）。
- **中文受众视角**：接棒前一日智谱 GLM-5.4 与今日腾讯 Hy4.1 Flash，平安夜国产开源形成「三家齐发」节奏；对中小开发者而言，`Agent-Venus-35BA3B` 的「单卡可跑 + Apache 2.0 商用无门槛」比 125B 旗舰更具即刻落地价值。
- **热度与互动**：中文开发者实测与许可拆解 [@c16888](https://x.com/c16888/status/2136061232050516362)、[@imalankai](https://x.com/imalankai/status/2136056764928004201)、[@chenYijl](https://x.com/chenYijl/status/2136223964985008636)；模型仓库 [Hugging Face: inclusionAI/Agent-Venus-35BA3B](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)
- **核验**：`verified`（`inclusionAI/Agent-Venus-35BA3B` Hugging Face 页面已确认可访）；125B 版本「20 项基准 17 项第一」为 `author-claim`。

### 3. yetone 以 MIT 协议全端开源 Alma：本地优先、跨平台 AI Agent 工作台
- **发生了什么**：Magpie 作者、独立开发者 `@yetone` 宣布将本地优先 AI Agent 工作台 Alma 全端开源，采用宽松的 MIT 协议，一次性放出桌面端（Go）、iOS（Swift）、Android（Kotlin）与服务端（Go）代码。社区体验将其概括为「多模型管理 + Claude Code / Codex 执行能力 + Swarm 多 Agent 协作 + 手机远程控制」的一体化个人工作台。
- **中文受众视角**：中文独立开发者与重度 Agent 用户对 Alma 关注已久，MIT 全端开源被视为「圣诞节第一份硬核礼物」，既可直接自托管使用，也能拆解其多端同步与 Swarm 调度架构作为二次开发底座。
- **热度与互动**：作者官宣 [@yetone](https://x.com/yetone/status/2136138336209432857)（1.77K 赞 / 157 转发 / 98.6K 浏览）；中文圈推荐 [@xulijian1994](https://x.com/xulijian1994/status/2136146586988351848)（87 赞 / 9.4K 浏览）、[@dotey](https://x.com/dotey/status/2136169009112404176)（65 赞 / 11.6K 浏览）
- **核验**：`verified`（作者本人原帖与多位社区开发者转发确认）；完整构建与移动端编译体验待进一步实测。

### 4. 浙大 RoboParty Lab 开源 18M 参数机器人策略 INTACT-Zero：Sim2Real 演示引爆「JEPA 到底贡献多少」技术复现争议
- **发生了什么**：浙江大学 RoboParty Lab 博士生孙俊涵（Junhan Sun）团队发布仅有 18M 参数的机器人控制策略 INTACT-Zero，完全在仿真环境训练即驱动实体机械臂完成拔插马克笔、合上 AirPods 盒与双臂拧魔方等高接触闭环操作。发布迅速在中文具身智能圈引发热议，但随后出现两极技术反馈：一方面被赞边缘端部署成本极低，另一方面有开发者复现其底层 JEPA 世界模型代码后指出「论文数字真实，但训练配方非常脆弱，且 JEPA 承担的作用远比『彻底解决』更窄」，亦有同行质疑 Zero-Shot Sim2Real 中 JEPA 与前序框架 RoboRAS 的各自贡献比例。
- **中文受众视角**：具身智能是 2026 年中文技术圈最容易出现「演示惊艳 vs 复现翻车」的赛道，这场从演示刷屏到 24 小时内独立复现拆解的快速交锋，为关注低成本 Sim2Real 的工程师提供了宝贵的冷静视角。
- **热度与互动**：中文传播与讨论 [@zhang_baoqing](https://x.com/zhang_baoqing/status/2135895464398782795)（30 赞 / 75.5K 浏览）、[@VedaAI00](https://x.com/VedaAI00/status/2135914450821779819)（26 赞）；独立复现 [@stan_info](https://x.com/stan_info/status/2135976592228884958)（49 赞 / 9K 浏览）；技术质疑 [@Edison_aware](https://x.com/Edison_aware/status/2135994766290801082)（12 赞 / 4.5K 浏览）
- **核验**：`author-claim`（演示传播、独立复现结论与质疑观点均来自各方自述，需待更多第三方真机复现交叉印证）。

## 更多话题

- **MiniMax 常驻 AI 管家 Bunny 的 Agent Harness 经验长文**：宝玉（`@dotey`）强推 MiniMax 团队总结常驻 AI 工作管家 Bunny 的 Harness 工程实践文章，称其硬核程度堪比 arXiv 论文，建议与 Anthropic《Building always-on agents》对照精读，为做长驻后台 Agent 的中文开发者提供了系统框架参考（227 赞 / 47 转发 / 13K 浏览，`verified` 推荐帖与文章存在，实践效果属 `author-claim`，原帖：[@dotey](https://x.com/dotey/status/2136185308425142331)）。
- **Kimi K3.2 Flash 猫榜出分与 DeepSeek V4.1 Flash 对比**：社区整理显示 Kimi K3.2 Flash 在猫榜逻辑中位分 45.50（低于 K3.1 Pro 与 DeepSeek V4.1 Flash 1214 的 59.07），但在 Arena 前端榜拿下全球第六；而同日英文圈又曝出 DeepSeek V4.1 Flash 在 DeepSWE 1.1 自动评分 79% 但人工核查真实通过率仅 30% 的反转，提醒开发者对不同榜单的侧重点保持清醒（20 赞 / 4.2K 浏览，`author-claim`，原帖：[@xulijian1994](https://x.com/xulijian1994/status/2136130965374444016)、[@abeirami](https://x.com/abeirami/status/2136190397881979235)）。
- **Google Search Console 官方 MCP 现身即传下线**：中文出海 SEO 开发者 `@shawnancy1015` 实测 Google 悄然上线的 Search Console MCP 端点并确认握手返回 200；但随后外媒报道 Google 的 John Mueller 暗示该端点尚未正式就绪、将很快下线，出海站长切勿将其接入生产脚本（`verified` 社区实测与媒体报道，下线时间属 `unverified`，原帖：[@shawnancy1015](https://x.com/shawnancy1015/status/2136031635518751128)、[@rustybrick](https://x.com/rustybrick/status/2136204139575001532)）。
- **微软用 AI 一周重写 Win11 照片应用前端引发吐槽**：中文技术圈转发微软博文称 Win11 内置照片应用大部分前端代码已由 AI 在黑客松起步快速生成，底层仍为 WebView2，引发开发者对「高喊原生化却用 AI 速搓 WebView2」的工程取舍讨论（`author-claim`，原帖：[@Aetherius521](https://x.com/Aetherius521/status/2136243252835864875)）。
