---
id: alfa-product-awus036achm
title: ALFA AWUS036ACHM — Budget Dual-Band AC600
sidebar_position: 7
description: ALFA AWUS036ACHM — budget MT7610U AC600 dual-band adapter with in-kernel driver (mt76x0u) and working monitor mode and injection. Tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 and x86_64, Ubuntu 24.04.5 LTS, kernel 7.0. Great budget Kali starter.
tags: [alfa, adapter, mt7610u, ac433, budget]
keywords: [AWUS036ACHM, MT7610U, budget adapter, AC600 Kali]
---

# ALFA AWUS036ACHM — Budget Dual-Band AC600

> **Quick Summary**: The **AWUS036ACHM** is the budget dual-band ALFA — a **MT7610U AC600** adapter with one detachable 5 dBi dual-band antenna and, crucially, an **in-kernel driver** (`mt76x0u` since Linux 4.19). Verified on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 (round 2): monitor and injection on 2.4 and 5 GHz (100 % on both), a 2.4 GHz HT20 and 5 GHz 80 MHz AP with WPA2 and WPA3. An end-to-end WPA handshake capture on our own network passed in round 1. Use only on your own or authorized networks.

## Specifications Overview (Spec overview)

| Item | Spec |
|---|---|
| Chipset | MediaTek MT7610U |
| Wi-Fi class | AC600 (150 + 433 Mbps) |
| Interface | USB 2.0 |
| Bands | 2.4 + 5 GHz |
| Antenna | 1 × detachable 5 dBi dual-band dipole, RP-SMA |
| Linux driver | `mt76x0u` — **in-kernel since 4.19** |
| Monitor mode | ✅ 2.4 + 5 GHz (tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17) |
| Packet injection | ✅ 2.4 GHz 100 %, 5 GHz 100 % (tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17) |

## Tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17

**Test environment**: ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel `6.17.0-1014-nvidia`. Round 2: 2026-11-23 to 2026-12-01, against an iPhone. Items marked (round 1) come from the exploratory round 1 (2026-11-16 to 2026-11-20) and were not re-run in round 2.

| Item | Result |
|---|---|
| Chipset | MediaTek MT7610U |
| USB ID | `0e8d:7610` |
| Kernel driver | `mt76x0u` (in-kernel) |
| Firmware | `mt7610u.bin` (linux-firmware) |
| DKMS needed? | No (kernel ≥ 4.19: not needed) |

| Feature | 2.4 GHz | 5 GHz |
|---|---|---|
| Monitor | ✅ | ✅ |
| Injection | ✅ 100 % | ✅ 100 % |
| AP | ✅ (HT20) | ✅ (VHT80, 80 MHz) |
| WPA3-SAE (AP side) | ✅ | ✅ (80 MHz) |

| Advanced feature | Result |
|---|---|
| WPA handshake capture | ✅ end-to-end (round 1; round 2 did not capture handshakes) — captured on 5 GHz ch36: deauth of our own phone, full 4-way M1–M4, converted to hashcat `.22000` |
| VIF | ✅ STA+AP (same channel; a client joining the VIF AP not tested), ✅ STA+monitor |
| Active monitor | 🟡 can be configured, ACK not verified (round 1) |
| IBSS (ad-hoc) | Unverified — `iw` lists the mode, but it did not join a network |
| Mesh (802.11s) | ✅ joined a mesh on 2.4 GHz ch1 |
| Wi-Fi Direct (P2P) | Not tested (needs a second device) |

Verify on your own machine:

```bash
lsusb | grep 0e8d:7610
sudo dmesg | grep mt76x0u | tail -3
iw phy $(cat /sys/class/net/$(ls /sys/class/net | grep '^wlx' | head -1)/phy80211/name) info | sed -n '/Supported interface modes/,/Band 1/p'
iw dev
```

Full test report: [AWUS036ACHM on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17](https://yupitek.com/en/blog/awus036achm-asus-gx10-ubuntu-test-report/).

**Notes**:
- Single-antenna 1×1 card (AC600 class). We did not benchmark it against the ACM; the STA+AP VIF test downloaded at 198 Mbit/s over a 5 GHz link (round 1).
- USB link as tested: 480M (the MT7610U is a USB 2.0 chip).
- `hcxdumptool` passive capture works when the adapter was just re-plugged; after many monitor / AP rounds in one plug-in, capture can stop — re-plug to restore it.
- AP: round 2 ran a 2.4 GHz HT20 AP and a 5 GHz VHT80 (80 MHz) AP, and the phone completed the WPA2 and WPA3 handshakes on both. Round 1 had needed 802.11n disabled (pure `hw_mode=g` / `hw_mode=a`); round 2 supersedes that.
- WPA3: with `sae_pwe=2` the iPhone 7 Plus could not connect; `sae_pwe=0` worked (round 1).
- 6 GHz: not applicable. Kali and NetHunter: not tested on real hardware.

## Overview

The ACHM is the "little brother" of the [AWUS036ACM](/alfa-network/products/awus036acm/). It uses the **1×1 MT7610U** radio, so its AC600 speed ceiling is about half the ACM's AC1200 — but for the two things university students actually need it for, it competes hard:

1. **It is in the kernel.** No DKMS, no compilation, no "broke after an upgrade." Plug it in on Ubuntu or Kali and the interface exists.
2. **Monitor mode + injection work** through the standard `mac80211` path, thanks to the MediaTek mainline driver.

If your coursework is "capture and analyze Wi-Fi management frames" or "demonstrate packet injection," the ACHM does it at the lowest price in the ALFA line. Buy the [ACM](/alfa-network/products/awus036acm/) instead if you want a 2×2 radio (in round 2 both injected on 5 GHz: 90 % on the ACM, 100 % on the ACHM).

## Install & drivers

Because the driver is in the kernel, **there is nothing to install** — see the [MT7610U driver page](/alfa-network/drivers/mt7610u/). Verify with:

```bash
lsusb | grep -i mediatek
iw dev
```

**Expected output**:

```text
Bus 003 Device 005: ID 0e8d:7610 MediaTek Inc. WiFi
phy#0
	Interface wlx00c0caxxxxxx
		ifindex 3
		type managed
```

```mermaid
flowchart LR
    A["AWUS036ACHM"] --> B["In-kernel driver (nothing to do)"]
    B --> C["iw dev shows the interface"]
    C --> D["iw set type monitor"]
    D --> E["monitor + injection (2.4 / 5 GHz)"]
```

## Advanced usage

### Monitor mode (no install needed)

Do not run `airmon-ng check kill` on a desktop (it stops NetworkManager); use `iw`:

```bash
IF=$(ls /sys/class/net | grep '^wlx' | head -1)
sudo nmcli dev set $IF managed no
sudo ip link set dev $IF down
sudo iw dev $IF set type monitor
sudo ip link set dev $IF up
sudo iw dev $IF set channel 6
sudo aireplay-ng --test $IF
```

**Expected output**: `Injection is working!` (measured 100 % on 2.4 and 5 GHz in round 2).

### Antenna upgrade

The RP-SMA ports accept [ALFA antennas](/alfa-network/products/apa-m25/) if you outgrow the stock dipoles — with the caveat that a 1×1 radio cannot use two antennas for MIMO, so run a single high-gain antenna for range.

## Compatibility

| Platform | Support | Notes |
|---|---|---|
| ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 | ✅ Tested | In-kernel `mt76x0u` |
| Kali Linux | ✅ In-kernel (not tested on real hardware by us) | |
| Ubuntu (other versions) | ✅ | In-kernel since 4.19 |
| NetHunter / Android | ✅ In-kernel (not tested on real hardware by us) | |
| Windows | Not tested by us | Official driver from ALFA |
| Raspberry Pi / Jetson | Not tested by us | In-kernel driver; only ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 and x86_64, Ubuntu 24.04.5 LTS, kernel 7.0 were tested |

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Not in `lsusb` | Power / cable | Different port / powered hub — [troubleshooting](/alfa-network/troubleshooting/) |
| No interface | Driver not loaded (rare) | `sudo modprobe mt76x0u` |
| Lower throughput than 2×2 cards | 1×1 hardware (AC600 class) | Not a bug; we did not benchmark throughput |
| Injection fails | Empty channel | `sudo iw $IF set channel 6` |
| iPhone cannot join your AP ("wrong password") | 802.11n enabled (seen in round 1; round 2 HT20 / VHT80 APs worked) | Check the hostapd config; as a fallback use pure `hw_mode=g` / `hw_mode=a` |
| iPhone 7 Plus cannot join WPA3 AP | `sae_pwe=2` (round 1) | Set `sae_pwe=0` |

## Related resources

- [MT7610U driver page](/alfa-network/drivers/mt7610u/)
- [Ubuntu setup guide](/alfa-network/linux-setup-ubuntu/) and [Kali setup guide](/alfa-network/linux-setup-kali/)
- [AWUS036ACM](/alfa-network/products/awus036acm/) — the faster sibling
- [Adapter comparison](/alfa-network/wifi-adapter-comparison/)
