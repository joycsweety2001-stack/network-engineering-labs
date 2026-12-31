# Enterprise LAN · Packet Tracer test log

[Open the lab file](01-enterprise-lan.pkt) · [Build guide](README.md)

PC0 in HR reached PC2 in IT after the router link was reconnected. The first request to PC2 timed out and the next three received replies.

## Ping results from PC0

Each run sent four requests. Counts below are replies received in the Packet Tracer command window.

| Destination | Command | Before reconnecting | After reconnecting |
|---|---|---|---|
| PC1 · HR | `ping 192.168.10.11` | 4/4 (0% loss) | No repeat recorded |
| HR gateway | `ping 192.168.10.1` | 0/4 (100% loss) | 4/4 (0% loss) |
| PC2 · IT | `ping 192.168.20.10` | 0/4 (100% loss) | 3/4 (25% loss) |

## How the fault was isolated

1. The successful local ping showed that PC0 could communicate through Switch0. The failed gateway ping narrowed the problem to the path toward Router0.
2. On Router0, `show ip interface brief` showed GigabitEthernet0/0 at 192.168.10.1 as down/down. GigabitEthernet0/1 at 192.168.20.1 was up/up. Only G0/1 appeared in `show cdp neighbors`.
3. The HR uplink was reconnected between Router0 G0/0 and Switch0 G0/1 using copper straight-through. The link indicators turned green and the gateway answered all four requests.

The exact reason for the initial missed reply after reconnection was not captured. A zero-loss repeat to PC2, a reverse ping and a retest after reopening the file remain unverified.
