---
title: 2026-12-14-X Chinese Topic Brief
headline: Chinese takes on OpenAI math manuscripts · flagship open-weight window · RobotSkills
type: x-cn-topic-brief
date: 2026-12-14
tags: [x-cn, topic-brief, openai, math, riemann, open-weights, deepseek, unitree, robotskills, minimax]
source: x.com (@gigitlm, @WWTLitee, @ruiwentest, @Mikewake2000, @wc8880, @Fomoooomi, @SolhawkGo, @VedaAI00, @klarkxy and others)
window: 2026-12-13 08:00 to ~2026-12-14 08:10 (Asia/Shanghai)
generated: 2026-12-14T08:20:00+08:00
coverage: full
---
# X Chinese Topic Brief (2026-12-14)

The hottest AI topic on the Chinese timeline over the past 24 hours was the 12 math manuscripts OpenAI posted to its openai/math repository, which several Chinese accounts unpacked in long threads. There was also plenty of discussion of Chinese flagship models launching without open weights and releasing them later, plus developer tools such as DeepSeek Harness and Unitree's robot skill library.

## Today's must-reads

### OpenAI math manuscripts: Chinese accounts walk through ERH, the abc conjecture and the Lean checks

After OpenAI researcher Dan Roberts announced a "transcendent update" to the math repo early on Dec 13 ([original](https://x.com/danintheory/status/2131803672946630736), ~2.69M impressions, 7,281 likes), Chinese accounts began systematic breakdowns. [gigitlm](https://x.com/gigitlm/status/2131982376561410332) says OpenAI posted 12 math manuscripts on GitHub on Dec 12 local time, from an unreleased internal model, covering the extended Riemann hypothesis as well as the abc conjecture and Schanuel's conjecture; the post relays MIT's Andrew Sutherland as saying the formalized proofs of the extended Riemann hypothesis and the classical abc conjecture both passed machine checks, but a machine can only confirm that the statement written in Lean was derived, not that it is the mathematical result the manuscript claims. [WWTLitee](https://x.com/WWTLitee/status/2132025756033376550) highlights the explicit abc bound and the 145-page generalized Riemann hypothesis paper as the most striking items, and stresses that these are "preprints claiming proofs, not theorems stamped by the mathematical community." [ruiwentest](https://x.com/ruiwentest/status/2132152891519488093) notes the batch also touches problems such as the Vojta conjecture, says Sutherland's check passed all ERH-related proofs and the formalized abc proof itself with only one auxiliary result erroring in the comparison tool, and reminds readers that passing machine checks is not formal acceptance by mathematicians.

- Source & engagement: gigitlm ~450 impressions; WWTLitee ~861 impressions; ruiwentest ~172 impressions.
- Verification: Manuscript release **verified**; Lean check results are outside mathematicians' checks relayed by users, **author-claim**; whether the proofs ultimately stand is **unverified**, with no peer-review outcome yet.

### Chinese flagships "API first, open weights later": the timeline debates open-source timing and the DeepSeek exception

An Artificial Analysis post from Dec 11 ([original](https://x.com/ArtificialAnlys/status/2131416411432173963), ~72k impressions) tallies that MiniMax-M4, Kimi K3.1 Pro, Qwen4 Max, Step 5 and GLM-5.4 all launched without open weights, which followed 10 days to ~3.5 weeks later under tightening licenses, while DeepSeek V4.1 Flash shipped under MIT. It sparked Chinese discussion on Dec 13: [Mikewake2000](https://x.com/Mikewake2000/status/2132052759612662034) writes that of the former first tier of open Chinese models, only DeepSeek V4.1 Flash is left; [willwang_xx](https://x.com/willwang_xx/status/2132128414073069916) describes the paid-API-then-open-weights cadence as a "theatrical window" period; [wc8880](https://x.com/wc8880/status/2132146895497957806) and [gimcall](https://x.com/gimcall/status/2132135706512519637) also shared and discussed the trend.

- Source & engagement: Mikewake2000 ~18.6k impressions, 64 likes; wc8880 ~5,605 impressions; gimcall ~4,601 impressions.
- Verification: AA tally **verified** (AA official account); Chinese commentary **author-claim**.

### Checkpoint forensics update: Blackwell fingerprints in six Chinese labs' models, relayed in Chinese with pushback

Former OpenAI researcher willdepue posted a checkpoint forensics update early on Dec 13 ([original](https://x.com/willdepue/status/2131865781931753511), ~307k impressions, 1,532 likes), saying two more labs were found on top of the earlier four, for six Chinese AI labs that initialized models on export-controlled Blackwell, and claiming direct evidence of Blackwell clusters inside mainland China. Chinese relay [Fomoooomi](https://x.com/Fomoooomi/status/2132117083882193276) lists DeepSeek, Moonshot, MiniMax, Ant Group, Tencent and Alibaba, and relays the estimate of ~126,000 datacenter Blackwell GPUs accessible to Chinese operators, 27,000–40,000 of them on the mainland. [MyDaebakCafe](https://x.com/MyDaebakCafe/status/2131894852887441435) argues the method cannot establish what it claims.

- Source & engagement: Fomoooomi ~471 impressions.
- Verification: Researcher-published forensics **author-claim**; method disputed.

## More topics

### DeepSeek Harness 0.3 release candidate: background Computer Use, office-platform connectors, Git plugins

DeepSeek Harness shipped the v0.3.0-rc.1 pre-release. [kris_zxw](https://x.com/kris_zxw/status/2131933103065293230) says it brings background mouse/keyboard, drag and cross-desktop/window operation, connectors for Linear, Notion, Feishu, WeCom and DingTalk, and a new code review page; [linfeng733](https://x.com/linfeng733/status/2131984414091727355) says plugins can be installed directly from Git repos, including private ones, and mentions QQ, Telegram and Feishu bot integrations. It matters for developers who want to wire agents into Chinese office software.

- Source & engagement: kris_zxw ~112 impressions, 5 likes.
- Verification: Feature descriptions come from user relays linking the official release page, **author-claim**.

### Unitree open-sources RobotSkills: driving robots with Codex / Claude Code, real-robot validation still pending

Unitree open-sourced RobotSkills on Dec 11, and developers kept discussing it on Dec 13. According to [VedaAI00](https://x.com/VedaAI00/status/2132078237039968368) and [hippo_7213](https://x.com/hippo_7213/status/2132083122745249940), RobotSkills splits capabilities into skill folders with SKILL.md files; the agent reads the skill description and generates tool calls. Coding agents such as Codex and Claude Code can drive robots including R1-D, R1-7a and G1-D, under Apache 2.0, in the unitreerobotics/unitree_robotskills repository. [JaywithyaJ](https://x.com/JaywithyaJ/status/2132080602715414756) notes that six R1-D household skills still await end-to-end real-robot validation.

- Source & engagement: VedaAI00 ~815 impressions.
- Verification: Release and features from community relays, **author-claim**; the pending-validation caveat also comes from a user post.

### Google Harness² spreads on the Chinese timeline: keep the model, change the harness

[SolhawkGo](https://x.com/SolhawkGo/status/2132211403616563703) explains that Google Research's Harness² lets an agent tune its own harness the way models are trained: weights stay fixed while the agent reads execution traces and rewrites its system prompt, memory, tool guidance, subagents and skills, keeping changes that work. The post says GLM-5 gained 11.8 points on a legal benchmark and that the project is open source.

- Source & engagement: SolhawkGo ~379 impressions.
- Verification: Mechanics and numbers from a community explainer, **author-claim**.

### MiniMax plan adds DeepSeek Flash; user measures ~0.5x the official API

[klarkxy](https://x.com/klarkxy/status/2132132043870138403) says the MiniMax plan now includes DeepSeek Flash, and that in their own testing each call consumed about 0.5x what the official API charges, calling it a rare half-price deal.

- Source & engagement: ~10.3k impressions, 54 likes.
- Verification: Personal test, **author-claim**, not checked against official pricing.

### Claimed qwen4-air spec table appeared in a GitHub PR, then deleted

[OLDPANN](https://x.com/OLDPANN/status/2132127151897850268) claims a spec table for a model named qwen4-air appeared in a GitHub PR and was later deleted. No official confirmation.

- Source & engagement: ~1,086 impressions.
- Verification: **unverified**.
