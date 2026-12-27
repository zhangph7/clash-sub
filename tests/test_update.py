import json
import unittest
from unittest.mock import patch

from scripts import update


def node(name, port):
    return {"type": "ss", "server": "node.example", "name": name, "port": port}


class SubscriptionTests(unittest.TestCase):
    def test_small_source_has_its_own_minimum(self):
        small = next(s for s in update.SOURCES if s["slug"] == "shaoyouvip")
        body = json.dumps({"proxies": [node(str(i), 1000 + i) for i in range(7)]}).encode()
        self.assertEqual(update.classify(body)[2], "too_few")
        self.assertEqual(update.classify(body, small["min_proxies"])[2], "ok")

    def test_changelog_is_removed_before_counting_and_mirroring(self):
        info = dict(node("说明-来源", 443), server="127.0.0.1")
        body = json.dumps({
            "proxies": [info, node("A", 443)],
            "proxy-groups": [
                {"name": "说明", "proxies": ["说明-来源"]},
                {"name": "选择", "proxies": ["说明-来源", "A"]},
            ],
        }).encode()
        self.assertEqual(update.classify(body, 2)[2], "too_few")
        config, valid, status, _ = update.classify(body, 1)
        self.assertEqual(status, "ok")
        self.assertEqual(config["proxies"], valid)
        self.assertEqual(config["proxy-groups"], [{"name": "选择", "proxies": ["A"]}])

    @patch.object(update, "TESTED_PATH")
    def test_snapshot_matches_only_live_configs_after_deduplication(self, snapshot):
        snapshot.is_file.return_value = True
        snapshot.read_bytes.return_value = json.dumps({"proxies": [node("old", 443)]}).encode()
        feeds = {"haiwanai": {"valid": [node("new", 443), node("duplicate", 443)]}}
        merged = update.build_merged(feeds, {"haiwanai": {}})
        groups = {g["name"]: g["proxies"] for g in merged["proxy-groups"]}
        self.assertEqual(groups[update.TESTED_GROUP], ["HW｜new"])
        self.assertEqual(len(merged["proxies"]), 1)

        feeds["haiwanai"]["valid"] = [node("old", 8443)]
        changed = update.build_merged(feeds, {"haiwanai": {}})
        self.assertNotIn(update.TESTED_GROUP, [g["name"] for g in changed["proxy-groups"]])
        self.assertEqual([p["port"] for p in changed["proxies"]], [8443])


if __name__ == "__main__":
    unittest.main()
