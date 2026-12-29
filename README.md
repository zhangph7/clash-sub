# Clash 免费订阅镜像（自动更新）

这个仓库自动从多个公开的 GitHub Clash / Mihomo 订阅源抓取节点，做访问、YAML 和结构校验后镜像到 `configs/`，并把通过检查的来源去重合并成 `clash.yaml`。

> [!WARNING]
> 免费节点由第三方提供，**不保证可用、安全或隐私**。节点运营者可能看到你的连接目标。请只用于学习测试，不要用它登录重要账号、付款或传输敏感数据，并遵守你所在地区的法律法规。本仓库不运营任何节点，只是公开订阅的镜像和聚合。

## 固定订阅地址

### 综合轻量版 `clash-fast.yaml`

```text
https://raw.githubusercontent.com/zhangph7/clash-sub/main/clash-fast.yaml
```

最新一次实测为 **2026-12-29 19:26–19:37（北京时间）**：Telegram 延迟 Top 10 与 Cloudflare 下载 Top 10 合并去重后共 **17 个节点**（3 个节点同时上榜，17 个节点来自不同服务器）。

这是一份实时测速快照，不会自动重新测速；节点有效性和速度会随时间变化。完整 Top 10、测试方法和统计见 [speedtest.md](speedtest.md) / [speedtest.json](speedtest.json)。

### 完整订阅 `clash.yaml`

```text
https://raw.githubusercontent.com/zhangph7/clash-sub/main/clash.yaml
```

主订阅由 **16 个并入来源**去重合并，当前共 **11,840 个节点**。最新来源状态见 [status.md](status.md) / [status.json](status.json)。

```text
https://cdn.jsdelivr.net/gh/zhangph7/clash-sub@main/clash.yaml
https://gh-proxy.com/raw.githubusercontent.com/zhangph7/clash-sub/main/clash.yaml
```

## 综合轻量版怎么用

`clash-fast.yaml` 在同一个配置里提供以下策略组：

| 策略组 | 类型 | 成员 | 作用 |
|---|---|---:|---|
| `🚀 节点选择` | select | 5 | 默认 `⚡ 综合自动选择`；可切到 Telegram / 下载 / 手动 / DIRECT |
| `⚡ 综合自动选择` | url-test | 17 | 包含全部精选节点，每 300 秒按低延迟自动选择 |
| `📲 Telegram 最快` | fallback | 10 | 按两轮平均延迟排序，自动故障切换 |
| `⬇️ 下载最快` | fallback | 10 | 按两轮 5 MiB 均速排序，自动故障切换 |
| `🎯 手动选择` | select | 17 | 可手动选任意精选节点 |

分流顺序：

1. 局域网、本机、保留地址直接 `DIRECT`。
2. Telegram 官方域名、相关域名及 `core.telegram.org` 官方 CIDR 网段继续走 `📲 Telegram 最快`（不随主策略组切换）。
3. 常见文件下载、软件更新和大型资源下载域名（如 GitHub、Apple/Microsoft 更新、Steam、Ubuntu、Docker、Cloudflare 测速、软件下载站等）走 `⬇️ 下载最快`。
4. 常见中国大陆网站和 CN IP 走 `DIRECT`（`GEOSITE,cn` + `GEOIP,CN`）。
5. 其他流量走 `🚀 节点选择`，默认选择 `⚡ 综合自动选择`；需要 Telegram 或下载专用线路时可在该组手动切换。

配置保留了 `fake-ip` DNS、`allow-lan: false`，不含 `external-controller` / `secret`。节点来自公开订阅，测速时刻的延迟和速度不代表长期可用性。

## 数据源

当前共登记 **24 个 GitHub 来源**，其中 **19 个通过检查**；16 个并入主订阅，其余作为单源镜像。2026-12-29 新增 6 个来源：

| 新增来源 | 标签 | 文件 |
|---|---|---|
| `chengaopan/AutoMergePublicNodes` | CP | `snippets/nodes.yml` |
| `snakem982/proxypool` | SN | `source/clash-meta-2.yaml` |
| `xyfqzy/free-nodes` | XY | `docs/subscriptions/clash.yaml` |
| `lemonnova/free-clash-nodes` | LM | `clash.yaml` |
| `sunmiao4458/free-proxy-airport` | SM | `output/clash.yaml` |
| `awesome-vpn/awesome-vpn` | AV | `clash.yaml` |

### 来源与标签

| 标签 | 来源 | 主订阅处理 |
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
| CP | chengaopan/AutoMergePublicNodes | 并入 |
| SN | snakem982/proxypool | 并入 |
| XY | xyfqzy/free-nodes | 并入 |
| LM | lemonnova/free-clash-nodes | 并入 |
| SM | sunmiao4458/free-proxy-airport | 并入 |
| AV | awesome-vpn/awesome-vpn | 并入 |
| BA | Barabama/FreeNodes | 仅检查/镜像 |
| EM | ermaozi/get_subscribe | 仅检查/镜像 |
| AN | anaer/Sub | 仅检查/镜像 |
| MF | mfuu/FreeProxies | 跳过（YAML 无效） |
| FN | free-nodes/clashfree | 跳过（占位节点） |
| CV | clashv2ray-hub/clashfree | 跳过（空文件） |
| F18 | free18/v2ray | 跳过（节点过少） |
| NF | nodesfree/nodesfree.github.io | 跳过（空文件） |

单源镜像示例：

```text
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/yy1588133.yaml
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/danmaifu.yaml
https://raw.githubusercontent.com/zhangph7/clash-sub/main/configs/ruk1ng001.yaml
```

完整单源列表以 `configs/` 和 [status.md](status.md) 为准。

## 数据清洗

`scripts/update.py` 在生成主订阅前会剔除：

- 缺少名称、协议、服务器、端口的无效节点；
- 回环、私网、链路本地、文档保留地址等非公网节点；
- RFC 5737 测试地址的占位节点；
- 完全相同配置的重复节点（忽略显示名称）。

本轮结构检查累计剔除：无效 1、占位 2、非公网 51、重复 180 条。输出前会关闭单源配置的 `allow-lan` 并移除 `external-controller` / `secret`。

## 自动更新

`.github/workflows/update.yml` 每 6 小时运行一次（`17 */6 * * *`，UTC），也可以在 Actions 页面手动触发 **Update subscriptions → Run workflow**。

`scripts/update.py` 会：

1. 从 `raw.githubusercontent.com` 或 jsDelivr 下载 24 个来源；带日期的来源会尝试今天及前两天的日期文件。
2. 用 PyYAML 解析，检查节点字段、端口、公网地址、占位和重复项，并要求有效节点数达到来源阈值。
3. 写入通过检查的 `configs/<slug>.yaml`，把 16 个合并来源去重后写入 `clash.yaml`。
4. 生成 `status.md` 和 `status.json`，由 Actions 用内置 `GITHUB_TOKEN` 提交。

自动任务只更新来源检查、单源镜像和主订阅，**不会重新测速**，也不会改写 `clash-fast.yaml`、`speedtest.md`、`speedtest.json`。

本地运行：

```bash
python3 -m pip install pyyaml
python3 scripts/update.py
python3 -m unittest discover -s tests
```

## 更换成自己的仓库名

这个仓库已经建在 `zhangph7/clash-sub` 下。如需复制到其他账号，使用 **Use this template** 或 Fork 后，在 **Settings → Actions → General → Workflow permissions** 选择 **Read and write permissions**，再在 Actions 页面运行 **Update subscriptions**。新订阅链接只需把 URL 中的 `zhangph7/clash-sub` 换成你的仓库即可。

## 文件说明

| 文件 | 作用 |
|---|---|
| `clash.yaml` | 主订阅：16 个并入来源去重聚合（当前 11,840 节点） |
| `clash-fast.yaml` | 唯一的综合轻量版：17 节点实测筛选快照 |
| `configs/*.yaml` | 19 个通过检查的单源镜像 |
| `status.md` / `status.json` | 最近一次来源检查结果 |
| `speedtest.md` / `speedtest.json` | 最新一轮 Telegram 延迟和下载速度排行 |
| `scripts/update.py` | 抓取、过滤、聚合、写状态 |
| `.github/workflows/update.yml` | 每 6 小时自动运行并提交 |
