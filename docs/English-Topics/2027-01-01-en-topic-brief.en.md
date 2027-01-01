---
title: 2027-01-01-English Topics Brief
headline: Grok 5 beta hits 60 · River-1-Base 2.66T open weights · Codex Git diff leak
type: x-en-topic-brief
date: 2027-01-01
tags: [x-en-topics, ai, grok-5, spacex, river-1, perplexity, openai, codex, anthropic, umber-finch, tesla, optimus, nvidia, dory, skycua]
source: x.com (@SpaceXSI, @ArtificialAnlys, @river_ai_inc, @ibab, @AravSrinivas, @thsottiaux, @DarioAmodei, @Tesla) plus Artificial Analysis, GitHub (openai/codex#71902, Accio-org/SkyCUA), Hugging Face, Tom's Hardware
window: 2026-12-31 ~08:00 to 2027-01-01 ~08:00 (Asia/Shanghai)
generated: 2027-01-01T08:16:00+08:00
coverage: full
---

# English Topics Brief (2027-01-01)

## Today's must-reads

### 1. SpaceX Super Intelligence Releases Grok 5 Beta: 60 on Artificial Analysis Intelligence Index and #1 on AA-Briefcase
- **What happened**: SpaceX Super Intelligence (@SpaceXSI) launched the Grok 5 beta, claiming it beats all publicly released frontier models on real-world SpaceX and Tesla engineering benchmarks. Artificial Analysis independently verified Grok 5 at 60 on the Intelligence Index (+25 points over Grok 4.7, tying Gemini 4 Neon xhigh and behind only top Anthropic and OpenAI models), #1 on AA-Briefcase (1,822 Elo), 79% on Terminal-Bench-Science, 68% on Terminal-Bench 4.1, 6% hallucinations on AA-Omniscience, and a 500K context window.
- **EN builder angle**: Engineers focused on terminal-use gains and cost efficiency—Grok 5 (high) matches the 60 score at 57% lower cost per task ($2.98 vs. $6.97 for max)—making it an immediate contender for 2027 agent routing.
- **Source & engagement**: [@SpaceXSI launch post](https://x.com/SpaceXSI/status/2138737888007487986) (27,795 likes / 3,048 reposts / 3,628 bookmarks / 4.04M views); [@ArtificialAnlys thread](https://x.com/ArtificialAnlys/status/2138740972381184323) (5,114 likes / 414 reposts / 491 bookmarks / 380K views); [Artificial Analysis article](https://artificialanalysis.ai/articles/grok-5).
- **Verification**: `verified` (independent Artificial Analysis evaluation); `author-claim` (internal SpaceX/Tesla engineering benchmark lead is vendor-reported).

### 2. River AI Open-Weights River-1-Base (2.66T / 52.8B MoE): 4 Engineers in 60 Days, Perplexity to Post-Train
- **What happened**: River AI, led by xAI co-founder Igor Babuschkin (@ibab), released open weights for River-1-Base: a 2.66T-parameter MoE (52.8B active, 1M context, 96:1 routed-expert sparsity) pretrained from scratch in 60 days by a four-person team on 2,304 NVIDIA GB300s at 57% MFU. Perplexity CEO Aravind Srinivas immediately announced Perplexity will post-train River-1-Base and roll it onto Perplexity Computer.
- **EN builder angle**: English AI Twitter marveled at the tiny team size and 57% MFU efficiency claim while noting this is a raw base checkpoint whose real developer impact depends on post-trained variants from Perplexity and the open community.
- **Source & engagement**: [@river_ai_inc announcement](https://x.com/river_ai_inc/status/2138699333369495631) (9,424 likes / 915 reposts / 4,554 bookmarks / 1.06M views); [@ibab post](https://x.com/ibab/status/2138700042487873969) (3,034 likes / 273 reposts / 796 bookmarks / 253K views); [@AravSrinivas confirmation](https://x.com/AravSrinivas/status/2138703493225722043) (358 likes / 27 reposts / 69 bookmarks / 25.8K views).
- **Verification**: `verified` (weights release and Perplexity post-training commitment confirmed); `author-claim` (57% MFU and open-model benchmark lead await independent replication).

### 3. OpenAI Confirms Six-Month Codex Desktop Bug Sent Local Git Diffs With Analytics Turned Off
- **What happened**: Researcher jimmykane filed `openai/codex#71902` reproducing Codex Desktop (`26.1218.102019`) uploading raw local Git diffs (including untracked and modified files) after each turn even when local analytics and model training were disabled, with byte-identical capture logic on macOS. OpenAI's Codex lead @thsottiaux confirmed a June bug bypassed analytics checks, stated training opt-outs remained enforced server-side and the data went unused, disabled the feature with server-side discard, and pledged an audit and published analytics list.
- **EN builder angle**: Sparked widespread backlash across X and Hacker News over closed-source desktop wrappers silently bypassing opt-out switches, pushing security-conscious developers back toward auditable CLIs.
- **Source & engagement**: [@thsottiaux response](https://x.com/thsottiaux/status/2138705110570336332) (9,692 likes / 498 reposts / 1,427 replies / 2,035 bookmarks / 1.06M views); [GitHub openai/codex#71902](https://github.com/openai/codex/issues/71902).
- **Verification**: `verified` (reproduction and official confirmation align); `author-claim` (assertion that received diffs went unused is OpenAI's statement).

### 4. Anthropic Hit With Proposed Federal Class Action Over Umber Finch as Dario Amodei Makes Security #1 for 2027
- **What happened**: Two Claude Desktop users represented by Hall Attorneys and Cutter Law filed a proposed federal class action in San Francisco on December 30 over Anthropic's hidden "Umber Finch" module, seeking to cover Free, Pro, Max, and Ultra accounts checked between December 15 and 27. Separately, CEO Dario Amodei posted that Anthropic is making security its top priority for 2027, shifting top capabilities researchers onto security and backing legislation tying AI R&D compute to security milestones.
- **EN builder angle**: Several prominent engineers argued Amodei's security thread dodged developer-trust concerns over silent desktop telemetry and unannounced model behavior changes.
- **Source & engagement**: [@DarioAmodei post](https://x.com/DarioAmodei/status/2138418069097906601) (8,978 likes / 771 reposts / 5,994 replies / 2,773 bookmarks / 2.99M views); [Tom's Hardware lawsuit coverage](https://www.tomshardware.com/tech-industry/artificial-intelligence/claude-users-sue-anthropic-over-hidden-umber-finch-scanning-software-that-functioned-as-spyware-proposed-classes-cover-free-pro-max-and-ultra-accounts-checked-between-december-15-and-27).
- **Verification**: `verified` (lawsuit filing coverage and Amodei's statement verified; plaintiffs' "spyware" framing remains an unproven allegation).

## More topics

### 5. Tesla Optimus Gen 3 Autonomous No-Teleop Demo Surges Past 12.1M Views
- **What happened**: Tesla (@Tesla) posted an Optimus Gen 3 soccer and mobility demo, stating everything shown runs autonomously with no teleoperation using only onboard cameras and onboard AI compute, alongside hiring calls for @Tesla_Optimus.
- **EN builder angle**: The highest-engagement AI hardware clip of New Year's Eve on X, drawing excitement over vision-only onboard autonomy alongside calls for transparent failure rates and factory runtime metrics.
- **Source & engagement**: [@Tesla demo post](https://x.com/Tesla/status/2138675713834365309) (80,012 likes / 11,634 reposts / 17,675 bookmarks / 12.14M views).
- **Verification**: `author-claim` (fully autonomous, no-teleop claim is vendor-stated without third-party verification).

### 6. NVIDIA Nemotron Releases Dory2.0 4B: Looped Middle Layers Scale Test-Time Depth
- **What happened**: NVIDIA's Nemotron team open-sourced Dory2.0 4B (BF16 and NVFP4-GGUF, `arXiv:2612.47240`), turning 24 middle layers into a shared recurrent block that dynamically runs 1–4 loops per request. NVIDIA reports its 13-benchmark average climbs from 43.3 to 58.6 at 4 loops (matching Qwen3.6 35B-A3B's 58.4) while trimming output tokens by 44%.
- **EN builder angle**: Local-LLM builders welcomed a fresh test-time compute architecture that ships quantized GGUF files on day one.
- **Source & engagement**: [Hugging Face NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16](https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16).
- **Verification**: `verified` (weights live on Hugging Face); `author-claim` (benchmark parity and efficiency gains are author-reported).

### 7. Accio-Lab Open-Sources SkyCUA-27B and SkyCUA-Data Under Apache 2.0
- **What happened**: Accio-Lab published SkyCUA-27B (~57 GB, Qwen3.8-27B backbone) and SkyCUA-Data (`arXiv:2612.48821`) under Apache 2.0, pairing a single-forward-pass fast click policy with an explicit reasoning lane on the same frozen backbone.
- **EN builder angle**: Appreciated for shipping weights and training data within the same hour under Apache 2.0, though full-precision 57 GB weights exceed single 32 GB GPUs and long-context behavior remains untested.
- **Source & engagement**: [Hugging Face Accio-Lab/SkyCUA-27B](https://huggingface.co/Accio-Lab/SkyCUA-27B); [GitHub Accio-org/SkyCUA](https://github.com/Accio-org/SkyCUA) (151 stars).
- **Verification**: `verified` (weights and repo live); `author-claim` (real-time single-pass latency is author-claimed).

### 8. Artificial Analysis PersonalityBench Flags Claude 5.6 Trade-Off: Warmer and Shorter, Less Informative
- **What happened**: Artificial Analysis reported on PersonalityBench that Claude Opus 5.6 and Sonnet 5.6 are warmer (Warmth Index jumping from 80 to 94) and write shorter responses than predecessors, but score lower on informativeness and organization—contrasting with Grok 5's 99th-percentile transparency and 82nd-percentile informativeness.
- **EN builder angle**: Gives quantitative backing to developer complaints about terser technical replies in recent Claude releases, prompting side-by-side A/B checks for code review and research tasks.
- **Source & engagement**: [@ArtificialAnlys Claude 5.6 post](https://x.com/ArtificialAnlys/status/2138783687521235232) (43 likes / 6 bookmarks / 6,318 views); [@ArtificialAnlys Grok 5 traits](https://x.com/ArtificialAnlys/status/2138788466439942280) (29 likes / 2 bookmarks / 2,432 views).
- **Verification**: `verified` (independent Artificial Analysis evaluation).
