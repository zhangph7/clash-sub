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

主订阅把 5 个优先源（`danmaifu`、`yy1588133`、`looomix`、`ruk1ng001`、`passionsu`）通过检查的节点去重后合并，节点名前的标签分别是 `DM｜`、`YY｜`、`LO｜`、`RK｜`、`PS｜`。策略组「🚀 节点选择」里可以选「♻️ 自动选择」或按来源分组。

### 测速精选轻量版（2026-12-25 14:36 快照，19 个节点）

```text
https://raw.githubusercontent.com/zhangph7/clash-sub/main/clash-fast.yaml
```

按实测结果选出的 19 个节点：`📲 Telegram 最快` 10 个、`⬇️ 下载最快` 10 个（1 个重叠），另有 `⚡ 综合自动`。默认策略组是 Telegram 最快；需要下载时请切换到「⬇️ 下载最快」。Telegram 常用域名和官方 CIDR 已单独规则分流。

这是一次性测速快照，**不会自动更新**；完整测试方法、Top 10 排名和两轮数据见 [speedtest.md](speedtest.md) 与 [speedtest.json](speedtest.json)。免费节点变化很快，失效后换回下面会自动更新的单源版即可。

### 单源轻量版（831 节点）

`yy1588133/proxy-pool` 的订阅（最新一次检查 831 节点，数字随上游更新变动），自带按地区分组的策略组：

```text
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/yy1588133.yaml
```

其余通过检查的来源也会自动生成在 `configs/<slug>.yaml`，例如：

```text
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/danmaifu.yaml
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/looomix.yaml
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/ruk1ng001.yaml
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/passionsu.yaml
```

当前哪些来源通过检查、每个源有多少节点、最近一次上游提交时间，请看 [status.md](status.md)；机器可读结果在 [status.json](status.json)。

## 怎么导入

1. 用支持 **Mihomo / Clash Meta 内核**的客户端，例如 Clash Verge Rev、FlClash、Clash Meta for Android。
2. 在「订阅 / Profiles」里新建订阅，粘贴上面的 URL，保存后点「更新」。
3. 选一个策略组，先做延迟测试；建议先用 `clash-fast.yaml`（19 节点，测速精选），失效后换用 `configs/yy1588133.yaml` 或主订阅。
4. 使用过程中如果节点大面积失效，点一下「更新订阅」即可；免费节点的存活时间通常很短。

说明：

- `clash.yaml` 是给 Mihomo 用的：里面包含 `vless`、`hysteria2`、`anytls` 等协议，老版 Clash 内核可能不认识。
- 镜像文件已统一设置 `allow-lan: false`，并移除 `external-controller` / `secret`，避免把代理或控制接口暴露到局域网；节点定义和原有策略组未被改动（主订阅的策略组是重新生成的）。
- jsDelivr 会缓存分支文件（可能延迟数小时）；gh-proxy 等属于第三方镜像，可能缓存、失效或被篡改。最可靠的是 raw.githubusercontent.com 原链接。
- 仓库是 public 的，匿名 raw 链接才能直接访问；改成 private 后客户端需要带 GitHub Token 才能拉取。

## 自动更新是怎么做的

`.github/workflows/update.yml` 每 6 小时运行一次（`17 */6 * * *`，UTC），也可以在 Actions 页面点击 **Update subscriptions → Run workflow** 手动触发。

`scripts/update.py` 做这些事：

1. 依次从 `raw.githubusercontent.com` 和 jsDelivr 下载源文件；`danmaifu`、`free-nodes` 这种文件名带日期的来源，会从今天起往前尝试最近 3 天的日期文件。
2. 用 PyYAML 解析，要求至少有 20 个有效节点，并拒绝 RFC 5737 测试地址的占位源。
3. 通过检查的来源写入 `configs/<slug>.yaml`；5 个优先源按「除节点名外完全相同即去重」的规则并入 `clash.yaml`。
4. 生成 `status.md`、`status.json`，由 Actions 用内置 `GITHUB_TOKEN` 提交回仓库。

### 本次检查发现（2026-12-25 13:56 北京时间）

| 来源 | 结果 |
|---|---|
| danmaifu/mianfeijiedian | ✅ 有效，2594 节点 |
| yy1588133/proxy-pool | ✅ 有效，831 节点 |
| looomix/Node-Configs | ✅ 有效，4940 节点 |
| Ruk1ng001/freeSub | ✅ 有效，346 节点（并入主订阅时去重后 171） |
| passionsu-su/free-nodes | ✅ 有效，597 节点 |
| ermaozi/get_subscribe | ✅ 有效，412 节点 |
| anaer/Sub | ✅ 有效，2464 节点 |
| Barabama/FreeNodes | ✅ 有效，4706 节点 |
| mfuu/FreeProxies | ⏭️ YAML 语法错误（第 84 行附近的节点名/短 ID 引号问题），Mihomo 也无法解析 |
| free-nodes/clashfree | ⏭️ 只有 1 个 `192.0.2.1` 占位节点，不是可用订阅 |
| clashv2ray-hub/clashfree | ⏭️ `clash.yaml` 是 0 字节（最后修改停在 2026-06-03） |
| free18/v2ray | ⏭️ 只有 4 个节点，且最后更新停在 2026-12-21 01:21（北京时间） |
| nodesfree/nodesfree.github.io | ⏭️ `clashnode/clash.yaml` 返回 HTTP 200 但内容为 0 字节 |

以上只是订阅文件和配置结构的检查结果，**没有做节点真实连通性测试**；「有效」不等于「能连」。最新结果以 [status.md](status.md) 为准。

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
| `clash-fast.yaml` | 2026-12-25 14:36 测速精选轻量版（19 节点，一次性快照） |
| `configs/*.yaml` | 通过检查的单源镜像 |
| `speedtest.md` / `speedtest.json` | 测速方法、Top 10 排名和机器可读结果 |
| `status.md` / `status.json` | 最近一次检查结果 |
| `scripts/update.py` | 下载、校验、聚合、写状态 |
| `.github/workflows/update.yml` | 每 6 小时自动运行并提交 |
