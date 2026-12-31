---
title: 2026-12-31-Chinese Topics Brief
headline: Qwen image & speech drops · UI-TARS CVSS 10 · HK AI stocks slide
type: x-cn-topic-brief
date: 2026-12-31
tags: [x-cn-topics, ai, qwen, alibaba, ui-tars, cve, minimax, zhipu, lastkv, openbmb, kimi, anthropic]
source: x.com (@Alibaba_Qwen, @arena, @ArtificialAnlys, @niandwo, @BaiZhongzh20198, @xiangL006, @SlowMist_Team, @GoPlusZH, @Zefan_Cai, @OpenBMB, @FireworksAI_HQ, @NFT_Chen) plus Pluto Security, Yicai, NBD, Hugging Face
window: ~2026-12-30 08:00 to 2026-12-31 08:00 (Asia/Shanghai)
generated: 2026-12-31T08:18:00+08:00
coverage: full
---
# Chinese Topics Brief (2026-12-31)

## Today's must-reads

### 1. Alibaba Qwen ships Qwen-Image-3.5 and Qwen-Audio-4-TTS on the same day, drawing heavy CN builder interest
- **What happened**: On December 30, Alibaba's Qwen team launched Qwen-Image-3.5 and the Qwen-Audio-4 family. Qwen-Image-3.5 scored 1,481 in the Image Edit Arena (tied #3 by model, #2 lab overall, ~$0.01 median cost per edit) and #5 on Artificial Analysis Image Editing, highlighting multi-turn edit consistency. Qwen-Audio-4-TTS ranked #1 in English on both Artificial Analysis Speech Arena leaderboards and #3 in Mandarin Controlled Voice, with API access currently limited to domestic Aliyun.
- **Reader angle**: Chinese builders focused on how cheap, stable iterative image editing hits e-commerce and poster workflows—and immediately began asking when open weights will follow.
- **Heat & sources**: [@Alibaba_Qwen](https://x.com/Alibaba_Qwen/status/2138184689110405281) (10,431 likes / 937 reposts / 3,882 bookmarks / 740K views); [@niandwo](https://x.com/niandwo/status/2138148215023440262) (194 likes / 155 bookmarks / 22K views); [@BaiZhongzh20198](https://x.com/BaiZhongzh20198/status/2138192885061390642) (12 likes); [@xiangL006](https://x.com/xiangL006/status/2138204116329316624) (11 likes).
- **Verification**: `verified` (official posts and @arena / @ArtificialAnlys rankings align; 100-round editing demos remain vendor/early-user reports).

### 2. ByteDance's open-source UI-TARS-desktop hit by actively exploited CVSS 10.0 flaw CVE-2026-81735
- **What happened**: Pluto Security disclosed unauthenticated remote command execution flaw CVE-2026-81735 (CVSS 10.0) in MCP servers from ByteDance's open-source UI-TARS-desktop project, now in VulnCheck's KEV catalog. Running the MCP servers in HTTP mode exposes shell execution, file access, and browser control without auth. ByteDance patched GitHub, never published to npm, and archived the repo, leaving three npm packages including `mcp-http-server@1.2.4` vulnerable; default stdio desktop mode is unaffected.
- **Reader angle**: SlowMist, GoPlus, and Chinese security accounts circulated urgent warnings that updating via npm will not patch the bug—making immediate dependency audits essential for local MCP users.
- **Heat & sources**: [@TheHackersNews](https://x.com/TheHackersNews/status/2137818915996832177) (134 likes / 34K views); [@SlowMist_Team](https://x.com/SlowMist_Team/status/2137867550440788107) (22 likes / 6.6K views); [@niandwo](https://x.com/niandwo/status/2138229267813290155) (12 likes / 1.4K views); [@GoPlusZH](https://x.com/GoPlusZH/status/2138138729114173525) (2 likes); [Pluto Security](https://pluto.security/blog/cvss-10-in-bytedance/).
- **Verification**: `verified` (confirmed across Pluto Security's disclosure and multiple security advisories).

### 3. Hong Kong LLM stocks slide on Dec 30: MiniMax drops over 17% intraday, Zhipu down over 10%
- **What happened**: Chinese foundation-model equities sold off sharply in Hong Kong on December 30. Yicai and National Business Daily reported MINIMAX-W fell over 17% intraday while Zhipu dropped over 10%; finance accounts on X noted closing declines of 16.01% (HK$191) for MiniMax and 11.96% (HK$349) for Zhipu, leading AI-sector losses.
- **Reader angle**: Year-end profit-taking meets relentless open-weight price competition, putting public-market scrutiny back on standalone model valuations and monetization pace.
- **Heat & sources**: [Yicai](https://www.yicai.com/news/103513531.html); [NBD](http://www.nbd.com.cn/articles/2026-12-30/4691321.html); [@Fc2024K close recap](https://x.com/Fc2024K/status/2138427515282800764).
- **Verification**: `verified` (intraday sell-off confirmed by Yicai and NBD; exact closing prices come from X market recaps rather than direct HKEX terminal verification).

### 4. LastKV open-sourced: sharing last-layer historical KV cache cuts memory ~10x
- **What happened**: Researcher Zefan Cai and co-authors open-sourced LastKV and published a Qwen4 preview checkpoint (`LastKV-Qwen4-Preview`) on Hugging Face. By keeping only the final layer's KV cache for completed history chunks and sharing it across layers, persistent KV storage trends toward `1/L`. Early summaries cite Qwen4-35B-A3B dropping from 20 KiB to 2 KiB per token at ~95.5% full-KV quality.
- **Reader angle**: Directly attacks the KV memory wall blocking high-concurrency long-context coding agents, with a ready-to-test Qwen4 checkpoint for self-hosting teams.
- **Heat & sources**: [@Zefan_Cai](https://x.com/Zefan_Cai/status/2138140810881413536) (716 likes / 69 reposts / 728 bookmarks / 123K views); [@unifiedenergy11](https://x.com/unifiedenergy11/status/2138196665924231427) (336 likes / 415 bookmarks / 15K views); [project page](https://zefancai.com/research/lastkv/) and [Hugging Face](https://huggingface.co/ZefanCai/LastKV-Qwen4-Preview).
- **Verification**: `verified` (project page and Hugging Face weights are live; quality retention and concurrency gains remain author/early-evaluator figures).

## More topics

### 5. OpenBMB launches open-source CPM-o Desktop harness and $18,000 Innovation Challenge
- **What happened**: Following yesterday's MiniCPM-o 5.5 weights release, OpenBMB shipped CPM-o Desktop on December 30—an open-source full-duplex omni agent harness allowing live voice interruptions and mid-task course changes—alongside an $18,000 "Reach Higher" developer challenge.
- **Reader angle**: Gives builders a turnkey desktop harness to test real-time audio-video-tool agents locally instead of wiring full-duplex loops from scratch.
- **Heat & sources**: [@OpenBMB CPM-o Desktop](https://x.com/OpenBMB/status/2138104001665310735) (373 likes / 34 reposts / 235 bookmarks / 16K views); [@OpenBMB challenge](https://x.com/OpenBMB/status/2138289282423091436) (127 likes / 122 bookmarks / 4.8K views).
- **Verification**: `verified` (official OpenBMB announcements).

### 6. Kimi K3.2 Flash (335B) launches on Fireworks AI as builders ask for open weights
- **What happened**: Fireworks AI launched Moonshot AI's Kimi K3.2 Flash at ~335B parameters (one-eighth of the 2.8T Kimi K3.1 Pro), offering ZDR certification and up to 270 TPS with strong results on contract and banking agent benchmarks. Builders across EN and CN X quickly began debating local workstation sizing and asking for weights.
- **Reader angle**: Highlights fierce year-end competition among Chinese labs in the fast ~300B workhorse tier.
- **Heat & sources**: [@FireworksAI_HQ](https://x.com/FireworksAI_HQ/status/2138348133604307220) (308 likes / 44K views); [@casper_hansen_](https://x.com/casper_hansen_/status/2138353458055131327) (1,034 likes / 123K views); [@CryY666666](https://x.com/CryY666666/status/2138370790991245738) (5 likes).
- **Verification**: `verified` (hosting launch and specs confirmed by Fireworks AI; any open-weight drop remains speculation).

### 7. Anthropic device-fingerprinting backlash spreads in CN developer circles
- **What happened**: After Anthropic acknowledged its short-lived Umber Finch device-check test, overseas researchers pointed to a second Glistening Summit fingerprinter sharing the same endpoint, while Chinese developers also flagged third-party anti-fraud vendor Sift on Anthropic's subprocessor list.
- **Reader angle**: With Claude widely used by Chinese indie builders and engineers, undisclosed client-side fingerprinting raises direct workspace privacy concerns.
- **Heat & sources**: [@omeragoldberg](https://x.com/omeragoldberg/status/2138060760173490359) (3,067 likes / 104K views); [@NFT_Chen](https://x.com/NFT_Chen/status/2138331702837850555) (15 likes / 1.5K views).
- **Verification**: `author-claim` (Umber Finch was confirmed by Anthropic; Glistening Summit's scope remains community-reported).
