---
title: 2026-11-28-X 中文热点简报
headline: Kimi 科研额度 · 混元翻译 GGUF · Octop 工作区
type: x-cn-topic-brief
date: 2026-11-28
tags: [x-cn-topic-brief, ai, kimi, moonshot, science-credits, tencent, hunyuan, hy-mt3, octop, deepseek, zhihu, google-cloud, distillation, glm-5.2, qwen3, gemma3]
source: x.com（@Kimi_Moonshot、@TencentHunyuan、@TencentAI_News；中文讨论帖；另引 kimi.com、huggingface.co、IT之家等转述）
window: 2026-11-27 08:00 至 2026-11-28 08:00（Asia/Shanghai）
generated: 2026-11-28T08:45:00+08:00
coverage: partial
---
# X 中文热点简报（2026-11-28）

今天中文侧的硬新闻，主要来自两家公司的官方帖：月之暗面推出 Kimi 科研支持计划，入选项目最高约 15 万元 API 额度；腾讯把 Hy-MT3 做成可本地跑的 GGUF，并更新开源工作区 Octop。中文原创讨论整体热度不高。DeepSeek 网页和 App 灰度展示「本轮消耗额度」、以及与知乎的内容检索合作，多见媒体转述，官方 X 账号本期没有发声。

## 今日必读

1. **Kimi for Science：最高约 15 万元 API 额度，12 月 8 日截止**（见 Daily 第 2 节）。中文角度：官方中文页与高校通知均写「最高 15 万元人民币额度、约 70 亿 token，不是现金资助」，面向自然科学、工程和交叉学科，博士生也可申请。它和昨天「K4 可能延期」的讨论叠在一起，更像是把现有模型能力开放给科研，而不是在回应档期传闻。热度：约 19.2 万曝光、2,796 赞、962 收藏。状态：可起草；计划与截止日 verified，额度数字以项目页为准。

2. **混元 Hy-MT3-30B-A3B 官方 GGUF：102 语、3B 激活、可跑 llama.cpp**（见 Daily 第 2 节）。中文角度：权重 11 月 24 日已开源，本期是官方量化包，对要在本地做游戏汉化、OCR 翻译的人更直接。官方自测称非思考模式超过评过的开源和国内旗舰，并接近闭源思考模型，需自行验证。热度：约 6.9 万曝光、1,042 赞、581 收藏。状态：可起草；上架 verified，跑分 author-claim。

3. **腾讯云 Octop：把 Claude Code、Codex 收进可集群的开源工作区**（见 Daily 第 2 节）。中文角度：不是新的编码模型，而是托管和调度层，带 Helm、共享 Postgres、故障转移和本地目录模式。热度：低（约 6,791 曝光、72 赞）。状态：可起草；功能介绍为官方帖，verified；生产可用性未测。

## 更多话题

- **DeepSeek 灰度展示单轮 Token 消耗，并与知乎做内容检索。** 中文媒体和低互动帖称，11 月 26 日起部分网页端/App 用户在一轮对话后能看到缓存命中、输出 token 和按闲时 API 价估算的费用，个人聊天仍显示免费；另有转述称知乎内容已接入 DeepSeek 检索，并提及知乎此前的投资公告。热度：低。核验：未见 DeepSeek 官方 X 帖，属媒体与用户转述，author-claim / unverified。
- **谷歌云文档支持开源模型蒸馏微调。** 教师模型写的是 GLM 5.2 MaaS，学生是 Qwen 3 与 Gemma 3 多个尺寸。有帖把它和 OpenAI、Anthropic 的反蒸馏措施对比。热度：低。核验：文档存在，verified；这不是一次高调产品发布，也不是在教人蒸馏闭源 Gemini。
- **昨日线索余波。** GLM-5.5 / Kimi K4 延期、出口管制和蒸馏限制仍有转帖，但没有新的官方回应。核验：仍是此前的路透匿名信源，unverified。
