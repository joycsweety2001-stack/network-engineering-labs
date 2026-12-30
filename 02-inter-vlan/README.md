# Inter-VLAN routing

## 1. Wire a fresh project

Use one 2911 router, 1 Cisco 2960 switch(es) and 6 PC-PT computers. Use copper straight-through cables. Connect R1 G0/0 to SW1 G0/1. This trunk will carry three VLANs.

```mermaid
flowchart TD
    R[R1] ---|G0/0 trunk| S[SW1]
    S ---|Fa0/1| P00[HR PC1]
    S ---|Fa0/2| P01[HR PC2]
    S ---|Fa0/3| P10[Finance PC1]
    S ---|Fa0/4| P11[Finance PC2]
    S ---|Fa0/5| P20[IT PC1]
    S ---|Fa0/6| P21[IT PC2]
```

## 2. Assign addresses

Connect each PC's FastEthernet0 port as shown. Open Desktop → IP Configuration → Static on each PC. Use mask 255.255.255.0 throughout. Leave DNS blank.

| Computer | Switch port | VLAN | IPv4 address | Gateway |
|---|---|---|---|---|
| HR PC1 | SW1 Fa0/1 | 10 | 192.168.10.10 | 192.168.10.1 |
| HR PC2 | SW1 Fa0/2 | 10 | 192.168.10.11 | 192.168.10.1 |
| Finance PC1 | SW1 Fa0/3 | 20 | 192.168.20.10 | 192.168.20.1 |
| Finance PC2 | SW1 Fa0/4 | 20 | 192.168.20.11 | 192.168.20.1 |
| IT PC1 | SW1 Fa0/5 | 30 | 192.168.30.10 | 192.168.30.1 |
| IT PC2 | SW1 Fa0/6 | 30 | 192.168.30.11 | 192.168.30.1 |

## 3. Configure devices

Open each device's CLI. Decline the initial setup dialog if offered and press Enter. Enter each linked file line by line from the > prompt. Press Enter at the destination filename prompt. This saves the settings on that device.

On SW1 enter [SW1.txt](SW1.txt). Each access port belongs to one department. The trunk carries VLANs 10, 20 and 30. Use `show vlan brief` to check port assignments. Before configuring R1, ping 192.168.10.11 and 192.168.20.10 from HR PC1. Only the first should succeed.

On R1 enter [R1.txt](R1.txt). Each dot1Q number must match the corresponding VLAN. Each subinterface supplies its department's gateway. On SW1 run `show interfaces trunk` and check that G0/1 forwards all three VLANs. Routing permits traffic between departments in this exercise.

## 4. Verify

Wait for green links. Run `show ip interface brief` on R1. Configured interfaces should be up/up. Run `show ip route` and find 3 directly connected /24 networks. From HR PC1 open Desktop → Command Prompt and run the pings in [results.md](results.md). Repeat a first timeout after ARP completes. Try the reverse direction from each department.

## 5. Troubleshoot and restore

On SW1, from the SW1# prompt, move HR PC1 to VLAN 20 while keeping its IP unchanged.

```text
configure terminal
interface FastEthernet0/1
switchport access vlan 20
end
show vlan brief
```

Ping HR PC2 again. The PCs now belong to different VLANs. Restore service by repeating the commands with VLAN 10 in place of 20. Check the port assignment and repeat all tests. Save the corrected switch configuration with `copy running-config startup-config`.

## 6. Save evidence

Fill in results.md. Save the restored project using File → Save As → 02-inter-vlan.pkt. Reopen it and repeat a cross-department ping before adding the file to GitHub.
