# Inter-VLAN routing · Packet Tracer results

[Packet Tracer project](02-inter-vlan.pkt) · [Setup and device configurations](README.md)

PC0 in HR received replies from all three departments. The IT test reached four replies on the second run. The Finance test recorded three replies and one timeout.

## Tests from PC0 (192.168.10.10)

Each run sent four requests. These counts come from the Packet Tracer command prompt during the lab.

| Destination | Command | First run | Repeat |
|---|---|---|---|
| PC1 · HR, VLAN 10 | `ping 192.168.10.11` | 4/4 replies (0% loss) | Not recorded |
| PC2 · Finance, VLAN 20 | `ping 192.168.20.10` | 3/4 replies (25% loss) | Not recorded |
| PC4 · IT, VLAN 30 | `ping 192.168.30.10` | 3/4 replies (25% loss) | 4/4 replies (0% loss) |

The first request timed out on both initial cross-VLAN tests. The output does not establish the cause.

## Configuration checks

- Switch0 reported Fa0/1–2 in VLAN 10, Fa0/3–4 in VLAN 20 and Fa0/5–6 in VLAN 30. The G0/1 trunk configuration allowed VLANs 10, 20 and 30.
- Router0 reported G0/0 and all three subinterfaces up/up. G0/0.10, G0/0.20 and G0/0.30 used 192.168.10.1, 192.168.20.1 and 192.168.30.1 respectively.

## Further checks

After reopening the project, repeat the Finance test from PC0. Check the local gateway with `ping 192.168.10.1` and the reverse path from PC2 with `ping 192.168.10.10`. These tests and the optional port reassignment exercise have no recorded results yet.
