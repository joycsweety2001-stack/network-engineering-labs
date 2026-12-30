import unittest
from vlan import HERE, compare, generate, read_plan


class VlanTests(unittest.TestCase):
    def setUp(self):
        self.rows = read_plan(HERE / "vlans.csv")

    def test_device_files(self):
        self.assertEqual(compare(HERE, generate(self.rows)), "")

    def test_port_conflict(self):
        self.rows[1]["first_port"] = "2"
        with self.assertRaisesRegex(ValueError, "Port conflict"):
            generate(self.rows)

    def test_duplicate_id(self):
        self.rows[1]["vlan"] = "10"
        with self.assertRaisesRegex(ValueError, "duplicate"):
            generate(self.rows)

    def test_overlapping_networks(self):
        self.rows[1]["gateway"] = "192.168.10.2/24"
        with self.assertRaisesRegex(ValueError, "Overlapping"):
            generate(self.rows)

    def test_change_reaches_both_devices(self):
        self.rows[2]["vlan"] = "40"
        files = generate(self.rows)
        self.assertIn("encapsulation dot1Q 40", files["R1.txt"])
        self.assertIn("allowed vlan 10,20,40", files["SW1.txt"])
        self.assertIn("switchport access vlan 40", files["SW1.txt"])

    def test_missing_trunk_vlan_shows_diff(self):
        files = generate(self.rows)
        files["SW1.txt"] = files["SW1.txt"].replace("10,20,30", "10,20")
        self.assertIn("+switchport trunk allowed vlan 10,20\n", compare(HERE, files))


if __name__ == "__main__":
    unittest.main()
