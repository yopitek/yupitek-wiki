---
slug: linux-compatibility-matrix
id: alfa-linux-compatibility-matrix
title: ALFA Linux Compatibility Matrix
sidebar_position: 3
description: Which ALFA adapter works on which OS — Ubuntu, Kali Linux and NetHunter/Android — with driver, in-kernel version, DKMS requirement and real test results from ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 and x86_64, Ubuntu 24.04.5 LTS, kernel 7.0.
tags: [alfa, compatibility, kali, ubuntu, nethunter, drivers]
keywords: [ALFA compatibility, Kali Linux adapter, Ubuntu Wi-Fi adapter, NetHunter, MT7612U, RTL8812AU, rtw88, rtw89]
---

# ALFA Linux Compatibility Matrix

> **Bottom Line Up Front**: All nine ALFA adapters are supported by **in-kernel drivers**. The MediaTek models (AWUS036ACM, ACHM, AXM, AXML) have been in the kernel since 4.19 / 5.18; the Realtek models are supported by the in-kernel `rtw88` / `rtw89` drivers from **kernel 6.2 (EACS), 6.14 (ACH, ACS) and 6.17 (AX, AXER)**. We tested all nine on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 and x86_64, Ubuntu 24.04.5 LTS, kernel 7.0: plug in and use, **no DKMS**. The community DKMS drivers are only needed for the Realtek models on kernels older than the version above for that card (ACM, ACHM, AXM and AXML never need DKMS). One caveat for the MT7921 models (AXM, AXML), monitor mode and packet injection: **ARM platform (kernel 6.17): unverified; Ubuntu 24.04 x86 (kernel 7.0): passed** (see the [x86 test page](./ubuntu-x86-compatibility.md)).

> **x86 test results**: For our results on an x86 laptop with Ubuntu 24.04 (kernel 7.0), see [ALFA USB Adapters on Ubuntu 24.04 (x86) — Compatibility Test Results](./ubuntu-x86-compatibility.md).

```mermaid
flowchart TD
    A["Your ALFA adapter's chipset?"] --> B{"MediaTek or Realtek?"}
    B -->|"MediaTek: MT7612U / MT7610U / MT7921AUN"| C["Driver is in the Linux kernel (4.19 / 5.18+)"]
    C --> D["Plug in: works on Ubuntu / Kali"]
    B -->|"Realtek: RTL8812AU / RTL8811AU / RTL8821CU / RTL8832BU"| E{"uname -r: kernel new enough for your card?<br/>EACS 6.2 / ACH, ACS 6.14 / AX, AXER 6.17"}
    E -->|"Yes"| F["In-kernel rtw88 / rtw89 driver: plug in and use"]
    E -->|"No"| G["Community DKMS driver (only if your kernel is older than the card's in-kernel version)"]
    D --> J["You are good to go"]
    F --> J
    G --> J
```


![ALFA Linux compatibility matrix — three driver paths](/img/linux-compatibility-matrix/linux-compatibility-matrix-overview.svg)

*💡 Click image to view in high-resolution full-screen lightbox.*
## The matrix

Legend: ✅ works out of the box · 🔧 needs a community DKMS driver · ⚠️ partial / limited · ❌ not supported / failed · ⬜ not tested

| Adapter | Chipset | Driver (in-kernel) | In-kernel since | DKMS needed? | ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 |
|---|---|---|---|---|---|
| AWUS036ACM | MT7612U | `mt76x2u` | 4.19 | No | ✅ tested |
| AWUS036ACHM | MT7610U | `mt76x0u` | 4.19 | No | ✅ tested |
| AWUS036ACH | RTL8812AU | `rtw88_8812au` | 6.14 | Only on kernel < 6.14 | ✅ tested |
| AWUS036ACS | RTL8811AU | `rtw88_8821au` | 6.14 | Only on kernel < 6.14 | ✅ tested (round 1 only) |
| AWUS036EACS | RTL8821CU | `rtw88_8821cu` | 6.2 | Only on kernel < 6.2 | ✅ tested (WiFi + BT) |
| AWUS036AX | RTL8832BU | `rtw89_8852bu` | 6.17 | Only on kernel < 6.17 | ✅ tested |
| AWUS036AXER | RTL8832BU | `rtw89_8852bu` | 6.17 | Only on kernel < 6.17 | ✅ tested |
| AWUS036AXM | MT7921AUN | `mt7921u` | 5.18 | No | ✅ AP (2.4 / 5 / 6 GHz) / WPA3 / BT; monitor and injection: ARM (kernel 6.17) unverified; x86 (kernel 7.0) passed |
| AWUS036AXML | MT7921AUN | `mt7921u` | 5.18 | No | ✅ AP / WPA3 / 6 GHz / BT (round 1; round 2 pending); monitor and injection: ARM (kernel 6.17) unverified; x86 (kernel 7.0) passed |

### Test results on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17

Round 2: 2026-11-23 to 2026-12-01, kernel `6.17.0-1014-nvidia`, against an iPhone. The ACS (out of stock for round 2) and the AXML (round 2 pending) show round-1 results (2026-11-16 to 2026-11-20). Injection percentages are `aireplay-ng --test` response rates. AP and WPA3: the phone completed the WPA2 / WPA3 handshakes.

| Adapter | Monitor 2.4 / 5 GHz | Injection 2.4 GHz | Injection 5 GHz | AP 2.4 / 5 GHz | WPA3-SAE AP (bands) |
|---|---|---|---|---|---|
| AWUS036ACM | ✅ / ✅ | ✅ 73 % | ✅ 90 % | 🟡 WPA3 only on 2.4 GHz (WPA2: phone did not connect) / ✅ 80 MHz | ✅ (2.4 + 5 GHz) |
| AWUS036ACHM | ✅ / ✅ | ✅ 100 % | ✅ 100 % | ✅ HT20 / ✅ 80 MHz | ✅ (2.4 + 5 GHz) |
| AWUS036ACH | ✅ / ✅ | ✅ 100 % | ✅ 100 % | ✅ HT20 / ✅ 80 MHz | ✅ (2.4 + 5 GHz) |
| AWUS036ACS (round 1 only) | ✅ / ✅ | ✅ 100 % | ✅ 96 % | ✅ / ✅ (802.11a 20 MHz) | ✅ (5 GHz) |
| AWUS036EACS | ✅ / ✅ | ✅ 100 % | ✅ 100 % | ✅ HT20 / ✅ 80 MHz | ✅ (2.4 + 5 GHz) |
| AWUS036AX | ✅ / ✅ | ✅ 100 % | ✅ 100 % | ✅ / ✅ 80 MHz, Wi-Fi 6 (HE) | ✅ (2.4 + 5 GHz; WPA3 + HE on 5 GHz) |
| AWUS036AXER | ✅ / ✅ | ✅ 100 % | ✅ 100 % | ✅ / ✅ 80 MHz | ✅ (2.4 + 5 GHz) |
| AWUS036AXM | Ubuntu 24.04 x86 (kernel 7.0): passed in our test; ARM platform (kernel 6.17): unverified | Ubuntu 24.04 x86 (kernel 7.0): passed in our test; ARM platform (kernel 6.17): unverified | Ubuntu 24.04 x86 (kernel 7.0): passed in our test; ARM platform (kernel 6.17): unverified | ✅ HT20 / ✅ 80 MHz; ✅ 6 GHz HE20 | ✅ (2.4 + 5 + 6 GHz; WPA3 + HE only on 6 GHz HE20) |
| AWUS036AXML (round 1; round 2 pending) | Ubuntu 24.04 x86 (kernel 7.0): passed in our test; ARM platform (kernel 6.17): unverified | Ubuntu 24.04 x86 (kernel 7.0): passed in our test; ARM platform (kernel 6.17): unverified | Ubuntu 24.04 x86 (kernel 7.0): passed in our test; ARM platform (kernel 6.17): unverified | ✅ / ✅ 80 MHz; ✅ 6 GHz | ✅ (2.4 + 6 GHz) |

AXM / AXML monitor mode and injection: on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 the MT7921 cards received frames in monitor mode but no beacons, so `aireplay-ng --test` could not start. Both are **unverified on this host** — this is not a statement that the adapters cannot do monitor mode or injection. On Ubuntu 24.04 x86 (kernel 7.0) both passed (see the [x86 test page](./ubuntu-x86-compatibility.md)). WPA3 on the AXM: on 2.4 and 5 GHz the phone connected with HT / VHT rates; WPA3 + Wi-Fi 6 (HE) is proven only on 6 GHz HE20. End-to-end WPA handshake capture (`.22000`) passed on seven adapters in round 1 (round 2 did not capture handshakes). `hcxdumptool` passive capture works when the adapter was just re-plugged (ACM, ACHM, ACH, AX, AXER). P2P (Wi-Fi Direct) was not tested (needs a second device).

### OS support

| Adapter | Ubuntu (kernel new enough, see "In-kernel since") | Ubuntu (older kernel) | Kali Linux | NetHunter / Android |
|---|---|---|---|---|
| AWUS036ACM | ✅ tested | ✅ | ✅ in-kernel, not tested on real hardware | ✅ in-kernel, not tested on real hardware |
| AWUS036ACHM | ✅ tested | ✅ | ✅ in-kernel, not tested on real hardware | ✅ in-kernel, not tested on real hardware |
| AWUS036ACH | ✅ tested | 🔧 DKMS (kernel < 6.14) | ✅ (kernel ≥ 6.14), not tested on real hardware | ⬜ not tested |
| AWUS036ACS | ✅ tested | 🔧 DKMS (kernel < 6.14) | ✅ (kernel ≥ 6.14), not tested on real hardware | ⬜ not tested |
| AWUS036EACS | ✅ tested | 🔧 community driver (kernel < 6.2) | ✅ (kernel ≥ 6.2), not tested on real hardware | ⬜ not tested |
| AWUS036AX | ✅ tested | 🔧 DKMS (kernel < 6.17) | ✅ (kernel ≥ 6.17), not tested on real hardware | ⬜ not tested |
| AWUS036AXER | ✅ tested | 🔧 DKMS (kernel < 6.17) | ✅ (kernel ≥ 6.17), not tested on real hardware | ⬜ not tested |
| AWUS036AXM | ✅ tested (monitor / injection: ARM kernel 6.17 unverified; x86 kernel 7.0 passed) | ✅ (kernel ≥ 5.18) | ✅ in-kernel, not tested on real hardware | ⬜ not tested |
| AWUS036AXML | ✅ tested in round 1 (monitor / injection: ARM kernel 6.17 unverified; x86 kernel 7.0 passed) | ✅ (kernel ≥ 5.18) | ✅ in-kernel, not tested on real hardware | ⬜ not tested |

## What "in-kernel" means for you

When a chipset's driver lives in the Linux kernel, your OS ships it pre-installed. Plug the adapter in and `dmesg` will show it being claimed by the driver — no compilation, no DKMS, no kernel-update breakage. For the Realtek models this is true from **kernel 6.2 (EACS), 6.14 (ACH, ACS) or 6.17 (AX, AXER)** onward; on older kernels the [Kali guide](/alfa-network/linux-setup-kali/) and [Ubuntu guide](/alfa-network/linux-setup-ubuntu/) walk you through the DKMS build (which rebuilds automatically after each kernel update). If something breaks, check the [troubleshooting index](/alfa-network/troubleshooting/).

## Per-OS notes

### Ubuntu (LTS)
**Tested here**: ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, NVIDIA kernel `6.17.0-1014-nvidia`; all nine adapters worked without DKMS. On Ubuntu 24.04 the GA kernel 6.8 already includes the drivers for ACM, ACHM, AXM, AXML and EACS; the HWE kernel 6.14 adds ACH and ACS; AX and AXER need kernel 6.17 or newer. On older kernels the Realtek models need the DKMS drivers (ACH, ACS below 6.14; EACS below 6.2; AX, AXER below 6.17); the MediaTek models work on 20.04+ (the MT7921 models need kernel 5.18+, i.e. **22.04 with HWE or newer**). Full walkthrough: [Ubuntu setup guide](/alfa-network/linux-setup-ubuntu/).

### Kali Linux
**Not tested on real hardware** by us. Kali tracks recent kernels, so on a Kali kernel of 6.17 or newer (check with `uname -r`) the in-kernel drivers are expected to work for all nine adapters; on an older Kali kernel, use the DKMS routes only for the Realtek models whose in-kernel version is higher than your kernel (ACH, ACS: 6.14; EACS: 6.2; AX, AXER: 6.17). Full walkthrough: [Kali setup guide](/alfa-network/linux-setup-kali/).

### NetHunter / Android
**Not tested on real hardware** by us. NetHunter on a rooted phone with OTG is the most demanding environment: Android kernels vary wildly by phone, so only the **MediaTek in-kernel chipsets** (MT7612U, MT7610U, MT7921AUN) are the safer bet, and the Realtek drivers depend on the phone kernel version (Realtek needs ≥ 6.2 for EACS, ≥ 6.14 for ACH and ACS, ≥ 6.17 for AX and AXER, which is rare on phones). See the [NetHunter guide](/alfa-network/linux-setup-nethunter/).

## How to check your kernel

Not sure which kernel you are on? Run:

```bash
uname -r
```

**Expected output** (examples):

```text
6.17.0-1014-nvidia      # ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS — tested, all nine in-kernel
6.14.0-27-generic       # Ubuntu 24.04 HWE — adds ACH, ACS in-kernel; AX, AXER still need DKMS
6.8.0-51-generic        # Ubuntu 24.04 GA kernel — ACM / ACHM / AXM / AXML / EACS in-kernel; ACH, ACS, AX, AXER need DKMS
5.15.0-91-generic       # Ubuntu 22.04 — Realtek DKMS; mt7921u NOT present (needs 5.18+)
```

Decision rule: **kernel 6.17 or newer** → every ALFA adapter on this page has an in-kernel driver. Below that, compare your kernel with the card's version: EACS 6.2, ACH / ACS 6.14, AX / AXER 6.17 (older → DKMS); ACM / ACHM never need DKMS. **Older than 5.18** → the MT7921 models (AXM / AXML) are not supported at all; update your OS first.

Next: follow the [Ubuntu](/alfa-network/linux-setup-ubuntu/) or [Kali](/alfa-network/linux-setup-kali/) guide for your OS, or jump to a [chipset driver page](/alfa-network/drivers/mt7612u/) for the deep dive.
