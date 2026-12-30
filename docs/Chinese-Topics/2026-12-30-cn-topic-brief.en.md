---
title: 2026-12-30-CN-Topic-Brief
headline: MiniCPM-o 5.5 open-sourced · Shanghai AI plan 2.0 · Robbyant raises 6B yuan
type: x-cn-topic-brief
date: 2026-12-30
tags: [x-cn-topics, ai, minicpm, openbmb, shanghai, robbyant, gemini-4, mundus, hypa]
source: x.com (@OpenBMB, @hacken2006, @liuren, @vsnews_ai, @LotusDecoder, @Leslie1in, @WMQ_23, etc.), Hugging Face, Shanghai Municipal Government, National Business Daily, Alphabet 8-K
window: ~2026-12-29 08:00 to ~2026-12-30 08:00 (Asia/Shanghai)
generated: 2026-12-30T08:25:00+08:00
coverage: full
---
# Chinese AI Topic Brief (2026-12-30)

## Today's must-reads

### 1. ModelBest / OpenBMB open-sources MiniCPM-o 5.5, with Apache 2.0 weights for local deployment
- **What happened**: On December 29, OpenBMB announced that MiniCPM-o 5.5 is open source. It is a 35B-A3B mixture-of-experts model. The company describes native full-duplex behavior: listening, watching, and speaking while it reasons and calls tools. Official efficiency figures say memory fell from 42.4 GiB to 7.58 GiB, and P95 frame-level decision latency from 2.28s to 0.88s. The Hugging Face card says the weights and code are under Apache License 2.0. On December 23 it was mainly available through an API. Chinese posts add that GGUF, AWQ, and GPTQ weights are now offered, and that a 32GB Mac may need tool calling turned off. Those deployment notes come from secondary posts, not the release post itself.
- **Audience angle**: Chinese developers are asking whether the model can be used commercially and run on their own machines as a real-time multimodal agent. The license is on the model card. Whether memory and tool calling fit together still depends on the local setup.
- **Heat & sources**: [@OpenBMB](https://x.com/OpenBMB/status/2137930266375340216) (1,504 likes / 195 reposts / 1,152 bookmarks / 480k views); [@hacken2006](https://x.com/hacken2006/status/2137969515363483901); [@liuren](https://x.com/liuren/status/2138050472296759398); [Hugging Face model card](https://huggingface.co/openbmb/MiniCPM-o-5_5).
- **Verification**: `verified` (the release and Apache 2.0 license match the official post and the model card. Memory, latency, leaderboard scores, and machine-specific limits remain vendor or secondary claims).

### 2. Shanghai publishes “Molding Shanghai” 2.0, targeting 20,000 embodied robots in real settings by 2028
- **What happened**: On December 29, the Shanghai government published its plan for further advancing “模塑申城” and the intelligent economy. By 2028 it targets 85% agent adoption in key fields, 20,000 embodied intelligent robots in real-world use, more than 3,000 AI-related startups, and an AI industry above 850 billion yuan. The plan also calls for a frontier-model “攀峰” program on foundation models around 10 trillion parameters, plus world models and high-value corpora.
- **Audience angle**: These are policy targets, not completed deployments. Teams working on agents, embodied scenes, compute, or data can use the document to see where Shanghai may open scenarios and support next.
- **Heat & sources**: [@vsnews_ai](https://x.com/vsnews_ai/status/2137829163516010652); [@mmdd88032215](https://x.com/mmdd88032215/status/2137884106205852121) (5 likes / 766 views); [@Zekunnnnn](https://x.com/Zekunnnnn/status/2137912677775085784) (28 likes / 3,195 views); [Shanghai government text](https://www.shanghai.gov.cn/nw12344/20261229/05b8f85283d14f2388db7a39b6034ad9.html).
- **Verification**: `verified` (the targets and the “攀峰” program are in the published municipal document).

### 3. Robbyant closes a 6 billion yuan Series A for embodied-native foundation models
- **What happened**: On December 29, Robbyant (蚂蚁灵波) said it completed a Series A of 6 billion yuan, with more than 20 industrial and financial investors. National Business Daily reported that the funds will mainly go to embodied-native foundation models and commercial deployment. Founded in December 2024, the company aims at a general robot “brain,” and says it has worked with robot makers and integrators on industrial loading, cable handling, logistics sorting, and consumer services. It did not formally disclose a valuation.
- **Audience angle**: The round shows embodied foundation models can still raise large sums. Valuation, orders, and delivery scale are not public, so 6 billion yuan does not by itself show that commercial rollout is broad.
- **Heat & sources**: [@liuren](https://x.com/liuren/status/2137796806268317870) (2 likes / 723 views); [@Xcan99](https://x.com/Xcan99/status/2137926632677450213) (3 likes / 309 views); [National Business Daily](https://www.nbd.com.cn/articles/2026-12-29/4690028.html).
- **Verification**: `verified` (amount, investor count, and use of funds are in the media report. A post-money valuation above 20 billion yuan is attributed to people familiar with the matter and was not disclosed by the company).

### 4. Google's SEC filing confirms a test-environment intrusion and copied code from Gemini 4 Hydrogen and Carbon
- **What happened**: Alphabet's December 29 8-K says that on December 24–25 a standalone cloud testing environment was breached, and that an attacker used a vulnerability involving an employee credential to obtain copies of code from versions of Gemini 4 Hydrogen and Gemini 4 Carbon. In the Chinese discussion, [@LotusDecoder](https://x.com/LotusDecoder/status/2137955763360551061) pointed out that the filing says copies of code, and that weights were not necessarily taken.
- **Audience angle**: Chinese posts can slide from “code was copied” to “the model leaked.” What can be checked is the code copy. Weight or training-data theft has not been officially confirmed.
- **Heat & sources**: [@LotusDecoder](https://x.com/LotusDecoder/status/2137955763360551061) (84 likes / 20 bookmarks / 21k views); [@Polymarket](https://x.com/Polymarket/status/2137950229207064802) (11,470 likes / 1,081 bookmarks / 685k views); [Alphabet 8-K summary](https://tickdelta.com/company/GOOGL/filing/0001652044-26-000091).
- **Verification**: `verified` (the intrusion and the code copies are in the 8-K. Whether weights leaked is still unconfirmed).

## More topics

### 5. Mundus Dev, an open 3D world model, enters Chinese discussion; single-GPU and 8K claims are the publisher's
- **What happened**: On December 29, Sperid Labs released Mundus and a local version, Mundus Dev. The company says it can generate explorable 3D scenes from text, photos, or panoramas, produce an 8K scene in about 5 minutes, and run Dev on a single consumer GPU. Chinese posts began asking whether one 4090 is enough, and some said they had not tested it.
- **Audience angle**: For 3D content and game tooling, a local world model is worth a trial. Export quality and memory use do not yet have an independent evaluation.
- **Heat & sources**: [@speridlabs](https://x.com/speridlabs/status/2137957621554364627) (1,715 likes / 257 reposts / 2,130 bookmarks / 1.26M views); [@Leslie1in](https://x.com/Leslie1in/status/2137993737661804558); [@wxffyyds](https://x.com/wxffyyds/status/2137990457124942256); [Hugging Face](https://huggingface.co/speridlabs/mundus-dev).
- **Verification**: `author-claim` (the release is confirmed; speed, resolution, and single-GPU operation are the publisher's claims).

### 6. Tencent Hunyuan's Hypa connects a coding-agent harness to robot control
- **What happened**: Tencent Hunyuan released the research framework Hypa. It says the framework reuses a coding-agent harness, adds five robot tools, and lets coding agents help build simulation environments. Reported results: 34.0% to 64.7% on RoboDojo-Sim and RoboTwin 2.0, and 23% to 46% on an unseen robot. A Chinese recap also mentioned a lower per-task cost, which should be checked against the original material. The launch post is from 13:20 UTC on December 28, 21:20 Asia/Shanghai, and discussion continued on the 29th.
- **Audience angle**: A coding-agent harness being reused for robots suggests that tool interfaces may carry over to physical tasks. The numbers are lab benchmarks, not factory results.
- **Heat & sources**: [@TencentHunyuan](https://x.com/TencentHunyuan/status/2137539261385826754) (584 likes / 223 bookmarks / 74k views); [@WMQ_23](https://x.com/WMQ_23/status/2137857189381648895).
- **Verification**: `author-claim` (the release and benchmark numbers come from Tencent Hunyuan's post. No independent rerun was found).

### 7. A 365-byte controller on Unitree's pen-spinning task draws debate over skipping neural nets
- **What happened**: Jiayi Weng said he solved Unitree's pen-spinning task without a neural net, human demonstration, or external reward, using 365 bytes of Python while keeping generalization. He calls the method Heuristic Learning and says it was found with Astra 6.3 (max). The comparison point is Unitree's open-sourced Dex5-S pen-spinning skill, trained with reinforcement learning.
- **Audience angle**: Readers following robots and agents want to know whether a short code policy can replace a trained policy. So far there is only the author's demo.
- **Heat & sources**: [@Trinkle23897](https://x.com/Trinkle23897/status/2137789994047852852) (3,122 likes / 355 reposts / 2,093 bookmarks / 570k views).
- **Verification**: `author-claim` (the method and demo are the author's. No independent reproduction was found).
