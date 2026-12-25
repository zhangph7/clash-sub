# 测速精选轻量版（2026-12-25）

> 这是一次性测速快照，**不会随上游自动更新**。免费节点存活时间短，失效后请重新测速，或使用自动更新的 `clash.yaml` / `configs/yy1588133.yaml`。

## 订阅地址

```text
https://raw.githubusercontent.com/zhangph7/clash-sub/main/clash-fast.yaml
```

- 共 **16 个节点**：Telegram 最快 10 个、下载最快 10 个，其中 4 个重叠。
- `🚀 轻量选择` 默认选中 `📲 Telegram 最快`；需要下载时切到 `⬇️ 下载最快`，也可以切到 `⚡ 综合自动` 按延迟自动选。
- 已加入 Telegram 常用域名规则和 Telegram 官方 CIDR 列表（共 23 条 Telegram 规则），Telegram 域名/IP 会自动走 `📲 Telegram 最快` 组。

## 测试方法

- 测试时间：2026-12-25 11:07–11:27（北京时间）；内核 Mihomo v1.19.35；候选为 8 个有效来源去重后的 **12912** 个节点。
- Telegram：Mihomo delay API，URL `https://telegram.org/`，3000 ms 超时、要求 HTTP 200。全量初测 338 个成功；对这 338 个再测第二轮，299 个仍成功；按两轮平均延迟取前 10。
- 下载：对第一轮 Telegram 可达的 338 个节点测 `https://speed.cloudflare.com/__down`。1 MiB（16 并发）236 个完整成功 → 选 58 个做 3 MiB 复测（55 个完整成功）→ 前 25 个再做两轮 5 MiB 顺序下载，按两轮均速取前 10。
- 速度按有效载荷字节/耗时换算 Mbps（1 MB = 10^6 bytes）。“Telegram 最快”是到 telegram.org 的 HEAD 延迟，不代表 Telegram 消息发送或文件下载速度。

## 📲 Telegram 最快 Top 10

| # | 节点 | 两轮平均延迟 | 第 1 轮 | 第 2 轮 |
|---:|---|---:|---:|---:|
| 1 | YY｜[AutoMerge#001] 🇩🇪250440 \| ⚡️Telegram = t.me/S... | 158 ms | 160 ms | 156 ms |
| 2 | LO｜🇫🇷 FR-Vmess-546 | 160 ms | 155 ms | 165 ms |
| 3 | LO｜🇫🇷 FR-Vmess-545 | 164 ms | 145 ms | 183 ms |
| 4 | LO｜🇫🇷 FR-Vmess-549 | 164.5 ms | 167 ms | 162 ms |
| 5 | LO｜SS-586 | 167 ms | 171 ms | 163 ms |
| 6 | LO｜SS-608 | 168 ms | 161 ms | 175 ms |
| 7 | YY｜[zhuhaiuk#023] DE - zhuhai.uk 02 | 178.5 ms | 209 ms | 148 ms |
| 8 | EM｜🇩🇪 德国 \| DEU 9 | 189 ms | 160 ms | 218 ms |
| 9 | YY｜[freeSub#016] D🔴🇩🇪mob[🤖💬🔮🧩]_dokng.com_c17cf2b2 | 190 ms | 210 ms | 170 ms |
| 10 | YY｜[freeSub#074] C🟠🇫🇷hos[🤖💬🔮🧩]_dokng.com_a73b7cf3 | 192 ms | 193 ms | 191 ms |

## ⬇️ 下载最快 Top 10

| # | 节点 | 两轮平均下载速度 | 第 1 轮 | 第 2 轮 |
|---:|---|---:|---:|---:|
| 1 | YY｜[freeSub#016] D🔴🇩🇪mob[🤖💬🔮🧩]_dokng.com_c17cf2b2 | 17.59 Mbps | 17.74 Mbps | 17.44 Mbps |
| 2 | YY｜[zhuhaiuk#024] TH - zhuhai.uk 12 | 17.09 Mbps | 16.87 Mbps | 17.31 Mbps |
| 3 | YY｜[zhuhaiuk#023] DE - zhuhai.uk 02 | 16.79 Mbps | 17.24 Mbps | 16.34 Mbps |
| 4 | EM｜🇩🇪 德国 \| DEU 9 | 14.76 Mbps | 16.04 Mbps | 13.48 Mbps |
| 5 | EM｜🇩🇪 德国 \| DEU | 14.74 Mbps | 15.45 Mbps | 14.03 Mbps |
| 6 | LO｜SS-608 | 14.68 Mbps | 13.46 Mbps | 15.89 Mbps |
| 7 | LO｜🇫🇮 FI-Vless-1450 | 14.3 Mbps | 13.13 Mbps | 15.47 Mbps |
| 8 | LO｜🇪🇪 EE-Vless-103 | 12.76 Mbps | 11.47 Mbps | 14.05 Mbps |
| 9 | DM｜🇺🇸US_191\|5.3MB/s\|K001-260618 [b2de528b4ce5] | 12.64 Mbps | 12.21 Mbps | 13.06 Mbps |
| 10 | DM｜🇺🇸US_26\|8.2MB/s\|R002-260618 [f60433afb5c8] | 12.49 Mbps | 12.26 Mbps | 12.71 Mbps |

机器可读的完整前 10 数据在 [speedtest.json](speedtest.json)。测速结果会随本机网络、时间、节点负载变化，仅供参考。

Telegram CIDR 来源：<https://core.telegram.org/resources/cidr.txt>（2026-12-24 抓取）。
