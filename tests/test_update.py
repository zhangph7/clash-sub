import json
import unittest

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

    def test_invalid_placeholder_non_public_and_duplicate_are_removed(self):
        body = json.dumps({
            "proxies": [
                node("keep", 443),
                node("duplicate", 443),
                dict(node("loop", 443), server="127.0.0.53"),
                dict(node("doc", 443), server="192.0.2.1"),
                dict(node("bad-port", 443), port=0),
                dict(node("bad-host", 443), server="使用前记得更新订阅"),
                node("keep2", 8443),
            ],
            "proxy-groups": [
                {"name": "选择", "proxies": ["keep", "duplicate", "loop", "doc", "bad-port", "bad-host", "keep2"]},
            ],
        }).encode()
        stats = {}
        cfg, valid, status, _ = update.classify(body, 2, stats=stats)
        self.assertEqual(status, "ok")
        self.assertEqual([p["name"] for p in valid], ["keep", "keep2"])
        self.assertEqual(cfg["proxy-groups"][0]["proxies"], ["keep", "keep2"])
        self.assertEqual(
            stats,
            {"invalid": 1, "non_public": 2, "placeholder": 1, "duplicate": 1},
        )

    def test_merge_deduplicates_same_config_across_sources(self):
        feeds = {
            "haiwanai": {"valid": [node("same", 443), node("new", 8443)]},
            "wzmwayne": {"valid": [node("duplicate", 443), node("extra", 9443)]},
        }
        results = {"haiwanai": {}, "wzmwayne": {}}
        merged = update.build_merged(feeds, results)
        self.assertEqual(
            [p["name"] for p in merged["proxies"]],
            ["HW｜same", "HW｜new", "WZ｜extra"],
        )
        self.assertNotIn("🧪 实测精选", [g["name"] for g in merged["proxy-groups"]])

    def test_sources_do_not_point_back_at_this_repository(self):
        self.assertFalse(
            any(src["repo"].lower() == update.SELF_REPO for src in update.SOURCES)
        )
        update.assert_no_self_reference()


if __name__ == "__main__":
    unittest.main()
