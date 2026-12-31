# Network engineering labs

Explore two office networks with Python and Cisco IOS. The first lab explains why a PC can reach a neighbor but fail to reach another department. The second builds matching router and switch configurations from one VLAN plan.

| Project and setup | Python source | Cisco IOS commands | Example output |
|---|---|---|---|
| [01 · Enterprise LAN](01-enterprise-lan/README.md) | [Path predictor](01-enterprise-lan/lan.py) | [Router](01-enterprise-lan/R1.txt) | [Six paths before and after a fault](01-enterprise-lan/example.txt) |
| [02 · Inter-VLAN routing](02-inter-vlan/README.md) | [Configuration generator](02-inter-vlan/vlan.py) | [Router](02-inter-vlan/R1.txt) · [Switch](02-inter-vlan/SW1.txt) | [Generated files and comparison](02-inter-vlan/example.txt) |

## Run the code

Use Python 3.9 or newer. Both tools run locally with the standard library. On macOS, download the ZIP from the **Code** menu, unzip it and open Terminal in the extracted folder. Alternatively, clone the repository with Git.

```sh
git clone https://github.com/joycsweety2001-stack/network-engineering-labs.git
cd network-engineering-labs
```

From the folder containing this README, run these commands one at a time.

```sh
python3 01-enterprise-lan/lan.py
python3 01-enterprise-lan/lan.py --bad-gateway
python3 02-inter-vlan/vlan.py
python3 02-inter-vlan/vlan.py --output generated
```

The LAN model predicts six paths. With the fault enabled, only the two paths from HR PC1 to IT are blocked. The VLAN tool checks the saved IOS commands and can write a new pair to a fresh directory.

## Check the results

```sh
python3 01-enterprise-lan/test_lan.py -v
python3 02-inter-vlan/test_vlan.py -v
```

[Four LAN tests](01-enterprise-lan/test_lan.py) and [six VLAN tests](02-inter-vlan/test_vlan.py) cover the offline logic. See the [test run](tests.txt). Neither program connects to live equipment.

## Build the networks in Packet Tracer

Open either project guide above for wiring diagrams, PC addresses, command files and fault recovery. In Simulation mode, filter for ARP and ICMP, then ping a remote PC. Use Capture/Forward to see which device forwards the packet between subnets.

**Enterprise LAN** · [Open the Packet Tracer file on GitHub](01-enterprise-lan/01-enterprise-lan.pkt) and choose **Download raw file**. See the [recorded ping results](01-enterprise-lan/results.md) for the HR link repair and retest.

**Inter-VLAN routing** · [Open the Packet Tracer file on GitHub](02-inter-vlan/02-inter-vlan.pkt) and choose **Download raw file**. The [test log](02-inter-vlan/results.md) shows how PC0 reached HR, Finance and IT through one switch.
