# Enterprise LAN

[Packet Tracer project](01-enterprise-lan.pkt) · [Measured ping results](results.md)

Select **Download raw file** on the project page. In Cisco Packet Tracer, choose **File → Open** and select the downloaded file. PC0 and PC1 are the HR computers. PC2 and PC3 are the IT computers. To test the saved network, open PC0 → Desktop → Command Prompt and run the three commands in the test log.

**[Python code](lan.py) · [PC addresses](hosts.csv) · [Router commands](R1.txt) · [Example output](example.txt) · [Tests](test_lan.py)**

## Why can HR PC1 reach HR PC2 but lose access to IT?

Run these commands from the repository root using Python 3.9 or newer.

```sh
python3 01-enterprise-lan/lan.py
python3 01-enterprise-lan/lan.py --bad-gateway
python3 01-enterprise-lan/test_lan.py -v
```

The program reads the two enabled interfaces in R1.txt and checks PC addresses against their subnets. It considers every pair of PCs. For a local destination the switch delivers the frame directly. For a remote destination both PCs need a working gateway so a reply can return.

The second command changes HR PC1's gateway to 192.168.10.99 in memory. Look for two BLOCKED lines and the correct gateway beside each. Run the first command again to restore the baseline.

This model assumes the wiring below, default switch settings and functioning links. It understands the IOS commands in this example only. Use Packet Tracer to observe actual packets.

## 1. Wire a fresh project

Use one 2911 router, two Cisco 2960 switches and 4 PC-PT computers. Use copper straight-through cables. Connect R1 G0/0 to SW1 G0/1 and R1 G0/1 to SW2 G0/1. Leave both switches at their defaults.

```mermaid
flowchart TD
    R[R1] ---|G0/0| S0[SW1]
    S0 ---|Fa0/1| P00[HR PC1]
    S0 ---|Fa0/2| P01[HR PC2]
    R[R1] ---|G0/1| S1[SW2]
    S1 ---|Fa0/1| P10[IT PC1]
    S1 ---|Fa0/2| P11[IT PC2]
```

## 2. Assign addresses

Connect each PC's FastEthernet0 port as shown. Open Desktop → IP Configuration → Static on each PC. Use mask 255.255.255.0 throughout. Leave DNS blank.

| Computer | Switch port | VLAN | IPv4 address | Gateway |
|---|---|---|---|---|
| HR PC1 | SW1 Fa0/1 | Default | 192.168.10.10 | 192.168.10.1 |
| HR PC2 | SW1 Fa0/2 | Default | 192.168.10.11 | 192.168.10.1 |
| IT PC1 | SW2 Fa0/1 | Default | 192.168.20.10 | 192.168.20.1 |
| IT PC2 | SW2 Fa0/2 | Default | 192.168.20.11 | 192.168.20.1 |

## 3. Configure devices

Open each device's CLI. Decline the initial setup dialog if offered and press Enter. Enter each linked file line by line from the > prompt. Press Enter at the destination filename prompt. This saves the settings on that device.

On R1 enter [R1.txt](R1.txt). Each physical port provides the gateway for one department. The command `no shutdown` enables the port. R1 learns both connected routes automatically.

## 4. Verify

Wait for green links. Run `show ip interface brief` on R1. Configured interfaces should be up/up. Run `show ip route` and find 2 directly connected /24 networks. From HR PC1 open Desktop → Command Prompt and run the pings in [results.md](results.md). Repeat a first timeout after ARP completes. Try the reverse direction from each department.

## 5. Troubleshoot and restore

Change only HR PC1's gateway to 192.168.10.99. Ping HR PC2 and IT PC1. Only the local ping should work because it bypasses the gateway. Check the gateway with `ipconfig`, restore 192.168.10.1 and repeat both tests.

## 6. Save evidence

After restoring the correct gateway, save the router settings with `copy running-config startup-config` at the privileged prompt. Press Enter to accept the filename. Save your working copy in Packet Tracer, reopen it and repeat the cross-department ping. Record new observations separately from the original results.
