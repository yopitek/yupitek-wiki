---
id: alfa-product-awus036acm
title: ALFA AWUS036ACM — The Classic All-Rounder (MT7612U)
sidebar_position: 8
description: ALFA AWUS036ACM — the classic MT7612U AC1200 dual-band adapter with in-kernel driver, high power and working monitor mode and injection. Tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 and x86_64, Ubuntu 24.04.5 LTS, kernel 7.0. The recommended beginner Kali adapter.
tags: [alfa, adapter, mt7612u, ac1200, kali, monitor-mode]
keywords: [AWUS036ACM, MT7612U, recommended Kali adapter, AC1200 USB adapter]
---

# ALFA AWUS036ACM — The Classic All-Rounder (MT7612U)

> **Quick Summary**: The **AWUS036ACM** is the community's default recommendation: a **high-power MT7612U AC1200** dual-band adapter whose driver (`mt76x2u`) is **built into the Linux kernel**. No DKMS, no compilation — plug it in on Kali or Ubuntu and monitor mode just works. Verified on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 (round 2): monitor and injection on 2.4 and 5 GHz, a 5 GHz 80 MHz AP with WPA2 and WPA3, and a 2.4 GHz WPA3 AP (on 2.4 GHz the phone did not connect to the WPA2 AP). An end-to-end WPA handshake capture passed in round 1. Use only on your own or authorized networks.

## Specifications Overview (Spec overview)

| Item | Spec |
|---|---|
| Chipset | MediaTek MT7612U |
| Wi-Fi class | AC1200 (300 + 867 Mbps) |
| Interface | USB 3.0 |
| Bands | 2.4 + 5 GHz |
| Antenna | 2 × external 5 dBi, RP-SMA |
| TX power | 19–23 dBm depending on mode (about 100–200 mW), per ALFA's spec sheet |
| Linux driver | `mt76x2u` — **in-kernel since 4.19** |
| Monitor mode | ✅ 2.4 + 5 GHz (tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17) |
| Packet injection | ✅ 2.4 GHz 73 %, 5 GHz 90 % (tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17) |

## Tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17

**Test environment**: ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel `6.17.0-1014-nvidia`. Round 2: 2026-11-23 to 2026-12-01, against an iPhone. Items marked (round 1) come from the exploratory round 1 (2026-11-16 to 2026-11-20) and were not re-run in round 2.

| Item | Result |
|---|---|
| Chipset | MediaTek MT7612U |
| USB ID | `0e8d:7612` |
| Kernel driver | `mt76x2u` (in-kernel) |
| Firmware | `mt7662.bin` + `mt7662_rom_patch.bin` (linux-firmware) |
| DKMS needed? | No (kernel ≥ 4.19: not needed) |

| Feature | 2.4 GHz | 5 GHz |
|---|---|---|
| Monitor | ✅ | ✅ |
| Injection | ✅ 73 % | ✅ 90 % |
| AP | 🟡 WPA3 ✅; WPA2: phone did not connect | ✅ (80 MHz, WPA2 + WPA3) |
| WPA3-SAE (AP side) | ✅ | ✅ (80 MHz) |

| Advanced feature | Result |
|---|---|
| WPA handshake capture | ✅ end-to-end (round 1; round 2 did not capture handshakes) — deauth of our own phone, full 4-way M1–M4, converted to hashcat `.22000` |
| VIF | ✅ STA+AP (same channel; a client joining the VIF AP not tested), ✅ STA+monitor; AP+monitor ✅ (round 1) |
| Active monitor | 🟡 can be configured, ACKs not verified (round 1) |
| IBSS (ad-hoc) | ❌ the mode can be set, but it did not join a network |
| Mesh (802.11s) | 🟡 single-node start (ch1); two-node not tested |
| Wi-Fi Direct (P2P) | Not tested (needs a second device) |

Verify on your own machine:

```bash
lsusb | grep 0e8d:7612
sudo dmesg | grep mt76x2u | tail -3
iw phy $(cat /sys/class/net/$(ls /sys/class/net | grep '^wlx' | head -1)/phy80211/name) info | sed -n '/Supported interface modes/,/Band 1/p'
iw dev
```

Full test report: [AWUS036ACM on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17](https://yupitek.com/en/blog/awus036acm-asus-gx10-ubuntu-test-report/).

**Notes**:
- Known quirk (round 1): if you connected the adapter to Wi-Fi first and then switched to monitor mode, only the last-used channel was received. Unplug and replug before switching to monitor mode.
- AP on 2.4 GHz works at 20 MHz; HT40 failed to connect in testing (round 1).
- `hcxdumptool` passive capture works when the adapter was just re-plugged; after many monitor / AP rounds in one plug-in, capture can stop — re-plug to restore it.
- USB link as tested: 480M through a USB-A to USB-C adapter; USB 3 not verified.
- 6 GHz: not applicable (2.4/5 GHz card). Kali and NetHunter: not tested on real hardware.

## Overview

The AWUS036ACM takes everything the [AWUS036ACH](/alfa-network/products/awus036ach/) is famous for — 2×2 AC1200, high power, dual-band, two external antennas — and removes the one thing that annoyed students about it on older kernels: the **DKMS driver build**. The ACM's MT7612U is a full citizen of the Linux kernel, so:

- Plug in → a `wlx…` (or `wlan0`) interface appears. Zero commands.
- No DKMS → nothing breaks when your kernel updates.
- Monitor mode + injection → work through the stock `mac80211` tooling.

That combination is why it is the answer to "I'm a student, I want one adapter for my security course, I don't want a fight with my OS" — and why this whole wiki uses it as the reference adapter in the [Ubuntu](/alfa-network/linux-setup-ubuntu/) and [Kali](/alfa-network/linux-setup-kali/) guides.

## Install & drivers

Nothing to install — see the [MT7612U driver page](/alfa-network/drivers/mt7612u/) for full details. Quick verify:

```bash
lsusb | grep -i mediatek
iw dev
```

**Expected output**:

```text
Bus 003 Device 003: ID 0e8d:7612 MediaTek Inc. MT7612U 802.11a/b/g/n/ac Wireless Adapter
phy#0
	Interface wlx00c0caxxxxxx
		ifindex 3
		addr 00:c0:ca:xx:xx:xx
		type managed
```

(The `00:c0:ca` prefix is ALFA's MAC OUI — a handy lab-identification trick. On the test machine the interface is named `wlx` + MAC, e.g. `wlx00c0caxxxxxx`.)

```mermaid
flowchart LR
    A["AWUS036ACM"] --> B["In-kernel mt76x2u (0 steps)"]
    B --> C["iw dev shows the interface"]
    C --> D["airmon-ng start / iw set type monitor"]
    D --> E["monitor + injection"]
```

## Advanced usage

### Monitor mode + injection

On the test machine, do **not** run `airmon-ng check kill` (it stops NetworkManager); use `iw` instead:

```bash
IF=$(ls /sys/class/net | grep '^wlx' | head -1)
sudo nmcli dev set $IF managed no
sudo ip link set dev $IF down
sudo iw dev $IF set type monitor
sudo ip link set dev $IF up
sudo iw dev $IF set channel 6
sudo aireplay-ng --test $IF
```

**Expected output**: `Injection is working!` (measured 73 % on 2.4 GHz, 90 % on 5 GHz in round 2).

### Antenna upgrades

Two RP-SMA ports mean you can run a [panel](/alfa-network/products/apa-m25/) for focused long links, or twin high-gain dipoles for omni coverage — and the 2×2 radio will actually use both streams.

### Wireshark capture rig

Combine with the [Raspberry Pi guide](/alfa-network/hardware/raspberry-pi/) to build a headless always-on capture station.

## Compatibility

| Platform | Support | Notes |
|---|---|---|
| ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 | ✅ Tested | In-kernel, plug & play |
| Kali Linux | ✅ In-kernel (not tested on real hardware by us) | Zero-setup expected |
| Ubuntu (other versions) | ✅ | In-kernel since mt76x2u 4.19 |
| NetHunter / Android | ✅ In-kernel (not tested on real hardware by us) | The standard NetHunter adapter |
| Windows | Not tested by us | Official driver from ALFA |
| Raspberry Pi / Jetson | Not tested by us | In-kernel driver; only ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 and x86_64, Ubuntu 24.04.5 LTS, kernel 7.0 were tested |

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Not in `lsusb` | Power / cable | Different port / powered hub — [troubleshooting](/alfa-network/troubleshooting/) |
| No interface | Driver not loaded (rare) | `sudo modprobe mt76x2u`; check `dmesg \| grep mt76` |
| Monitor sees only one channel | Adapter was connected to Wi-Fi before switching to monitor | Unplug and replug, then switch to monitor |
| Injection 0/30 | Empty channel / dead RF zone | `sudo iw $IF set channel 6`; test near an AP |
| Scan/monitor stops receiving after many mode switches | RX stall | Unplug and replug |
| WLAN dies on suspend/resume | Known laptop USB quirk | Unplug/replug after resume |

## Related resources

- [MT7612U driver page](/alfa-network/drivers/mt7612u/)
- [Kali setup guide](/alfa-network/linux-setup-kali/)
- [Ubuntu setup guide](/alfa-network/linux-setup-ubuntu/)
- [NetHunter setup guide](/alfa-network/linux-setup-nethunter/)
- [AWUS036AXM](/alfa-network/products/awus036axm/) — the Wi-Fi 6E upgrade (monitor and injection: Ubuntu 24.04 x86 (kernel 7.0): passed in our test; ARM platform (kernel 6.17): unverified; Bluetooth 5.2 tested)
- [Adapter comparison](/alfa-network/wifi-adapter-comparison/)
