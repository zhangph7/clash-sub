# 测速精选轻量版（2026-12-26）

> 这是一次性测速快照，**不会随上游自动更新**。免费节点存活时间短，失效后请重新测速，或使用自动更新的 `clash.yaml` / `configs/yy1588133.yaml`。

## 订阅地址

```text
https://raw.githubusercontent.com/zhangph7/clash-sub/main/clash-fast.yaml
```

- 共 **18 个节点**：Telegram 最快 10 个、下载最快 10 个，其中 2 个重叠。
- `🚀 轻量选择` 默认选中 `📲 Telegram 最快`；需要下载时切到 `⬇️ 下载最快`，也可以切到 `⚡ 综合自动` 按延迟自动选。
- 已加入 Telegram 常用域名规则和 Telegram 官方 CIDR 列表（共 23 条 Telegram 规则），Telegram 域名/IP 会自动走 `📲 Telegram 最快` 组。

## 测试方法

- 测试时间：2026-12-26 00:13–00:39（北京时间）；内核 Mihomo v1.19.35；候选为 8 个有效来源去重后的 **13390** 个节点。
- Telegram：Mihomo delay API，URL `https://telegram.org/`，3000 ms 超时、要求 HTTP 200。全量初测 392 个成功；对这 392 个再测第二轮，306 个仍成功；按两轮平均延迟取前 10。
- 下载：对第一轮 Telegram 可达的 392 个节点测 `https://speed.cloudflare.com/__down`。1 MiB（16 并发）174 个完整成功 → 选 58 个做 3 MiB 复测（42 个完整成功）→ 前 25 个再做两轮 5 MiB 顺序下载，按两轮均速取前 10。
- 速度按有效载荷字节/耗时换算 Mbps（1 MB = 10^6 bytes）。“Telegram 最快”是到 telegram.org 的 HEAD 延迟，不代表 Telegram 消息发送或文件下载速度。

## 📲 Telegram 最快 Top 10

| # | 节点 | 两轮平均延迟 | 第 1 轮 | 第 2 轮 |
|---:|---|---:|---:|---:|
| 1 | YY｜[zhuhaiuk#003] DE - zhuhai.uk 03 | 174.5 ms | 187 ms | 162 ms |
| 2 | LO｜🇫🇷 FR-Vless-583 | 182.5 ms | 168 ms | 197 ms |
| 3 | EM｜NL_speednode_0049 | 192 ms | 238 ms | 146 ms |
| 4 | EM｜DE_speednode_0005 | 193.5 ms | 172 ms | 215 ms |
| 5 | EM｜🇩🇪DE_2\|1.2MB/s | 198 ms | 195 ms | 201 ms |
| 6 | EM｜NL_speednode_0048 | 200 ms | 221 ms | 179 ms |
| 7 | EM｜DE_speednode_0003 | 202 ms | 224 ms | 180 ms |
| 8 | EM｜DK_speednode_0011 | 202 ms | 194 ms | 210 ms |
| 9 | EM｜DK_speednode_0012 | 206 ms | 190 ms | 222 ms |
| 10 | EM｜🇩🇪 德国 \| DEU 4 | 209 ms | 194 ms | 224 ms |

## ⬇️ 下载最快 Top 10

| # | 节点 | 两轮平均下载速度 | 第 1 轮 | 第 2 轮 |
|---:|---|---:|---:|---:|
| 1 | EM｜🇩🇪DE_2\|1.2MB/s | 13.77 Mbps | 14.32 Mbps | 13.22 Mbps |
| 2 | YY｜[freeSub#004] D🔴🇰🇷hos_dokng.com_e6634bb5 | 12.87 Mbps | 11.4 Mbps | 14.34 Mbps |
| 3 | EM｜🇩🇪 德国 \| DEU 4 | 12.85 Mbps | 14.32 Mbps | 11.37 Mbps |
| 4 | YY｜[freeSub#127] D🔴🇳🇱hos[🤖💬🔮🧩]_dokng.com_47dbdd00 | 12.17 Mbps | 12.63 Mbps | 11.72 Mbps |
| 5 | EM｜NL_speednode_0054 | 11.33 Mbps | 12.2 Mbps | 10.46 Mbps |
| 6 | YY｜[zhuhaiuk#002] DE - zhuhai.uk 02 | 10.72 Mbps | 10.26 Mbps | 11.17 Mbps |
| 7 | DM｜🇺🇸US_1778\|814KB/s\|A004-260618 [9d78c4b335fb] | 8.91 Mbps | 11.62 Mbps | 6.21 Mbps |
| 8 | PS｜[ermaozi] NL_speednode_0020 \| 768ms | 8.8 Mbps | 5.97 Mbps | 11.63 Mbps |
| 9 | PS｜[freeSub] D🔴🇳🇱hos[🤖💬🔮🧩]_dokng.com_2e05780f \| 741ms | 8.76 Mbps | 5.75 Mbps | 11.77 Mbps |
| 10 | RK｜D🔴🇳🇱hos[🤖💬🔮🧩]_dokng.com_48362131 | 8.49 Mbps | 5.44 Mbps | 11.54 Mbps |

机器可读的完整前 10 数据在 [speedtest.json](speedtest.json)。测速结果会随本机网络、时间、节点负载变化，仅供参考。

Telegram CIDR 来源：<https://core.telegram.org/resources/cidr.txt>（2026-12-24 抓取）。
