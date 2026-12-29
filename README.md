# Rule

自用精简 **Loon** 专用网络分流规则集，面向 `Loon 3.5.3+`。  
Curated, traffic-verified proxy rulesets exclusively for **Loon** (`3.5.3+`).

---

## Structure / 仓库说明

```text
rule/
└── <name>   # 单个服务或场景的纯文本 Loon 规则文件（按真实抓包去重精简）
```

- 全部规则按高频使用场景与真实抓包维护，避免臃肿上游全量堆砌。
- 采用无后缀纯文本规则格式（`DOMAIN` / `DOMAIN-SUFFIX` / `DOMAIN-WILDCARD` / `DOMAIN-KEYWORD` / `IP-CIDR` / `IP-ASN` 等），可直接作为 Loon 远程规则集订阅。

---

## Usage / 使用方式

Raw base URL: `https://raw.githubusercontent.com/talltze/rule/main/<file>`

在 Loon 的 **配置 → 分流规则 → 远程规则** 中添加对应 Raw 链接，或在配置文件 `[Remote Rule]` 段中引用：

```ini
[Remote Rule]
https://raw.githubusercontent.com/talltze/rule/main/<file>, policy=<Policy>, tag=<Tag>, enabled=true
```

### Notes / 通用说明

- **版本要求**：部分规则使用 `DOMAIN-WILDCARD`，建议在 `Loon 3.5.3 (Build 1008)+` 中使用。
- **优先级排序**：细分服务规则与直连/CDN 例外规则应放在更宽泛的主规则上方；IP 类规则应放在所有域名规则之后。
- **策略绑定**：单文件规则不内嵌策略名，订阅时按需绑定 `DIRECT`、`REJECT` 或自定义策略组。

---

## Contributors / 贡献者

- **[talltze](https://github.com/talltze)** — Ruleset curation & maintenance / 规则集维护
- **[Gemini](https://github.com/apps/gemini-code-assist)** (`gemini-code-assist[bot]`) — AI-assisted curation & verification / AI 协同整理与校验

---

## Disclaimer / 免责声明

- 本仓库所有规则集仅供个人学习与网络分流测试，请勿用于任何商业用途。
- 请遵守所在地区法律法规及各服务条款，使用本仓库内容产生的任何后果由使用者自行承担。

<sub>For personal learning and network testing only.</sub>
