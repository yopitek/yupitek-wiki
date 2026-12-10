---
slug: ubuntu-x86-compatibility
id: alfa-ubuntu-x86-compatibility
title: ALFA USB Adapters on Ubuntu 24.04 (x86) — Compatibility Test Results
sidebar_position: 3.5
description: Test results for 9 ALFA USB Wi-Fi adapters on an x86 laptop with Ubuntu 24.04.5 and kernel 7.0 — driver, plug and play, monitor mode, packet injection, AP (WPA2 / WPA3), STA + monitor — plus fixes for two common issues.
tags: [alfa, ubuntu, compatibility, x86, drivers]
keywords: [ALFA Ubuntu 24.04, ALFA x86, kernel 7.0, mt76x2u, mt7921u, rtw88, rtw89, monitor mode, packet injection]
---

# ALFA USB Adapters on Ubuntu 24.04 (x86) — Compatibility Test Results

> **Bottom Line Up Front**: On an **x86 laptop (Intel Core i5) + Ubuntu 24.04.5 + kernel 7.0**, all nine ALFA USB Wi-Fi adapters are supported by **in-kernel drivers**: plug in and use, no DKMS or vendor driver needed. Monitor mode, packet injection (2.4 GHz and 5 GHz) and AP mode (WPA2 and WPA3) all passed on all nine. Two things to watch out for are covered in "Common issues and fixes" at the end.

> **Legal notice**: Use monitor mode and packet injection only for authorized testing or on networks you own.

## Test environment

| Item | Details |
|---|---|
| Host | x86 laptop (Intel Core i5) |
| OS | Ubuntu 24.04.5 LTS |
| Kernel | 7.0 (Ubuntu HWE) |
| Drivers | All in-kernel; no DKMS or vendor driver installed |
| Connection | USB-A adapters plugged directly into the laptop's USB-A port; USB-C adapters via ALFA's USB-C to USB-A cable; AWUS036ACHM via a USB-A to mini-USB cable |
| Test period | December 2026 |

## Compatibility table

Legend: ✅ passed in our test, ❌ not supported, — not declared by the driver.

| Model | Driver (in-kernel) | Plug and play | Monitor mode | Injection (2.4G / 5G) | AP (WPA2 / WPA3) | STA + monitor at the same time |
|---|---|---|---|---|---|---|
| [AWUS036ACM](https://yupitek.com/en/products/alfa/awus036acm/) | `mt76x2u` | ✅ | ✅ | ✅ / ✅ | ✅ / ✅ | ✅ |
| [AWUS036ACH](https://yupitek.com/en/products/alfa/awus036ach/) | `rtw88_8812au` | ✅ | ✅ | ✅ / ✅ | ✅ / ✅ | ✅ |
| [AWUS036AXM](https://yupitek.com/en/products/alfa/awus036axm/) | `mt7921u` | ✅ | ✅ (note 1) | ✅ / ✅ (note 1) | ✅ / ✅ | ✅ (note 4) |
| [AWUS036AXML](https://yupitek.com/en/products/alfa/awus036axml/) | `mt7921u` | ✅ | ✅ (note 1) | ✅ / ✅ (note 1) | ✅ / ✅ | ✅ (note 2) |
| [AWUS036AX](https://yupitek.com/en/products/alfa/awus036ax/) | `rtw89_8852bu` | ✅ | ✅ | ✅ / ✅ | ✅ / ✅ | ✅ |
| [AWUS036AXER](https://yupitek.com/en/products/alfa/awus036axer/) | `rtw89_8852bu` | ✅ | ✅ | ✅ / ✅ | ✅ / ✅ | ✅ |
| [AWUS036EACS](https://yupitek.com/en/products/alfa/awus036eacs/) | `rtw88_8821cu` | ✅ | ✅ | ✅ / ✅ | ✅ / ✅ | ✅ |
| [AWUS036ACHM](https://yupitek.com/en/products/alfa/awus036achm/) | `mt76x0u` | ✅ | ✅ | ✅ / ✅ | ✅ / ✅ | ✅ |
| [AWUS036ACS](https://yupitek.com/en/products/alfa/awus036acs/) | `rtw88_8821au` | ✅ | ✅ | ✅ / ✅ | ✅ / ✅ | ✅ |

- **Note 1**: Monitor mode and packet injection on the AWUS036AXM / AXML: **Ubuntu 24.04 x86 (kernel 7.0): passed in our test; ARM platform (kernel 6.17): unverified**.
- **Note 2**: AWUS036AXML STA + monitor: monitor capture works; in one run the ping over the STA connection got no reply, and a re-test worked.
- **Note 4**: AWUS036AXM STA + monitor: on the first run, ping over the STA connection got 0 replies out of 3; after re-plugging the adapter, a re-test got 3 replies out of 3; cause not determined.
- We also tested a 6 GHz AP on the AWUS036AXM / AXML: the AXML accepted a phone at 6 GHz with both 20 MHz and 80 MHz; the AXM accepted a phone at 20 MHz, but at 80 MHz the phone could not see the network.
- "STA + AP at the same time" is supported by only some of the drivers and is not listed here.

## 5 GHz throughput (single test run, for reference only)

Median of three iperf3 runs, download / upload, 5 GHz at 80 MHz channel width (Mbit/s). **Conditions: short distance, single test run.** The numbers depend heavily on the number of spatial streams (1×1 or 2×2) and the USB speed (USB 2.0 or 3.0); they are not the rated maximum of each model.

| Model | Spatial streams | USB in our test | Download / upload (Mbit/s) |
|---|---|---|---|
| AWUS036AXM | 2×2 | USB 3.0 | 748 / 603 |
| AWUS036AXML | 2×2 | USB 3.0 | 720 / 603 |
| AWUS036ACH | 2×2 | USB 3.0 | 426 / 420 |
| AWUS036ACM | 2×2 | USB 3.0 | 354 / 360 |
| AWUS036AXER | 2×2 | USB 2.0 (note 3) | 292 / 265 |
| AWUS036AX | 2×2 | USB 2.0 (note 3) | 289 / 259 |
| AWUS036EACS | 1×1 | USB 2.0 | 233 / 223 |
| AWUS036ACHM | 1×1 | USB 2.0 | 233 / 148 |
| AWUS036ACS | 1×1 | USB 2.0 | 204 / 176 |

- **Note 3**: With the in-kernel `rtw89` driver, the AWUS036AX / AXER run at USB 2.0 on Linux. Whether they can switch to USB 3, and the speed with the vendor driver, are unverified.

## Common issues and fixes

### 1. After connecting to Wi-Fi, monitor mode may get stuck on one channel

**Symptom**: The adapter was used as a normal Wi-Fi client (STA mode) first. Even after disconnecting, you switch it to monitor mode and set a channel; the command reports success, but you only receive packets from the channel it was connected on.

**Fix**: Reload the driver (or unplug and re-plug the adapter). Unload only the adapter's own driver module and leave the other modules alone:

```bash
# Example for the AWUS036ACM (mt76x2u); use the driver name from the table for other models
sudo rmmod mt76x2u
sudo modprobe mt76x2u
# Check that the adapter's interface is back
iw dev
```

When the driver is reloaded, the kernel re-initializes the USB device, which is close to unplugging and re-plugging it. In our tests this recovered `mt76x2u`, `mt7921u`, `mt76x0u`, `rtw88_8821cu`, `rtw88_8821au` and `rtw89_8852bu`; `rtw88_8812au` (AWUS036ACH) has not been verified yet, so unplug and re-plug that one.

### 2. Before starting an AP, stop NetworkManager from managing the adapter

**Symptom**: You start an AP with hostapd and it reports that the AP is up, but your phone cannot see the network.

**Cause**: Before the AP started, NetworkManager may have already connected the adapter to a Wi-Fi network automatically.

**Fix**: Before starting the AP, tell NetworkManager to stop managing this adapter; otherwise the AP may not broadcast properly.

```bash
# Replace wlxXXXXXXXXXXXX with your adapter's interface name (see iw dev)
sudo nmcli device set wlxXXXXXXXXXXXX managed no
# Check that it is not connected to any network; it should say "Not connected."
iw dev wlxXXXXXXXXXXXX link
```

If the adapter has already been connected automatically, unplug and re-plug it first, then run the commands above before starting the AP. To return to normal use afterwards, run `sudo nmcli device set wlxXXXXXXXXXXXX managed yes`.

## Further reading

- [ALFA Linux Compatibility Matrix](./linux-compatibility-matrix.md)
- [ALFA Wi-Fi Adapter Comparison](./wifi-adapter-comparison.md)

---

These test results apply only to the environment described above; for specifications, see each model's product page:
[AWUS036ACM](https://yupitek.com/en/products/alfa/awus036acm/),
[AWUS036ACH](https://yupitek.com/en/products/alfa/awus036ach/),
[AWUS036AXM](https://yupitek.com/en/products/alfa/awus036axm/),
[AWUS036AXML](https://yupitek.com/en/products/alfa/awus036axml/),
[AWUS036AX](https://yupitek.com/en/products/alfa/awus036ax/),
[AWUS036AXER](https://yupitek.com/en/products/alfa/awus036axer/),
[AWUS036EACS](https://yupitek.com/en/products/alfa/awus036eacs/),
[AWUS036ACHM](https://yupitek.com/en/products/alfa/awus036achm/),
[AWUS036ACS](https://yupitek.com/en/products/alfa/awus036acs/).
