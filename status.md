# 数据源检查状态

最近检查时间为 **2026-12-27 18:36:01（北京时间）**。

结果：共 18 个来源，13 个通过检查，5 个跳过。主订阅并入 10 个来源，去重后共 **11668** 个节点。

> 这里只检查订阅能否下载、YAML 是否有效、节点数量是否合理，**没有做真实连通性测试，也不代表节点安全或可用**。

## 优先推荐来源

| 来源 | 状态 | 节点数 | 并入主订阅 | 源最近提交（北京时间） | 说明 |
|---|---:|---:|---:|---|---|
| [danmaifu/mianfeijiedian](https://github.com/danmaifu/mianfeijiedian) | ✅ 有效 | 2850 | ✅ 2850 | 2026-12-27 09:05 | 每日更新；文件名带日期 |
| [yy1588133/proxy-pool](https://github.com/yy1588133/proxy-pool) | ✅ 有效 | 961 | ✅ 957 | 2026-12-27 13:58 | 每 6 小时更新；自带策略组 |
| [mfuu/FreeProxies](https://github.com/mfuu/FreeProxies) | ⏭️ YAML 无效 | — | — | 2026-12-27 08:14 | YAML 解析失败：expected ',' or '}', but got '<scalar>'（第 101 行，第 17 列） |
| [looomix/Node-Configs](https://github.com/looomix/Node-Configs) | ✅ 有效 | 6140 | ✅ 5944 | 2026-12-27 13:26 | 每 12 小时更新；Mihomo 配置 |
| [Ruk1ng001/freeSub](https://github.com/Ruk1ng001/freeSub) | ✅ 有效 | 346 | ✅ 60 | 2026-12-25 12:15 | 作者称实测筛选；更新频繁 |
| [free-nodes/clashfree](https://github.com/free-nodes/clashfree) | ⏭️ 占位节点 | — | — | 2026-12-27 04:27 | 占位节点（1 个，RFC 5737 测试地址） |
| [passionsu-su/free-nodes](https://github.com/passionsu-su/free-nodes) | ✅ 有效 | 631 | ✅ 75 | 2026-12-27 13:39 | 带测速结果的聚合节点 |
| [clashv2ray-hub/clashfree](https://github.com/clashv2ray-hub/clashfree) | ⏭️ 空文件 | — | — | 2026-06-03 12:27 | 源文件为空（0 字节） |
| [haiwanai/free-nodes](https://github.com/haiwanai/free-nodes) | ✅ 有效 | 160 | ✅ 12 | 2026-12-27 17:30 | 轻量订阅，带自动选择 |
| [zhuhaiuk/free-nodes](https://github.com/zhuhaiuk/free-nodes) | ✅ 有效 | 32 | ✅ 19 | 2026-12-27 18:05 | 单源版默认直连，需手动选择出口 |
| [kooker/FreeSubsCheck](https://github.com/kooker/FreeSubsCheck) | ✅ 有效 | 62 | ✅ 18 | 2026-12-27 18:00 | Mihomo 配置，单源版依赖外部规则集 |
| [shaoyouvip/free](https://github.com/shaoyouvip/free) | ✅ 有效 | 17 | ✅ 15 | 2026-12-27 18:24 | 小型订阅，至少 5 个节点，单源版依赖外部规则集 |
| [wzmwayne/proxy-node](https://github.com/wzmwayne/proxy-node) | ✅ 有效 | 3637 | ✅ 1718 | 2026-12-27 12:47 | 多源聚合，排除本机回环地址的说明条目 |

## 其他 GitHub 来源

| 来源 | 状态 | 节点数 | 源最近提交（北京时间） | 说明 |
|---|---:|---:|---|---|
| [Barabama/FreeNodes](https://github.com/Barabama/FreeNodes) | ✅ 有效 | 4958 | 2026-12-26 18:50 | 多源爬虫聚合 |
| [free18/v2ray](https://github.com/free18/v2ray) | ⏭️ 节点过少 | — | 2026-12-21 01:21 | 有效节点仅 4 个（少于阈值 20） |
| [ermaozi/get_subscribe](https://github.com/ermaozi/get_subscribe) | ✅ 有效 | 598 | 2026-12-27 08:24 | 每日更新 |
| [anaer/Sub](https://github.com/anaer/Sub) | ✅ 有效 | 269 | 2026-12-27 00:01 | Clash 订阅 |
| [nodesfree/nodesfree.github.io](https://github.com/nodesfree/nodesfree.github.io) | ⏭️ 空文件 | — | — | 源文件为空（0 字节） |

## 如何使用这些文件

- 主订阅：`clash.yaml`（上方标为“并入主订阅”的来源去重合并）。
- 单源镜像：`configs/<slug>.yaml`，例如 `configs/yy1588133.yaml`。
- 镜像已关闭局域网访问并移除控制接口。回环地址上的说明条目不计入节点。
- 主订阅的「🧪 实测精选」保留了 [实测快照](clash-tested.yaml) 中仍与上游配置匹配的 17 个节点。自动更新不会重新测速。
- 字段含义和导入方法见 [README.md](README.md)。

更新时间是 GitHub API 返回的源文件最近一次提交时间（UTC 转北京时间）；“—”表示 API 未返回或该源未能获取。
