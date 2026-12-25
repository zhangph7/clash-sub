# 测速精选轻量版（2026-12-25）

> 这是一次性测速快照，**不会随上游自动更新**。免费节点存活时间短，失效后请重新测速，或使用自动更新的 `clash.yaml` / `configs/yy1588133.yaml`。

## 订阅地址

```text
https://raw.githubusercontent.com/zhangph7/clash-sub/main/clash-fast.yaml
```

- 共 **19 个节点**：Telegram 最快 10 个、下载最快 10 个，其中 1 个重叠。
- `🚀 轻量选择` 默认选中 `📲 Telegram 最快`；需要下载时切到 `⬇️ 下载最快`，也可以切到 `⚡ 综合自动` 按延迟自动选。
- 已加入 Telegram 常用域名规则和 Telegram 官方 CIDR 列表（共 23 条 Telegram 规则），Telegram 域名/IP 会自动走 `📲 Telegram 最快` 组。

## 测试方法

- 测试时间：2026-12-25 14:12–14:36（北京时间）；内核 Mihomo v1.19.35；候选为 8 个有效来源去重后的 **13199** 个节点。
- Telegram：Mihomo delay API，URL `https://telegram.org/`，3000 ms 超时、要求 HTTP 200。全量初测 446 个成功；对这 446 个再测第二轮，361 个仍成功；按两轮平均延迟取前 10。
- 下载：对第一轮 Telegram 可达的 446 个节点测 `https://speed.cloudflare.com/__down`。1 MiB（16 并发）255 个完整成功 → 选 57 个做 3 MiB 复测（54 个完整成功）→ 前 25 个再做两轮 5 MiB 顺序下载，按两轮均速取前 10。
- 速度按有效载荷字节/耗时换算 Mbps（1 MB = 10^6 bytes）。“Telegram 最快”是到 telegram.org 的 HEAD 延迟，不代表 Telegram 消息发送或文件下载速度。

## 📲 Telegram 最快 Top 10

| # | 节点 | 两轮平均延迟 | 第 1 轮 | 第 2 轮 |
|---:|---|---:|---:|---:|
| 1 | YY｜[AutoMerge#001] 🇩🇪250440 \| ⚡️Telegram = t.me/S... | 160.5 ms | 160 ms | 161 ms |
| 2 | LO｜🇩🇪 DE-SS-998 | 168.5 ms | 180 ms | 157 ms |
| 3 | LO｜SS-845 | 175 ms | 176 ms | 174 ms |
| 4 | RK｜D🔴🇩🇪hos[🤖💬🧩🎵]_dokng.com_08e74764 | 176.5 ms | 157 ms | 196 ms |
| 5 | LO｜🇩🇪 DE-SS-866 | 182.5 ms | 168 ms | 197 ms |
| 6 | LO｜SS-1014 | 188 ms | 165 ms | 211 ms |
| 7 | YY｜[freeSub#283] D🔴🇩🇪hos[🤖💬🎵🎮]_dokng.com_f53c6917 | 192 ms | 178 ms | 206 ms |
| 8 | LO｜🇫🇷 FR-Vless-303 | 195.5 ms | 195 ms | 196 ms |
| 9 | RK｜D🔴🇳🇱hos[🤖💬🔮🧩]_dokng.com_9b0650db | 199.5 ms | 202 ms | 197 ms |
| 10 | RK｜C🟠🇳🇱hos[🤖💬🧩🎵]_dokng.com_fa4bbe37 | 200.5 ms | 206 ms | 195 ms |

## ⬇️ 下载最快 Top 10

| # | 节点 | 两轮平均下载速度 | 第 1 轮 | 第 2 轮 |
|---:|---|---:|---:|---:|
| 1 | LO｜🇧🇬 BG-Hy2-004 | 17.85 Mbps | 17.48 Mbps | 18.22 Mbps |
| 2 | BA｜美国_加州_12 | 12.2 Mbps | 11.7 Mbps | 12.7 Mbps |
| 3 | RK｜A🟢🇺🇸res[🤖💬🔮🧩]_dokng.com_fa7b2385 | 11.94 Mbps | 11.96 Mbps | 11.91 Mbps |
| 4 | RK｜C🟠🇳🇱hos[🤖💬🧩🎵]_dokng.com_fa4bbe37 | 11.85 Mbps | 10.27 Mbps | 13.43 Mbps |
| 5 | YY｜[freeSub#149] A🟢🇺🇸res[🤖💬🔮🧩]_dokng.com_ff2ab602 | 11.78 Mbps | 11.66 Mbps | 11.9 Mbps |
| 6 | BA｜🇺🇸_US_美国_IPV4 (10) | 11.55 Mbps | 11.12 Mbps | 11.98 Mbps |
| 7 | BA｜🇺🇸_US_美国_IPV4 (4) | 11.46 Mbps | 9.81 Mbps | 13.11 Mbps |
| 8 | EM｜🇫🇷 法国 \| FRA 2 | 11.12 Mbps | 11.05 Mbps | 11.19 Mbps |
| 9 | BA｜美国_加州_08 | 11.1 Mbps | 13.12 Mbps | 9.09 Mbps |
| 10 | YY｜[freeSub#041] A🟢🇺🇸res[🤖💬🔮🧩]_dokng.com_0e08af6f | 11.06 Mbps | 10.76 Mbps | 11.36 Mbps |

机器可读的完整前 10 数据在 [speedtest.json](speedtest.json)。测速结果会随本机网络、时间、节点负载变化，仅供参考。

Telegram CIDR 来源：<https://core.telegram.org/resources/cidr.txt>（2026-12-24 抓取）。
