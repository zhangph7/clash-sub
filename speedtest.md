# 测速精选轻量版（2026-12-24）

> 这是一次性测速快照，**不会随上游自动更新**。免费节点存活时间短，失效后请重新测速，或使用自动更新的 `clash.yaml` / `configs/yy1588133.yaml`。

## 订阅地址

```text
https://raw.githubusercontent.com/zhangph7/clash-sub/main/clash-fast.yaml
```

- 共 **16 个节点**：Telegram 最快 10 个、下载最快 10 个，其中 4 个重叠。
- `🚀 轻量选择` 默认选中 `📲 Telegram 最快`；需要下载时切到 `⬇️ 下载最快`，也可以切到 `⚡ 综合自动` 按延迟自动选。
- 已加入 Telegram 常用域名规则和 Telegram 官方 CIDR 列表（共 23 条 Telegram 规则），Telegram 域名/IP 会自动走 `📲 Telegram 最快` 组。

## 测试方法

- 测试时间：2026-12-24 22:12–22:35（北京时间）；内核 Mihomo v1.19.35；候选为 7 个有效来源去重后的 **12726** 个节点。
- Telegram：Mihomo delay API，URL `https://telegram.org/`，3000 ms 超时、要求 HTTP 200。全量初测 272 个成功；对这 272 个再测第二轮，187 个仍成功；按两轮平均延迟取前 10。
- 下载：对第一轮 Telegram 可达的 272 个节点测 `https://speed.cloudflare.com/__down`。1 MiB（16 并发）118 个完整成功 → 选 52 个做 3 MiB 复测（41 个完整成功）→ 前 25 个再做两轮 5 MiB 顺序下载，按两轮均速取前 10。
- 速度按有效载荷字节/耗时换算 Mbps（1 MB = 10^6 bytes）。“Telegram 最快”是到 telegram.org 的 HEAD 延迟，不代表 Telegram 消息发送或文件下载速度。

## 📲 Telegram 最快 Top 10

| # | 节点 | 两轮平均延迟 | 第 1 轮 | 第 2 轮 |
|---:|---|---:|---:|---:|
| 1 | YY｜[AutoMerge#006] 🇩🇪 德国 \| DEU 13 | 198 ms | 202 ms | 194 ms |
| 2 | YY｜[freeSub#016] D🔴🇩🇪mob[🤖💬🔮🧩]_dokng.com_c17cf2b2 | 200 ms | 198 ms | 202 ms |
| 3 | PS｜[ermaozi] DK_speednode_0004 \| 661ms | 201.5 ms | 202 ms | 201 ms |
| 4 | YY｜[zhuhaiuk#006] DE - zhuhai.uk 02 | 208 ms | 204 ms | 212 ms |
| 5 | PS｜[ermaozi] DK_speednode_0005 \| 647ms | 209 ms | 221 ms | 197 ms |
| 6 | YY｜[freeSub#283] D🔴🇩🇪hos[🤖💬🎵🎮]_dokng.com_f53c6917 | 209.5 ms | 203 ms | 216 ms |
| 7 | YY｜[NoMoreWalls#261] 🇳🇱 荷兰 \| NLD | 211.5 ms | 212 ms | 211 ms |
| 8 | EM｜🇫🇷 法国 \| FRA | 213.5 ms | 214 ms | 213 ms |
| 9 | LO｜🇩🇪 DE-Vless-2071 | 215 ms | 225 ms | 205 ms |
| 10 | YY｜[freeSub#021] D🔴🇩🇪hos[🤖💬🧩🎵]_dokng.com_8d208906 | 217.5 ms | 226 ms | 209 ms |

## ⬇️ 下载最快 Top 10

| # | 节点 | 两轮平均下载速度 | 第 1 轮 | 第 2 轮 |
|---:|---|---:|---:|---:|
| 1 | YY｜[zhuhaiuk#006] DE - zhuhai.uk 02 | 13.94 Mbps | 13.27 Mbps | 14.62 Mbps |
| 2 | YY｜[AutoMerge#006] 🇩🇪 德国 \| DEU 13 | 13.36 Mbps | 12.75 Mbps | 13.97 Mbps |
| 3 | LO｜🇫🇮 FI-Vless-1635 | 13.34 Mbps | 12.66 Mbps | 14.03 Mbps |
| 4 | YY｜[freeSub#283] D🔴🇩🇪hos[🤖💬🎵🎮]_dokng.com_f53c6917 | 12.09 Mbps | 11.26 Mbps | 12.91 Mbps |
| 5 | YY｜[freeSub#021] D🔴🇩🇪hos[🤖💬🧩🎵]_dokng.com_8d208906 | 11.65 Mbps | 9.02 Mbps | 14.27 Mbps |
| 6 | LO｜🇵🇱 PL-Vless-807 | 10.9 Mbps | 11.78 Mbps | 10.03 Mbps |
| 7 | LO｜🇺🇸 US-Vmess-391 | 9.23 Mbps | 12.12 Mbps | 6.33 Mbps |
| 8 | YY｜[NoMoreWalls#272] DK_speednode_0006 | 8.69 Mbps | 13.69 Mbps | 3.69 Mbps |
| 9 | YY｜[freeSub#118] D🔴🇳🇱hos[🤖💬🔮🧩]_dokng.com_f4205fb0 | 8.42 Mbps | 5.75 Mbps | 11.09 Mbps |
| 10 | PS｜[ermaozi] NL_speednode_0020 \| 611ms | 8.04 Mbps | 6.77 Mbps | 9.32 Mbps |

机器可读的完整前 10 数据在 [speedtest.json](speedtest.json)。测速结果会随本机网络、时间、节点负载变化，仅供参考。

Telegram CIDR 来源：<https://core.telegram.org/resources/cidr.txt>（2026-12-24 抓取）。
