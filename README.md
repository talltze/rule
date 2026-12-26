# Rule

自用精简网络分流规则集，兼容 **Loon**、**Clash / Mihomo** 与 **Surge**。  
Curated, traffic-verified proxy rulesets compatible with **Loon**, **Clash / Mihomo**, and **Surge**.

---

## Structure / 仓库说明

```text
rule/
└── <name>   # 单个服务或场景的纯文本 classical 规则文件（按真实抓包去重精简）
```

- 全部规则按高频使用场景与真实抓包维护，避免臃肿上游全量堆砌。
- 采用无后缀纯文本经典格式（`DOMAIN` / `DOMAIN-SUFFIX` / `DOMAIN-KEYWORD` / `IP-CIDR` 等），可直接作为远程规则集订阅。

---

## Usage / 使用方式

Raw base URL: `https://raw.githubusercontent.com/talltze/rule/main/<file>`

### Loon

```ini
[Remote Rule]
https://raw.githubusercontent.com/talltze/rule/main/<file>, policy=<Policy>, tag=<Tag>, enabled=true
```

### Clash / Mihomo

```yaml
rule-providers:
  <name>:
    type: http
    behavior: classical
    format: text
    interval: 86400
    url: "https://raw.githubusercontent.com/talltze/rule/main/<file>"
    path: ./rule_providers/<file>.txt
```

### Notes / 通用说明

- **优先级排序**：细分服务规则与直连/CDN 例外规则应放在更宽泛的主规则上方；IP 类规则应放在所有域名规则之后。
- **兼容性**：单文件规则不内嵌策略名，由客户端订阅时按需绑定 `DIRECT`、`REJECT` 或自定义策略组。

---

## Disclaimer / 免责声明

- 本仓库所有规则集仅供个人学习与网络分流测试，请勿用于任何商业用途。
- 请遵守所在地区法律法规及各服务条款，使用本仓库内容产生的任何后果由使用者自行承担。

<sub>For personal learning and network testing only.</sub>
