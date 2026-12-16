---
title: 2026-12-16-X Chinese Topic Brief
headline: Apple Intelligence in China with Qwen · DeepSeek 1214 independent eval · ZJU JEPA supervisor screenshot
type: x-cn-topic-brief
date: 2026-12-16
tags: [x-cn, topic-brief, apple-intelligence, qwen, deepseek, jepa, doubao, hy3d, kling, compute, beal, sakana]
source: x.com (@linqi601, @Lonely__MH, @duoyun_77, @lehui99, @ArtificialAnlys, @analogalok, @FY30Turbo, @lubuzhou, @cor2345a, @jomasun, @TencentHunyuan, @Kling_ai, @YxzRainy, @callmejie6 and others)
window: ~2026-12-15 08:00 to ~2026-12-16 08:00 (Asia/Shanghai)
generated: 2026-12-16T08:40:00+08:00
coverage: full
---
# X Chinese Topic Brief (2026-12-16)

The most-discussed topic on the Chinese AI timeline on Dec 15 was Apple Intelligence officially launching in mainland China with the iOS 27.3 updates, with Siri, Writing Tools and Visual Intelligence able to use Alibaba's Qwen; storage topics such as "256G 慎开" (256 GB users, think before enabling) also trended. DeepSeek-V4.1-Flash-1214 saw a new development: Artificial Analysis published an independent evaluation scoring it 41, with clear gains on agentic tasks but more output tokens. The Zhejiang University PhD student's claim to have "solved JEPA" also moved on: a circulating WeChat screenshot shows his supervisor saying it has been preliminarily validated on a real robot. Elsewhere, discussion continued about compensation and the claim that "155 apps refused access" after Doubao's phone assistant shutdown, Tencent Hunyuan released Hy3D 3.6 flash, and Chinese accounts shared a US think tank's estimate of US and Chinese compute.

## Today's must-reads

### Apple Intelligence launches in mainland China, with optional Alibaba Qwen in Siri, Writing Tools and Visual Intelligence

On Dec 15 Apple announced in a [newsroom post on apple.com.cn](https://www.apple.com.cn/newsroom/2026/12/apple-intelligence-features-are-available-to-users-in-china/) that the first core Apple Intelligence features are available to users in China with iOS 27.3, iPadOS 27.3 and macOS Golden Gate 27.3, including Live Translation, Writing Tools, Visual Intelligence, Clean Up in Photos and Genmoji. Apple partnered with Alibaba, so users who sign in with a Qwen account or Sign in with Apple can use Qwen in Siri, Writing Tools and Visual Intelligence. Supported iPhones include 15 Pro / 15 Pro Max and iPhone 16 and later, 7 GB of free storage is required, and Siri AI is not included. Chinese discussion centered on three points. First, the long wait: [laopai1990](https://x.com/laopai1990/status/2132703367315214542) wrote that the overseas version connects to ChatGPT while the China version connects to Qwen, and noted the new Siri AI is absent. Second, who owns the entry point: [duoyun_77](https://x.com/duoyun_77/status/2132686989254447417) argued Alibaba gained a traffic entry through Apple's system extension. Third, storage: [lehui99](https://x.com/lehui99/status/2132789175594488148) says "256G 慎开" trended, with the system update taking about 22.87 GB and Apple Intelligence needing about 7 GB more.

- Source & engagement: [linqi601](https://x.com/linqi601/status/2132699169345483141) ~111k impressions; duoyun_77 ~30.2k impressions; [Lonely__MH](https://x.com/Lonely__MH/status/2132651605761671646) ~8,123 impressions; laopai1990 ~1,456 impressions.
- Verification: Launch and Qwen integration **verified** (Apple China newsroom and support page); trending and storage claims are user and media relays, **author-claim**; "Alibaba is the real winner" is opinion.

### DeepSeek-V4.1-Flash-1214 follow-up: Artificial Analysis independent score of 41, with higher cost

DeepSeek-V4.1-Flash-1214, released the day before, now has a third-party evaluation. At 05:11 Shanghai time on Dec 16, Artificial Analysis posted ([ArtificialAnlys](https://x.com/ArtificialAnlys/status/2132946751778955542)) that 1214 scores 41 on its Intelligence Index, up from 32 for the October release and second among open-weights models behind Kimi K3.1 Pro. Almost all of the gain comes from agentic tasks, with Terminal-Bench 4.1 rising from 32% to 53%. But output tokens per task rose from 139k to 208k, so at unchanged prices cost per task went from $0.60 to $0.86, still about a quarter of Kimi K3.1 Pro. Earlier, a screenshot claiming "AA 56" had circulated on the Chinese timeline, and [dohewater](https://x.com/dohewater/status/2132635866128650613) had pointed out problems with it; another Chinese post says DeepSeek had its own model predict the AA score and got 52.2 ([lxd87257936](https://x.com/lxd87257936/status/2132870159987781663)), well above AA's measured 41.

- Source & engagement: ArtificialAnlys ~71.0k impressions, 721 likes; dohewater ~2,185 impressions; lxd87257936 ~4,074 impressions; [analogalok](https://x.com/analogalok/status/2132937052979372540) ~2,306 impressions.
- Verification: AA score **verified** (Artificial Analysis post); the "56" screenshot is **unverified** and contradicts AA's result; 52.2 is a model self-prediction, **author-claim**.

### ZJU JEPA follow-up: circulating screenshot says supervisor confirmed "preliminary real-robot validation"; no paper or code yet

On Dec 13 a Zhejiang University PhD student claimed to have "completely solved JEPA," and yesterday's discussion noted there was no paper or code. The new development: [FY30Turbo](https://x.com/FY30Turbo/status/2132844448707129565) posted a screenshot of a WeChat chat said to be with the student's supervisor, ZJU professor Guofeng Zhang. In it, the other party writes that the student "got a bit too excited" but that the work "has indeed been preliminarily validated experimentally in embodied settings": trained from scratch on only 4,400 simulation samples with no pretraining, the 18M-parameter model reached over 80% success on pick-and-place of 22 objects on a real robot, is still being optimized and validated, and more details will come when the technical report and code are open-sourced. Skepticism continues: [lubuzhou](https://x.com/lubuzhou/status/2132924175937634679) notes that the same 95.33% appears as the "before" score in the same author's July INTACT paper and as the "after" score in the November SADL paper, which is hard to reconcile; Chinese commenter [ourfoodcourt](https://x.com/ourfoodcourt/status/2132892483768262868) criticized not open-sourcing while seeking attention.

- Source & engagement: FY30Turbo ~4,485 impressions; lubuzhou ~116 impressions; ourfoodcourt ~257 impressions.
- Verification: Screenshot circulating **verified** (post exists); whether the screenshot really reflects the supervisor's own words is **unverified** and cannot be independently confirmed; experimental results **unverified**, with no paper, code or demo yet.

## More topics

### After the Doubao phone assistant shutdown: compensation plans and the "155 apps refused access" claim

After Doubao's phone assistant shut down its system-level agent service at 22:00 on Dec 14, Chinese users on Dec 15 kept discussing compensation and causes. [0xCzyan](https://x.com/0xCzyan/status/2132641357043044511) says first-generation buyers can choose a portable WiFi device or a year of Doubao membership, and second-generation buyers can alternatively choose a new first-generation phone; [jomasun](https://x.com/jomasun/status/2132744902828024192) mentions a 559-yuan portable WiFi in the compensation plan. On causes, [cor2345a](https://x.com/cor2345a/status/2132794410970849501) says 155 apps refused screen-automation access during an earlier notice period, including 66 from Tencent, 23 from Alibaba, 14 from Kuaishou and 11 from Meituan; the official explanation remains "feature adjustment."

- Source & engagement: 0xCzyan ~763 impressions; jomasun ~190 impressions; cor2345a ~4 impressions.
- Verification: Shutdown **verified** (relayed from the team's announcement yesterday); compensation plans and the 155-app list **author-claim**, with no official source seen.

### Tencent Hunyuan releases Hy3D 3.6 flash, a faster 3D generation model

Tencent Hunyuan's official account [TencentHunyuan](https://x.com/TencentHunyuan/status/2132780177939997001) released Hy3D 3.6 flash, described as the faster sibling of the high-detail Hy3D 3.6: geometry in 20 seconds and texture in 60 seconds, comparable quality in less than a third of the time, and 60% lower cost for image-to-geometry, built for rapid drafts and batch generation and live on Tencent Cloud TokenHub.

- Source & engagement: ~21.6k impressions, 454 likes.
- Verification: Release **verified** (official post); speed, quality and cost comparisons are the vendor's own, **author-claim**.

### Kling 4.5 Preview highlights 45-second single-shot generation

Kling's official account [Kling_ai](https://x.com/Kling_ai/status/2132628290359742484) showed a continuous 45-second shot generated in one go with Kling 4.5 Preview, saying subscribers can save up to 50% during launch week, with 480p drafts from $0.014/s and 1080p videos from $0.072/s. Another post ([Kling_ai](https://x.com/Kling_ai/status/2132853199413412102)) says it moved from native 30s to native 45s, and Kling 4.5 Preview has appeared on platforms such as Higgsfield and Manus.

- Source & engagement: 45-second shot post ~508k impressions, 4,277 likes; 30s-to-45s post ~6,143 impressions.
- Verification: Launch and pricing **verified** (official posts).

### US think tank compute estimate spreads on the Chinese timeline: top US companies at ~1.8M B300-equivalents each

Several Chinese users shared a report said to be from a US think tank that converts each AI company's available compute at the end of 2026 into NVIDIA B300 equivalents: about 1.8M each for OpenAI and Anthropic, 1.4M for Google and 1.1M for Meta; in China, about 350k for ByteDance, 110k for Alibaba's Qwen, 80k for Tencent Hunyuan and 35k for DeepSeek. [YxzRainy](https://x.com/YxzRainy/status/2132763052760293422) said the numbers were hard to take in; [y7528578](https://x.com/y7528578/status/2132799077628735929) attributes the report to the Center for Technology & Statecraft and argues US compute is about 8 times China's while the model-capability lead is under a year; [vansinhu](https://x.com/vansinhu/status/2132698683271737639) says the report runs 184 pages and China's share rises when measured by memory bandwidth.

- Source & engagement: YxzRainy ~6,300 impressions, 72 likes; xiaoheshang2025 ~2,634 impressions.
- Verification: Report and figures **unverified**; seen only in user relays, and the original report was not opened.

### OpenAI math repo claims a proof of Beal's conjecture; Chinese users note Lean and paper use different arguments

At 15:46 Shanghai time on Dec 15, an OpenAI researcher posted that the math repo had received a "marginal update"; the [openai/math history](https://github.com/openai/math/blob/main/history.md#december-14-2026) lists four new manuscripts claiming to prove Beal's conjecture, posed in 1993, and to give a new proof of Fermat's Last Theorem. Chinese post [callmejie6](https://x.com/callmejie6/status/2132750325706559949) summarized the four manuscripts; [bljping1](https://x.com/bljping1/status/2132811554148257795) notes the paper and the Lean code use different arguments, outsiders have not verified it, and the prize requires peer review.

- Source & engagement: callmejie6 ~841 impressions; TedCai233 ~681 impressions; bljping1 ~342 impressions.
- Verification: Repo update **verified** (GitHub history); whether the proof holds is **unverified**.
