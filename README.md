# Clash 免费订阅镜像（自动更新）

这个仓库会自动从多个公开的 GitHub Clash / Mihomo 订阅源抓取节点，做基础检查后镜像到 `configs/`，并把优先来源去重合并成 `clash.yaml`。每 6 小时自动更新一次。

> [!WARNING]
> 免费节点由第三方提供，**不保证可用、安全或隐私**。节点运营者可能看到你的连接目标。请只用于学习测试，不要用它登录重要账号、付款或传输敏感数据，并遵守你所在地区的法律法规。本仓库不运营任何节点，只是公开订阅的镜像和聚合。

## 我的订阅地址

### 主订阅：`clash.yaml`（优先源去重聚合）

```text
https://raw.githubusercontent.com/zhangph7/clash-sub/main/clash.yaml
```

国内网络如果打不开 raw.githubusercontent.com，可以改用：

```text
https://cdn.jsdelivr.net/gh/zhangph7/clash-sub@main/clash.yaml
https://gh-proxy.com/raw.githubusercontent.com/zhangph7/clash-sub/main/clash.yaml
```

主订阅从下方列出的 10 个候选来源合并节点。打开「🚀 节点选择」可切换「♻️ 自动选择」、按来源分组或「🧪 实测精选」。每次更新都会重新匹配实测快照，仅保留连接配置仍与上游一致的节点。没有匹配时会隐藏精选组。

### 实测精选（2026-12-27 18:34 北京时间，17 个节点）

```text
https://raw.githubusercontent.com/zhangph7/clash-sub/main/clash-tested.yaml
```

[下载本次快照](clash-tested.yaml)。这 17 个节点均通过了 Google 和 Cloudflare 两个 HTTPS 204 测试，按服务器 IP 去重，并按两站平均延迟从低到高排列。轻量版会自动测延迟，节点名单固定。主订阅会随上游变化调整精选组成员。

本次抽测包括不同订阅中的同一服务器。连通性结果仅代表测试时的本机网络，Telegram 和下载速度排名见下方独立测速版。

### 测速精选轻量版（2026-12-26 00:39 快照，18 个节点）

```text
https://raw.githubusercontent.com/zhangph7/clash-sub/main/clash-fast.yaml
```

按实测结果选出的 18 个节点：`📲 Telegram 最快` 10 个、`⬇️ 下载最快` 10 个（2 个重叠），另有 `⚡ 综合自动`。默认策略组是 Telegram 最快；需要下载时请切换到「⬇️ 下载最快」。Telegram 常用域名和官方 CIDR 已单独规则分流。

这是一次性测速快照，**不会自动更新**；完整测试方法、Top 10 排名和两轮数据见 [speedtest.md](speedtest.md) 与 [speedtest.json](speedtest.json)。免费节点变化很快，失效后换回下面会自动更新的单源版即可。

### 单源镜像

需要按地区选择节点时，可以使用 `yy1588133/proxy-pool` 的单源镜像。

```text
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/yy1588133.yaml
```

其余通过检查的来源也会自动生成在 `configs/<slug>.yaml`，例如：

```text
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/danmaifu.yaml
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/looomix.yaml
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/ruk1ng001.yaml
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/passionsu.yaml
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/haiwanai.yaml
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/zhuhaiuk.yaml
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/kooker.yaml
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/shaoyouvip.yaml
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/wzmwayne.yaml
```

`zhuhaiuk` 单源版的「选择出口」默认直连，导入后需手动选择节点。`kooker` 和 `shaoyouvip` 单源版需要下载外部规则集。

当前哪些来源通过检查、每个源有多少节点、最近一次上游提交时间，请看 [status.md](status.md)；机器可读结果在 [status.json](status.json)。

## 怎么导入

1. 用支持 **Mihomo / Clash Meta 内核**的客户端，例如 Clash Verge Rev、FlClash、Clash Meta for Android。
2. 在「订阅 / Profiles」里新建订阅，粘贴上面的 URL，保存后点「更新」。
3. 建议用主订阅 `clash.yaml`，在「🚀 节点选择」中打开「🧪 实测精选」并测试延迟。想只加载 17 个节点时，可直接导入 `clash-tested.yaml`。
4. 使用过程中如果节点大面积失效，点一下「更新订阅」即可；免费节点的存活时间通常很短。

说明：

- `clash.yaml` 是给 Mihomo 用的：里面包含 `vless`、`hysteria2`、`anytls` 等协议，老版 Clash 内核可能不认识。
- 镜像统一设置 `allow-lan: false` 并移除外部控制接口和密钥。脚本过滤 `wzmwayne` 指向本机的说明条目，主订阅另行生成策略组。
- jsDelivr 会缓存分支文件（可能延迟数小时）；gh-proxy 等属于第三方镜像，可能缓存、失效或被篡改。最可靠的是 raw.githubusercontent.com 原链接。
- 仓库是 public 的，匿名 raw 链接才能直接访问；改成 private 后客户端需要带 GitHub Token 才能拉取。

## 自动更新是怎么做的

`.github/workflows/update.yml` 每 6 小时运行一次（`17 */6 * * *`，UTC），也可以在 Actions 页面点击 **Update subscriptions → Run workflow** 手动触发。

`scripts/update.py` 做这些事：

1. 依次从 `raw.githubusercontent.com` 和 jsDelivr 下载源文件；`danmaifu`、`free-nodes` 这种文件名带日期的来源，会从今天起往前尝试最近 3 天的日期文件。
2. 用 PyYAML 解析，默认要求至少 20 个有效节点。小型源 `shaoyouvip` 的下限为 5 个。全部使用 RFC 5737 测试地址的占位源会被跳过。
3. 将通过检查的来源写入 `configs/<slug>.yaml`，优先源合并到 `clash.yaml`。除节点名外配置完全相同的条目只保留首个，并按相同规则匹配实测快照。
4. 生成 `status.md`、`status.json`，由 Actions 用内置 `GITHUB_TOKEN` 提交回仓库。

自动任务检查订阅文件和配置结构。查看 [最近一次来源检查结果](status.md) 了解各来源的提交时间、状态和实际并入数量。自动任务不会复测连通性或改写两份实测快照。

## 更换成自己的仓库名

这个仓库已经建在 `zhangph7/clash-sub` 下。如果你以后改名，或者想复制到自己另一个账号：

1. 用本仓库的 **Use this template** 新建一个 **public** 仓库，或直接 Fork。Fork 后要在 Actions 页面手动启用 workflows（GitHub 默认会禁用 Fork 的 Actions）。
2. 进入 **Settings → Actions → General → Workflow permissions**，选择 **Read and write permissions**。
3. 打开 **Actions → Update subscriptions → Run workflow**，等它跑完。
4. 你的新订阅链接就是把下面地址里的 `zhangph7/clash-sub` 换掉：

   ```text
   https://raw.githubusercontent.com/<你的用户名>/<你的仓库>/main/clash.yaml
   ```

无论用哪种方式，`scripts/update.py` 都会直接去抓原始上游，不依赖 `zhangph7/clash-sub` 本身，所以新仓库也能自己更新。

## 本地运行

```bash
python3 -m pip install pyyaml
python3 scripts/update.py

# 本机访问 raw.githubusercontent.com 慢时，优先走 jsDelivr
CDN_FIRST=1 python3 scripts/update.py
```

## 来源与标签

| 标签 | 来源 | 在主订阅中的处理 |
|---|---|---|
| DM | danmaifu/mianfeijiedian | 并入 |
| YY | yy1588133/proxy-pool | 并入 |
| LO | looomix/Node-Configs | 并入 |
| RK | Ruk1ng001/freeSub | 并入 |
| PS | passionsu-su/free-nodes | 并入 |
| HW | haiwanai/free-nodes | 并入 |
| ZH | zhuhaiuk/free-nodes | 并入 |
| KO | kooker/FreeSubsCheck | 并入 |
| SY | shaoyouvip/free | 并入 |
| WZ | wzmwayne/proxy-node | 并入 |
| MF | mfuu/FreeProxies | 仅检查/镜像 |
| FN | free-nodes/clashfree | 仅检查/镜像 |
| CV | clashv2ray-hub/clashfree | 仅检查/镜像 |
| BA | Barabama/FreeNodes | 仅检查/镜像 |
| F18 | free18/v2ray | 仅检查/镜像 |
| EM | ermaozi/get_subscribe | 仅检查/镜像 |
| AN | anaer/Sub | 仅检查/镜像 |
| NF | nodesfree/nodesfree.github.io | 仅检查/镜像 |

## 文件说明

| 文件 | 作用 |
|---|---|
| `clash.yaml` | 主订阅，优先源去重聚合 |
| `clash-tested.yaml` | 2026-12-27 18:34 实测连通快照（17 个节点），用于匹配主订阅的精选组 |
| `clash-fast.yaml` | 2026-12-26 00:39 测速精选轻量版（18 节点，一次性快照） |
| `configs/*.yaml` | 通过检查的单源镜像 |
| `speedtest.md` / `speedtest.json` | 测速方法、Top 10 排名和机器可读结果 |
| `status.md` / `status.json` | 最近一次检查结果 |
| `scripts/update.py` | 下载、校验、聚合、写状态 |
| `.github/workflows/update.yml` | 每 6 小时自动运行并提交 |
