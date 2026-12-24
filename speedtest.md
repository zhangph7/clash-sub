# 测速精选轻量版（2026-12-24）

> 这是一次性测速快照，**不会随上游自动更新**。免费节点存活时间短，失效后请重新测速，或使用自动更新的 `clash.yaml` / `configs/yy1588133.yaml`。

## 订阅地址

```text
https://raw.githubusercontent.com/zhangph7/clash-sub/main/clash-fast.yaml
```

- 共 **17 个节点**：Telegram 最快 10 个、下载最快 10 个，其中 3 个重叠。
- `🚀 轻量选择` 默认选中 `📲 Telegram 最快`；需要下载时切到 `⬇️ 下载最快`，也可以切到 `⚡ 综合自动` 按延迟自动选。
- 已加入 Telegram 常用域名规则和 Telegram 官方 CIDR 列表（共 23 条 Telegram 规则），Telegram 域名/IP 会自动走 `📲 Telegram 最快` 组。

## 测试方法

- 测试时间：2026-12-24 17:28–17:51（北京时间）；内核 Mihomo v1.19.35；候选为 7 个有效来源去重后的 **12,425** 个节点。
- Telegram：Mihomo delay API，URL `https://telegram.org/`，3000 ms 超时、要求 HTTP 200。全量初测 471 个成功；对这 471 个再测第二轮，291 个仍成功；按两轮平均延迟取前 10。
- 下载：对第一轮 Telegram 可达的 471 个节点测 `https://speed.cloudflare.com/__down`。1 MiB（16 并发）251 个完整成功 → 选 59 个做 3 MiB 复测（47 个完整成功）→ 前 25 个再做两轮 5 MiB 顺序下载，按两轮均速取前 10。
- 速度按有效载荷字节/耗时换算 Mbps（1 MB = 10^6 bytes）。“Telegram 最快”是到 telegram.org 的 HEAD 延迟，不代表 Telegram 消息发送或文件下载速度。

## 📲 Telegram 最快 Top 10

| # | 节点 | 两轮平均延迟 | 第 1 轮 | 第 2 轮 |
|---:|---|---:|---:|---:|
| 1 | LO｜🇩🇪 DE-Vless-1853 | 183 ms | 158 ms | 208 ms |
| 2 | LO｜SS-594 | 200.5 ms | 228 ms | 173 ms |
| 3 | LO｜🇩🇪 DE-Vless-440 | 201 ms | 207 ms | 195 ms |
| 4 | LO｜🇫🇮 FI-Vless-1635 | 201 ms | 215 ms | 187 ms |
| 5 | YY｜[freeSub#016] D🔴🇩🇪mob[🤖💬🔮🧩]_dokng.com_c17cf2b2 | 206 ms | 190 ms | 222 ms |
| 6 | YY｜[freeSub#059] D🔴🇫🇷hos[💬🔮🧩🎵]_dokng.com_a19a479b | 206 ms | 206 ms | 206 ms |
| 7 | LO｜🇬🇧 GB-Vless-795 | 208 ms | 202 ms | 214 ms |
| 8 | YY｜[freeSub#054] D🔴🇷🇴hos[🤖💬🔮🧩]_dokng.com_c52f2f9b | 211.5 ms | 216 ms | 207 ms |
| 9 | YY｜[freeSub#046] D🔴🇷🇴hos[🤖💬🔮🧩]_dokng.com_caa83497 | 212 ms | 214 ms | 210 ms |
| 10 | LO｜🇬🇧 GB-Vless-793 | 213 ms | 224 ms | 202 ms |

## ⬇️ 下载最快 Top 10

| # | 节点 | 两轮平均下载速度 | 第 1 轮 | 第 2 轮 |
|---:|---|---:|---:|---:|
| 1 | LO｜🇭🇰 HK-SS-1054 | 16.49 Mbps | 16.89 Mbps | 16.1 Mbps |
| 2 | YY｜[freeSub#016] D🔴🇩🇪mob[🤖💬🔮🧩]_dokng.com_c17cf2b2 | 15.3 Mbps | 15.75 Mbps | 14.85 Mbps |
| 3 | LO｜🇫🇮 FI-Vless-1635 | 14.47 Mbps | 13.82 Mbps | 15.11 Mbps |
| 4 | YY｜[freeSub#018] D🔴🇺🇸hos[🤖💬🔮🧩]_dokng.com_d16eb79e | 13.71 Mbps | 13.7 Mbps | 13.73 Mbps |
| 5 | PS｜[freeSub] D🔴🇺🇸hos[🤖💬🧩🎵]_dokng.com_a773897f \| 140ms | 13.71 Mbps | 14.48 Mbps | 12.93 Mbps |
| 6 | LO｜SS-594 | 13.7 Mbps | 16.8 Mbps | 10.6 Mbps |
| 7 | LO｜SS-421 | 13.67 Mbps | 13.98 Mbps | 13.37 Mbps |
| 8 | DM｜🇺🇸US_198\|7.7MB/s\|K001-260618 [b2de528b4ce5] | 12.98 Mbps | 13.09 Mbps | 12.88 Mbps |
| 9 | YY｜[freeSub#004] D🔴🇺🇸hos[🤖🔮🧩🎵]_dokng.com_1db8b948 | 12.71 Mbps | 14.39 Mbps | 11.03 Mbps |
| 10 | YY｜[freeSub#082] D🔴🇺🇸hos[🤖💬🔮🧩]_dokng.com_e1a5b654 | 12.62 Mbps | 12.53 Mbps | 12.72 Mbps |

机器可读的完整前 10 数据在 [speedtest.json](speedtest.json)。测速结果会随本机网络、时间、节点负载变化，仅供参考。

Telegram CIDR 来源：<https://core.telegram.org/resources/cidr.txt>（2026-12-24 抓取）。
