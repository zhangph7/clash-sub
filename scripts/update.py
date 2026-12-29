#!/usr/bin/env python3
"""Fetch, validate and mirror public Clash subscriptions.

The script is intentionally dependency-light: it needs only PyYAML.  It is
meant to be run by the GitHub Actions workflow in this repository, but can
also be run locally:

    python3 -m pip install pyyaml
    python3 scripts/update.py

Set CDN_FIRST=1 to prefer jsDelivr over raw.githubusercontent.com (useful
when raw.githubusercontent.com is slow on the local network).
"""

from __future__ import annotations

import copy
import hashlib
import ipaddress
import json
import os
import re
import socket
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import yaml


ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = ROOT / "configs"
MERGED_PATH = ROOT / "clash.yaml"
STATUS_MD = ROOT / "status.md"
STATUS_JSON = ROOT / "status.json"

CST = timezone(timedelta(hours=8))
NOW = datetime.now(CST)
REQUEST_TIMEOUT = 25
MIN_PROXIES = 20
CDN_FIRST = os.environ.get("CDN_FIRST") == "1"
USER_AGENT = "clash-sub-updater/1.0 (+https://github.com/zhangph7/clash-sub)"
SELF_REPO = os.environ.get("GITHUB_REPOSITORY", "zhangph7/clash-sub").lower()

# merge=True 的来源会去重后并入 clash.yaml；其余通过检查的来源只会
# 保存到 configs/<slug>.yaml，作为单独的订阅链接使用。
SOURCES: list[dict[str, Any]] = [
    {
        "slug": "danmaifu",
        "tag": "DM",
        "repo": "danmaifu/mianfeijiedian",
        "branch": "main",
        "path": "feed/clash-{date}.yaml",
        "tier": "priority",
        "merge": True,
        "note": "每日更新；文件名带日期",
    },
    {
        "slug": "yy1588133",
        "tag": "YY",
        "repo": "yy1588133/proxy-pool",
        "branch": "main",
        "path": "clash.yaml",
        "tier": "priority",
        "merge": True,
        "note": "每 6 小时更新；自带策略组",
    },
    {
        "slug": "mfuu",
        "tag": "MF",
        "repo": "mfuu/FreeProxies",
        "branch": "master",
        "path": "sub.yaml",
        "tier": "priority",
        "merge": False,
        "note": "Clash/V2ray 免费代理",
    },
    {
        "slug": "looomix",
        "tag": "LO",
        "repo": "looomix/Node-Configs",
        "branch": "main",
        "path": "configs/clash/config.yaml",
        "tier": "priority",
        "merge": True,
        "note": "每 12 小时更新；Mihomo 配置",
    },
    {
        "slug": "ruk1ng001",
        "tag": "RK",
        "repo": "Ruk1ng001/freeSub",
        "branch": "main",
        "path": "clash.yaml",
        "tier": "priority",
        "merge": True,
        "note": "作者称实测筛选；更新频繁",
    },
    {
        "slug": "free-nodes",
        "tag": "FN",
        "repo": "free-nodes/clashfree",
        "branch": "main",
        "path": "clash{date}.yml",
        "tier": "priority",
        "merge": False,
        "note": "每日日期文件",
    },
    {
        "slug": "passionsu",
        "tag": "PS",
        "repo": "passionsu-su/free-nodes",
        "branch": "main",
        "path": "clash/all.yaml",
        "tier": "priority",
        "merge": True,
        "note": "带测速结果的聚合节点",
    },
    {
        "slug": "clashv2ray-hub",
        "tag": "CV",
        "repo": "clashv2ray-hub/clashfree",
        "branch": "main",
        "path": "clash.yaml",
        "tier": "priority",
        "merge": False,
        "note": "每日更新",
    },
    {
        "slug": "haiwanai",
        "tag": "HW",
        "repo": "haiwanai/free-nodes",
        "branch": "main",
        "path": "sub.yaml",
        "tier": "priority",
        "merge": True,
        "note": "轻量订阅，带自动选择",
    },
    {
        "slug": "zhuhaiuk",
        "tag": "ZH",
        "repo": "zhuhaiuk/free-nodes",
        "branch": "main",
        "path": "clash_config.yaml",
        "tier": "priority",
        "merge": True,
        "note": "单源版默认直连，需手动选择出口",
    },
    {
        "slug": "kooker",
        "tag": "KO",
        "repo": "kooker/FreeSubsCheck",
        "branch": "main",
        "path": "mihomo.yaml",
        "tier": "priority",
        "merge": True,
        "note": "Mihomo 配置，单源版依赖外部规则集",
    },
    {
        "slug": "shaoyouvip",
        "tag": "SY",
        "repo": "shaoyouvip/free",
        "branch": "main",
        "path": "mihomo.yaml",
        "tier": "priority",
        "merge": True,
        "min_proxies": 5,
        "note": "小型订阅，至少 5 个节点，单源版依赖外部规则集",
    },
    {
        "slug": "wzmwayne",
        "tag": "WZ",
        "repo": "wzmwayne/proxy-node",
        "branch": "main",
        "path": "output/aio/clash.yaml",
        "tier": "priority",
        "merge": True,
        "note": "多源聚合，排除本机回环地址的说明条目",
    },
    {
        "slug": "chengaopan",
        "tag": "CP",
        "repo": "chengaopan/AutoMergePublicNodes",
        "branch": "master",
        "path": "snippets/nodes.yml",
        "tier": "priority",
        "merge": True,
        "note": "每日自动合并公开节点",
    },
    {
        "slug": "snakem982",
        "tag": "SN",
        "repo": "snakem982/proxypool",
        "branch": "main",
        "path": "source/clash-meta-2.yaml",
        "tier": "priority",
        "merge": True,
        "note": "每 3 小时更新；Mihomo 配置",
    },
    {
        "slug": "xyfqzy",
        "tag": "XY",
        "repo": "xyfqzy/free-nodes",
        "branch": "main",
        "path": "docs/subscriptions/clash.yaml",
        "tier": "priority",
        "merge": True,
        "note": "每 2 小时更新；Clash YAML",
    },
    {
        "slug": "lemonnova",
        "tag": "LM",
        "repo": "lemonnova/free-clash-nodes",
        "branch": "main",
        "path": "clash.yaml",
        "tier": "priority",
        "merge": True,
        "note": "每日实测；亚洲优先",
    },
    {
        "slug": "sunmiao4458",
        "tag": "SM",
        "repo": "sunmiao4458/free-proxy-airport",
        "branch": "main",
        "path": "output/clash.yaml",
        "tier": "priority",
        "merge": True,
        "note": "自动更新；Clash 订阅",
    },
    {
        "slug": "awesomevpn",
        "tag": "AV",
        "repo": "awesome-vpn/awesome-vpn",
        "branch": "master",
        "path": "clash.yaml",
        "tier": "priority",
        "merge": True,
        "note": "每日聚合",
    },
    {
        "slug": "barabama",
        "tag": "BA",
        "repo": "Barabama/FreeNodes",
        "branch": "main",
        "path": "nodes/merged.yaml",
        "tier": "other",
        "merge": False,
        "note": "多源爬虫聚合",
    },
    {
        "slug": "free18",
        "tag": "F18",
        "repo": "free18/v2ray",
        "branch": "main",
        "path": "c.yaml",
        "tier": "other",
        "merge": False,
        "note": "Clash 订阅",
    },
    {
        "slug": "ermaozi",
        "tag": "EM",
        "repo": "ermaozi/get_subscribe",
        "branch": "main",
        "path": "subscribe/clash.yml",
        "tier": "other",
        "merge": False,
        "note": "每日更新",
    },
    {
        "slug": "anaer",
        "tag": "AN",
        "repo": "anaer/Sub",
        "branch": "main",
        "path": "clash.yaml",
        "tier": "other",
        "merge": False,
        "note": "Clash 订阅",
    },
    {
        "slug": "nodesfree",
        "tag": "NF",
        "repo": "nodesfree/nodesfree.github.io",
        "branch": "main",
        "path": "clashnode/clash.yaml",
        "url": "https://nodesfree.github.io/clashnode/clash.yaml",
        "tier": "other",
        "merge": False,
        "note": "GitHub Pages；每 3 小时更新",
        "no_meta": True,
    },
]


def assert_no_self_reference() -> None:
    """Never let the subscription repository consume its own output as a feed."""
    for src in SOURCES:
        repo = str(src.get("repo", "")).lower()
        url = str(src.get("url", "")).lower()
        if repo == SELF_REPO or SELF_REPO in url:
            raise RuntimeError(
                f"source {src.get('slug')} points at this repository: {repo or url}"
            )


class QuotedStrDumper(yaml.SafeDumper):
    """Always quote strings so YAML 1.2 readers do not turn them into floats.

    PyYAML implements YAML 1.1 and leaves e.g. short-id "94325e82" unquoted
    when dumping; Go's YAML 1.2 parser reads that as a float and Mihomo then
    rejects the REALITY short-id.  Quoting every string avoids that class of
    serialization bug.
    """

    def ignore_aliases(self, data: Any) -> bool:
        return True


def _represent_str(dumper: yaml.SafeDumper, data: str) -> yaml.ScalarNode:
    return dumper.represent_scalar("tag:yaml.org,2002:str", data, style='"')


QuotedStrDumper.add_representer(str, _represent_str)


def log(message: str) -> None:
    print(message, flush=True)


def utc_iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def short_error(exc: BaseException) -> str:
    if isinstance(exc, urllib.error.HTTPError):
        return f"HTTP {exc.code}"
    if isinstance(exc, urllib.error.URLError):
        reason = exc.reason
        if isinstance(reason, (TimeoutError, socket.timeout)):
            return "超时"
        return f"URLError: {str(reason)[:120]}"
    if isinstance(exc, (TimeoutError, socket.timeout)):
        return "超时"
    message = str(exc).strip().replace("\n", " ")
    return (message or type(exc).__name__)[:180]


def date_candidates() -> list[str]:
    return [
        (NOW.date() - timedelta(days=offset)).strftime("%Y%m%d")
        for offset in range(0, 3)
    ]


def source_paths(src: dict[str, Any]) -> list[str]:
    template = src["path"]
    if "{date}" not in template:
        return [template]
    return [template.replace("{date}", day) for day in date_candidates()]


def mirror_order() -> tuple[str, ...]:
    return ("cdn", "raw") if CDN_FIRST else ("raw", "cdn")


def url_for(src: dict[str, Any], path: str, mirror: str) -> str:
    if src.get("url"):
        return str(src["url"])
    if mirror == "cdn":
        return f"https://cdn.jsdelivr.net/gh/{src['repo']}@{src['branch']}/{path}"
    return f"https://raw.githubusercontent.com/{src['repo']}/{src['branch']}/{path}"


def fetch_url(url: str) -> bytes:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "*/*",
        },
    )
    with urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT) as response:
        body = response.read()
    return body


def fetch_source(src: dict[str, Any]) -> dict[str, Any]:
    """Return the first successfully downloaded copy of a source."""
    errors: list[str] = []
    saw_empty = False
    mirrors = ("url",) if src.get("url") else mirror_order()
    for path in source_paths(src):
        for mirror in mirrors:
            url = url_for(src, path, mirror)
            try:
                body = fetch_url(url)
                if not body.strip():
                    saw_empty = True
                    errors.append(f"{mirror}:{path}: 响应为空")
                    log(f"  fetch failed [{mirror}] {path}: 响应为空")
                    continue
                return {
                    "body": body,
                    "url": url,
                    "path": path,
                    "mirror": mirror,
                    "errors": errors,
                }
            except Exception as exc:  # noqa: BLE001 - one failed mirror must not stop the rest
                text = short_error(exc)
                errors.append(f"{mirror}:{path}: {text}")
                log(f"  fetch failed [{mirror}] {path}: {text}")
    return {"body": None, "errors": errors, "saw_empty": saw_empty}


def upstream_meta(src: dict[str, Any], path: str) -> dict[str, Any] | None:
    """Ask the GitHub API for the latest commit touching the source file."""
    if src.get("no_meta"):
        return None
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    quoted_path = urllib.parse.quote(path, safe="")
    url = (
        f"https://api.github.com/repos/{src['repo']}/commits"
        f"?path={quoted_path}&per_page=1"
    )
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    try:
        request = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(request, timeout=20) as response:
            payload = json.loads(response.read().decode("utf-8"))
        if not isinstance(payload, list) or not payload:
            return None
        item = payload[0]
        return {
            "sha": item.get("sha"),
            "date": (item.get("commit") or {}).get("committer", {}).get("date"),
        }
    except Exception as exc:  # metadata is optional; never fail the update for it
        log(f"  upstream metadata unavailable for {src['repo']}: {short_error(exc)}")
        return None


def yaml_error_text(exc: BaseException) -> str:
    problem = getattr(exc, "problem", None) or str(exc).strip().splitlines()[0]
    mark = getattr(exc, "problem_mark", None)
    if mark is not None:
        return f"YAML 解析失败：{problem}（第 {mark.line + 1} 行，第 {mark.column + 1} 列）"
    return f"YAML 解析失败：{str(problem)[:160]}"


def is_placeholder(proxy: dict[str, Any]) -> bool:
    server = str(proxy.get("server", ""))
    return server.startswith(("192.0.2.", "198.51.100.", "203.0.113."))


def is_public_server(server: Any) -> bool:
    """Reject loopback/private/documentation IPs and obviously local names."""
    if not isinstance(server, str):
        return False
    host = server.strip()
    if host.startswith("[") and host.endswith("]"):
        host = host[1:-1]
    if (
        not host
        or "%" in host
        or any(char.isspace() for char in host)
        or "/" in host
        or "\\" in host
    ):
        return False
    try:
        return ipaddress.ip_address(host).is_global
    except ValueError:
        host = host.rstrip(".").lower()
        if "." not in host or len(host) > 253:
            return False
        if host == "localhost" or host.endswith(
            (".local", ".localhost", ".lan", ".internal", ".invalid", ".home.arpa")
        ):
            return False
        return re.fullmatch(r"[a-z0-9_.-]+", host) is not None


def classify(
    body: bytes,
    min_proxies: int = MIN_PROXIES,
    stats: dict[str, int] | None = None,
) -> tuple[dict[str, Any] | None, list[dict[str, Any]] | None, str | None, str | None]:
    """Return (config, valid_proxies, status, reason).

    status is either "ok" or a machine-friendly error code.  A valid, but
    unusable source (e.g. a placeholder node) is also a rejection.
    """
    if not body.strip():
        return None, None, "empty", "源文件为空（0 字节）"

    try:
        cfg = yaml.safe_load(body)
    except Exception as exc:  # noqa: BLE001 - yaml raises several exception types
        return None, None, "invalid_yaml", yaml_error_text(exc)

    if not isinstance(cfg, dict):
        return None, None, "invalid_config", "YAML 顶层不是配置对象"

    proxies = cfg.get("proxies")
    if not isinstance(proxies, list) or not proxies:
        return None, None, "no_proxies", "没有 proxies 节点列表"

    groups = cfg.get("proxy-groups") or []
    if not isinstance(groups, list) or not all(isinstance(g, dict) for g in groups):
        return None, None, "invalid_config", "代理组格式错误"

    counts = {"invalid": 0, "non_public": 0, "placeholder": 0, "duplicate": 0}
    rejected: set[str] = set()
    seen_signatures: set[str] = set()
    valid: list[dict[str, Any]] = []

    for proxy in proxies:
        if not isinstance(proxy, dict):
            counts["invalid"] += 1
            continue

        name = proxy.get("name")
        if (
            name in (None, "")
            or proxy.get("type") in (None, "")
            or proxy.get("server") in (None, "")
            or proxy.get("port") in (None, "")
        ):
            counts["invalid"] += 1
            if isinstance(name, str):
                rejected.add(name)
            continue

        try:
            port = int(proxy["port"])
        except (TypeError, ValueError):
            counts["invalid"] += 1
            rejected.add(str(name))
            continue
        if not 1 <= port <= 65535:
            counts["invalid"] += 1
            rejected.add(str(name))
            continue

        if is_placeholder(proxy):
            counts["placeholder"] += 1
            rejected.add(str(name))
            continue
        if not is_public_server(proxy.get("server")):
            counts["non_public"] += 1
            rejected.add(str(name))
            continue

        signature = proxy_signature(proxy)
        if signature in seen_signatures:
            counts["duplicate"] += 1
            rejected.add(str(name))
            continue
        seen_signatures.add(signature)
        valid.append(proxy)

    if stats is not None:
        for key, value in counts.items():
            stats[key] = stats.get(key, 0) + value

    if not valid:
        if counts["placeholder"]:
            return None, None, "placeholder", f"只有占位节点（{counts['placeholder']} 个，RFC 5737 测试地址）"
        return None, None, "no_proxies", "过滤无效、非公网和重复节点后没有可用节点"

    if len(valid) < min_proxies:
        return None, None, "too_few", f"有效节点仅 {len(valid)} 个（少于阈值 {min_proxies}）"

    cfg["proxies"] = valid
    for group in groups:
        names = group.get("proxies")
        if not isinstance(names, list):
            continue
        filtered_names = [name for name in names if name not in rejected]
        if (
            group.get("name") != "说明"
            and
            names
            and not filtered_names
            and not group.get("use")
            and not group.get("include-all")
            and not group.get("include-all-proxies")
            and not group.get("include-all-providers")
        ):
            filtered_names = ["DIRECT"]
        group["proxies"] = filtered_names
    cfg["proxy-groups"] = [
        group
        for group in groups
        if group.get("name") != "说明" or group.get("proxies")
    ]

    return cfg, valid, "ok", None


def process_source(src: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any] | None]:
    log(f"[{src['slug']}] fetching {src['repo']}/{src['path']}")
    result: dict[str, Any] = {
        "slug": src["slug"],
        "repo": src["repo"],
        "tier": src["tier"],
        "merge_requested": bool(src["merge"]),
        "status": "fetch_failed",
        "reason": "",
        "proxies": None,
        "used_in_merge": False,
        "merged_proxies": None,
        "upstream_updated_at": None,
        "upstream_commit": None,
        "fetched_from": None,
        "sha256": None,
        "filtered": {},
    }

    fetched = fetch_source(src)
    if fetched["body"] is None:
        errs = fetched.get("errors") or ["未获取到内容"]
        meta = upstream_meta(src, source_paths(src)[0])
        if meta:
            result["upstream_updated_at"] = meta.get("date")
            result["upstream_commit"] = meta.get("sha")
        if fetched.get("saw_empty"):
            result["status"] = "empty"
            result["reason"] = "源文件为空（0 字节）"
        else:
            result["status"] = "fetch_failed"
            result["reason"] = f"所有地址均获取失败（最后错误：{errs[-1][:160]}）"
        log(f"  -> FAILED: {result['reason']}")
        return result, None

    body = fetched["body"]
    result["fetched_from"] = fetched["url"]
    result["sha256"] = hashlib.sha256(body).hexdigest()

    meta = upstream_meta(src, fetched["path"])
    if meta:
        result["upstream_updated_at"] = meta.get("date")
        result["upstream_commit"] = meta.get("sha")

    filtered: dict[str, int] = {}
    cfg, valid, status, reason = classify(
        body, src.get("min_proxies", MIN_PROXIES), stats=filtered
    )
    result["filtered"] = filtered
    if status != "ok" or cfg is None or valid is None:
        result["status"] = status or "invalid_config"
        result["reason"] = reason or "配置不可用"
        log(f"  -> SKIP ({result['status']}): {result['reason']}")
        return result, None

    result["status"] = "ok"
    result["proxies"] = len(valid)
    log(f"  -> OK: {len(valid)} proxies")
    return result, {"cfg": cfg, "valid": valid}


def sanitized_for_mirror(cfg: dict[str, Any]) -> dict[str, Any]:
    """Remove unsafe listener settings from a mirrored config.

    Source configs sometimes enable allow-lan or expose the controller on
    all interfaces without a secret.  A subscription should not do that.
    """
    out = copy.deepcopy(cfg)
    out["allow-lan"] = False
    for key in (
        "external-controller",
        "external-controller-tls",
        "external-controller-unix",
        "external-controller-pipe",
        "secret",
    ):
        out.pop(key, None)
    if "bind-address" in out:
        out["bind-address"] = "127.0.0.1"
    return out


def proxy_signature(proxy: dict[str, Any]) -> str:
    # Ignore only the display name: otherwise identical endpoints would all
    # be kept, inflating the merged config without adding a usable choice.
    data = {key: value for key, value in proxy.items() if key != "name"}
    return json.dumps(data, ensure_ascii=False, sort_keys=True, default=str)


def build_merged(
    accepted: dict[str, dict[str, Any]],
    results: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    merged_proxies: list[dict[str, Any]] = []
    used_names: set[str] = set()
    names_by_signature: dict[str, str] = {}
    by_source: dict[str, list[str]] = {}

    for src in SOURCES:
        if not src["merge"] or src["slug"] not in accepted:
            continue
        bucket = by_source.setdefault(src["slug"], [])
        for original in accepted[src["slug"]]["valid"]:
            signature = proxy_signature(original)
            if signature in names_by_signature:
                continue
            proxy = copy.deepcopy(original)
            base_name = f"{src['tag']}｜{original.get('name', 'node')}"
            name = base_name
            suffix = 2
            while name in used_names:
                name = f"{base_name} #{suffix}"
                suffix += 1
            used_names.add(name)
            names_by_signature[signature] = name
            proxy["name"] = name
            merged_proxies.append(proxy)
            bucket.append(name)

    if not merged_proxies:
        raise RuntimeError("没有可并入主订阅的有效来源")

    source_group_pairs: list[tuple[str, str]] = []
    for src in SOURCES:
        if src["slug"] in by_source and by_source[src["slug"]]:
            source_group_pairs.append((src["slug"], f"📦 {src['slug']}"))

    main_group = {
        "name": "🚀 节点选择",
        "type": "select",
        "proxies": ["♻️ 自动选择"] + [g for _, g in source_group_pairs] + ["DIRECT"],
    }
    auto_group = {
        "name": "♻️ 自动选择",
        "type": "url-test",
        "url": "https://www.gstatic.com/generate_204",
        "interval": 600,
        "tolerance": 100,
        "lazy": True,
        "proxies": [p["name"] for p in merged_proxies],
    }
    groups: list[dict[str, Any]] = [main_group, auto_group]
    for slug, group_name in source_group_pairs:
        groups.append(
            {
                "name": group_name,
                "type": "select",
                "proxies": by_source[slug],
            }
        )

    config: dict[str, Any] = {
        "mixed-port": 7890,
        "allow-lan": False,
        "mode": "rule",
        "log-level": "info",
        "ipv6": False,
        "unified-delay": True,
        "tcp-concurrent": True,
        "dns": {
            "enable": True,
            "listen": "127.0.0.1:1053",
            "ipv6": False,
            "enhanced-mode": "fake-ip",
            "fake-ip-range": "198.18.0.1/16",
            "nameserver": ["223.5.5.5", "119.29.29.29"],
            "fallback": ["https://dns.google/dns-query", "https://1.1.1.1/dns-query"],
            "default-nameserver": ["223.5.5.5", "119.29.29.29"],
            "fake-ip-filter": [
                "*.lan",
                "*.local",
                "localhost.*",
                "*.msftconnecttest.com",
                "*.msftncsi.com",
                "time.*.com",
                "*.stun.*.*",
            ],
        },
        "proxies": merged_proxies,
        "proxy-groups": groups,
        "rules": [
            "IP-CIDR,127.0.0.0/8,DIRECT,no-resolve",
            "IP-CIDR,10.0.0.0/8,DIRECT,no-resolve",
            "IP-CIDR,172.16.0.0/12,DIRECT,no-resolve",
            "IP-CIDR,192.168.0.0/16,DIRECT,no-resolve",
            "IP-CIDR,100.64.0.0/10,DIRECT,no-resolve",
            "IP-CIDR6,::1/128,DIRECT,no-resolve",
            "IP-CIDR6,fc00::/7,DIRECT,no-resolve",
            "IP-CIDR6,fe80::/10,DIRECT,no-resolve",
            "DOMAIN-SUFFIX,local,DIRECT",
            "GEOIP,CN,DIRECT",
            "MATCH,🚀 节点选择",
        ],
        "profile": {"store-selected": True, "store-fake-ip": True},
    }

    for slug, _group_name in source_group_pairs:
        results[slug]["used_in_merge"] = True
        results[slug]["merged_proxies"] = len(by_source[slug])

    # Basic self-check: no duplicate names and all group references resolve.
    all_names = [p["name"] for p in merged_proxies]
    if len(all_names) != len(set(all_names)):
        raise RuntimeError("合并结果中存在重复节点名")
    group_names_set = {g["name"] for g in groups}
    builtins = {"DIRECT", "REJECT", "REJECT-DROP", "PASS", "COMPATIBLE"}
    for group in groups:
        for ref in group.get("proxies", []):
            if ref not in group_names_set and ref not in used_names and ref not in builtins:
                raise RuntimeError(f"代理组 {group['name']} 引用了不存在的节点: {ref}")

    return config


def dump_yaml(data: dict[str, Any], header: str) -> str:
    body = yaml.dump(
        data,
        Dumper=QuotedStrDumper,
        allow_unicode=True,
        sort_keys=False,
        width=1_000_000_000,
    )
    return header.rstrip("\n") + "\n" + body


def write_text(path: Path, text: str) -> bool:
    """Write text and return True when the file content changed."""
    old = path.read_text(encoding="utf-8") if path.exists() else None
    if old == text:
        return False
    path.write_text(text, encoding="utf-8")
    return True


def format_cst(iso_value: str | None) -> str:
    if not iso_value:
        return "—"
    try:
        parsed = datetime.fromisoformat(iso_value.replace("Z", "+00:00"))
        return parsed.astimezone(CST).strftime("%Y-%m-%d %H:%M")
    except ValueError:
        return iso_value


def md_cell(value: Any) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ").strip()


STATUS_LABELS = {
    "ok": "✅ 有效",
    "fetch_failed": "❌ 获取失败",
    "invalid_yaml": "⏭️ YAML 无效",
    "invalid_config": "⏭️ 配置无效",
    "no_proxies": "⏭️ 无节点",
    "empty": "⏭️ 空文件",
    "placeholder": "⏭️ 占位节点",
    "too_few": "⏭️ 节点过少",
}


def write_status(results: list[dict[str, Any]], merged: dict[str, Any]) -> None:
    ordered = {src["slug"]: src for src in SOURCES}
    ok_count = sum(1 for r in results if r["status"] == "ok")
    used_count = sum(1 for r in results if r["used_in_merge"])
    filtered = {}
    for result in results:
        for key, value in (result.get("filtered") or {}).items():
            filtered[key] = filtered.get(key, 0) + value

    lines: list[str] = []
    lines.append("# 数据源检查状态")
    lines.append("")
    lines.append(f"最近检查时间为 **{NOW.strftime('%Y-%m-%d %H:%M:%S')}（北京时间）**。")
    lines.append("")
    lines.append(
        f"结果：共 {len(results)} 个来源，{ok_count} 个通过检查，"
        f"{len(results) - ok_count} 个跳过。主订阅并入 {used_count} 个来源，"
        f"去重后共 **{merged['proxies']}** 个节点。"
    )
    lines.append("")
    lines.append(
        "结构检查时剔除："
        f"无效 {filtered.get('invalid', 0)}、"
        f"占位 {filtered.get('placeholder', 0)}、"
        f"非公网 {filtered.get('non_public', 0)}、"
        f"重复 {filtered.get('duplicate', 0)} 条。"
    )
    lines.append("")
    lines.append(
        "> 这里只检查订阅能否下载、YAML 是否有效、节点数量是否合理，"
        "**没有做真实连通性测试，也不代表节点安全或可用**。"
    )
    lines.append("")
    lines.append("## 优先推荐来源")
    lines.append("")
    lines.append("| 来源 | 状态 | 节点数 | 并入主订阅 | 源最近提交（北京时间） | 说明 |")
    lines.append("|---|---:|---:|---:|---|---|")
    for result in results:
        src = ordered[result["slug"]]
        if src["tier"] != "priority":
            continue
        if result["status"] == "ok":
            note = src["note"]
        else:
            note = result["reason"]
        merged_note = "—"
        if result["used_in_merge"]:
            merged_note = f"✅ {result['merged_proxies']}"
        elif result["status"] == "ok":
            merged_note = "仅镜像"
        source_link = f"[{src['repo']}](https://github.com/{src['repo']})"
        lines.append(
            "| "
            + " | ".join(
                [
                    source_link,
                    STATUS_LABELS.get(result["status"], result["status"]),
                    md_cell(result["proxies"]) if result["proxies"] is not None else "—",
                    merged_note,
                    format_cst(result["upstream_updated_at"]),
                    md_cell(note),
                ]
            )
            + " |"
        )
    lines.append("")
    lines.append("## 其他 GitHub 来源")
    lines.append("")
    lines.append("| 来源 | 状态 | 节点数 | 源最近提交（北京时间） | 说明 |")
    lines.append("|---|---:|---:|---|---|")
    for result in results:
        src = ordered[result["slug"]]
        if src["tier"] != "other":
            continue
        note = src["note"] if result["status"] == "ok" else result["reason"]
        source_link = f"[{src['repo']}](https://github.com/{src['repo']})"
        lines.append(
            "| "
            + " | ".join(
                [
                    source_link,
                    STATUS_LABELS.get(result["status"], result["status"]),
                    md_cell(result["proxies"]) if result["proxies"] is not None else "—",
                    format_cst(result["upstream_updated_at"]),
                    md_cell(note),
                ]
            )
            + " |"
        )
    lines.append("")
    lines.append("## 如何使用这些文件")
    lines.append("")
    lines.append("- 主订阅：`clash.yaml`（上方标为“并入主订阅”的来源去重合并）。")
    lines.append("- 单源镜像：`configs/<slug>.yaml`，例如 `configs/yy1588133.yaml`。")
    lines.append("- 镜像已关闭局域网访问并移除控制接口；回环、私网、占位和重复节点已剔除。")
    lines.append("- 综合轻量版 `clash-fast.yaml` 与测速榜为人工测速快照，自动任务不会改写。")
    lines.append("- 字段含义和导入方法见 [README.md](README.md)。")
    lines.append("")
    lines.append(
        "更新时间是 GitHub API 返回的源文件最近一次提交时间（UTC 转北京时间）；"
        "“—”表示 API 未返回或该源未能获取。"
    )
    lines.append("")

    write_text(STATUS_MD, "\n".join(lines))

    payload = {
        "generated_at": NOW.isoformat(timespec="seconds"),
        "repository": os.environ.get("GITHUB_REPOSITORY", "zhangph7/clash-sub"),
        "merged": merged,
        "sources": results,
    }
    write_text(
        STATUS_JSON,
        json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=False) + "\n",
    )


def main() -> int:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    assert_no_self_reference()
    log(f"Checking {len(SOURCES)} sources at {NOW.isoformat(timespec='seconds')} ...")

    results: list[dict[str, Any]] = []
    accepted: dict[str, dict[str, Any]] = {}
    for src in SOURCES:
        result, data = process_source(src)
        results.append(result)
        if data is not None:
            accepted[src["slug"]] = data

    merged = build_merged(accepted, {r["slug"]: r for r in results})

    # Write per-source mirrors only for sources that passed today's checks.
    for src in SOURCES:
        slug = src["slug"]
        target = CONFIG_DIR / f"{slug}.yaml"
        if slug not in accepted:
            if target.exists():
                target.unlink()
                log(f"removed stale mirror configs/{slug}.yaml")
            continue
        detail = (
            "# Loopback changelog entries are excluded."
            if slug == "wzmwayne" else "# Node definitions and proxy-groups are kept from the source."
        )
        header = (
            f"# Mirrored from https://github.com/{src['repo']} "
            f"(branch {src['branch']}, path {src['path']})\n"
            "# Sanitized by scripts/update.py: allow-lan=false, no external-controller.\n"
            f"{detail}\n"
        )
        safe_cfg = sanitized_for_mirror(accepted[slug]["cfg"])
        text = dump_yaml(safe_cfg, header)
        changed = write_text(target, text)
        log(f"wrote configs/{slug}.yaml ({len(accepted[slug]['valid'])} proxies){' [changed]' if changed else ''}")

    merge_slugs = [s["slug"] for s in SOURCES if s["merge"] and s["slug"] in accepted]
    header = (
        "# AUTO-GENERATED by scripts/update.py — DO NOT EDIT.\n"
        f"# Merged from: {', '.join(merge_slugs)}\n"
        "# Per-source mirrors are in configs/. Details: status.md.\n"
    )
    text = dump_yaml(merged, header)
    changed = write_text(MERGED_PATH, text)
    log(f"wrote clash.yaml ({len(merged['proxies'])} proxies, {len(text.encode('utf-8'))} bytes){' [changed]' if changed else ''}")

    # Re-parse the generated main config before reporting it as successful.
    check = yaml.safe_load(text)
    if not isinstance(check, dict) or len(check.get("proxies") or []) != len(merged["proxies"]):
        raise RuntimeError("生成的 clash.yaml 无法通过二次解析")

    of_result = [r for r in results if r["status"] == "ok"]
    skipped = [r for r in results if r["status"] != "ok"]
    merged_info = {
        "proxies": len(merged["proxies"]),
        "filtered": {
            key: sum((r.get("filtered") or {}).get(key, 0) for r in results)
            for key in ("invalid", "placeholder", "non_public", "duplicate")
        },
        "bytes": len(text.encode("utf-8")),
        "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
    }
    write_status(results, merged_info)
    log(
        f"Done: {len(of_result)} ok, {len(skipped)} skipped; "
        f"clash.yaml has {len(merged['proxies'])} de-duplicated proxies from "
        f"{len(merge_slugs)} merged sources."
    )
    for item in skipped:
        log(f"  skipped {item['slug']}: {item['reason']}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:  # noqa: BLE001 - surface a useful Actions failure
        print(f"ERROR: {error}", file=sys.stderr)
        raise
