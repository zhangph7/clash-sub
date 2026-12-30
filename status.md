# 数据源检查状态

最近检查时间为 **2026-12-30 14:16:18（北京时间）**。

结果：共 24 个来源，18 个通过检查，6 个跳过。主订阅并入 15 个来源，去重后共 **12614** 个节点。

结构检查时剔除：无效 1、占位 1、非公网 42、重复 249 条。

> 这里只检查订阅能否下载、YAML 是否有效、节点数量是否合理，**没有做真实连通性测试，也不代表节点安全或可用**。

## 优先推荐来源

| 来源 | 状态 | 节点数 | 并入主订阅 | 源最近提交（北京时间） | 说明 |
|---|---:|---:|---:|---|---|
| [danmaifu/mianfeijiedian](https://github.com/danmaifu/mianfeijiedian) | ✅ 有效 | 3134 | ✅ 3134 | 2026-12-30 06:48 | 每日更新；文件名带日期 |
| [yy1588133/proxy-pool](https://github.com/yy1588133/proxy-pool) | ✅ 有效 | 942 | ✅ 941 | 2026-12-30 04:07 | 每 6 小时更新；自带策略组 |
| [mfuu/FreeProxies](https://github.com/mfuu/FreeProxies) | ⏭️ YAML 无效 | — | — | 2026-12-30 09:44 | YAML 解析失败：expected ',' or '}', but got '<scalar>'（第 84 行，第 17 列） |
| [looomix/Node-Configs](https://github.com/looomix/Node-Configs) | ✅ 有效 | 6336 | ✅ 6322 | 2026-12-30 13:57 | 每 12 小时更新；Mihomo 配置 |
| [Ruk1ng001/freeSub](https://github.com/Ruk1ng001/freeSub) | ✅ 有效 | 543 | ✅ 342 | 2026-12-30 12:24 | 作者称实测筛选；更新频繁 |
| [free-nodes/clashfree](https://github.com/free-nodes/clashfree) | ⏭️ 占位节点 | — | — | 2026-12-30 06:25 | 只有占位节点（1 个，RFC 5737 测试地址） |
| [passionsu-su/free-nodes](https://github.com/passionsu-su/free-nodes) | ✅ 有效 | 593 | ✅ 136 | 2026-12-30 14:12 | 带测速结果的聚合节点 |
| [clashv2ray-hub/clashfree](https://github.com/clashv2ray-hub/clashfree) | ⏭️ 空文件 | — | — | 2026-06-03 12:27 | 源文件为空（0 字节） |
| [haiwanai/free-nodes](https://github.com/haiwanai/free-nodes) | ✅ 有效 | 160 | ✅ 16 | 2026-12-30 00:05 | 轻量订阅，带自动选择 |
| [zhuhaiuk/free-nodes](https://github.com/zhuhaiuk/free-nodes) | ✅ 有效 | 28 | ✅ 12 | 2026-12-30 09:33 | 单源版默认直连，需手动选择出口 |
| [kooker/FreeSubsCheck](https://github.com/kooker/FreeSubsCheck) | ✅ 有效 | 65 | ✅ 34 | 2026-12-30 04:01 | Mihomo 配置，单源版依赖外部规则集 |
| [shaoyouvip/free](https://github.com/shaoyouvip/free) | ✅ 有效 | 31 | ✅ 23 | 2026-12-30 13:40 | 小型订阅，至少 5 个节点，单源版依赖外部规则集 |
| [wzmwayne/proxy-node](https://github.com/wzmwayne/proxy-node) | ✅ 有效 | 3600 | ✅ 1548 | 2026-12-30 13:24 | 多源聚合，排除本机回环地址的说明条目 |
| [chengaopan/AutoMergePublicNodes](https://github.com/chengaopan/AutoMergePublicNodes) | ✅ 有效 | 179 | ✅ 9 | 2026-12-30 07:45 | 每日自动合并公开节点 |
| [snakem982/proxypool](https://github.com/snakem982/proxypool) | ✅ 有效 | 63 | ✅ 33 | 2026-12-30 12:15 | 每 3 小时更新；Mihomo 配置 |
| [xyfqzy/free-nodes](https://github.com/xyfqzy/free-nodes) | ✅ 有效 | 65 | ✅ 5 | 2026-12-30 05:13 | 每 2 小时更新；Clash YAML |
| [lemonnova/free-clash-nodes](https://github.com/lemonnova/free-clash-nodes) | ✅ 有效 | 65 | ✅ 46 | 2026-12-30 12:45 | 每日实测；亚洲优先 |
| [sunmiao4458/free-proxy-airport](https://github.com/sunmiao4458/free-proxy-airport) | ✅ 有效 | 73 | ✅ 13 | 2026-12-30 11:38 | 自动更新；Clash 订阅 |
| [awesome-vpn/awesome-vpn](https://github.com/awesome-vpn/awesome-vpn) | ⏭️ 节点过少 | — | — | 2026-12-30 12:20 | 有效节点仅 13 个（少于阈值 20） |

## 其他 GitHub 来源

| 来源 | 状态 | 节点数 | 源最近提交（北京时间） | 说明 |
|---|---:|---:|---|---|
| [Barabama/FreeNodes](https://github.com/Barabama/FreeNodes) | ✅ 有效 | 5593 | 2026-12-29 19:57 | 多源爬虫聚合 |
| [free18/v2ray](https://github.com/free18/v2ray) | ⏭️ 节点过少 | — | 2026-12-21 01:21 | 有效节点仅 4 个（少于阈值 20） |
| [ermaozi/get_subscribe](https://github.com/ermaozi/get_subscribe) | ✅ 有效 | 566 | 2026-12-30 08:23 | 每日更新 |
| [anaer/Sub](https://github.com/anaer/Sub) | ✅ 有效 | 1221 | 2026-12-30 01:45 | Clash 订阅 |
| [nodesfree/nodesfree.github.io](https://github.com/nodesfree/nodesfree.github.io) | ⏭️ 空文件 | — | — | 源文件为空（0 字节） |

## 如何使用这些文件

- 主订阅：`clash.yaml`（上方标为“并入主订阅”的来源去重合并）。
- 单源镜像：`configs/<slug>.yaml`，例如 `configs/yy1588133.yaml`。
- 镜像已关闭局域网访问并移除控制接口；回环、私网、占位和重复节点已剔除。
- 综合轻量版 `clash-fast.yaml` 与测速榜为人工测速快照，自动任务不会改写。
- 字段含义和导入方法见 [README.md](README.md)。

更新时间是 GitHub API 返回的源文件最近一次提交时间（UTC 转北京时间）；“—”表示 API 未返回或该源未能获取。
