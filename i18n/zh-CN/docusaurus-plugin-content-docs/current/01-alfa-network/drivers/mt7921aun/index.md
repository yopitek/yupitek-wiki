---
id: alfa-driver-mt7921aun
title: MT7921AUN 驱动指南（AWUS036AXM / AWUS036AXML）
sidebar_position: 3
description: MT7921AUN 芯片组深度解析——AWUS036AXM 与 AWUS036AXML（Wi-Fi 6E）背后的内核内置 mt7921u 驱动，含内核要求、6 GHz、蓝牙，以及监听模式与数据包注入的实测说明（ARM 平台 kernel 6.17 未验证；Ubuntu 24.04 x86 kernel 7.0 实测通过）。
tags: [alfa, 驱动程序, mt7921aun, wifi-6e, 蓝牙, 内核]
keywords: [MT7921AUN 驱动, mt7921u, AWUS036AXML, Linux Wi-Fi 6E, AWUS036AXM]
---

# MT7921AUN 驱动指南（AWUS036AXM / AWUS036AXML）

> **一句话定位（One-liner）**：**MediaTek MT7921AUN** 驱动 **AWUS036AXM** 与 **AWUS036AXML**（两者都是 Wi-Fi 6E 三频 AXE3000）；两者同为 `mt7921u` 驱动。它的 `mt7921u` 驱动**自内核 5.18 起进入主线**——是备受喜爱的 MT7612U 的现代继任者，也是本产品线在 Linux 上通往 6 GHz 的路径（AXM 于第二轮、AXML 于第一轮实测 6 GHz AP 可运作）。**注意：监听模式与数据包注入：ARM 平台（kernel 6.17）：未验证；Ubuntu 24.04 x86（kernel 7.0）：实测通过**——详见下方说明。

## 实测摘要：监听与注入（ARM 平台 kernel 6.17 未验证；x86 kernel 7.0 实测通过）

**实测平台**：ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17.0-1014-nvidia；USB ID `0e8d:7961`。AXM：第二轮（2026-11-23 至 2026-12-01）。AXML：第一轮结果（2026-11-16 至 2026-11-20）；第二轮待测。

| 项目 | AXM / AXML 实测 |
|---|---|
| Monitor 2.4 GHz / 5 GHz | 在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上未验证（monitor 收得到帧，但收不到 beacon）；Ubuntu 24.04 x86（kernel 7.0）：实测通过 |
| 注入 2.4 GHz / 5 GHz | 在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上未验证（monitor 收不到 beacon，测试无法开始）；Ubuntu 24.04 x86（kernel 7.0）：实测通过（30/30） |
| AP 2.4 GHz / 5 GHz | ✅ / ✅（80 MHz）；AXM 2.4 GHz 为 HT20 |
| WPA3-SAE（AP 端） | AXM ✅（2.4 + 5 + 6 GHz；**只有 6 GHz HE20 证实 WPA3 + Wi-Fi 6（HE）**，2.4 与 5 GHz 手机为 HT／VHT 速率）；AXML ✅（2.4 + 6 GHz，第一轮） |
| VIF | AXM ✅ STA + AP；AXML ✅（第一轮） |
| WPA handshake 抓取 | 未验证（注入：Ubuntu 24.04 x86（kernel 7.0）：实测通过；ARM 平台（kernel 6.17）：未验证） |
| IBSS / Mesh | ❌ `iw` 未列出；Active monitor 🟡（第一轮）；P2P 未测试 |
| 6 GHz | AXM ✅（第二轮：HE20 + WPA3，iPhone 15 Pro HE-MCS 11、2 串流；6 GHz 80 MHz 时 AP 可启动、手机客户端未验证（ARM 平台，kernel 6.17）；Ubuntu 24.04 x86（kernel 7.0）：AXM 在 6 GHz 20 MHz 可以连上，80 MHz 时手机看不到网络；不宣称 160 MHz）；AXML ✅（第一轮：6 GHz WPA3-SAE AP，ch37 / 6135 MHz，iPhone 15 Pro 以 802.11ax 连上） |
| 蓝牙 | AXM ✅ 蓝牙 5.2（第二轮：HCI version 11，WiFi 与蓝牙可共存）；AXML ✅（第一轮：控制器 UP、扫到 31 个 BLE + 1 个经典蓝牙设备，Wi-Fi 与蓝牙可共存） |

**监听与注入**：在本机，MT7921 的卡在监听模式收得到帧但**收不到 beacon**，因此 `aireplay-ng --test` 无法开始，`hcxdumptool` 也是 0 个 beacon。所以 AXM 与 AXML 的监听模式、注入、deauth 与 WPA handshake 抓取**在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上皆未验证**。这是本机在此内核与固件下的观察，并不代表这两张卡不能做监听或注入。监听模式后 `iw` 回报 txpower 3 dBm（第一轮）；若 AP 的 beacon 弱到手机看不到 SSID，请重新插拔网卡。不宣称发射功率。在 Ubuntu 24.04 x86（kernel 7.0）上，AXM 与 AXML 的监听模式（2.4 与 5 GHz 都收得到 beacon）与注入（`aireplay-ng --test` 2.4 与 5 GHz 皆 30/30）都实测通过（见 [x86 实测页](/alfa-network/ubuntu-x86-compatibility/)）。若在 ARM 平台上需要注入／handshake，请改用注入已验证的卡——ACM、ACHM、ACH、ACS、EACS、AX 或 AXER。

### 实测：x86_64、Ubuntu 24.04.5 LTS、kernel 7.0

- 测试平台：x86_64、Ubuntu 24.04.5 LTS、kernel 7.0（Ubuntu HWE），2026 年 12 月；使用 kernel 内建的 `mt7921u`，没有安装 DKMS 或原厂驱动。
- AWUS036AXM：即插即用 ✅；监听模式与数据包注入：Ubuntu 24.04 x86（kernel 7.0）：实测通过；ARM 平台（kernel 6.17）：未验证；AP WPA2 ✅／WPA3 ✅；STA＋监听同时使用 ✅；6 GHz AP：20 MHz 手机可以连上，80 MHz 时手机看不到网络。
- AWUS036AXML：即插即用 ✅；监听模式与数据包注入：Ubuntu 24.04 x86（kernel 7.0）：实测通过；ARM 平台（kernel 6.17）：未验证；AP WPA2 ✅／WPA3 ✅；STA＋监听同时使用 ✅（监听可以正常收包；其中一次测试 STA 连接的 ping 没有回应，另一次重测正常）；6 GHz AP：20 MHz 与 80 MHz 手机都能连上。
- 资料来源：[ALFA USB 网卡 × Ubuntu 24.04（x86）兼容性实测](/alfa-network/ubuntu-x86-compatibility/) 的兼容性总表。

## 概念：MT7921AUN 给你带来什么

这是 ALFA 产品线中 MediaTek 最新的无线电，一款 **2×2:2 802.11ax** 设计，同一适配器上还包含**蓝牙 5.2**（AXM 与 AXML 皆已实测）。对 Linux 用户有三件事很重要：

1. **内核内置驱动**（`drivers/net/wireless/mediatek/mt76/mt7921/`），自 **Linux 5.18** 起——无需 DKMS、无需编译。
2. **Wi-Fi 6E**：AXM 与 AXML 都打开 **6 GHz 频段**（5 GHz 以上的信道 1–233），这是目前可用频谱中拥塞最少的部分。
3. **需要固件 blob**——驱动从 `linux-firmware` 加载 `mt7921` 固件，所以请保持该软件包更新。

主要注意事项：由于驱动需要 **5.18+ 内核**，较旧的操作系统版本看不到这款网卡适配器。Ubuntu 22.04+（kernel 5.15 需 HWE）和较新的 Kali 没问题；Ubuntu 20.04 不行；Ubuntu 24.04 + kernel 6.17 已实测。

```mermaid
flowchart LR
    A["AXM / AXML plugged in"] --> B{"Kernel >= 5.18?"}
    B -->|"No"| C["Adapter invisible — upgrade OS first"]
    B -->|"Yes"| D["mt7921u binds, firmware loads"]
    D --> E["wlan0 + (on AXML) 6 GHz channels"]
    E --> F["Monitor mode via airmon-ng"]
    E --> G["Bluetooth on the same dongle (AXML verified)"]
```

## 前置需求

- [ ] 内核 **5.18 或更新**的 Linux（`uname -r`）
- [ ] 已安装且版本较新的 `linux-firmware` 软件包
- [ ] `sudo` 权限
- [ ] AWUS036AXM 或 AWUS036AXML

## 第 1 步：内核检查

```bash
uname -r
```

**预期输出**（示例）：

```text
6.8.0-51-generic        # Ubuntu 24.04 GA — OK（示例）
6.17.0-1014-nvidia      # 本次 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 测试平台 — OK（实测）
5.15.0-91-generic       # Ubuntu 22.04 base — TOO OLD for mt7921u（示例）
```

在 5.15 或更旧版本上：`sudo apt update && sudo apt upgrade`（或在 Ubuntu 22.04 上安装 HWE 内核）。旧内核上驱动不存在——这是硬性要求，不是配置细节。

## 第 2 步：验证驱动和固件

插上网卡适配器：

```bash
lsusb | grep 0e8d:7961
sudo dmesg | grep mt7921u | tail -3
```

**预期输出**（ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 以 AWUS036AXML 实测；AXM 的输出相同，仅总线／设备编号与 `wlx` MAC 不同）：

```text
Bus 004 Device 002: ID 0e8d:7961 MediaTek Inc. Wireless_Device
mt7921u 4-1:1.3: HW/SW Version: 0x8a108a10, Build Time: 20240219110958a
mt7921u 4-1:1.3: WM Firmware Version: ____010000, Build Time: 20240219111038
mt7921u 4-1:1.3 wlx00c0caxxxxxx: renamed from wlan0
```

驱动会从 `linux-firmware` 加载 `mediatek/WIFI_MT7961_patch_mcu_1_2_hdr.bin` 和 `mediatek/WIFI_RAM_CODE_MT7961_1.bin`。没有 `dmesg` 行但 `lsusb` 显示设备？更新固件：

```bash
sudo apt install linux-firmware
```

然后重新插拔网卡适配器。

## 第 3 步：确认接口和频段

```bash
iw dev
iwlist wlan0 freq | grep -E "^          Channel" | sort -u | tail -5
```

**预期输出**：一个接口行；对于 AXML，频率列表应包含 **6 GHz 信道**（「6 GHz band」下的 `Channel 1 ... Channel 233`）。如果 AXML 上只看到 2.4/5 GHz 条目，可能是你的法规域隐藏了 6 GHz——`sudo iw reg set TW`（使用你的国家代码）并让接口 down/up。

## 第 4 步：连接

```bash
nmcli device wifi connect "MySSID" password "my-passphrase"
```

**预期输出**：`Device 'wlan0' successfully activated with 'MySSID'.`

## 第 5 步：监听模式

在 stock 6.17 内核上仅能被动接收：

```bash
IF=$(ls /sys/class/net | grep '^wlx' | head -1)
sudo nmcli dev set $IF managed no
sudo ip link set dev $IF down
sudo iw dev $IF set type monitor
sudo ip link set dev $IF up
sudo iw dev $IF set channel 36
sudo timeout 8 tcpdump -l -i $IF -nn -e -c 200
```

**预期输出**：在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上收得到帧但收不到 beacon，因此监听模式与注入在本机未验证；`aireplay-ng --test` 无法开始。在 Ubuntu 24.04 x86（kernel 7.0）上两者都实测通过。在桌面机上切勿执行 `airmon-ng check kill`（会停掉 NetworkManager）。

> **你可能想知道**——*「监听模式在 6 GHz 上能用吗？」* 6 GHz 的 AP 运作已在 AXM（第二轮）与 AXML（第一轮）上实测，6 GHz 客户端模式未测试；6 GHz 上的监听抓包**未测试**。如果你试了却什么都收不到，先在 5 GHz 上测试，把驱动问题与环境问题区分开。

## 第 6 步：蓝牙

蓝牙 5.2 已在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上两张卡都实测：AXML 于第一轮（控制器 UP、扫描正常），AXM 于第二轮（HCI version 11，WiFi 与蓝牙可共存）。以下命令两者皆适用。配对：

```bash
bluetoothctl
power on
scan on
pair <MAC>
```

**预期输出**：你的设备显示 `Pairing successful`（配对本身不在我们的测试范围内，我们验证的是控制器与扫描）。如果 `bluetoothctl` 什么都看不到，加载蓝牙协议栈模块：`sudo modprobe btusb` 并重试。

## 故障排查

| 症状 | 原因 | 修复 |
|---|---|---|
| `lsusb` 什么都没有 | 供电（AXML 耗电更大）/ 线缆 | 带供电的集线器；带数据线的 USB-C 线缆 |
| `lsusb` 正常，没有 `wlan0` | 内核 < 5.18，或固件缺失 | 升级内核；`sudo apt install linux-firmware`；重启 |
| `dmesg` 显示固件加载失败 | 固件 blob 过旧 | 更新 `linux-firmware`，拔插重试 |
| 6 GHz 信道缺失（AXML） | 法规域未设置 | `sudo iw reg set <CC>`；让接口 bounce |
| 找不到 BT 设备 | `btusb` 未加载 | `sudo modprobe btusb` |
| 注入 `No Answer` / `Found 0 APs` | 在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上监听收不到 beacon（未验证）；在 Ubuntu 24.04 x86（kernel 7.0）上实测通过 | 在 ARM 平台上需要注入请改用注入已验证的卡（ACM / ACHM / ACH / EACS 等） |
| 重新插拔后 Wi-Fi probe 卡死（AXML） | 蓝牙 + Wi-Fi 组合设备 | 换一个 USB 口 |
| 监听模式收得到帧但收不到 beacon | 在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上出现（监听在本机未验证）；在 Ubuntu 24.04 x86（kernel 7.0）上 2.4 与 5 GHz 监听实测通过；6 GHz 监听未测试 | 确认范围内有接入点；换一台主机或内核再试 |

## 参考

- [AWUS036AXM 产品页面](/alfa-network/products/awus036axm/)和 [AWUS036AXML 产品页面](/alfa-network/products/awus036axml/)
- [Ubuntu 设置指南](/alfa-network/linux-setup-ubuntu/)和 [Kali 设置指南](/alfa-network/linux-setup-kali/)
- [兼容性矩阵](/alfa-network/linux-compatibility-matrix/)
- 主线驱动源码：Linux 内核树中的 `drivers/net/wireless/mediatek/mt76/mt7921/`
- [linux-firmware](https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/)——MT7921 的固件 blob