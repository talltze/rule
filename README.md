# Rule

自用精简网络分流规则集，兼容 **Loon**、**Clash / Mihomo** 与 **Surge**。  
Curated, traffic-verified proxy rulesets compatible with **Loon**, **Clash / Mihomo**, and **Surge**.

- 所有规则基于真实抓包与高频使用场景维护，避免臃肿上游全量堆砌。
- 每周定期核查主流服务新增域名，保持去重与精简。

---

## Ruleset Index / 规则清单

Raw base URL: https://raw.githubusercontent.com/talltze/rule/main/<file>

### AI Services / AI 服务

| File | Description | Raw |
| :--- | :--- | :--- |
| [OpenAI](./openai) | OpenAI / ChatGPT / Sora | [Raw](https://raw.githubusercontent.com/talltze/rule/main/openai) |
| [Anthropic](./anthropic) | Anthropic / Claude | [Raw](https://raw.githubusercontent.com/talltze/rule/main/anthropic) |
| [Gemini](./gemini) | Google Gemini / AI Studio / Antigravity | [Raw](https://raw.githubusercontent.com/talltze/rule/main/gemini) |
| [Grok](./grok) | xAI / Grok | [Raw](https://raw.githubusercontent.com/talltze/rule/main/grok) |
| [Siri AI](./siriai) | Apple Intelligence / Siri AI | [Raw](https://raw.githubusercontent.com/talltze/rule/main/siriai) |

### Finance & Banking / 金融与银行

| File | Description | Raw |
| :--- | :--- | :--- |
| [Financial](./financial) | Hong Kong Banks (Traditional & All 8 Digital Banks) / 香港主流传统银行与全部 8 家数字银行 | [Raw](https://raw.githubusercontent.com/talltze/rule/main/financial) |
| [Wise](./wise) | Wise (formerly TransferWise) | [Raw](https://raw.githubusercontent.com/talltze/rule/main/wise) |
| [PayPal](./paypal) | PayPal | [Raw](https://raw.githubusercontent.com/talltze/rule/main/paypal) |

### Streaming & Social / 流媒体与社交

| File | Description | Raw |
| :--- | :--- | :--- |
| [YouTube](./youtube) | YouTube | [Raw](https://raw.githubusercontent.com/talltze/rule/main/youtube) |
| [YouTubeMusic](./youtubemusic) | YouTube Music | [Raw](https://raw.githubusercontent.com/talltze/rule/main/youtubemusic) |
| [Netflix](./netflix) | Netflix | [Raw](https://raw.githubusercontent.com/talltze/rule/main/netflix) |
| [PrimeVideo](./primevideo) | Amazon Prime Video | [Raw](https://raw.githubusercontent.com/talltze/rule/main/primevideo) |
| [Disney+](./disney) | Disney+ / Star+ / Hotstar | [Raw](https://raw.githubusercontent.com/talltze/rule/main/disney) |
| [Spotify](./spotify) | Spotify | [Raw](https://raw.githubusercontent.com/talltze/rule/main/spotify) |
| [TikTok](./tiktok) | TikTok | [Raw](https://raw.githubusercontent.com/talltze/rule/main/tiktok) |
| [Meta](./meta) | Meta / Facebook / Instagram / Threads / WhatsApp | [Raw](https://raw.githubusercontent.com/talltze/rule/main/meta) |
| [Muse](./muse) | Meta AI / Muse / Ray-Ban Meta | [Raw](https://raw.githubusercontent.com/talltze/rule/main/muse) |
| [X](./x) | X (Twitter) | [Raw](https://raw.githubusercontent.com/talltze/rule/main/x) |
| [Telegram](./telegram) | Telegram | [Raw](https://raw.githubusercontent.com/talltze/rule/main/telegram) |
| [WeChat](./wechat) | WeChat / 微信（含海外加速域名与直连兜底） | [Raw](https://raw.githubusercontent.com/talltze/rule/main/wechat) |

### Gaming / 游戏

| File | Description | Raw |
| :--- | :--- | :--- |
| [Steam](./steam) | Steam Store & Community | [Raw](https://raw.githubusercontent.com/talltze/rule/main/steam) |
| [SteamCN](./steamcn) | Steam CN Download & Direct | [Raw](https://raw.githubusercontent.com/talltze/rule/main/steamcn) |
| [Xbox](./xbox) | Xbox / Xbox Live / Game Pass / xCloud | [Raw](https://raw.githubusercontent.com/talltze/rule/main/xbox) |

### Core & Infrastructure / 基础服务

| File | Description | Raw |
| :--- | :--- | :--- |
| [Google](./google) | Google Services | [Raw](https://raw.githubusercontent.com/talltze/rule/main/google) |
| [GitHub](./github) | GitHub | [Raw](https://raw.githubusercontent.com/talltze/rule/main/github) |
| [Cloudflare](./cloudflare) | Cloudflare | [Raw](https://raw.githubusercontent.com/talltze/rule/main/cloudflare) |
| [Speedtest](./speedtest) | Speedtest by Ookla (Video Test & Downdetector) | [Raw](https://raw.githubusercontent.com/talltze/rule/main/speedtest) |

### Custom & Utility / 专项规则

| File | Description | Raw |
| :--- | :--- | :--- |
| [Antisnapback](./antisnapback) | Anti-Snapback / 防止定位或区服回弹 | [Raw](https://raw.githubusercontent.com/talltze/rule/main/antisnapback) |
| [ByteDanceCN](./bytedancecn) | ByteDance / DouYin Media, BGM & Local Life Direct (Place above DouYinAPI) | [Raw](https://raw.githubusercontent.com/talltze/rule/main/bytedancecn) |
| [DouYinAPI](./douyinapi) | DouYin API | [Raw](https://raw.githubusercontent.com/talltze/rule/main/douyinapi) |
| [XiaoHongShuAPI](./xiaohongshuapi) | XiaoHongShu API | [Raw](https://raw.githubusercontent.com/talltze/rule/main/xiaohongshuapi) |

---

## Usage / 使用方式

### Loon

`ini
[Remote Rule]
https://raw.githubusercontent.com/talltze/rule/main/financial, policy=DIRECT, tag=Financial, enabled=true
https://raw.githubusercontent.com/talltze/rule/main/openai, policy=AI, tag=OpenAI, enabled=true
`

### Clash / Mihomo

`yaml
rule-providers:
  financial:
    type: http
    behavior: classical
    format: text
    url: "https://raw.githubusercontent.com/talltze/rule/main/financial"
    path: ./ruleset/financial.list
    interval: 86400
`

---

<sub>For personal learning and network testing only.</sub>
