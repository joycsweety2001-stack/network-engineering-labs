import unittest
from dataclasses import replace
from ipaddress import IPv4Address

from lan import HERE, load_hosts, path, router_ports


class LanTests(unittest.TestCase):
    def setUp(self):
        self.config = (HERE / "R1.txt").read_text()
        self.ports = router_ports(self.config)
        self.hr, self.peer, self.it, _ = load_hosts(self.ports)
        self.fault = replace(self.hr, gateway=IPv4Address("192.168.10.99"))

    def test_local_bypasses_gateway(self):
        self.assertEqual(path(self.fault, self.peer, self.ports), "HR PC1 -> SW1 -> HR PC2")

    def test_routed_path(self):
        self.assertEqual(path(self.hr, self.it, self.ports), "HR PC1 -> SW1 -> R1 -> SW2 -> IT PC1")

    def test_wrong_gateway_blocks_both_directions(self):
        for a, b in [(self.fault, self.it), (self.it, self.fault)]:
            self.assertIn("BLOCKED", path(a, b, self.ports))

    def test_missing_enable_command(self):
        with self.assertRaises(ValueError):
            router_ports(self.config.replace("no shutdown", "", 1))


if __name__ == "__main__":
    unittest.main()
