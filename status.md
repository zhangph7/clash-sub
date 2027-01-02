# 数据源检查状态

最近检查时间为 **2027-01-02 14:03:48（北京时间）**。

结果：共 24 个来源，19 个通过检查，5 个跳过。主订阅并入 16 个来源，去重后共 **12061** 个节点。

结构检查时剔除：无效 1、占位 2、非公网 51、重复 285 条。

> 这里只检查订阅能否下载、YAML 是否有效、节点数量是否合理，**没有做真实连通性测试，也不代表节点安全或可用**。

## 优先推荐来源

| 来源 | 状态 | 节点数 | 并入主订阅 | 源最近提交（北京时间） | 说明 |
|---|---:|---:|---:|---|---|
| [danmaifu/mianfeijiedian](https://github.com/danmaifu/mianfeijiedian) | ✅ 有效 | 2922 | ✅ 2922 | 2027-01-02 13:53 | 每日更新；文件名带日期 |
| [yy1588133/proxy-pool](https://github.com/yy1588133/proxy-pool) | ✅ 有效 | 802 | ✅ 799 | 2027-01-02 04:00 | 每 6 小时更新；自带策略组 |
| [mfuu/FreeProxies](https://github.com/mfuu/FreeProxies) | ⏭️ YAML 无效 | — | — | 2027-01-02 09:46 | YAML 解析失败：expected ',' or '}', but got '<scalar>'（第 82 行，第 17 列） |
| [looomix/Node-Configs](https://github.com/looomix/Node-Configs) | ✅ 有效 | 6363 | ✅ 6358 | 2027-01-02 13:49 | 每 12 小时更新；Mihomo 配置 |
| [Ruk1ng001/freeSub](https://github.com/Ruk1ng001/freeSub) | ✅ 有效 | 436 | ✅ 140 | 2026-12-31 12:05 | 作者称实测筛选；更新频繁 |
| [free-nodes/clashfree](https://github.com/free-nodes/clashfree) | ⏭️ 占位节点 | — | — | 2027-01-02 06:27 | 只有占位节点（1 个，RFC 5737 测试地址） |
| [passionsu-su/free-nodes](https://github.com/passionsu-su/free-nodes) | ✅ 有效 | 513 | ✅ 128 | 2027-01-02 14:00 | 带测速结果的聚合节点 |
| [clashv2ray-hub/clashfree](https://github.com/clashv2ray-hub/clashfree) | ⏭️ 空文件 | — | — | 2026-06-03 12:27 | 源文件为空（0 字节） |
| [haiwanai/free-nodes](https://github.com/haiwanai/free-nodes) | ✅ 有效 | 113 | ✅ 11 | 2027-01-02 00:05 | 轻量订阅，带自动选择 |
| [zhuhaiuk/free-nodes](https://github.com/zhuhaiuk/free-nodes) | ✅ 有效 | 32 | ✅ 13 | 2027-01-02 10:53 | 单源版默认直连，需手动选择出口 |
| [kooker/FreeSubsCheck](https://github.com/kooker/FreeSubsCheck) | ✅ 有效 | 27 | ✅ 24 | 2027-01-02 06:00 | Mihomo 配置，单源版依赖外部规则集 |
| [shaoyouvip/free](https://github.com/shaoyouvip/free) | ✅ 有效 | 26 | ✅ 22 | 2027-01-02 12:57 | 小型订阅，至少 5 个节点，单源版依赖外部规则集 |
| [wzmwayne/proxy-node](https://github.com/wzmwayne/proxy-node) | ✅ 有效 | 4372 | ✅ 1526 | 2027-01-02 13:15 | 多源聚合，排除本机回环地址的说明条目 |
| [chengaopan/AutoMergePublicNodes](https://github.com/chengaopan/AutoMergePublicNodes) | ✅ 有效 | 160 | ✅ 6 | 2027-01-02 07:50 | 每日自动合并公开节点 |
| [snakem982/proxypool](https://github.com/snakem982/proxypool) | ✅ 有效 | 63 | ✅ 5 | 2027-01-01 19:47 | 每 3 小时更新；Mihomo 配置 |
| [xyfqzy/free-nodes](https://github.com/xyfqzy/free-nodes) | ✅ 有效 | 27 | ✅ 27 | 2027-01-02 07:40 | 每 2 小时更新；Clash YAML |
| [lemonnova/free-clash-nodes](https://github.com/lemonnova/free-clash-nodes) | ✅ 有效 | 60 | ✅ 49 | 2027-01-02 12:48 | 每日实测；亚洲优先 |
| [sunmiao4458/free-proxy-airport](https://github.com/sunmiao4458/free-proxy-airport) | ✅ 有效 | 39 | ✅ 3 | 2027-01-02 13:08 | 自动更新；Clash 订阅 |
| [awesome-vpn/awesome-vpn](https://github.com/awesome-vpn/awesome-vpn) | ✅ 有效 | 50 | ✅ 28 | 2027-01-02 12:14 | 每日聚合 |

## 其他 GitHub 来源

| 来源 | 状态 | 节点数 | 源最近提交（北京时间） | 说明 |
|---|---:|---:|---|---|
| [Barabama/FreeNodes](https://github.com/Barabama/FreeNodes) | ✅ 有效 | 5313 | 2027-01-01 20:06 | 多源爬虫聚合 |
| [free18/v2ray](https://github.com/free18/v2ray) | ⏭️ 节点过少 | — | 2026-12-21 01:21 | 有效节点仅 4 个（少于阈值 20） |
| [ermaozi/get_subscribe](https://github.com/ermaozi/get_subscribe) | ✅ 有效 | 454 | 2027-01-02 08:21 | 每日更新 |
| [anaer/Sub](https://github.com/anaer/Sub) | ✅ 有效 | 1787 | 2027-01-02 01:57 | Clash 订阅 |
| [nodesfree/nodesfree.github.io](https://github.com/nodesfree/nodesfree.github.io) | ⏭️ 空文件 | — | — | 源文件为空（0 字节） |

## 如何使用这些文件

- 主订阅：`clash.yaml`（上方标为“并入主订阅”的来源去重合并）。
- 单源镜像：`configs/<slug>.yaml`，例如 `configs/yy1588133.yaml`。
- 镜像已关闭局域网访问并移除控制接口；回环、私网、占位和重复节点已剔除。
- 综合轻量版 `clash-fast.yaml` 与测速榜为人工测速快照，自动任务不会改写。
- 字段含义和导入方法见 [README.md](README.md)。

更新时间是 GitHub API 返回的源文件最近一次提交时间（UTC 转北京时间）；“—”表示 API 未返回或该源未能获取。
