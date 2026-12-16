---
title: 2026-12-16-X English Topic Brief
headline: Google and NVIDIA decision models · Sakana open-sources coding agent · Claude Code voice
type: x-en-topic-brief
date: 2026-12-16
tags: [x-en, topic-brief, gemini-decision, nemotron, claude-code, anthropic, sakana, deepseek, openai, math, beal, lyria, pixverse, dust, openpilot, soniox, dots]
source: x.com (@GoogleAIStudio, @joshwoodward, @NVIDIAAI, @ArtificialAnlys, @SakanaAILabs, @ClaudeDevs, @AnthropicAI, @danintheory, @sama, @GoogleDeepMind, @PixVerse, @ThiboNeveu, @comma_ai, @soniox_ai, @ChatGPT, @bot, @OpenAI, @OpenAIDevs and others)
window: ~2026-12-15 08:00 to ~2026-12-16 08:00 (Asia/Shanghai)
generated: 2026-12-16T08:40:00+08:00
coverage: full
---
# X English Topic Brief (2026-12-16)

Tuesday's launches on the English AI timeline clustered around the "decision layer" of agents and developer tools. Google released Gemini Decision 2 and NVIDIA open-sourced the 8B Nemotron 3.5 Decision, both returning probabilities over options in a single forward pass. Sakana AI open-sourced the Sakana Code coding agent, and Anthropic added voice conversations and /eval-builder to Claude Code while disclosing the scale of its internal agent teams. The most-viewed post was OpenAI researcher Dan Roberts' "marginal update" to the company's math repo, which contains manuscripts claiming a proof of Beal's conjecture. In generative media, Google DeepMind released Lyria 4, PixVerse V7 topped the text-to-video-with-audio leaderboard, and Sandflow open-sourced the small 3D models Dust.

## Today's must-reads

### Google releases Gemini Decision 2; NVIDIA open-sources Nemotron 3.5 Decision

At 05:49 Shanghai time on Dec 16, [GoogleAIStudio](https://x.com/GoogleAIStudio/status/2132956308865523830) introduced Gemini Decision 2 via the Decisions API in AI Studio, citing 120–170 ms latency, a 13-point gain over Decision 1 on the Artificial Analysis Decision Index, stronger 256K context and multimodal judgment, and unchanged pricing of $0.10 per 1M input tokens with free output. [Another post](https://x.com/GoogleAIStudio/status/2132965473541029939) says it can scan 100 PDFs in under a second or route support calls straight from raw audio. Google's [joshwoodward](https://x.com/joshwoodward/status/2132967719947633087) says there is no need to duct-tape custom classifiers and slow LLMs to grade text, audio or PDFs, since it does it in one pass. On NVIDIA's side, [NVIDIAAI](https://x.com/NVIDIAAI/status/2132869189526512018) released the open 8B Nemotron 3.5 Decision for decisions inside agents, such as routing requests, checking actions and prioritizing tickets, returning probabilities for supplied options in one pass.

- Source & engagement: AI Studio launch post ~49.3k impressions, 983 likes; NVIDIAAI ~77.7k impressions, 1,131 likes; [ArtificialAnlys](https://x.com/ArtificialAnlys/status/2132957138096152716) says Gemini Decision 2 ties for #1 on its Decision Index with 79 (~35.9k impressions); [another AA post](https://x.com/ArtificialAnlys/status/2132873911616626956) says Nemotron 3.5 Decision scores 66, tying for #1 among open-weight decision models under 10B, averaging 98 ms per task (~37.5k impressions).
- Verification: Both releases **verified** (official posts); rankings and latency are third-party evaluation and vendor statements, **author-claim**.

### Sakana AI open-sources the Sakana Code coding agent and releases Fugu Max v2

At 09:46 Shanghai time on Dec 15, [SakanaAILabs](https://x.com/SakanaAILabs/status/2132653434994331760) released the open-source (Apache 2.0) coding agent Sakana Code and the orchestration model Fugu Max v2. Sakana Code offers a macOS desktop app and CLIs for macOS and Linux; it analyzes code or files from a prompt, proposes diffs and runs commands with approval, and can produce sourced reports and charts from documents, spreadsheets and selected Google Drive files. The core engine and CLI are on GitHub, and users can inspect and rewrite the system prompt and extend it with plugins or WebAssembly middleware. The default model, Fugu Max v2, routes tasks across open, closed and in-house models and can switch models mid-response on failure. Developer [realsuperai](https://x.com/realsuperai/status/2132856160197792043) says the interesting part is that the control loop, tools, middleware and even system prompts can be swapped out.

- Source & engagement: Japanese launch post ~2.04M impressions, 5,146 likes, 4,179 bookmarks; [English launch post](https://x.com/SakanaAILabs/status/2132652765755359386) ~364k impressions; [benchmark post](https://x.com/SakanaAILabs/status/2132852932701991311) claims #1 on Terminal-Bench 4.0 at 72.2% ($1.53/task).
- Verification: Launch and open-source release **verified** (official posts); benchmarks and costs are Sakana's own, **author-claim**.

### Claude Code voice conversations and /eval-builder; Anthropic reports on internal agent teams

[ClaudeDevs](https://x.com/ClaudeDevs/status/2132951643415367772) announced voice conversations in Claude Code: press the sound-wave button and talk through what you want to build or change, and Claude answers out loud and passes it to your session, in beta for Pro, Max, Ultra and Team plans on desktop and web. At 08:34 Shanghai time on Dec 15, [ClaudeDevs](https://x.com/ClaudeDevs/status/2132635379463537078) released /eval-builder, which turns past PRs into a code-review eval, runs /code-review on PRs with known bugs, and shows which bugs were caught and missed. [ClaudeDevs](https://x.com/ClaudeDevs/status/2132911536733602047) also said Broadcast mode is in beta in the desktop app, hiding on-screen emails, IPs, billing and API keys. On research, [AnthropicAI](https://x.com/AnthropicAI/status/2132907661876142081) published a report saying hours worked by AI agents inside Anthropic have increased around 500-fold since late 2025, the median researcher works with up to 10 agents at once, and 99% of public internal messages are now written to or by an agent.

- Source & engagement: Voice ~302k impressions, 6,378 likes; /eval-builder ~1.01M impressions, 9,301 likes, 8,926 bookmarks; Broadcast mode ~528k impressions, 4,799 likes; Anthropic report ~570k impressions, 3,383 likes.
- Verification: Product updates and report **verified** (official posts); internal figures are Anthropic's own, **author-claim**.

### OpenAI's "marginal update" to its math repo: claimed proof of Beal's conjecture

OpenAI researcher Dan Roberts posted "[We made a marginal update to our math repo.](https://x.com/danintheory/status/2132744117432033454)" at 15:46 Shanghai time on Dec 15. The [openai/math history](https://github.com/openai/math/blob/main/history.md#december-14-2026) lists four new manuscripts dated Dec 14 that prove Beal's conjecture, giving a new proof of Fermat's Last Theorem, and settle the Erdős–Mollin–Walsh conjecture. Sam Altman [quoted it](https://x.com/sama/status/2132863679729144211): "Come for the math updates, stay for Dan's adjective choices." Questions in the discussion center on verification: [PokeBenchTV](https://x.com/PokeBenchTV/status/2132746396767793401) notes the Lean formalization differs from the paper's proof; [Greshamtrade](https://x.com/Greshamtrade/status/2132868003335204930) says the Polymarket market "AI lab announces Beal solution in 2026?" went from 4% to 84% in ten minutes, but it settles on the announcement, not on the math being confirmed.

- Source & engagement: Roberts' post ~902k impressions, 3,121 likes, 567 bookmarks; Altman's quote ~430k impressions, 4,985 likes.
- Verification: Repo update **verified** (GitHub history); whether the proof holds is **unverified**, with no peer review yet.

## More topics

### DeepSeek-V4.1-Flash-1214 follow-up: Artificial Analysis scores it 41

At 05:11 Shanghai time on Dec 16, Artificial Analysis published its evaluation of DeepSeek-V4.1-Flash-1214 ([ArtificialAnlys](https://x.com/ArtificialAnlys/status/2132946751778955542)): 41 on the Intelligence Index, up from 32 for the October release, the #2 open-weights model behind Kimi K3.1 Pro, with almost all of the gain from agentic tasks. The trade-off is 50% more output tokens, raising cost per task from $0.60 to $0.86. Some English users found the score lower than expected ([valthvn](https://x.com/valthvn/status/2132888844148285567)).

- Source & engagement: ~71.0k impressions, 721 likes.
- Verification: AA score **verified** (Artificial Analysis post).

### Google DeepMind releases the Lyria 4 music model

[GoogleDeepMind](https://x.com/GoogleDeepMind/status/2132898781733761348) released Lyria 4, saying it maps out a song using your own recordings so you can rework sections, genres or stems. [GoogleAIStudio](https://x.com/GoogleAIStudio/status/2132899664890343450) added that it generates and extends songs up to 5 minutes at 48kHz, restyles tracks into new genres, and translates lyrics across languages while keeping the melody, via the Gemini API and AI Studio; uploading audio with vocals is not currently supported via the API.

- Source & engagement: GoogleDeepMind ~270k impressions, 3,214 likes; GoogleAIStudio ~209k impressions, 4,441 likes.
- Verification: Release **verified** (official posts).

### PixVerse V7: up to 60 seconds in one generation, #1 on text-to-video with audio

[PixVerse](https://x.com/PixVerse/status/2132823350875771162) announced PixVerse V7, generating up to 60 seconds in a single continuous take with native audio. [ArtificialAnlys](https://x.com/ArtificialAnlys/status/2132718248575881410) says the model previously shown as "Kung Fu Santa Preview" is V7, which ranks #1 on AA-Video-T2V v2.1 for text-to-video with audio, ahead of Alibaba's HappyWan, Seedance 2.5 and MiniMax H3, and #2 on image-to-video; it accepts up to 40 reference images, videos and audio clips, and costs about $8.45 per minute of 1080p video.

- Source & engagement: PixVerse ~67.7k impressions; ArtificialAnlys ~31.1k impressions, 159 likes.
- Verification: Release **verified** (official post); rankings and prices are third-party evaluation, **author-claim**.

### Sandflow open-sources Dust, small models that generate 3D as code

Sandflow co-founder [ThiboNeveu](https://x.com/ThiboNeveu/status/2132813383783141429) released Dust, open-weights 2B, 4B and 9B models that turn images or text into 3D assets written as code; the output is an editable Python file with a parts plan, real dimensions and materials. Quantized ComfyUI versions, a preprint and the 116K-program training corpus are also released. [Sandflow_ai](https://x.com/Sandflow_ai/status/2132808165926285680) says Dust 9B reaches 98% of Opus 5.5's level on 3D benchmarks in one shot.

- Source & engagement: ThiboNeveu ~140k impressions, 3,052 likes, 3,308 bookmarks; Sandflow_ai ~128k impressions, 2,913 likes.
- Verification: Release **verified** (publisher posts); performance is the vendor's own, **author-claim**.

### comma.ai releases the openpilot 1.0 end-to-end driving model

comma released openpilot 1.0 at its first Autonomy Day. The press release, relayed by [DavidMoss](https://x.com/DavidMoss/status/2132898887514169733), says that for the first time steering, gas and brakes all come from one driving model, learned end-to-end from 10 million minutes of human driving. [comma_ai](https://x.com/comma_ai/status/2132906145828458784) posted the event video.

- Source & engagement: comma_ai ~26.9k impressions, 213 likes; DavidMoss ~17.6k impressions, 206 likes.
- Verification: Release **verified** (official account and relayed press release).

### Soniox launches the Omnio real-time interaction model

[soniox_ai](https://x.com/soniox_ai/status/2132814546972663924) launched Omnio, described as a new category of "interaction models": speech, text, screen context, application state and events are brought into one continuous interaction, so users can speak, type, click or interrupt at any moment, and the application can respond in conversation, show information or use tools. It targets voice agents, in-app assistants and game characters.

- Source & engagement: ~218k impressions, 312 likes.
- Verification: Release **verified** (official post).

### ChatGPT dots get their own email address; Grok Bot turns routines into reusable scripts

[ChatGPT](https://x.com/ChatGPT/status/2132955232338424057) announced that Plus users can give their dot its own email address; Plus, Pro and Business users can ask their dot to email others, and a dot can receive emails but will only act or reply with permission or based on prior instructions, keeping the user in cc by default. Separately, [bot](https://x.com/bot/status/2132945446033133958) says Grok Bot uses code mode to transform routines into repeatable scripts, so routines run twice as fast and use 30% fewer tokens on complex tasks; Musk quoted it as "Grok @Bot upgrades" ([elonmusk](https://x.com/elonmusk/status/2132974018571681861)).

- Source & engagement: ChatGPT ~195k impressions, 2,822 likes; bot ~643k impressions, 9,437 likes.
- Verification: Both updates **verified** (official posts); speed and token savings are the vendor's own, **author-claim**.

### OpenAI: over 25,000 plugins; enterprise report says leading firms use computer-use agents more

[OpenAIDevs](https://x.com/OpenAIDevs/status/2132935810953728406) says the developer community and partners have built over 25,000 plugins for ChatGPT and Codex, up from about 5,000 two months ago, and introduced plugin analytics plus updates to plugin extensions, publishing and review. [OpenAI](https://x.com/OpenAI/status/2132901997800239446) published its Enterprise Signals report, saying teams at frontier firms were 7× as likely as those at typical firms to regularly use AI agents for browser or computer use.

- Source & engagement: OpenAIDevs ~63.9k impressions, 745 likes; OpenAI ~258k impressions, 2,641 likes.
- Verification: Announcements **verified** (official posts); statistics are OpenAI's own, **author-claim**.
