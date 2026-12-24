# Rules

自用精简网络分流规则集，兼容 **Loon**、**Clash / Mihomo** 与 **Surge**。  
Curated, traffic-verified proxy rulesets compatible with **Loon**, **Clash / Mihomo**, and **Surge**.

- 所有规则基于真实抓包与高频使用场景维护，避免臃肿上游全量堆砌。
- 每周定期核查主流服务新增域名，保持去重与精简。

---

## Ruleset Index / 规则清单

Raw base URL: https://raw.githubusercontent.com/talltze/rules/main/<file>

### AI Services / AI 服务

| File | Description | Raw |
| :--- | :--- | :--- |
| [openai](./openai) | OpenAI / ChatGPT / Sora | [Raw](https://raw.githubusercontent.com/talltze/rules/main/openai) |
| [Anthropic](./anthropic) | Anthropic / Claude | [Raw](https://raw.githubusercontent.com/talltze/rules/main/anthropic) |
| [Gemini](./gemini) | Google Gemini / AI Studio / Antigravity | [Raw](https://raw.githubusercontent.com/talltze/rules/main/gemini) |
| [Grok](./grok) | xAI / Grok | [Raw](https://raw.githubusercontent.com/talltze/rules/main/grok) |
| [Siri AI](./siriai) | Apple Intelligence / Siri AI | [Raw](https://raw.githubusercontent.com/talltze/rules/main/siriai) |

### Finance & Banking / 金融与银行

| File | Description | Raw |
| :--- | :--- | :--- |
| [Financial](./financial) | Hong Kong Banks (Traditional & All 8 Digital Banks) / 香港主流传统银行与全部 8 家数字银行 | [Raw](https://raw.githubusercontent.com/talltze/rules/main/financial) |
| [wise](./wise) | Wise (formerly TransferWise) | [Raw](https://raw.githubusercontent.com/talltze/rules/main/wise) |
| [paypal](./paypal) | PayPal | [Raw](https://raw.githubusercontent.com/talltze/rules/main/paypal) |

### Streaming & Social / 流媒体与社交

| File | Description | Raw |
| :--- | :--- | :--- |
| [youtube](./youtube) | YouTube | [Raw](https://raw.githubusercontent.com/talltze/rules/main/youtube) |
| [youtubemusic](./youtubemusic) | YouTube Music | [Raw](https://raw.githubusercontent.com/talltze/rules/main/youtubemusic) |
| [Netflix](./netflix) | Netflix | [Raw](https://raw.githubusercontent.com/talltze/rules/main/netflix) |
| [spotify](./spotify) | Spotify | [Raw](https://raw.githubusercontent.com/talltze/rules/main/spotify) |
| [	iktok](./tiktok) | TikTok | [Raw](https://raw.githubusercontent.com/talltze/rules/main/tiktok) |
| [meta](./meta) | Meta / Facebook / Instagram / Threads / WhatsApp | [Raw](https://raw.githubusercontent.com/talltze/rules/main/meta) |
| [muse](./muse) | Meta AI / Muse / Ray-Ban Meta | [Raw](https://raw.githubusercontent.com/talltze/rules/main/muse) |
| [x](./x) | X (Twitter) | [Raw](https://raw.githubusercontent.com/talltze/rules/main/x) |
| [	elegram](./telegram) | Telegram | [Raw](https://raw.githubusercontent.com/talltze/rules/main/telegram) |
| [wechat](./wechat) | WeChat / 微信（含海外加速域名与直连兜底） | [Raw](https://raw.githubusercontent.com/talltze/rules/main/wechat) |

### Gaming / 游戏

| File | Description | Raw |
| :--- | :--- | :--- |
| [steam](./steam) | Steam Store & Community | [Raw](https://raw.githubusercontent.com/talltze/rules/main/steam) |
| [steamcn](./steamcn) | Steam CN Download & Direct | [Raw](https://raw.githubusercontent.com/talltze/rules/main/steamcn) |

### Core & Infrastructure / 基础服务

| File | Description | Raw |
| :--- | :--- | :--- |
| [google](./google) | Google Services | [Raw](https://raw.githubusercontent.com/talltze/rules/main/google) |
| [github](./github) | GitHub | [Raw](https://raw.githubusercontent.com/talltze/rules/main/github) |
| [cloudflare](./cloudflare) | Cloudflare | [Raw](https://raw.githubusercontent.com/talltze/rules/main/cloudflare) |

### Custom & Utility / 专项规则

| File | Description | Raw |
| :--- | :--- | :--- |
| [ntisnapback](./antisnapback) | Anti-Snapback / 防止定位或区服回弹 | [Raw](https://raw.githubusercontent.com/talltze/rules/main/antisnapback) |
| [douyinapi](./douyinapi) | Douyin API | [Raw](https://raw.githubusercontent.com/talltze/rules/main/douyinapi) |
| [xiaohongshuapi](./xiaohongshuapi) | Xiaohongshu API | [Raw](https://raw.githubusercontent.com/talltze/rules/main/xiaohongshuapi) |

---

## Usage / 使用方式

### Loon

`ini
[Remote Rule]
https://raw.githubusercontent.com/talltze/rules/main/financial, policy=DIRECT, tag=Financial, enabled=true
https://raw.githubusercontent.com/talltze/rules/main/openai, policy=AI, tag=OpenAI, enabled=true
`

### Clash / Mihomo

`yaml
rule-providers:
  financial:
    type: http
    behavior: classical
    format: text
    url: "https://raw.githubusercontent.com/talltze/rules/main/financial"
    path: ./ruleset/financial.list
    interval: 86400
`

---

<sub>For personal learning and network testing only.</sub>
