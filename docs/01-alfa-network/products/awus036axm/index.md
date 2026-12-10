---
id: alfa-product-awus036axm
title: ALFA AWUS036AXM — Wi-Fi 6E AXE3000 + Bluetooth 5.2
sidebar_position: 12
description: ALFA AWUS036AXM — Wi-Fi 6E MT7921AUN AXE3000 tri-band adapter with Bluetooth 5.2, USB 3.2 and in-kernel mt7921u driver. Tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17; AP on 2.4 / 5 / 6 GHz, WPA3 and Bluetooth 5.2 work. Monitor mode and injection — unverified on the ARM platform (kernel 6.17), passed on Ubuntu 24.04 x86 (kernel 7.0).
tags: [alfa, adapter, mt7921au, wifi-6, bluetooth, ax3000]
keywords: [AWUS036AXM, MT7921AUN, AX3000, Bluetooth 5.2 adapter, in-kernel WiFi 6]
---

# ALFA AWUS036AXM — Wi-Fi 6E AXE3000 + Bluetooth 5.2

> **Quick Summary**: The **AWUS036AXM** is ALFA's **Wi-Fi 6E** tri-band dongle — an **MT7921AUN AXE3000** adapter (2.4 / 5 / 6 GHz, same `mt7921u` driver as the AXML) with **Bluetooth 5.2**, USB 3.2, two antennas and an **in-kernel driver** (`mt7921u` since Linux 5.18). Tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 (round 2): AP on 2.4 GHz, 5 GHz (80 MHz) and 6 GHz (HE20), WPA3 handshakes on all three bands, Bluetooth 5.2 and STA + AP work. **WPA3 + Wi-Fi 6 (HE) is proven only on 6 GHz HE20** — on 2.4 and 5 GHz the phone connected with HT / VHT rates. **Monitor mode and packet injection are unverified on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17** (monitor receives frames but no beacons); **on Ubuntu 24.04 x86 (kernel 7.0) both passed** (injection 30/30 on 2.4 and 5 GHz; see the [x86 test results](/alfa-network/ubuntu-x86-compatibility/)). Use only on your own or authorized networks.

## Specifications Overview (Spec overview)

| Item | Spec |
|---|---|
| Chipset | MediaTek MT7921AUN (same `mt7921u` driver family as the AXML's MT7921AUN) |
| Wi-Fi class | Wi-Fi 6E, AXE3000 class — up to 600 / 1200 / 1200 Mbps (2.4 / 5 / 6 GHz), per ALFA's spec sheet |
| Interface | USB 3.2 (tested through a USB 2.0 OTG cable at 480M; USB 3 not verified) |
| Bands | 2.4 + 5 + 6 GHz (all three tested as an AP on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17; on x86_64, Ubuntu 24.04.5 LTS, kernel 7.0: AP passed, and on 6 GHz AP the AXM accepted a phone at 20 MHz, but at 80 MHz the phone could not see the network) |
| Antenna | 2 × external 5 dBi, RP-SMA |
| Bluetooth | **BT 5.2** (tested: HCI version 11) |
| MIMO | 2×2 |
| Linux driver | `mt7921u` — **in-kernel since 5.18** |
| Monitor mode | ARM (kernel 6.17): unverified (monitor receives frames but no beacons); x86 (kernel 7.0): passed (2.4 and 5 GHz beacons received) |
| Packet injection | ARM (kernel 6.17): unverified (the test could not start because monitor saw no beacons); x86 (kernel 7.0): passed (30/30 on 2.4 and 5 GHz) |

## Tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17

**Test environment**: ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel `6.17.0-1014-nvidia`. Round 2: 2026-11-23 to 2026-12-01, against an iPhone. Items marked (round 1) come from the exploratory round 1 (2026-11-16 to 2026-11-20) and were not re-run in round 2.

| Item | Result |
|---|---|
| Chipset | MediaTek MT7921AUN |
| USB ID | `0e8d:7961` |
| Kernel driver | `mt7921u` (in-kernel) |
| Firmware | `WIFI_RAM_CODE_MT7961` (linux-firmware) |
| DKMS needed? | No (kernel ≥ 5.18: not needed) |

| Feature | 2.4 GHz | 5 GHz | 6 GHz |
|---|---|---|---|
| Monitor | Ubuntu 24.04 x86 (kernel 7.0): passed in our test; ARM platform (kernel 6.17): unverified | Ubuntu 24.04 x86 (kernel 7.0): passed in our test; ARM platform (kernel 6.17): unverified | — |
| Injection | Ubuntu 24.04 x86 (kernel 7.0): passed in our test; ARM platform (kernel 6.17): unverified | Ubuntu 24.04 x86 (kernel 7.0): passed in our test; ARM platform (kernel 6.17): unverified | — |
| AP | ✅ (HT20) | ✅ (80 MHz) | ✅ HE20 (iPhone 15 Pro, HE-MCS 11, 2 streams); HE80: the AP starts, a phone client was not verified (ARM platform, kernel 6.17); Ubuntu 24.04 x86 (kernel 7.0): the AXM accepted a phone at 20 MHz, but at 80 MHz the phone could not see the network |
| WPA3-SAE (AP side) | ✅ (client at HT rates) | ✅ (client at VHT rates) | ✅ HE20 — **the only band where WPA3 + Wi-Fi 6 (HE) is proven** |

| Advanced feature | Result |
|---|---|
| Wi-Fi 6 (HE) AP with WPA2 | ✅ the client connected with HE |
| WPA3 client side | Not tested |
| `sae_pwe=0` for the iPhone 7 Plus | Needed in round 1 (round 1) |
| Bluetooth | ✅ Bluetooth 5.2 (HCI version 11); WiFi + Bluetooth coexist |
| WPA handshake capture | Not verified (round 2 did not capture handshakes; round 1 could not run injection; injection: Ubuntu 24.04 x86 (kernel 7.0): passed in our test; ARM platform (kernel 6.17): unverified) |
| VIF | ✅ STA + AP; 🟡 STA + monitor can be created; monitor: Ubuntu 24.04 x86 (kernel 7.0): passed in our test; ARM platform (kernel 6.17): unverified |
| Active monitor | 🟡 accepted by `iw`, ACK not verified (round 1) |
| IBSS (ad-hoc) | ❌ not listed by `iw` |
| Mesh (802.11s) | ❌ not listed by `iw` |
| Wi-Fi Direct (P2P) | Not tested (needs a second device) |

Verify on your own machine:

```bash
lsusb | grep 0e8d:7961
sudo dmesg | grep mt7921u | tail -3
iw phy $(cat /sys/class/net/$(ls /sys/class/net | grep '^wlx' | head -1)/phy80211/name) info | sed -n '/Supported interface modes/,/Band 1/p'
iw dev
```

Full test report: [AWUS036AXM on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17](https://yupitek.com/en/blog/awus036axm-asus-gx10-ubuntu-test-report/).

**Notes**:
- Monitor mode and injection: on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 the card received frames in monitor mode but no beacons, so `aireplay-ng --test` could not start. This is an observation on this host, **not** a statement that the adapter cannot do monitor mode or injection; both are unverified here. `hcxdumptool` saw the same (0 beacons). On Ubuntu 24.04 x86 (kernel 7.0) monitor mode and injection passed (30/30 on 2.4 and 5 GHz).
- WPA3: handshakes completed on 2.4, 5 and 6 GHz. On 2.4 and 5 GHz the phone connected with HT / VHT rates even with HE enabled on the AP, so do not read this as "WPA3 HE on all bands".
- 6 GHz: HE20 with WPA3 verified (iPhone 15 Pro, HE-MCS 11, 2 streams). At 80 MHz on 6 GHz the AP starts but a phone client was not verified (ARM platform, kernel 6.17). Ubuntu 24.04 x86 (kernel 7.0): the AXM accepted a phone at 20 MHz, but at 80 MHz the phone could not see the network. 160 MHz is not claimed.
- USB link as tested: 480M through a USB-A female to USB-C male OTG cable; the card has a USB 3 connector, USB 3 not verified. Throughput numbers and transmit power are not claimed.
- Kali and NetHunter: not tested on real hardware.
- On ARM hosts, if you need injection or handshake capture today, choose a card with verified injection (see the [comparison](/alfa-network/wifi-adapter-comparison/)).

## Overview

The AXM is the modern successor to the beloved [AWUS036ACM](/alfa-network/products/awus036acm/) in terms of speed and features — MediaTek radio, in-kernel driver, no DKMS pain — but with a whole generation of upgrades: **AX3000** speeds (up to 1200 Mbps on 5 GHz, per ALFA's spec sheet), **Bluetooth 5.2** riding on the same USB device, and a newer radio.

For everyday Linux use the appeal is the same as the ACM: **it just works** as a client or AP adapter. Driver in the kernel (5.18+), AP on all three bands, WPA3 and Bluetooth 5.2 tested, and WiFi and Bluetooth share one USB port. For security coursework that needs injection, note that monitor mode and injection are unverified on the ARM platform (kernel 6.17) — on ARM hosts, use a card with verified injection, such as the ACM or a Realtek card. On Ubuntu 24.04 x86 (kernel 7.0) the AXM passed monitor mode and injection.

## Install & drivers

In-kernel since 5.18 — nothing to compile. See the [MT7921AUN driver page](/alfa-network/drivers/mt7921aun/). Verify:

```bash
lsusb | grep -i mediatek
iw dev
bluetoothctl list
```

**Expected output**: the MT7921U line in `lsusb` and an interface in `iw dev`. A Bluetooth controller appears in `bluetoothctl list` (BT may need `sudo modprobe btusb`); round 2 saw Bluetooth 5.2 (HCI version 11).

```mermaid
flowchart LR
    A["AWUS036AXM"] --> B["In-kernel mt7921u (kernel >= 5.18)"]
    B --> C["Wi-Fi 6E interface"]
    B --> D["Bluetooth 5.2"]
```

## Advanced usage

### Max-speed connect + BT pairing (not tested by us)

```bash
nmcli device wifi connect "MySSID" password "my-passphrase"
bluetoothctl
power on
scan on
pair <MAC>
```

**Expected output**: Wi-Fi activated; `Pairing successful` for your BT device. The client connection and Bluetooth pairing were not tested on the AXM (round 2 tested the Bluetooth controller and WiFi + BT coexistence).

### Monitor mode (unverified on ARM kernel 6.17, passed on x86 kernel 7.0)

```bash
IF=$(ls /sys/class/net | grep '^wlx' | head -1)
sudo nmcli dev set $IF managed no
sudo ip link set dev $IF down
sudo iw dev $IF set type monitor
sudo ip link set dev $IF up
sudo iw dev $IF set channel 36
sudo timeout 8 tcpdump -l -i $IF -nn -e -c 200
```

**Expected output**: on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 frames were received but no beacons, so monitor mode and injection are unverified on this host. On Ubuntu 24.04 x86 (kernel 7.0) beacons were received on 2.4 and 5 GHz and injection passed (30/30).

## Compatibility

| Platform | Support | Notes |
|---|---|---|
| ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 | ✅ Tested for AP (2.4 / 5 / 6 GHz) / WPA3 / Bluetooth | Monitor and injection: Ubuntu 24.04 x86 (kernel 7.0): passed in our test; ARM platform (kernel 6.17): unverified |
| Ubuntu 24.04 x86 (kernel 7.0) | ✅ Tested for monitor mode / injection | Monitor and injection passed (30/30 on 2.4 and 5 GHz); see the [x86 test results](/alfa-network/ubuntu-x86-compatibility/) |
| Ubuntu / Kali (other versions) | ✅ In-kernel (kernel 5.18+) | Not tested by us |
| NetHunter / Android | Not tested | Needs a 5.18+ kernel on the phone |
| Windows | Not tested by us | Official driver from ALFA |
| Raspberry Pi / Jetson (JetPack 6) | Not tested by us | In-kernel driver; tested only on Ubuntu 24.04 (ARM test platform and x86 laptop) |

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Not detected on Ubuntu 20.04 | Kernel < 5.18 | Upgrade OS / kernel |
| No interface but device seen | Firmware missing | `sudo apt install linux-firmware`; re-plug |
| Bluetooth absent | `btusb` not loaded | `sudo modprobe btusb` |
| AP SSID not visible on the phone | `iw` reported 3 dBm TX power after monitor mode (round 1) | Unplug and replug the adapter, or move the phone closer |
| Injection / deauth finds 0 APs | Monitor receives frames but no beacons on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 (unverified); passed on Ubuntu 24.04 x86 (kernel 7.0) | On ARM hosts, use a card with verified injection (ACM, ACHM, ACH, ACS, EACS, AX, AXER) |

## Related resources

- [MT7921AUN driver page](/alfa-network/drivers/mt7921aun/)
- [AWUS036AXML](/alfa-network/products/awus036axml/) — the same chip with a USB-C connector (round 2 pending)
- [AWUS036AX](/alfa-network/products/awus036ax/) — cheaper AX1800 alternative with working injection
- [Ubuntu setup guide](/alfa-network/linux-setup-ubuntu/) / [Kali setup guide](/alfa-network/linux-setup-kali/)
- [Adapter comparison](/alfa-network/wifi-adapter-comparison/)
