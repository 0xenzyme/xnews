---
title: 2026-12-31-中文热点简报
headline: 千问图像语音双连发 · UI-TARS 10 分漏洞 · 港股大模型重挫
type: x-cn-topic-brief
date: 2026-12-31
tags: [x-cn-topics, ai, qwen, alibaba, ui-tars, cve, minimax, zhipu, lastkv, openbmb, kimi, anthropic]
source: x.com（@Alibaba_Qwen、@arena、@ArtificialAnlys、@niandwo、@BaiZhongzh20198、@xiangL006、@SlowMist_Team、@GoPlusZH、@Zefan_Cai、@OpenBMB、@FireworksAI_HQ、@NFT_Chen 等）与 Pluto Security、第一财经、每日经济新闻、Hugging Face
window: 2026-12-30 约 08:00 至 2026-12-31 约 08:00（Asia/Shanghai）
generated: 2026-12-31T08:18:00+08:00
coverage: full
---
# 中文热点简报（2026-12-31）

## 今日必读

### 1. 阿里千问同日发布 Qwen-Image-3.5 与 Qwen-Audio-4-TTS：低价与盲测高分引爆中文圈
- **发生了什么**：12 月 30 日，阿里通义连续发布图像生成编辑模型 Qwen-Image-3.5 和语音模型家族 Qwen-Audio-4。Qwen-Image-3.5 在 Arena 单图编辑榜取得 1,481 分（模型并列第 3、厂商综合第 2，单次编辑中位成本约 0.01 美元），在 Artificial Analysis 图像编辑榜排第 5，并主打多轮连续编辑不跑偏。Qwen-Audio-4-TTS 则在 Artificial Analysis 英语语音盲测 Provider Voice 与 Controlled Voice 双榜夺魁（中文 Controlled Voice 第 3），目前 API 仅向国内阿里云开放。
- **读者视角**：中文区讨论最集中的是“电商与海报改稿终于便宜又稳”以及“什么时候放开源权重”。不少做数字人和视觉工作流的开发者晒出历史用量，直接催更本地权重。
- **热度与来源**：[@Alibaba_Qwen 公告](https://x.com/Alibaba_Qwen/status/2138184689110405281)（10,431 赞 / 937 转发 / 3,882 收藏 / 74.0 万阅读）；[@niandwo 评价 Qwen-Audio-4](https://x.com/niandwo/status/2138148215023440262)（194 赞 / 155 收藏 / 2.2 万阅读）；[@BaiZhongzh20198](https://x.com/BaiZhongzh20198/status/2138192885061390642)（12 赞）；[@xiangL006 成本对比](https://x.com/xiangL006/status/2138204116329316624)（11 赞）。
- **核验**：`verified`（官方发布及 @arena、@ArtificialAnlys 榜单数据一致；具体百轮改图案例仍以官方和社区转述为主）。

### 2. 字节开源 UI-TARS-desktop 曝 CVSS 10.0 漏洞 CVE-2026-81735，npm 三个包仍未修复
- **发生了什么**：安全研究团队 Pluto Security 披露，字节开源桌面 Agent 项目 UI-TARS-desktop 配套 MCP 服务存在未认证远程命令执行漏洞 CVE-2026-81735（CVSS 10.0），VulnCheck 已收入在野利用目录。按文档启用 HTTP 模式后，外部无需认证即可执行系统命令、读写文件与接管浏览器。尽管 GitHub 源码已修补，但字节未向 npm 发新版并已归档仓库，导致 `mcp-http-server@1.2.4` 等 3 个 npm 包至今带洞；普通桌面端默认 stdio 模式不受影响。
- **读者视角**：慢雾、GoPlus 和中文安全博主密集转发提醒“别以为 npm 更新就能修好”，对正在本地跑 MCP 工具链的开发者有直接排查价值。
- **热度与来源**：[@TheHackersNews](https://x.com/TheHackersNews/status/2137818915996832177)（134 赞 / 3.4 万阅读）；[@SlowMist_Team](https://x.com/SlowMist_Team/status/2137867550440788107)（22 赞 / 6,629 阅读）；[@niandwo](https://x.com/niandwo/status/2138229267813290155)（12 赞 / 1,372 阅读）；[@GoPlusZH](https://x.com/GoPlusZH/status/2138138729114173525)（2 赞）；[Pluto Security 原文](https://pluto.security/blog/cvss-10-in-bytedance/)。
- **核验**：`verified`（多方安全团队与原始漏洞披露博文交叉确认）。

### 3. 港股大模型股 12 月 30 日重挫：MiniMax 盘中跌超 17%、智谱跌超 10%
- **发生了什么**：12 月 30 日港股交易时段，大模型概念股出现明显回调。据第一财经与每日经济新闻报道，MINIMAX-W 盘中一度跌超 17%，智谱跌超 10%；收盘时 X 财经账号整理显示 MiniMax 跌 16.01% 收 191 港元、智谱跌 11.96% 收 349 港元，位列当日港股 AI 概念跌幅前列。
- **读者视角**：年底资金兑现叠加开源模型价格战，市场正在重新审视纯模型公司的估值弹性与现金流兑现速度；对关注国产大模型一级/二级市场风向的从业者是重要情绪指标。
- **热度与来源**：[第一财经快讯](https://www.yicai.com/news/103513531.html)；[每日经济新闻](http://www.nbd.com.cn/articles/2026-12-30/4691321.html)；[@Fc2024K 收盘记录](https://x.com/Fc2024K/status/2138427515282800764)。
- **核验**：`verified`（盘中重挫幅度由第一财经与每日经济新闻证实；具体收盘价位来自 X 财经账号转述，未逐笔核对港交所收盘终端）。

### 4. LastKV 开源：仅留最后一层历史 KV Cache，把长上下文显存压低约 10 倍
- **发生了什么**：华人研究者 Zefan Cai 等人开源 LastKV，并在 Hugging Face 上线基于 Qwen4 的预览模型 `LastKV-Qwen4-Preview`。该方法把长序列分块，仅用最后一层的 KV 作为历史块的跨层共享缓存，将持久化 KV 存储逼近 `1/L`。早期实测称每 token KV 占用从 20 KiB 降至 2 KiB，保留约 95.5% 完整 KV 质量，单卡可承载的长上下文编程 Agent 并发数大幅提升。
- **读者视角**：直击长上下文 Agent 推理最贵的显存墙，而且直接给出 Qwen4 预览权重，方便国内推理与自托管团队上手验证。
- **热度与来源**：[@Zefan_Cai](https://x.com/Zefan_Cai/status/2138140810881413536)（716 赞 / 69 转发 / 728 收藏 / 12.3 万阅读）；[@unifiedenergy11](https://x.com/unifiedenergy11/status/2138196665924231427)（336 赞 / 415 收藏 / 1.5 万阅读）；[项目页](https://zefancai.com/research/lastkv/) 与 [Hugging Face](https://huggingface.co/ZefanCai/LastKV-Qwen4-Preview)。
- **核验**：`verified`（论文项目页与权重公开可查；质量保留率与并发倍数为作者与早期评测口径）。

## 更多话题

### 5. OpenBMB 推出开源桌面端全双工框架 CPM-o Desktop 并启动 1.8 万美元挑战赛
- **发生了什么**：继前一日开源 MiniCPM-o 5.5 权重后，面壁智能 / OpenBMB 于 12 月 30 日上线开源桌面代理框架 CPM-o Desktop，支持在 Agent 执行任务时实时语音打断、追问与改指令，并同步启动总奖金 1.8 万美元的“Reach Higher”开发者挑战赛，展示了多个社区桌面与智能家居原型。
- **读者视角**：把全双工权重进一步落成可直接跑在桌面端的开源套壳框架，降低了国内开发者做实时语音视觉 Agent 的试错成本。
- **热度与来源**：[@OpenBMB CPM-o Desktop](https://x.com/OpenBMB/status/2138104001665310735)（373 赞 / 34 转发 / 235 收藏 / 1.6 万阅读）；[@OpenBMB 挑战赛](https://x.com/OpenBMB/status/2138289282423091436)（127 赞 / 122 收藏 / 4,827 阅读）。
- **核验**：`verified`（官方账号连续发布）。

### 6. Kimi K3.2 Flash（335B）上线 Fireworks AI，中文社区催更开源权重
- **发生了什么**：Fireworks AI 上线月之暗面 Kimi K3.2 Flash，公开其约 335B 参数体量（约为 2.8T Kimi K3.1 Pro 的 1/8），提供最高 270 TPS 与 ZDR 认证，在合同与金融类 Agent 基准中表现突出。海内外开发者随即围绕“335B 能否塞进单机工作站”和“何时放权重”展开热议。
- **读者视角**：年末国产模型在 300B 级高速高性价比档位竞争白热化，K3.2 Flash 的海外托管表现成了重要风向标。
- **热度与来源**：[@FireworksAI_HQ](https://x.com/FireworksAI_HQ/status/2138348133604307220)（308 赞 / 4.4 万阅读）；[@casper_hansen_](https://x.com/casper_hansen_/status/2138353458055131327)（1,034 赞 / 12.3 万阅读）；[@CryY666666 年底国产盘点](https://x.com/CryY666666/status/2138370790991245738)（5 赞）。
- **核验**：`verified`（托管上线与规格由 Fireworks AI 官方确认；开源权重计划目前仅为社区猜测）。

### 7. Anthropic 设备指纹风波在中文区发酵：Umber Finch 之外再被指涉 Glistening Summit 与 Sift
- **发生了什么**：继 Anthropic 承认曾短期运行隐蔽设备检查模块 Umber Finch 后，海外研究者又曝出客户端存在指向同端点的 Glistening Summit 模块；中文区用户同步翻出 Anthropic 官网子处理器列表中的第三方反欺诈服务 Sift，对桌面端隐私边界表达强烈不满。
- **读者视角**：Claude 是国内不少独立开发者和程序员的主力工具，这类客户端隐蔽采集争议直接关系到账号安全与开发环境隐私。
- **热度与来源**：[@omeragoldberg](https://x.com/omeragoldberg/status/2138060760173490359)（3,067 赞 / 10.4 万阅读）；[@NFT_Chen 中文讨论](https://x.com/NFT_Chen/status/2138331702837850555)（15 赞 / 1,519 阅读）。
- **核验**：`author-claim`（Umber Finch 获官方确认；Glistening Summit 与 Sift 的具体采集范围仍待 Anthropic 进一步说明）。
