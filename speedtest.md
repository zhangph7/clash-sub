# Telegram 延迟和下载速度实测

北京时间 2026-12-27 23:25–23:31，本机使用 Mihomo v1.19.35 复测。Telegram 官网响应最快的节点为 **TG01 · 德国 · SS · DM**，两轮平均 **673 ms**。下载最快的节点为 **DL01 · 英国 · VMESS · YY**，两轮平均 **13.48 Mbps**。

初筛时间为 2026-12-27 18:44–18:53（北京时间）。本榜使用上方复测时段的新成绩。主订阅独立更新，节点名单可能已有变化。

## 轻量订阅

| 配置 | 节点数 | 默认行为 |
|---|---:|---|
| [综合版](https://raw.githubusercontent.com/zhangph7/clash-sub/main/clash-fast.yaml) | 19 | Telegram 走低延迟组，其他代理流量走下载组 |
| [Telegram 专用版](https://raw.githubusercontent.com/zhangph7/clash-sub/main/clash-telegram.yaml) | 10 | 优先使用低延迟节点 |
| [下载专用版](https://raw.githubusercontent.com/zhangph7/clash-sub/main/clash-download.yaml) | 10 | 优先使用高速下载节点 |

两个榜单合计 19 个不同节点。TG 和 DL 后的数字分别代表延迟和下载排名，地区沿用上游标注。策略组按榜单顺序选择可用节点，每 5 分钟检查连通性。轻量版为固定快照，自动任务只刷新 [主订阅](https://raw.githubusercontent.com/zhangph7/clash-sub/main/clash.yaml) 和单源镜像。

## Telegram 官网响应延迟

单位为毫秒，越低越好。这里只测到 telegram.org 的 HTTPS 响应，实际消息收发和文件传输还受 Telegram 数据中心及网络情况影响。

| 排名 | 节点 | 平均 ms | 第 1 轮 | 第 2 轮 |
|---:|---|---:|---:|---:|
| 1 | TG01 · 德国 · SS · DM | **673** | 605 | 741 |
| 2 | TG02 · 德国 · HTTP · PS | **833** | 819 | 847 |
| 3 | TG03 · 德国 · HTTP · ZH | **890.5** | 888 | 893 |
| 4 | TG04 · 德国 · VMESS · KO | **894** | 900 | 888 |
| 5 | TG05 · 丹麦 · HTTP · PS | **938** | 948 | 928 |
| 6 | TG06 · 丹麦 · HTTP · YY | **943.5** | 899 | 988 |
| 7 | TG07 · 丹麦 · HTTP · EM | **956.5** | 1002 | 911 |
| 8 | TG08 · 德国 · VLESS · YY | **958** | 900 | 1016 |
| 9 | TG09+DL05 · 德国 · SS · YY | **980** | 959 | 1001 |
| 10 | TG10 · 德国 · SS · LO | **990** | 996 | 984 |

## Cloudflare 下载速度

两次分别下载 5 MiB，按平均 Mbps 降序排列。MB/s 为十进制每秒兆字节数，约等于 Mbps 除以 8。

| 排名 | 节点 | 平均 Mbps | 约 MB/s | 第 1 轮 Mbps | 第 2 轮 Mbps |
|---:|---|---:|---:|---:|---:|
| 1 | DL01 · 英国 · VMESS · YY | **13.48** | 1.69 | 13.55 | 13.41 |
| 2 | DL02 · 台湾 · HTTP · YY | **13.19** | 1.65 | 13.99 | 12.39 |
| 3 | DL03 · 美国 · VLESS · LO | **12.1** | 1.51 | 11.77 | 12.44 |
| 4 | DL04 · 墨西哥 · VMESS · DM | **9.41** | 1.18 | 9.52 | 9.29 |
| 5 | TG09+DL05 · 德国 · SS · YY | **7.05** | 0.88 | 6.98 | 7.13 |
| 6 | DL06 · 美国 · HTTP · DM | **6.96** | 0.87 | 5.29 | 8.62 |
| 7 | DL07 · 阿联酋 · SS · LO | **6.96** | 0.87 | 7.43 | 6.48 |
| 8 | DL08 · 巴西 · VLESS · LO | **6.9** | 0.86 | 6.64 | 7.16 |
| 9 | DL09 · 尼日利亚 · SS · YY | **6.78** | 0.85 | 7.3 | 6.26 |
| 10 | DL10 · 阿联酋 · SS · LO | **6.46** | 0.81 | 5.89 | 7.03 |

## 原 17 个精选节点复测

下表保留 [连通性快照](clash-tested.yaml) 的节点名。Telegram 列为两轮复测均值，下载列为初筛阶段 3 MiB 的成绩。下载排名使用上方两轮 5 MiB 单独测试。破折号表示没有完整成绩或未上榜。

| 原节点 | Telegram 平均 ms | 初筛下载 Mbps | 本次入选 |
|---|---:|---:|---|
| 01｜德国 · SS · kooker | 673 | HTTP 403 | TG01 · 德国 · SS · DM |
| 02｜德国 · VLESS · shaoyouvip | — | — | — |
| 03｜德国 · VMESS · kooker | 894 | 4.14 | TG04 · 德国 · VMESS · KO |
| 04｜香港 · VLESS · haiwanai | — | — | — |
| 05｜德国 · VLESS · zhuhaiuk | 958 | HTTP 403 | TG08 · 德国 · VLESS · YY |
| 06｜爱沙尼亚 · VLESS · kooker | — | 8.87 | — |
| 07｜巴西 · SS · kooker | — | 4.66 | — |
| 08｜巴西 · SS · haiwanai | — | 4.81 | — |
| 09｜墨西哥 · VMESS · kooker | 1488 | 7.9 | DL04 · 墨西哥 · VMESS · DM |
| 10｜德国 · SS · shaoyouvip | 990 | HTTP 403 | TG10 · 德国 · SS · LO |
| 11｜巴西 · SS · haiwanai | 1676 | — | — |
| 12｜法国 · VLESS · zhuhaiuk | 1441.5 | HTTP 403 | — |
| 13｜巴西 · VMESS · kooker | 2012.5 | 4.3 | — |
| 14｜巴西 · VMESS · kooker | 2114 | — | — |
| 15｜巴西 · VMESS · zhuhaiuk | 2300 | 4.77 | — |
| 16｜巴西 · VLESS · zhuhaiuk | 2039 | 5.07 | — |
| 17｜尼日利亚 · SS · kooker | 1411.5 | 9.2 | DL09 · 尼日利亚 · SS · YY |

## 样本与限制

1. 从 13 个有效来源整理出 13,846 条不同配置。相同服务器、端口和协议只选一条，优先保留原 17 节点，减少 6,277 条重复测试。跳过 118 条非公网、解析失败或端口无效的记录。候选包括仅提供单源镜像的仓库。
2. 通过 Mihomo 向 [Telegram 官网](https://telegram.org/) 发起 HTTPS HEAD 请求，3 秒内返回 200 才计入。共测 7,451 组，首轮 272 组通过，第二轮 208 组通过。取两轮平均延迟最低的 30 台不同服务器，再加原精选节点，共 43 组。以 4 并发正序、倒序各测一次，34 组两次均成功，最终按这两次均值排名。
3. 对首轮 Telegram 可达的 264 台不同服务器，使用 [Cloudflare](https://speed.cloudflare.com/) 实际下载 1 MiB。有 56 台完成。速度靠前的 36 台、Telegram 初筛前 10 和原精选节点合并后共 53 个候选，完成 3 MiB 测试的有 35 个。
4. 按 3 MiB 速度排名分批复测前 24 台不同服务器。每批正序和倒序各单独下载一次 5 MiB，13 台两次成功。要求 HTTP 200 且字节数完全匹配。速度按文件大小除以请求总耗时计算，含握手时间。下载榜只比较本次入围的服务器，未覆盖 Telegram 不可达的节点。
5. 综合版按 [Telegram 官方网段](https://core.telegram.org/resources/cidr.txt) 和常用域名分流。所有版本都保留局域网和中国大陆 IP 直连规则。部分节点沿用了上游跳过代理服务器证书验证的配置。请只用于测试，避免传输敏感信息。

[查看机器可读结果](speedtest.json)
