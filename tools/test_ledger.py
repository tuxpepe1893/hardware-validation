import json
import os
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import infobase
import ledger_data
import public_check


def models(status=None):
    return {m["board"]: m for m in ledger_data.models(infobase.ROOT, infobase.boards(), (status or {}).get if status else lambda b: {})}


def ledger(*args):
    r = subprocess.run([sys.executable, os.path.join(infobase.ROOT, "tools", "ledger"), *args], capture_output=True, text=True)
    return r.returncode, r.stdout


class Versions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ms = models()

    def test_ledger_is_consistent(self):
        self.assertEqual(ledger_data.validate(infobase.ROOT, infobase.boards(), infobase.chips()), [])

    def test_neo_has_two_versions(self):
        m = self.ms["j700"]
        self.assertEqual(m["differs_in"], ["touch_id_reader"])
        self.assertEqual({v["touch_id_reader"]: v["storage_gb"] for v in m["versions"]}, {False: [256], True: [512]})

    def test_core_counts_reach_the_board_and_chip_records(self):
        self.assertEqual({b["id"]: b for b in infobase.boards()}["k114s"]["gpu_cores"], "16 or 20")
        self.assertEqual({c["id"]: c for c in infobase.chips()}["m5-pro"]["gpu"]["cores"], [16, 20])

    def test_a_start_never_counts_for_another_version(self):
        # The board works, but the start was made on the version with 8 GPU cores.
        m = models({"j713": {"boot": {"state": "working", "kernel": "abc"}}, **{b: {} for b in self.ms if b != "j713"}})["j713"]
        self.assertEqual({v["gpu_cores"]: v["start"]["state"] for v in m["versions"]}, {8: "working", 10: "untested"})

    def test_board_result_counts_when_there_is_one_version(self):
        rows = {"boot": {"state": "working", "kernel": "abc"}}
        s = ledger_data._status(infobase.ROOT, "x1", "v", True, rows, [])
        self.assertEqual((s["state"], s["kernel"]), ("working", "abc"))
        self.assertEqual(ledger_data._status(infobase.ROOT, "x1", "v", False, rows, [])["state"], "unknown")

    def test_every_sku_belongs_to_a_version(self):
        rows = ledger_data.skus(self.ms.values())
        self.assertEqual({r["version"] for r in rows}, {v["id"] for m in self.ms.values() for v in m["versions"]})
        self.assertEqual(len(rows), len({json.dumps(r, sort_keys=True) for r in rows}))


class Tool(unittest.TestCase):
    def test_find(self):
        for q in ("J714s", "Mac17,9", "A3404", "0x8140", "BCGA3404", "J700AP"):
            self.assertEqual(ledger("find", q)[0], 0, q)
        out = json.loads(ledger("find", "M5 Pro 16", "--json")[1])
        self.assertIn("j714s", {m["board"] for m in out})
        self.assertNotIn("m5-max", {m["chip"] for m in out})
        self.assertEqual(ledger("find", "nothing-like-this")[0], 1)

    def test_find_part(self):
        self.assertIn("j700", json.loads(ledger("find", "c88315", "--json")[1])[0]["boards"])

    def test_filter(self):
        out = json.loads(ledger("filter", "--model", "j700", "--touchid", "no", "--json")[1])
        self.assertEqual([v["id"] for v in out], ["j700:a18-pro-6c5g:no-reader"])

    def test_variants(self):
        self.assertIn("without Touch ID reader", ledger("variants", "J700")[1])


class PublicCheck(unittest.TestCase):
    def test_finds_what_must_not_be_public(self):
        for text in ("a4:83:e7:01:02:03", "serial number: 5", "C02XK1ABCDEF", "at 10.1.2.3", "see /home/me/x", "traces/boot/x.log",
                     "write me@example.org", "<div class=x>", "3f2504e0-4f89-41d3-9a0c-0305e82c3301", "0x1234567890abc", "seen by Some-Tester",
                     "https://github.com/aurora-silicon/some-private-repo/pull/3"):
            self.assertTrue(public_check.scan(text, {"Some-Tester"}), text)

    def test_finds_values_of_one_mac(self):
        for text in ("GPU ADT DVFS S1: main=338 MHz core=611 mV SRAM=removed", "S1: cluster 2 SRAM=777 mV",
                     "opp-microvolt = <611000 612000>;", "opp-microvolt-sram = <0 777000>;",
                     "voltage-states5 = 0011", "perf-states: 0x00000001", "apple,core-leak-coef = <0x44bbb000>;"):
            self.assertTrue(public_check.unit_values(text), text)

    def test_lets_clocks_and_removed_values_pass(self):
        for text in ("GPU ADT DVFS S1: main=338 MHz auxiliary=338 MHz core=removed SRAM=removed", "opp-microvolt-sram = <0 0>;",
                     "voltage-states5 = zeroes(0xa0)", "opp-microvolt-sram present for all 13 OPPs", "voltage_now=4397000 uV"):
            self.assertEqual(public_check.unit_values(text), [], text)

    def test_lets_facts_pass(self):
        for text in ("Mac17,5, A3404, board id 0x64", "Winbond W25Q16 (id ef6515)", "evidence/j700/20261218-sweep.md", "kernel b06c27f1b913",
                     "https://updates.cdn-apple.com/x/D3417F21-41BD-4DDF-9135-FA5A129AF6AF/a.ipsw", "RTL8127APA", "/arm-io/spi2"):
            self.assertEqual(public_check.scan(text, {"Some-Tester"}), [], text)


if __name__ == "__main__":
    unittest.main()
