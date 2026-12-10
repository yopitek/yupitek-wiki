---
id: alfa-driver-rtl8812au
title: RTL8812AU Driver Guide (AWUS036ACH)
sidebar_position: 4
description: RTL8812AU chipset deep-dive — the classic high-power AWUS036ACH. In-kernel rtw88_8812au on kernel 6.14+ (tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 and x86_64, Ubuntu 24.04.5 LTS, kernel 7.0), DKMS only for older kernels, monitor mode and injection with iw and aircrack-ng.
tags: [alfa, drivers, rtl8812au, rtw88, dkms, monitor-mode, aircrack-ng]
keywords: [RTL8812AU driver, AWUS036ACH, rtw88_8812au, rtl8812au-dkms, airmon-ng, packet injection]
---

# RTL8812AU Driver Guide (AWUS036ACH)

> **Quick Summary**: The **Realtek RTL8812AU** is the 2×2 dual-band chipset inside the **AWUS036ACH**. On **kernel 6.14 or newer** it uses the **in-kernel `rtw88_8812au` driver**, no DKMS; this was tested on x86 (kernel 7.0) and ARM64 (kernel 6.17). Only on **older kernels (< 6.14)** do you need to build the community `rtl8812au` driver with DKMS.

## Concept: the most famous Wi-Fi hacking chipset

The RTL8812AU drives the AC1200 AWUS036ACH with a high-power (500 mW) radio and two external antennas. Its fame comes from the **aircrack-ng community**: years of pentest work hardened an out-of-tree driver for **monitor mode** and **packet injection**. Those capabilities are now available in the mainline `rtw88_8812au` driver (kernel ≥ 6.14), and the old out-of-tree repositories now point to it.

### Tested on ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17

- Platform: ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel `6.17.0-1014-nvidia`, round 2: 2026-11-23 to 2026-12-01.
- USB ID `0bda:8812`, driver `rtw88_8812au` (in-kernel), firmware `rtw88/rtw8812a_fw.bin`. Connected at USB 3.0 (`5000M`).
- Results: monitor 2.4/5 GHz ✅, injection 100 % on both bands ✅, AP 2.4 GHz HT20 / 5 GHz 80 MHz ✅ with WPA2 and WPA3, STA + monitor ✅, STA + AP ❌ (`interface combinations are not supported`). IBSS returns `-95` and mesh is not listed by `iw`. Round 1 only: end-to-end handshake capture ✅ (round 2 did not capture handshakes), WPA3 needed `sae_pwe=0` for an iPhone 7 Plus, active monitor and P2P return `Operation not supported (-95)`.
- Known issue: 5 GHz RX can stall after repeated mode / regdomain changes (0 packets); only a replug recovers it. Test 5 GHz right after plugging in.

```mermaid
flowchart TD
    A["AWUS036ACH plugged in"] --> B{"Kernel version?"}
    B -->|"6.14 or newer"| C["rtw88_8812au binds (in-kernel)"]
    B -->|"older than 6.14"| D["Build community driver with DKMS"]
    C --> E["iw set type monitor"]
    D --> E
    E --> F["aireplay-ng --test: injection 30/30"]
```

### Tested on x86_64, Ubuntu 24.04.5 LTS, kernel 7.0

- Platform: x86_64, Ubuntu 24.04.5 LTS, kernel 7.0 (Ubuntu HWE), December 2026; in-kernel `rtw88_8812au`, no DKMS or vendor driver installed.
- AWUS036ACH: plug and play ✅; monitor mode ✅; packet injection 2.4 GHz ✅ / 5 GHz ✅; AP WPA2 ✅ / WPA3 ✅; STA + monitor at the same time ✅.
- Source: the compatibility table on [ALFA USB Adapters on Ubuntu 24.04 (x86) — Compatibility Test Results](/alfa-network/ubuntu-x86-compatibility/).

## Prerequisites

- [ ] Linux **kernel 6.14 or newer** (`uname -r`; e.g. Ubuntu 24.04 + HWE 6.14 / ARM64 (NVIDIA GB10), Ubuntu 24.04 LTS, kernel 6.17 — tested). Nothing else needed.
- [ ] Older kernel (< 6.14) only: build tools and internet — `sudo apt install -y build-essential dkms git`
- [ ] `sudo` access
- [ ] AWUS036ACH

## Step 1: Verify the in-kernel driver (kernel ≥ 6.14)

```bash
uname -r
lsusb | grep 0bda:8812
lsusb -t | grep rtw88_8812au
sudo dmesg | grep -iE 'rtw88_8812au|8812' | tail -5
iw dev
```

**Expected output**: the `0bda:8812` device, `Driver=rtw88_8812au`, and an interface (on the test machine named `wlx` + MAC). If so, skip the DKMS sections and go to Step 4.

## Step 2 (kernel < 6.14 only): Remove the kernel stub

Some old kernels ship a Realtek stub driver that grabs the adapter and refuses monitor mode. Unload it first:

```bash
sudo modprobe -r rtl8812au 2>/dev/null
```

(If the command errors "not found", great — no stub present.)

## Step 3 (kernel < 6.14 only): Build the community driver with DKMS

```bash
cd /opt
sudo git clone https://github.com/aircrack-ng/rtl8812au.git
cd rtl8812au
sudo make dkms_install
sudo modprobe 8812au
iw dev
```

**Expected output**: `DKMS: install completed.` and an `Interface wlan0` (or `wlan1`). If the stub loads again after reboot, blacklist it and auto-load the real module:

```bash
echo "blacklist rtl8812au" | sudo tee /etc/modprobe.d/alfa-8812au.conf
echo 8812au | sudo tee /etc/modules-load.d/alfa.conf
```

## Step 4: Monitor mode + injection

Do **not** run `airmon-ng check kill` (it stops NetworkManager and can cut your network). Use `iw` on the adapter's `wlx...` interface only:

```bash
IF=$(ls /sys/class/net | grep '^wlx' | head -1)
sudo nmcli dev set $IF managed no
sudo ip link set dev $IF down
sudo iw dev $IF set type monitor
sudo ip link set dev $IF up
sudo iw dev $IF set channel 6
sudo aireplay-ng --test $IF
```

**Expected output**:

```text
Injection is working!
30/30: 100%
```

For 5 GHz injection run `sudo iw reg set US` first and restore your region afterwards. `hcxdumptool` passive capture works when the adapter was just re-plugged; after many monitor / AP rounds in one plug-in, capture can stop — re-plug to restore it.

## Step 5: Back to managed mode

```bash
sudo ip link set dev $IF down
sudo iw dev $IF set type managed
sudo nmcli dev set $IF managed yes
sudo ip link set dev $IF up
```

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| 5 GHz capture shows 0 packets | RX stall after many mode/regdomain changes | Unplug and replug the adapter |
| Only USB 2.0 speed | Plugged into a hub / USB 2.0 port | Use a USB 3.0 port directly |
| (Kernel < 6.14 only) `make dkms_install` fails with "No rule to make target" | Repo snapshot older than your kernel | `sudo git pull && sudo make dkms_install` again |
| (Kernel < 6.14 only) Build fails: missing headers | Headers not installed | `sudo apt install linux-headers-$(uname -r)` |
| (Kernel < 6.14 only) Adapter only in managed mode | Kernel stub grabbed it first | Blacklist `rtl8812au` (Step 3) and reboot |
| Injection `0/30` | Channel with no AP | `sudo iw $IF set channel 6`; test near an AP |
| (Kernel < 6.14 only) Adapter vanishes after reboot | Module not auto-loaded | `echo 8812au \| sudo tee /etc/modules-load.d/alfa.conf` |
| (Kernel < 6.14 only) `dkms status` shows Error after upgrade | Rebuild failed | `sudo dkms autoinstall` |

## References

- [AWUS036ACH product page](/alfa-network/products/awus036ach/)
- [Kali setup guide](/alfa-network/linux-setup-kali/) — full monitor/injection workflow
- [Ubuntu setup guide](/alfa-network/linux-setup-ubuntu/)
- [Troubleshooting index](/alfa-network/troubleshooting/)
- Legacy driver repo (kernel < 6.14): [aircrack-ng/rtl8812au](https://github.com/aircrack-ng/rtl8812au)
