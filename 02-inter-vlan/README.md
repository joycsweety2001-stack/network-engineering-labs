# Inter-VLAN routing

[Packet Tracer project](02-inter-vlan.pkt) · [Recorded ping results](results.md)

Select **Download raw file** on the project page, then open the downloaded file in Cisco Packet Tracer. To reproduce the tests, select **PC0 → Desktop → Command Prompt** and run the commands in the test log.

| Department | VLAN | Packet Tracer devices | Guide labels |
|---|---|---|---|
| HR | 10 | PC0 and PC1 | HR PC1 and HR PC2 |
| Finance | 20 | PC2 and PC3 | Finance PC1 and Finance PC2 |
| IT | 30 | PC4 and PC5 | IT PC1 and IT PC2 |

**[Python code](vlan.py) · [VLAN plan](vlans.csv) · [Router commands](R1.txt) · [Switch commands](SW1.txt) · [Example output](example.txt) · [Tests](test_vlan.py)**

## How do the switch and router agree on VLAN IDs?

Run from the repository root with Python 3.9 or newer.

```sh
python3 02-inter-vlan/vlan.py
python3 02-inter-vlan/vlan.py --output generated
python3 02-inter-vlan/test_vlan.py -v
```

Each CSV row specifies the VLAN ID, department, inclusive switch port range and router gateway. For Finance, ID 20 appears in the access port assignment, the trunk list and the router's dot1Q tag. The gateway becomes the IPv4 address on subinterface G0/0.20.

The first command compares the generated text with both saved files. MATCH means the text agrees. A difference shows saved lines with a minus sign and generated lines with a plus sign. The second command writes both files to a new directory and refuses to overwrite an existing directory.

**Try a change.** Copy vlans.csv to the repository root as trial.csv. Change the IT VLAN ID from 30 to 40, leaving its IP subnet unchanged. Run the following command to see the affected lines without editing the original files.

```sh
python3 02-inter-vlan/vlan.py --plan trial.csv
```

A difference returns exit code 1. Invalid plans return 2. This lab uses VLAN IDs 2 through 1001, access ports 1 through 24 and distinct /24 subnets. The program checks file consistency. Packet Tracer is needed to verify forwarding.

## 1. Wire a fresh project

Use one 2911 router, one Cisco 2960 switch and 6 PC-PT computers. Use copper straight-through cables. Connect R1 G0/0 to SW1 G0/1. This trunk will carry three VLANs.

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

Save a working copy with **File → Save As** after restoring VLAN 10 on Fa0/1. Reopen the copy and repeat the cross-department pings. Record new results separately from the original observations.
