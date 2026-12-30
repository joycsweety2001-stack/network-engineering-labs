"""Predict paths in the two-switch lab using its actual IOS command file."""
import argparse
import csv
from dataclasses import dataclass, replace
from ipaddress import IPv4Address, IPv4Interface
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
WIRING = {"GigabitEthernet0/0": "SW1", "GigabitEthernet0/1": "SW2"}


@dataclass(frozen=True)
class Host:
    name: str
    switch: str
    address: IPv4Interface
    gateway: IPv4Address


def router_ports(commands):
    """Read just the physical interfaces and IPv4 commands used in R1.txt."""
    ports = {}
    switch = None
    for line in commands.splitlines():
        words = line.split()
        if words[:1] == ["interface"]:
            switch = WIRING[words[1]]
            address = None
        elif words[:2] == ["ip", "address"] and switch:
            address = IPv4Interface(f"{words[2]}/{words[3]}")
        elif words == ["no", "shutdown"] and switch and address:
            ports[switch] = address
        elif words == ["exit"]:
            switch = None
    if set(ports) != set(WIRING.values()):
        raise ValueError("Both router ports need an address and no shutdown")
    if ports["SW1"].network.overlaps(ports["SW2"].network):
        raise ValueError("Router subnets overlap")
    return ports


def load_hosts(ports):
    with (HERE / "hosts.csv").open(newline="") as source:
        hosts = [Host(row["name"], row["switch"], IPv4Interface(row["address"]),
                      IPv4Address(row["gateway"])) for row in csv.DictReader(source)]
    used = {port.ip for port in ports.values()}
    for host in hosts:
        network = ports[host.switch].network
        if host.address.network != network or host.address.ip in (
                network.network_address, network.broadcast_address):
            raise ValueError(f"{host.name} has an invalid address for {network}")
        if host.address.ip in used:
            raise ValueError(f"Duplicate IP {host.address.ip}")
        used.add(host.address.ip)
    return hosts


def path(a, b, ports):
    if b.address.ip in a.address.network:
        return f"{a.name} -> {a.switch} -> {b.name}"
    # A ping needs a route for the request AND for the reply.
    for host in (a, b):
        expected = ports[host.switch].ip
        if host.gateway != expected:
            return (f"BLOCKED {a.name} <-> {b.name} | {host.name} gateway "
                    f"{host.gateway}, expected {expected}")
    return f"{a.name} -> {a.switch} -> R1 -> {b.switch} -> {b.name}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bad-gateway", action="store_true",
                        help="Give HR PC1 the wrong gateway in memory")
    args = parser.parse_args()
    ports = router_ports((HERE / "R1.txt").read_text())
    hosts = load_hosts(ports)
    if args.bad_gateway:
        hosts = [replace(h, gateway=IPv4Address("192.168.10.99"))
                 if h.name == "HR PC1" else h for h in hosts]
    print("Predicted paths | offline model, no packets sent")
    for a, b in combinations(hosts, 2):
        print(path(a, b, ports))


if __name__ == "__main__":
    main()
