---
id: alfa-product-awus036eacs
title: ALFA AWUS036EACS — Nano WiFi + Bluetooth Combo
sidebar_position: 14
description: ALFA AWUS036EACS — the tiny RTL8821CU AC600 + Bluetooth 4.2 combo adapter. In-kernel rtw88_8821cu on kernel 6.2+, tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 with 100 % injection on both bands and working Bluetooth.
tags: [alfa, adapter, rtl8821cu, bluetooth, windows]
keywords: [AWUS036EACS, RTL8821CU, rtw88_8821cu, AC600 Bluetooth adapter, nano Wi-Fi adapter]
---

# ALFA AWUS036EACS — Nano WiFi + Bluetooth Combo

> **Quick Summary**: The **AWUS036EACS** is ALFA's **nano WiFi + Bluetooth combo** — an **RTL8821CU AC600** dual-band dongle with integrated **BT 4.2**. On **kernel 6.2 or newer** the in-kernel `rtw88_8821cu` driver supports it and, in our ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 tests, it delivered monitor mode, injection at 100 % on both bands, a 2.4 GHz HT20 and 5 GHz 80 MHz AP with WPA2 and WPA3, and working Bluetooth 4.2 (round 2); end-to-end handshake capture passed in round 1. Plug-and-play on Windows is the vendor's claim; we did not test it. Use only on your own or authorized networks.

## Specifications Overview (Spec overview)

| Item | Spec |
|---|---|
| Chipset | Realtek RTL8821CU |
| Wi-Fi class | AC600 (150 + 433 Mbps) |
| Interface | USB 2.0 |
| Bands | WiFi: 2.4 + 5 GHz ｜ BT: 2.4 GHz |
| Bluetooth | BT 4.2 (tested working on Linux) |
| Antenna | Integrated 2 dBi (no external RP-SMA) |
| Security | WEP / WPA / WPA2 / WPA3-SAE per the vendor spec (WPA2 and WPA3-SAE APs tested on Linux; WEP/WPA not tested) |
| Linux driver | `rtw88_8821cu` — **in-kernel on kernel ≥ 6.2** (see [RTL8821CU driver page](/alfa-network/drivers/rtl8821cu/)) |
| Monitor mode | ✅ 2.4 + 5 GHz (tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17) |
| Packet injection | ✅ 100 % on 2.4 and 5 GHz (tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17) |

## Tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17

**Test environment**: ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel `6.17.0-1014-nvidia`. Round 2: 2026-11-23 to 2026-12-01, against an iPhone. Items marked (round 1) come from the exploratory round 1 (2026-11-16 to 2026-11-20) and were not re-run in round 2.

| Item | Result |
|---|---|
| Chipset | Realtek RTL8821CU (WiFi + Bluetooth composite) |
| USB ID | `0bda:c820` |
| Kernel driver | `rtw88_8821cu` (in-kernel) |
| Firmware | WiFi 24.11.0 (H2C version 12, from `dmesg`); Bluetooth `rtl_bt/rtl8821c_fw.bin` |
| DKMS needed? | No (kernel ≥ 6.2: not needed) |

| Feature | 2.4 GHz | 5 GHz |
|---|---|---|
| Monitor | ✅ | ✅ |
| Injection | ✅ 100 % | ✅ 100 % |
| AP | ✅ (HT20) | ✅ (80 MHz, ch149) |
| WPA3-SAE (AP side) | ✅ | ✅ (80 MHz) |

| Advanced feature | Result |
|---|---|
| WPA handshake capture | ✅ end-to-end (round 1; round 2 did not capture handshakes) — 79 deauth ACKs, converted to `.22000` |
| VIF | ✅ STA + monitor (50 packets, ping 3/3); ❌ STA + AP (`interface combinations are not supported`) |
| Active monitor | ❌ `Operation not supported (-95)` (round 1) |
| IBSS (ad-hoc) | ❌ `-95` |
| Mesh (802.11s) | ❌ not listed by `iw` |
| Wi-Fi Direct (P2P) | ❌ `-95` (round 1) |
| Bluetooth | ✅ Bluetooth 4.2 (HCI version 8; the name string `RTK_BT_4.1` is not the version). Round 1 detail: firmware loads, the controller comes up, BR/EDR and LE scans found devices; WiFi + BT coexist (BR/EDR scan worked while WiFi was connected; an LE scan in that window found 0 devices) |

Verify on your own machine:

```bash
lsusb | grep -i 0bda:c820
sudo dmesg | grep -i 8821cu
iw phy $(cat /sys/class/net/$(ls /sys/class/net | grep '^wlx' | head -1)/phy80211/name) info | sed -n '/Supported interface modes/,/Band 1/p'
iw dev
bluetoothctl list
```

Full test report: [AWUS036EACS on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17](https://yupitek.com/en/blog/awus036eacs-asus-gx10-ubuntu-test-report/).

**Notes**:
- Composite device: after re-plugging, WiFi probing can hang and no `wlx` interface appears. Try a different USB port.
- After repeated mode switches the WiFi side can stall (RX stops, `ip link set up` returns `Operation already in progress`). Unplug and replug, ideally into another port, and run the next test first thing after plugging in.
- Do not run `airmon-ng check kill`. `hcxdumptool` was not run on the EACS in round 2 (in round 1 it armed on 2.4 GHz but not on 5 GHz); on other adapters round 2 showed passive capture works when the adapter was just re-plugged.
- USB link as tested: 480M (the EACS is a USB 2.0 device).
- For 5 GHz injection run `sudo iw reg set US` first and restore your region afterwards.
- 6 GHz: not applicable. Kali and NetHunter: not tested on real hardware.

## Overview

The EACS is designed for a buyer who wants **WiFi + Bluetooth in one tiny, unobtrusive stick**: a desktop, an embedded industrial PC or a small ARM box. AC600 speeds and a 2 dBi integrated antenna make it a "good enough internet + BT keyboard/mouse" upgrade, and the short integrated antenna means it is best used close to the AP.

Earlier community advice was that the RTL8821CU had no usable Linux driver. That is outdated: the mainline `rtw88_8821cu` driver (kernel ≥ 6.2) works, and in our tests it reached 100 % injection on both bands, level with the AWUS036ACH and ahead of the other ac-class cards we tested. Only kernels older than 6.2 depend on the unstable community driver.

## Install & drivers

### Linux, kernel 6.2 or newer

Nothing to install — the in-kernel `rtw88_8821cu` binds automatically and the Bluetooth part is handled by `btusb`. See the [RTL8821CU driver page](/alfa-network/drivers/rtl8821cu/).

### Linux, older kernels (< 6.2 only)

A community driver (`brektrou/rtl8821CU`) exists and may build on older kernels, but expect instability. Prefer upgrading the kernel; the driver page has the details.

### Windows

On Windows (not tested by us) the driver is expected to install automatically:

1. Plug the adapter into a USB port.
2. Windows installs the RTL8821CU driver automatically. WiFi and Bluetooth both appear in Device Manager.

```powershell
Get-PnpDevice -PresentOnly | Where-Object { $_.Class -eq "Net" }
```

**Expected output** (not verified by us): an `802.11ac NIC` network adapter and a Bluetooth radio listed.

```mermaid
flowchart TD
    A["AWUS036EACS"] --> B{"Your OS?"}
    B -->|"Windows (not tested)"| C["Vendor driver - WiFi + BT"]
    B -->|"Linux, kernel 6.2 or newer"| D["In-kernel rtw88_8821cu - monitor, injection, BT"]
    B -->|"Linux, kernel older than 6.2"| E["Community driver (unstable) - upgrade the kernel"]
```

## Compatibility

| Platform | Support | Notes |
|---|---|---|
| ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 | ✅ Tested | In-kernel, WiFi + BT |
| Linux kernel ≥ 6.2 | ✅ | In-kernel `rtw88_8821cu` |
| Linux kernel < 6.2 | 🔧 | Community driver only, may be unstable |
| Kali Linux | ✅ (not tested on real hardware by us) | In-kernel on kernel ≥ 6.2 |
| Windows | Not tested by us | Vendor-supplied driver; WiFi + BT expected |
| NetHunter / Android | ❓ | Not tested |
| Raspberry Pi | ❓ | Not tested by us (in-kernel on kernel ≥ 6.2) |
| macOS | Not tested by us | Limited; Apple Silicon unsupported |

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `lsusb` shows `0bda:c820` but no `wlx` interface | Composite device WiFi probe stuck after re-plug | Use a different USB port; unplug/replug |
| BT devices not found (Windows; not tested by us) | Driver / service conflict | Check Device Manager; reinstall driver from ALFA support |
| Linux kernel < 6.2: no stable driver | Only a community driver exists | Upgrade to kernel ≥ 6.2 |
| Scan or capture shows 0 packets after many mode switches | WiFi RX stall on the composite device | Unplug and replug (another USB port); run the next test right after plugging in |
| Short range | Integrated 2 dBi antenna | By design; use it near the AP |

## Related resources

- [RTL8821CU driver page](/alfa-network/drivers/rtl8821cu/)
- [AWUS036ACM](/alfa-network/products/awus036acm/) — MediaTek alternative with external antennas
- [AWUS036ACS](/alfa-network/products/awus036acs/) — pocket monitor-mode alternative
- [Adapter comparison](/alfa-network/wifi-adapter-comparison/)
- [Compatibility matrix](/alfa-network/linux-compatibility-matrix/)
