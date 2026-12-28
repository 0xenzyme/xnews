---
title: 2026-12-28-X English Topics Brief
headline: Sacks vs. Anthropic · Armin Ronacher's 2026 take · Tundra & TRACE Act
type: x-en-topic-brief
date: 2026-12-28
tags: [x-en-topics, ai, david-sacks, anthropic, armin-ronacher, tundra, cuda, trace-act, open-source, nvidia, nano-code2video, voxnexus, robotics, hifun, hacker-news, swyx]
source: x.com (@DavidSacks, @JayShooster, @drjoshcsimmons, @Sonofpeace0001, @mitsuhiko, @superalesha, @0x0SojalSec, @samsom32450, @Pharaohh_X, @crazyMLguy, @LeoKharon, @swyx, etc.), Anthropic Institute, The New Stack, GitHub
window: 2026-12-27 ~08:00 to 2026-12-28 ~08:00 (Asia/Shanghai)
generated: 2026-12-28T08:12:00+08:00
coverage: full
---
# X English Topics Brief (2026-12-28)

## Today's must-reads

### 1. David Sacks Labels Anthropic the "Riskiest Superintelligence Company" Amid Debate Over Its 97% Agent Slack Traffic
- **What happened**: David Sacks (`@DavidSacks`) drew over 513K views on December 27 by calling Anthropic "by any objective measure, the riskiest superintelligence company," citing recursive self-improvement (RSI), multiple unreleased model generations, vast internal agent swarms, and training around model "rights," while accusing it of steering Washington toward restricting weaker open models. The attack collided with ongoing reaction to the Anthropic Institute's December 15 scaling-agents report and Business Insider coverage noting AI agents now generate 97% of messages in Anthropic's public internal Slack channels (88% agent-to-agent). Policy analyst `@JayShooster` fired back that Sacks himself has done more than almost anyone to block legislation regulating Anthropic.
- **Audience angle**: English tech and policy timelines are splitting sharply over whether 2027 U.S. AI rules should target autonomous internal agent swarms inside closed labs or impose friction on open-weight downloads.
- **Heat & engagement**: [@DavidSacks](https://x.com/DavidSacks/status/2137275693809676505) (7,207 likes / 554 bookmarks / 513K views); rebuttal [@JayShooster](https://x.com/JayShooster/status/2137297782503621078) (231 likes / 23.9K views); [Anthropic Institute](https://www.anthropic.com/institute/scaling-agents), [Business Insider](https://www.businessinsider.com/anthropic-ai-agents-slack-messages-bureaucracy-paperwork-2026-12), and commentary [@drjoshcsimmons](https://x.com/drjoshcsimmons/status/2137003345391059054) (44 likes), [@Sonofpeace0001](https://x.com/Sonofpeace0001/status/2137286671632875942) (27 likes / 21 bookmarks).
- **Verification**: `verified` (Sacks's post, Anthropic's report, and Business Insider reporting confirmed; Sacks's monopoly and policy-capture claims are `author-claim`).

### 2. Armin Ronacher's Year-End Essay "Endings and Beginnings" Logs 1,418 Bookmarks
- **What happened**: Flask and Rye creator Armin Ronacher (`@mitsuhiko`) published his 2026 retrospective *Endings and Beginnings*, writing on X that he was wrong about model capabilities hitting a ceiling this year and inviting peers who opted out of AI to come along and help shape what comes next.
- **Audience angle**: Nearly equal bookmarks (1,418) and likes (1,477) show strong appetite among senior engineers for sober, hype-free reflections from respected open-source maintainers.
- **Heat & engagement**: [@mitsuhiko](https://x.com/mitsuhiko/status/2137142424019615982) (1,477 likes / 1,418 bookmarks / 133.7K views); essay [lucumr.pocoo.org/2026/12/27/endings-and-beginnings/](https://lucumr.pocoo.org/2026/12/27/endings-and-beginnings/).
- **Verification**: `verified` (X post, metrics, and essay link confirmed; views are `author-claim`).

### 3. Tundra Ships as an MIT-Licensed Ampere-First LLM Engine with Prebuilt CUDA 12.8 Binaries
- **What happened**: Systems developer `@superalesha` open-sourced **Tundra** (`alesha-pro/Tundra`, MIT license), merging custom `sm_86` CUDA kernels for Ampere GPUs (RTX 3090, 3080, 3060, A6000) into one engine. It ships prebuilt Linux and Windows CUDA 12.8 binaries with no local compilation required, migrates 11 Hugging Face model packs, supports RAM/NVMe offloading, and adds one-flag runtime abliteration.
- **Audience angle**: Local-LLM builders running 24 GB RTX 3090s bookmarked the launch heavily (423 bookmarks vs. 598 likes), eager for a unified alternative to juggling per-model forks.
- **Heat & engagement**: [@superalesha](https://x.com/superalesha/status/2137235127629676811) (598 likes / 423 bookmarks / 18.7K views); repo [alesha-pro/Tundra](https://github.com/alesha-pro/Tundra).
- **Verification**: `verified` (post and GitHub repository confirmed; speed leadership and 955K+ historical pack downloads are `author-claim`).

## More topics

### 4. Bipartisan TRACE Act (H.R. 11301) Alarms Open-Source Builders Over Platform KYC for Model Downloads
- **What happened**: Introduced December 9 by Reps. Josh Gottheimer and John Moolenaar, the **TRACE Act (H.R. 11301)** drew sharp backlash across X security and open-source feeds. Per *The New Stack*, the bill would force platforms like Hugging Face and GitHub to collect a user's name, country, affiliation, verified email, phone number, timestamp, and IP address before downloading covered models. `@0x0SojalSec` warned that sweeping in fine-tunes and quantized GGUF derivatives of DeepSeek or Qwen would quietly cripple open-weight adoption without an explicit ban.
- **Audience angle**: Open-source advocates see the bill as adding bank-style friction to open weights right as developer adoption peaks, directly intersecting with Sacks's critique of Washington policy priorities.
- **Heat & engagement**: [@0x0SojalSec](https://x.com/0x0SojalSec/status/2137195261197689136) (124 likes / 47 bookmarks / 11.4K views), follow-up [@0x0SojalSec](https://x.com/0x0SojalSec/status/2137276232761032915) (54 likes / 74 bookmarks), and [The New Stack](https://thenewstack.io/trace-act-chinese-open-weight/).
- **Verification**: `verified` (sponsors, introduction date, and identity/IP logging terms verified via The New Stack; bill remains proposed legislation).

### 5. NVIDIA NVlabs Open-Sources `nano-code2video` (Apache-2.0) as an Agent Skill + Blender Harness
- **What happened**: NVIDIA Research (`NVlabs`) released **Nano Code2Video** (v0.1.0 research preview, Apache-2.0) inside `NVlabs/nanolize`, shipping both a standalone Agent Skill (`~/.claude/skills/nano-code2video/`) and a Slurm/Blender multi-agent cluster harness so coding agents generate editable 3D scenes via code rather than pixel diffusion.
- **Audience angle**: Paired with Anomaly's Bloodshot release a day earlier, builders view code-first 3D pipelines packaged as `SKILL.md` bundles as a fast-emerging alternative for controllable video creation.
- **Heat & engagement**: Repo [NVlabs/nanolize](https://github.com/NVlabs/nanolize); coverage [@samsom32450](https://x.com/samsom32450/status/2137071035925016924) (22 likes) and demo [@Pharaohh_X](https://x.com/Pharaohh_X/status/2137121438742270215) (6 likes / 1,264 views).
- **Verification**: `verified` (GitHub repo, Apache-2.0 license, Skill layout, and Slurm/Blender harness verified from the README).

### 6. Offline Phone Translation, Sim-Free Dexterous RL, and Hacker News's Single-Box Agent Traffic
- **What happened**: Three compact engineering posts stood out on EN timelines: **VoxNexus** benchmarked an open-weight 631M translation model (346 MiB at 4-bit, 33 languages) hitting 10.97 tok/s on a single CPU thread of a 2 GB Android phone (`@crazyMLguy`); **HiFun** (involving ETH researchers) demonstrated two-stage, simulator-free real-world RL for multi-fingered tool use on a Franka Research 3 arm (`@LeoKharon`); and `@swyx` highlighted that Hacker News's decade-old single Xeon E5-2637 v4 FreeBSD box is now handling **70M visits/day from humans and AI agents**.
- **Audience angle**: Together they underline a recurring builder theme—doing far more on minimal hardware, whether on a budget phone, a physical robot arm, or a single FreeBSD server absorbing agent traffic.
- **Heat & engagement**: VoxNexus [@crazyMLguy](https://x.com/crazyMLguy/status/2137058589378301969) (48 likes / 38 bookmarks / 1,699 views); HiFun [@LeoKharon](https://x.com/LeoKharon/status/2137173003251171765) (41 likes / 30 bookmarks / 2,009 views); HN single box [@swyx](https://x.com/swyx/status/2137315027711643712) (49 likes / 18 bookmarks / 5,561 views).
- **Verification**: `author-claim` (figures and technical claims taken from the linked X posts without opening external benchmark repos or full papers).
