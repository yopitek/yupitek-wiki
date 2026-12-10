---
id: alfa-driver-mt7921aun
title: MT7921AUN Driver Guide (AWUS036AXM / AWUS036AXML)
sidebar_position: 3
description: MT7921AUN chipset deep-dive — the in-kernel mt7921u driver behind the AWUS036AXM and AWUS036AXML (Wi-Fi 6E). Tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 - AP on 2.4 / 5 / 6 GHz, WPA3 and Bluetooth work. Monitor mode and injection — unverified on the ARM platform (kernel 6.17), passed on Ubuntu 24.04 x86 (kernel 7.0).
tags: [alfa, drivers, mt7921aun, wifi-6e, bluetooth, kernel]
keywords: [MT7921AU driver, MT7921AUN driver, mt7921u, AWUS036AXML, Wi-Fi 6E Linux, AWUS036AXM]
---

# MT7921AUN Driver Guide (AWUS036AXM / AWUS036AXML)

> **Quick Summary**: The **MediaTek MT7921AUN** — the chip in both the AWUS036AXM and the AWUS036AXML — uses one in-kernel driver, `mt7921u`, **mainline since kernel 5.18** — no DKMS. Tested on an ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17: AP on 2.4 / 5 / 6 GHz, WPA3-SAE and Bluetooth 5.2 work on the AXM (round 2), and the AXML's 6 GHz AP and Bluetooth were verified in round 1. **Monitor mode and packet injection are unverified on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17** (monitor received frames but no beacons). **On Ubuntu 24.04 x86 (kernel 7.0) both passed** for the AXM and the AXML (injection 30/30 on 2.4 and 5 GHz; see the [x86 test results](/alfa-network/ubuntu-x86-compatibility/)).

## Tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17

- Platform: ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel `6.17.0-1014-nvidia`. AXM: round 2 (2026-11-23 to 2026-12-01). AXML: round 1 results (2026-11-16 to 2026-11-20); round 2 pending. USB ID `0e8d:7961`, driver `mt7921u` (in-kernel).
- AXM (round 2): AP on 2.4 GHz (HT20), 5 GHz (80 MHz) and 6 GHz (HE20, iPhone 15 Pro at HE-MCS 11, 2 streams); WPA3 handshakes on all three bands, with **WPA3 + Wi-Fi 6 (HE) proven only on 6 GHz HE20** (on 2.4 and 5 GHz the phone connected with HT / VHT rates); Bluetooth 5.2 (HCI version 11) and WiFi + BT coexistence; STA + AP. On 6 GHz at 80 MHz the AP starts but a phone client was not verified (ARM platform, kernel 6.17); Ubuntu 24.04 x86 (kernel 7.0): the AXM accepted a phone at 20 MHz, but at 80 MHz the phone could not see the network; 160 MHz is not claimed.
- AXML (round 1): AP 2.4 GHz and 5 GHz (80 MHz), WPA3-SAE, VIF; **6 GHz AP verified** (WPA3-SAE AP on ch37 / 6135 MHz, iPhone 15 Pro joined at 802.11ax); **Bluetooth verified** (controller up, 31 BLE + 1 classic device scanned, WiFi + BT coexist).
- IBSS and mesh are not listed by `iw`; active monitor 🟡 (round 1); P2P not tested.

### Monitor mode and injection: unverified on ARM (kernel 6.17), passed on x86 (kernel 7.0)

On this host the MT7921 cards received frames in monitor mode but **no beacons**, so `aireplay-ng --test` could not start and `hcxdumptool` saw 0 beacons. Monitor mode, injection, deauth and WPA handshake capture are therefore **unverified on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17** for both the AXM and the AXML. This is an observation on this host with this kernel and firmware, not a statement that the adapters cannot do monitor mode or injection. On Ubuntu 24.04 x86 (kernel 7.0) both cards passed monitor mode (2.4 and 5 GHz beacons received) and injection (`aireplay-ng --test` 30/30 on 2.4 and 5 GHz).

- `iw` reported 3 dBm TX power after monitor mode (round 1). If the AP beacon becomes too weak for phones to see the SSID, replug the adapter. Transmit power is not claimed.
- On ARM hosts, if you need injection / handshake work today, use a card with verified injection — the ACM, ACHM, ACH, ACS, EACS, AX or AXER (see the [adapter comparison](/alfa-network/wifi-adapter-comparison/)).

## Tested on x86_64, Ubuntu 24.04.5 LTS, kernel 7.0

- Platform: x86_64, Ubuntu 24.04.5 LTS, kernel 7.0 (Ubuntu HWE), December 2026; in-kernel `mt7921u`, no DKMS or vendor driver installed.
- AWUS036AXM: plug and play ✅; monitor mode and packet injection: Ubuntu 24.04 x86 (kernel 7.0): passed in our test; ARM platform (kernel 6.17): unverified; AP WPA2 ✅ / WPA3 ✅; STA + monitor at the same time ✅; 6 GHz AP: a phone connected at 20 MHz, but at 80 MHz the phone could not see the network.
- AWUS036AXML: plug and play ✅; monitor mode and packet injection: Ubuntu 24.04 x86 (kernel 7.0): passed in our test; ARM platform (kernel 6.17): unverified; AP WPA2 ✅ / WPA3 ✅; STA + monitor at the same time ✅ (monitor capture works; in one run the ping over the STA connection got no reply, and a re-test worked); 6 GHz AP: a phone connected at both 20 MHz and 80 MHz.
- Source: the compatibility table on [ALFA USB Adapters on Ubuntu 24.04 (x86) — Compatibility Test Results](/alfa-network/ubuntu-x86-compatibility/).

## Concept: what you get with MT7921AUN

This is MediaTek's newest radio in the ALFA line, a **2×2:2 802.11ax** design that also includes **Bluetooth 5.2** on the same dongle (verified on both the AXM and the AXML). Three things matter for Linux users:

1. **In-kernel driver** (`drivers/net/wireless/mediatek/mt76/mt7921/`) since **Linux 5.18** — no DKMS, no compilation.
2. **Wi-Fi 6E**: both the AXM and the AXML open the **6 GHz band** (channels 1–233 above 5 GHz), which is currently the least congested spectrum available.
3. **Firmware blobs** are required — the driver loads `mt7921` firmware from `linux-firmware`, so keep that package updated.

The main caveat: because the driver needs a **5.18+ kernel**, older OS releases won't see the adapter. Ubuntu 22.04+ and recent Kali are fine; Ubuntu 20.04 is not.

```mermaid
flowchart LR
    A["AXM / AXML plugged in"] --> B{"Kernel >= 5.18?"}
    B -->|"No"| C["Adapter invisible — upgrade OS first"]
    B -->|"Yes"| D["mt7921u binds, firmware loads"]
    D --> E["wlan0 + (on AXML) 6 GHz channels"]
    E --> F["Monitor mode via airmon-ng"]
    E --> G["Bluetooth on the same dongle (AXML verified)"]
```

## Prerequisites

- [ ] Linux with kernel **5.18 or newer** (`uname -r`)
- [ ] `linux-firmware` package installed and reasonably recent
- [ ] `sudo` access
- [ ] AWUS036AXM or AWUS036AXML

## Step 1: Kernel check

```bash
uname -r
```

**Expected output** (examples):

```text
6.8.0-51-generic        # Ubuntu 24.04 GA — OK (example)
6.17.0-1014-nvidia      # our ARM64 (NVIDIA GB10) test platform — OK (measured)
5.15.0-91-generic       # Ubuntu 22.04 base — TOO OLD for mt7921u (example)
```

On 5.15 or older: `sudo apt update && sudo apt upgrade` (or install the HWE kernel on Ubuntu 22.04). The driver will not exist on old kernels — this is a hard requirement, not a config detail.

## Step 2: Verify the driver and firmware

Plug in the adapter:

```bash
lsusb | grep 0e8d:7961
sudo dmesg | grep mt7921u | tail -3
```

**Expected output** (measured on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 with an AWUS036AXML; the AXM shows the same lines, only the bus/device numbers and the `wlx` MAC differ):

```text
Bus 004 Device 002: ID 0e8d:7961 MediaTek Inc. Wireless_Device
mt7921u 4-1:1.3: HW/SW Version: 0x8a108a10, Build Time: 20240219110958a
mt7921u 4-1:1.3: WM Firmware Version: ____010000, Build Time: 20240219111038
mt7921u 4-1:1.3 wlx00c0caxxxxxx: renamed from wlan0
```

The driver loads `mediatek/WIFI_MT7961_patch_mcu_1_2_hdr.bin` and `mediatek/WIFI_RAM_CODE_MT7961_1.bin` from `linux-firmware`. No `dmesg` line but `lsusb` shows the device? Update firmware:

```bash
sudo apt install linux-firmware
```

then re-plug the adapter.

## Step 3: Confirm interface and bands

```bash
iw dev
iwlist wlan0 freq | grep -E "^          Channel" | sort -u | tail -5
```

**Expected output**: an interface line, and for the AXML the frequency list should include **6 GHz channels** (`Channel 1 ... Channel 233` under "6 GHz band"). If you only see 2.4/5 GHz entries on the AXML, your regulatory domain may be hiding 6 GHz — `sudo iw reg set TW` (use your country code) and bring the interface down/up.

## Step 4: Connect

```bash
nmcli device wifi connect "MySSID" password "my-passphrase"
```

**Expected output**: `Device '<interface>' successfully activated with 'MySSID'.`

## Step 5: Monitor mode

Receive-only on the tested stock 6.17 kernel:

```bash
IF=$(ls /sys/class/net | grep '^wlx' | head -1)
sudo nmcli dev set $IF managed no
sudo ip link set dev $IF down
sudo iw dev $IF set type monitor
sudo ip link set dev $IF up
sudo iw dev $IF set channel 36
sudo timeout 8 tcpdump -l -i $IF -nn -e -c 200
```

**Expected output**: on Ubuntu 24.04 x86 (kernel 7.0) beacons are received on 2.4 and 5 GHz and injection (`aireplay-ng --test`) passed (30/30 on both bands). On the ARM platform (kernel 6.17) monitor mode received frames but no beacons, so injection is unverified there — see the section above. Do not run `airmon-ng check kill` on a desktop (it stops NetworkManager).

> **You might be wondering** — *"Does monitor mode work on 6 GHz?"* 6 GHz AP operation was verified on the AXM (round 2) and the AXML (round 1); 6 GHz client mode was not tested. Monitor capture on 6 GHz was **not tested**; if you try it and see nothing, test on 5 GHz first to isolate the driver from the environment.

## Step 6: Bluetooth

Bluetooth 5.2 was verified on both cards on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17: the AXML in round 1 (controller up, 31 BLE + 1 classic device scanned, Wi-Fi and BT coexist) and the AXM in round 2 (HCI version 11, Wi-Fi and BT coexist). The commands below apply to both. Pair with:

```bash
bluetoothctl
power on
scan on
pair <MAC>
```

**Expected output**: `Pairing successful` for your device (pairing itself was not part of our test — we verified the controller and scanning). If `bluetoothctl` sees nothing, load the Bluetooth stack module: `sudo modprobe btusb` and retry.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| `lsusb` shows nothing | Power (AXML draws more) / cable | Powered hub; USB-C cable with data lines |
| `lsusb` ok, no `wlan0` | Kernel < 5.18, or firmware missing | Upgrade kernel; `sudo apt install linux-firmware`; reboot |
| `dmesg` shows firmware load failure | Stale firmware blob | Update `linux-firmware`, unplug/replug |
| 6 GHz channels missing (AXML) | Regulatory domain unset | `sudo iw reg set <CC>`; bounce the interface |
| BT devices not found | `btusb` not loaded | `sudo modprobe btusb` |
| Monitor mode receives frames but no beacons | Seen on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 (monitor unverified there; passed on Ubuntu 24.04 x86, kernel 7.0); 6 GHz monitor not tested | Verify an AP is in range; try another host or kernel |
| Injection / deauth finds 0 APs | Monitor saw no beacons on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 (unverified); passed on Ubuntu 24.04 x86 (kernel 7.0) | On ARM hosts, use a card with verified injection |
| No `wlx` interface after re-plug (AXML) | Composite WiFi + BT probe stuck | Use a different USB port |

## References

- [AWUS036AXM product page](/alfa-network/products/awus036axm/) and [AWUS036AXML product page](/alfa-network/products/awus036axml/)
- [Ubuntu setup guide](/alfa-network/linux-setup-ubuntu/) and [Kali setup guide](/alfa-network/linux-setup-kali/)
- [Compatibility matrix](/alfa-network/linux-compatibility-matrix/)
- Mainline driver source: `drivers/net/wireless/mediatek/mt76/mt7921/` in the Linux kernel tree
- [linux-firmware](https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/) — firmware blobs for MT7921
