# Network engineering labs

Two Cisco Packet Tracer exercises show how traffic moves between departments. Start with separate physical networks, then carry three VLANs across one router link.

| Build in order | What changes | What to observe |
| --- | --- | --- |
| [01 · Enterprise LAN](01-enterprise-lan/README.md) | Two switches, two router ports | A bad gateway affects remote traffic but local traffic still works |
| [02 · Inter-VLAN routing](02-inter-vlan/README.md) | One switch, one trunk, three router subinterfaces | A misplaced access port can prevent even local communication |

## Start here

Open the first lab and follow its wiring table. Use a fresh Cisco 2911 and Cisco 2960 switches for each build. Each device has its own text configuration where needed. A text file contains commands to enter in the device CLI. Packet Tracer saves the actual topology as a separate .pkt file.

**Status** · Build instructions and expected results only. Both simulations await testing. Record observations in each lab's results file. Save your .pkt file beside it after testing.

## Follow a packet

In Packet Tracer, switch to Simulation mode, filter for ARP and ICMP, then ping a remote PC. Use Capture/Forward to step through the exchange. ARP finds a local hardware address. ICMP carries the ping request and reply. Watch which device forwards the request to the other network.
