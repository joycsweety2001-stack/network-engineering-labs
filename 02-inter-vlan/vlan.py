"""Generate Cisco IOS commands for a 2911 and 2960 from a VLAN plan."""
import argparse
import csv
import difflib
import re
from ipaddress import IPv4Interface
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read_plan(filename):
    with filename.open(newline="") as source:
        return list(csv.DictReader(source))


def generate(rows):
    if not rows:
        raise ValueError("No VLANs in plan")
    router = ["enable", "configure terminal", "hostname R1",
              "interface GigabitEthernet0/0", "no shutdown", "exit"]
    switch = ["enable", "configure terminal", "hostname SW1"]
    ids, ports, networks = [], set(), []
    for row in rows:
        vid = int(row["vlan"])
        name = row["department"]
        start, end = int(row["first_port"]), int(row["last_port"])
        gw = IPv4Interface(row["gateway"])
        if not 2 <= vid <= 1001 or vid in ids:
            raise ValueError(f"Invalid or duplicate lab VLAN {vid}")
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{0,30}", name):
            raise ValueError("Use a short department name without spaces")
        if not 1 <= start <= end <= 24:
            raise ValueError("Use access ports 1 through 24")
        assigned = set(range(start, end + 1))
        if assigned & ports:
            raise ValueError(f"Port conflict on {sorted(assigned & ports)}")
        if gw.network.prefixlen != 24 or gw.ip in (gw.network.network_address,
                                                    gw.network.broadcast_address):
            raise ValueError("Use a host address with a /24 prefix")
        if any(gw.network.overlaps(net) for net in networks):
            raise ValueError(f"Overlapping subnet {gw.network}")
        networks.append(gw.network)
        ports.update(assigned)
        ids.append(vid)

        # Use the same VLAN ID on both ends of the trunk.
        router.extend([f"interface GigabitEthernet0/0.{vid}",
                       f"encapsulation dot1Q {vid}", f"description {name}",
                       f"ip address {gw.ip} {gw.netmask}", "no shutdown", "exit"])
        access = (f"interface FastEthernet0/{start}" if start == end else
                  f"interface range FastEthernet0/{start} - {end}")
        switch.extend([f"vlan {vid}", f"name {name.upper()}", "exit", access,
                       "switchport mode access", f"switchport access vlan {vid}", "exit"])
    allowed = ",".join(map(str, ids))
    switch.extend(["interface GigabitEthernet0/1", "switchport mode trunk",
                   f"switchport trunk allowed vlan {allowed}", "no shutdown", "exit"])
    save = ["end", "copy running-config startup-config"]
    return {file: "\n".join(lines + save) + "\n"
            for file, lines in [("R1.txt", router), ("SW1.txt", switch)]}


def compare(folder, configs):
    differences = []
    for filename, expected in configs.items():
        current = (folder / filename).read_text()
        differences.extend(difflib.unified_diff(
            current.splitlines(True), expected.splitlines(True),
            fromfile=filename, tofile="generated/" + filename))
    return "".join(differences)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, default=HERE / "vlans.csv")
    parser.add_argument("--output", type=Path, help="Write to a new directory")
    args = parser.parse_args()
    try:
        configs = generate(read_plan(args.plan))
        if args.output:
            args.output.mkdir(parents=True, exist_ok=False)
            for name, text in configs.items():
                (args.output / name).write_text(text)
                print("Created", args.output / name)
        else:
            diff = compare(HERE, configs)
            if diff:
                print(diff)
                return 1
            print("MATCH | R1.txt and SW1.txt agree with the VLAN plan")
    except (ValueError, KeyError, OSError, TypeError) as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
