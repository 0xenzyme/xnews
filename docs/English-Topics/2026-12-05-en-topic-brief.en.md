---
title: 2026-12-05-X English Topic Brief
headline: Qwen4-35B-A3B open weights · Juice-1 design model · Anthropic loss curve
type: x-en-topic-brief
date: 2026-12-05
tags: [x-en-topic-brief, ai, qwen, qwen4, juice-1, magicpath, anthropic, loss-curve, gemini-decisions-api]
source: x.com (@Alibaba_Qwen, @skirano, @AnthropicAI, @GoogleAIStudio, @arena, @testingcatalog)
window: 2026-12-04 08:00 to 2026-12-05 08:00 (Asia/Shanghai)
generated: 2026-12-13T22:30:00+08:00
coverage: partial
---
# X English Topic Brief (2026-12-05)

Three citable items led the English timeline: Alibaba open-weighted Qwen4-35B-A3B (~3.78M impressions), MagicPath CEO Pietro Schirano introduced Juice-1, which he called "the first design taste model" (~4.97M impressions, 51k bookmarks), and Anthropic chief scientist Jared Kaplan shared Anthropic's own pretraining loss curve (~8.3M impressions). Google AI Studio also posted a getting-started guide for the Gemini Decisions API.

## Today's must-reads

1. **Qwen4-35B-A3B released as open weights under Apache 2.0.** [Alibaba_Qwen launch post](https://x.com/Alibaba_Qwen/status/2128672205282435077) (Dec 4, 10:06 Shanghai) describes a native multimodal MoE with 35B total and 3B activated parameters and a native 1M-token context. Alibaba says it outperforms dense Qwen3.8-27B and matches Qwen3.8-Flash-Next at about one-third the size, with stronger agentic performance on long-document analysis, enterprise knowledge bases, and edge deployment, and that it runs on a single GPU when quantized. Follow-up posts thanked day-0 partners including [vLLM](https://x.com/Alibaba_Qwen/status/2128692155116143073), Ollama, Hugging Face, Unsloth, and SGLang. Heat: ~3.78M impressions, 24,041 likes, 8,316 bookmarks. Verification: release and specs **verified** (official post); capability comparisons are Alibaba's own claims.

2. **MagicPath introduces Juice-1, a "design taste model."** [skirano](https://x.com/skirano/status/2128907172826288167) (Dec 5, 01:39 Shanghai) says Juice "was trained to reason and work like a designer" and that on MagicPath's benchmark it "consistently outperforms frontier models like Opus, Fable, Astra, and Gemini 4." A secondary write-up by [ClewlightAI](https://x.com/ClewlightAI/status/2129238810470875547) adds that Schirano calls it a ~27B model, offered as a research-preview app, an API, and a plugin/skill for coding agents, billed in prepaid credits; the benchmark, Slop Off, is internal, its judge model is not offered for others to rerun, and no public weights download was found. Heat: ~4.97M impressions, 41,305 likes, 51,350 bookmarks. Verification: launch **verified** (author's own post); "beats frontier models" is **author-claim**.

3. **Anthropic shares its pretraining loss curve.** [AnthropicAI](https://x.com/AnthropicAI/status/2128932614069444731) (Dec 5, 03:21 Shanghai) says that after OpenAI's @merettm shared the pretraining loss trend for OpenAI models, Anthropic CSO Jared Kaplan is sharing Anthropic's, and discusses the advantages and drawbacks of loss as a measure for pacing the frontier. Heat: ~8.3M impressions, 20,212 likes, 6,936 bookmarks. Verification: **verified**.

## More topics

- **Qwen relays Artificial Analysis: "most intelligent under 150B."** [Thanks post](https://x.com/Alibaba_Qwen/status/2128689014370918506), ~91.7k impressions, 1,598 likes. Verification: post **verified**; the ranking is Qwen quoting AA, and the AA original was not opened.
- **Arena: Qwen4-35B-A3B on the open-source Pareto frontier for Code and Agent Arena.** [arena](https://x.com/arena/status/2128919828627144938) says it is +43 points over GPT-5.6 Luna and +233 over Claude Haiku 4.5 in Code Arena: WebDev, and +37 over GPT-5.6 Luna on the Agent Arena Index, at lower cost in each (~2.3k impressions). A second [Arena details post](https://x.com/arena/status/2128919833559654436) lists Qwen Cloud pricing at $0.06 per million input tokens and $0.48 per million output tokens. Verification: Arena official account **verified**.
- **DesignArena demo.** [Intelligence_ai](https://x.com/Intelligence_ai/status/2128771120832922106) (~23.5k impressions, 283 likes) gave Qwen4-35B-A3B and Qwen3.6-35B-A3B the same scooter-game prompt; it says the new model built a playable game in under 2 minutes and was 1.4x cheaper and 1.1x faster for this example. Verification: **author-claim**.
- **Design Creativity Bench.** [Kombaico](https://x.com/Kombaico/status/2128851826481180677) says Qwen4-35B-A3B leads all open-weight models there and is 97% cheaper and 3.3x faster than Kimi K3.1 Pro (~607 impressions). Verification: **author-claim**.
- **Gemini Decisions API guide.** [GoogleAIStudio](https://x.com/GoogleAIStudio/status/2128941754313269431) (~643k impressions, 3,477 likes, 3,094 bookmarks) lists calibrated yes/no, choice, and rubric scores (up to 1,000 per call), 50–100 ms compute, $0.10 per million input tokens and $0 output, and multimodal input including PDFs. Verification: **verified**.
- **Daily digest: OpenAI revenue stall.** [testingcatalog, Dec 4](https://x.com/testingcatalog/status/2128774525080719472) (~35.6k impressions, 119 likes) cites WSJ that OpenAI's annualized revenue stalled at about $50B in November, roughly 20% below its internal Q4 target; it also lists MiniMax M4 (2.74T-parameter MoE, 66B active, weights later). Verification: **author-claim**.
