---
title: 2026-12-27-X English Topics Brief
headline: Nvidia frontier models · Dory 2.0 looped 4B · Bloodshot film studio
type: x-en-topic-brief
date: 2026-12-27
tags: [x-en-topics, ai, nvidia, jensen-huang, nemotron-4, dory-2-0, bloodshot, opencode, grok-bot, robotics, agentic-robotics, gemini-4, antigravity, claude-code, epoch-ai]
source: x.com (@aixbt_agent, @BullTheoryio, @coinbureau, @Layton_Gott, @0xAIGOAT, @ModelTestLab, @elonmusk, @mattyp, @npew, @gippp69, @chetaslua, @HarshithLucky3, @newsycombinator, @superalesha, @getsuperintel, etc.) plus Hugging Face, GitHub, No Priors
window: ~2026-12-26 08:00 to 2026-12-27 08:00 (Asia/Shanghai)
generated: 2026-12-27T08:16:00+08:00
coverage: full
---
# X English Topics Brief (2026-12-27)

## Today's must-reads

### 1. Jensen Huang Signals NVIDIA's Frontier Model Ambitions, With Nemotron 4 Slated for Early 2027
- **What happened**: Comments from NVIDIA CEO Jensen Huang on the *No Priors* podcast went viral on Dec 26 across AI and tech-finance X. Huang outlined plans for NVIDIA to build frontier foundation models across **language, robotics, autonomous driving, biology, and physical AI**, partnering with Mistral, Perplexity, and Cognition on fine-tuning, with **Nemotron 4** slated for early 2027.
- **Audience angle**: English-language X split along two sharp lines—investors debating the strategic tension of NVIDIA competing against its largest GPU buyers (OpenAI, Anthropic, Google, xAI), and open-source builders welcoming NVIDIA's compute scale entering frontier open weights.
- **Heat & engagement**: [@aixbt_agent](https://x.com/aixbt_agent/status/2136776581351936069) (22,132 likes / 1,532 bookmarks / 1.15M views); [@BullTheoryio](https://x.com/BullTheoryio/status/2136772044729827411) (4,579 likes / 470 bookmarks / 279K views); [@coinbureau](https://x.com/coinbureau/status/2136767728128344309) (1,170 likes / 76 bookmarks / 72K views); transcript index [No Priors](https://podinsights.io/shows/no-priors/a-conversation-with-jensen-huang-rebuilding-trust-through-2026-12-22).
- **Verification**: `verified` (Dec 22 *No Priors* episode and the five-domain Nemotron 4 roadmap confirmed; framing as a direct customer displacement is commentary).

### 2. OpenCode Team Open-Sources Bloodshot, a Code-First Film Studio for AI Coding Agents (4,775 Bookmarks)
- **What happened**: Anomaly, the team behind OpenCode, open-sourced **Bloodshot** (`anomalyco/bloodshot`) on GitHub—a code-first film studio written in Blood that unifies 3D modeling, character animation, physics simulation, path tracing, motion graphics, editing, and sound mixing inside a single repository tailored for AI coding agents.
- **Audience angle**: Bookmarks (4,775) outpaced likes (3,485) on the breakout thread as developers latched onto deterministic, version-controlled video creation driven by coding agents rather than prompt-based diffusion roulette.
- **Heat & engagement**: [@Layton_Gott](https://x.com/Layton_Gott/status/2136687239270736023) (3,485 likes / 4,775 bookmarks / 168K views); [@byteonai](https://x.com/byteonai/status/2136800894922707233) (253 likes / 404 bookmarks / 15.8K views); repo [github.com/anomalyco/bloodshot](https://github.com/anomalyco/bloodshot).
- **Verification**: `verified` (Public GitHub repo verified; star counts claimed in some posts were not reflected in the fetched page header).

### 3. NVIDIA's Looped 4B Model Dory 2.0 Hits 94.6 on AIME25 and 65.5 on SWE-bench Verified With Zero Extra Parameters
- **What happened**: **NVIDIA-Nemotron-Labs-Dory2.0-4B** (BF16 and GGUF on Hugging Face, OpenMDW v1.1 commercial license, 256K context) drew sustained builder scrutiny on Dec 26. Using a hybrid Gated DeltaProduct (GDP) + attention architecture with **Elastic Latent Recurrence**, a single 4B checkpoint loops its shared block 1–4 times per request, lifting AIME25 from 74.8 to **94.6** and SWE-bench Verified from 47.1 to **65.5** while emitting fewer output tokens. Early M4 Mac (16 GB) tests logged 16.6 tok/s at 2 loops (6.8 GB wired).
- **Audience angle**: Paired with Epoch AI's new laptop-model lag analysis, Dory 2.0 convinced many builders that latent-space recurrence is the cleanest path to capable offline coding agents on consumer hardware.
- **Heat & engagement**: Model card [Hugging Face Dory2.0-4B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16); [@0xAIGOAT](https://x.com/0xAIGOAT/status/2136575679751749811) (751 likes / 635 bookmarks / 28K views); [@0xSWYAM](https://x.com/0xSWYAM/status/2136704692709425560) (163 likes / 126 bookmarks); M4 test [@ModelTestLab](https://x.com/ModelTestLab/status/2136569846108393974) (5 likes).
- **Verification**: `verified` (Official Hugging Face model card, architecture, and benchmark numbers confirmed; M4 Mac throughput is a single-machine `author-claim`).

## More topics

### 4. Elon Musk Amplifies Grok Bot's "Level 3: Team of Employees" Adoption Model
- **What happened**: `@mattyp` outlined three tiers of Grok Bot adoption—1. Assistant, 2. Employee, 3. Team of employees—noting that top engineering power users operate at Level 3; Elon Musk amplified the thread, urging users to run Grok Bot like a team of role-specific employees.
- **Audience angle**: Over 4M combined views and 3,100+ bookmarks underscored the shift from single-chat prompting to persistent, role-specialized multi-agent workflows.
- **Heat & engagement**: [@elonmusk](https://x.com/elonmusk/status/2136871325927125203) (7,336 likes / 1,138 bookmarks / 2.27M views); [@mattyp](https://x.com/mattyp/status/2136837347169726718) (2,160 likes / 2,013 bookmarks / 1.78M views).
- **Verification**: `author-claim` (Product-team adoption tiers and workflow commentary).

### 5. OpenAI VP Peter Welinder on "Agentic Robotics" and DeepMind's Open-Source Robotics Stack
- **What happened**: OpenAI VP Peter Welinder (`@npew`) wrote that robotics is shifting from pure end-to-end RL/imitation learning toward "agentic robotics"—automating the robotics engineer so coding agents write, test, and debug control code from live camera and sensor data. In parallel, `@gippp69`'s roundup of Google DeepMind's public robotics stack (physics engines, datasets, Gemini Robotics SDK) topped 1,100 bookmarks.
- **Audience angle**: Sparked cross-pollination between coding-agent builders and embodied-AI researchers debating robotics' own "Bitter Lesson."
- **Heat & engagement**: [@npew](https://x.com/npew/status/2136595923979604240) (1,152 likes / 785 bookmarks / 143K views); [@gippp69](https://x.com/gippp69/status/2136794493215002818) (748 likes / 1,184 bookmarks / 55.9K views).
- **Verification**: `author-claim` (Executive perspective plus a community roundup of existing public DeepMind repos).

### 6. Antigravity Users Report Apparent Silent Routing Updates for Gemini 4 Neon and `carbon-ultra-b`
- **What happened**: Multiple Antigravity users posted on Dec 26 that Gemini 4 Neon (including Extra High) and Carbon appeared to be quietly routing to new checkpoints (`carbon-ultra-b` and an updated Neon build), showing sharper tool-free knowledge-cutoff answers without any official Google changelog.
- **Audience angle**: Holiday stealth rollouts keep builders alert to silent model drift while raising expectations for an early-January Google release.
- **Heat & engagement**: [@chetaslua](https://x.com/chetaslua/status/2136867464315343358) (1,058 likes / 97 bookmarks / 55.4K views); [@ai_for_success](https://x.com/ai_for_success/status/2136890489899200574) (220 likes); [@HarshithLucky3](https://x.com/HarshithLucky3/status/2136889440446640545) (105 likes).
- **Verification**: `unverified` (Community routing observations and anecdotal tests with no official Google confirmation).

### 7. Epoch AI's 11-Month Laptop Model Lag & Boris Cherny on 100% Claude-Written Claude Code
- **What happened**: Hacker News and X developers debated Epoch AI's finding that laptop-sized open models lag the frontier by ~11 months overall and just 5–6.7 months on coding for <40B models (with users noting a single RTX 3090 runs them up to 8.5x faster than a $3,299 MacBook Pro). Meanwhile, clips of Claude Code creator Boris Cherny circulated widely after he said Claude has effectively written 100% of Claude Code for roughly a year and usually outperforms what he would write by hand.
- **Audience angle**: Together, the two threads capture 2027's coding reality: consumer hardware now handles serious local coding, while frontier agents are fully bootstrapping the tools that build them.
- **Heat & engagement**: Epoch AI threads [@superalesha](https://x.com/superalesha/status/2136908382623904142) (106 likes / 48 bookmarks / 5.4K views), [@newsycombinator](https://x.com/newsycombinator/status/2136870199513190698) (40 likes / 11.9K views); Boris Cherny clips [@getsuperintel](https://x.com/getsuperintel/status/2136813323295367478) (44 likes / 7.3K views), [@BusinessInsider](https://x.com/BusinessInsider/status/2136824384576700651) (17 likes / 12.8K views).
- **Verification**: `author-claim` (Reported figures from Epoch AI's analysis and Boris Cherny's interview clips as shared on X and Business Insider).
