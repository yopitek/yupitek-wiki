---
id: alfa-product-awus036axm
title: ALFA AWUS036AXM——Wi-Fi 6E AXE3000 + 蓝牙 5.2
sidebar_position: 12
description: ALFA AWUS036AXM——Wi-Fi 6E MT7921AUN AXE3000 三频网卡适配器，含蓝牙 5.2、USB 3.2 与内置于内核的 mt7921u 驱动。已在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 实测——2.4 / 5 / 6 GHz 的 AP、WPA3 与蓝牙 5.2 可用；监听模式与注入：ARM 平台（kernel 6.17）未验证，Ubuntu 24.04 x86（kernel 7.0）实测通过。
tags: [alfa, 网卡适配器, mt7921au, wifi-6, 蓝牙, ax3000]
keywords: [AWUS036AXM, MT7921AUN, AX3000, 蓝牙 5.2 网卡适配器, 内置于内核 WiFi 6]
---

# ALFA AWUS036AXM——Wi-Fi 6E AXE3000 + 蓝牙 5.2

> **一句话定位（Quick Summary）**：**AWUS036AXM** 是 ALFA 的 **Wi-Fi 6E** 三频 dongle——一支 **MT7921AUN AXE3000** 网卡适配器（2.4 / 5 / 6 GHz，与 AXML 使用相同的 `mt7921u` 驱动），含 **蓝牙 5.2**、USB 3.2、两支天线，而且关键的是**内置于内核的驱动**（自 Linux 5.18 起的 `mt7921u`）。已在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 实测（第二轮）：2.4 GHz、5 GHz（80 MHz）与 6 GHz（HE20）的 AP、三个频段的 WPA3 握手、蓝牙 5.2 与 STA + AP 皆可用。**只有 6 GHz HE20 证实 WPA3 + Wi-Fi 6（HE）**——2.4 与 5 GHz 手机以 HT／VHT 速率连线。**监听模式与数据包注入在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上未验证**（monitor 收得到帧，但收不到 beacon）；在 Ubuntu 24.04 x86（kernel 7.0）上两者都实测通过（见 [x86 实测页](/alfa-network/ubuntu-x86-compatibility/)）。仅限在自有或已授权的网络使用。

## 规格总览 (Spec overview)

| 项目 | 规格 |
|---|---|
| 芯片 | MediaTek MT7921AUN（与 AXML 的 MT7921AUN 属同一个 `mt7921u` 驱动家族） |
| Wi-Fi 等级 | Wi-Fi 6E，AXE3000 等级——最高 600 / 1200 / 1200 Mbps（2.4 / 5 / 6 GHz），依 ALFA 规格表 |
| 接口 | USB 3.2（测试经 USB 2.0 OTG 线，为 480M；USB 3 未验证） |
| 频段 | 2.4 + 5 + 6 GHz（三个频段都在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上以 AP 实测；x86_64、Ubuntu 24.04.5 LTS、kernel 7.0：AP 实测通过；6 GHz AP：AXM 在 6 GHz 20 MHz 可以连上，80 MHz 时手机看不到网络） |
| 天线 | 2 × 外置 5 dBi，RP-SMA |
| 蓝牙 | **BT 5.2**（已测试：HCI version 11） |
| MIMO | 2×2 |
| Linux 驱动 | `mt7921u`——**自 5.18 起内置于内核** |
| 监听模式 | 在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上未验证（monitor 收得到帧，但收不到 beacon）；Ubuntu 24.04 x86（kernel 7.0）：实测通过 |
| 数据包注入 | 在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上未验证（monitor 收不到 beacon，测试无法开始）；Ubuntu 24.04 x86（kernel 7.0）：实测通过（2.4 / 5 GHz 皆 30/30） |

## 实测：ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17

**测试环境**：ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel `6.17.0-1014-nvidia`。第二轮：2026-11-23 至 2026-12-01，测试设备为 iPhone。标注（第一轮）的项目来自第一轮探索测试（2026-11-16 至 2026-11-20），第二轮未重测。

| 项目 | 结果 |
|---|---|
| 芯片 | MediaTek MT7921AUN |
| USB ID | `0e8d:7961` |
| 内核驱动 | `mt7921u`（内置于内核） |
| 固件 | `WIFI_RAM_CODE_MT7961`（linux-firmware） |
| 是否需要 DKMS | 否（kernel ≥ 5.18 不需要） |

| 功能 | 2.4 GHz | 5 GHz | 6 GHz |
|---|---|---|---|
| Monitor | Ubuntu 24.04 x86（kernel 7.0）：实测通过；ARM 平台（kernel 6.17）：未验证 | Ubuntu 24.04 x86（kernel 7.0）：实测通过；ARM 平台（kernel 6.17）：未验证 | — |
| Injection | Ubuntu 24.04 x86（kernel 7.0）：实测通过；ARM 平台（kernel 6.17）：未验证 | Ubuntu 24.04 x86（kernel 7.0）：实测通过；ARM 平台（kernel 6.17）：未验证 | — |
| AP 热点 | ✅（HT20） | ✅（80 MHz） | ✅ HE20（iPhone 15 Pro，HE-MCS 11，2 串流）；HE80：AP 可启动，手机客户端未验证（ARM 平台，kernel 6.17）；Ubuntu 24.04 x86（kernel 7.0）：AXM 在 6 GHz 20 MHz 可以连上，80 MHz 时手机看不到网络 |
| WPA3-SAE（AP 端） | ✅（客户端为 HT 速率） | ✅（客户端为 VHT 速率） | ✅ HE20——**唯一证实 WPA3 + Wi-Fi 6（HE）的频段** |

| 高级功能 | 结果 |
|---|---|
| WPA2 下的 Wi-Fi 6（HE）热点 | ✅ 客户端以 HE 连线 |
| WPA3 客户端 | 未测试 |
| iPhone 7 Plus 需要 `sae_pwe=0` | 第一轮需要（第一轮） |
| 蓝牙 | ✅ 蓝牙 5.2（HCI version 11）；WiFi 与蓝牙可共存 |
| WPA handshake 捕获 | 未验证（第二轮未抓 handshake；第一轮无法进行注入；注入：Ubuntu 24.04 x86（kernel 7.0）：实测通过；ARM 平台（kernel 6.17）：未验证） |
| VIF | ✅ STA + AP；🟡 STA + monitor 可建立；监听：Ubuntu 24.04 x86（kernel 7.0）：实测通过；ARM 平台（kernel 6.17）：未验证 |
| Active monitor | 🟡 `iw` 接受设置，ACK 未验证（第一轮） |
| IBSS（Ad-hoc） | ❌ `iw` 未列出 |
| Mesh（802.11s） | ❌ `iw` 未列出 |
| Wi-Fi Direct（P2P） | 未测试（需第二台设备） |

在你自己的机器上验证：

```bash
lsusb | grep 0e8d:7961
sudo dmesg | grep mt7921u | tail -3
iw phy $(cat /sys/class/net/$(ls /sys/class/net | grep '^wlx' | head -1)/phy80211/name) info | sed -n '/Supported interface modes/,/Band 1/p'
iw dev
```

完整测试报告：[AWUS036AXM 于 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 的实测报告](https://yupitek.com/zh-cn/blog/awus036axm-asus-gx10-ubuntu-test-report/)。

**备注**：
- 监听模式与注入：在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上，这张卡在监听模式收得到帧但收不到 beacon，因此 `aireplay-ng --test` 无法开始。这是本机的观察，**并不**代表这张卡不能做监听或注入；两者在此皆未验证。`hcxdumptool` 也一样（0 个 beacon）。在 Ubuntu 24.04 x86（kernel 7.0）上两者都实测通过。
- WPA3：2.4、5、6 GHz 都完成握手。2.4 与 5 GHz 即使 AP 开了 HE，手机仍以 HT／VHT 速率连线，因此不要解读成「WPA3 全频段 HE」。
- 6 GHz：HE20 搭配 WPA3 已验证（iPhone 15 Pro，HE-MCS 11，2 串流）。6 GHz 80 MHz 时 AP 可启动，但手机客户端未验证（ARM 平台，kernel 6.17）。Ubuntu 24.04 x86（kernel 7.0）：AXM 在 6 GHz 20 MHz 可以连上，80 MHz 时手机看不到网络。不宣称 160 MHz。
- 实测 USB 连接：经 USB-A 母转 USB-C 公 OTG 线为 480M；这张卡是 USB 3 接头，USB 3 未验证。不宣称吞吐量数字与发射功率。
- Kali 与 NetHunter：未实机测试。
- 若你现在就需要注入或 handshake 捕获，请选择注入已验证的卡（见[比较页](/alfa-network/wifi-adapter-comparison/)）。

## 总览

就速度与功能而言，AXM 是备受喜爱的 [AWUS036ACM](/alfa-network/products/awus036acm/) 的现代接班人——MediaTek 射频、内置驱动、没有 DKMS 的麻烦——但整整升级了一个世代：**AX3000** 速度（5 GHz 最高 1200 Mbps，依 ALFA 规格表）、同一支 USB 设备上的**蓝牙 5.2**，以及更新的射频。

就日常 Linux 使用而言，它的吸引力和 ACM 相同：作为客户端或 AP 网卡适配器，**它就是能用**。驱动在内核里（5.18+）、三个频段的 AP、WPA3 与蓝牙 5.2 已测试，而且 WiFi 与蓝牙共用同一个 USB 端口。不过，若你的信息安全课程需要注入，请注意监听与注入：ARM 平台（kernel 6.17）：未验证；Ubuntu 24.04 x86（kernel 7.0）：实测通过。在 ARM 平台上请改用注入已验证的卡，例如 ACM 或 Realtek 的卡。

## 安装与驱动

自 5.18 起内置于内核——不需要编译。请见 [MT7921AUN 驱动页面](/alfa-network/drivers/mt7921aun/)。验证：

```bash
lsusb | grep -i mediatek
iw dev
bluetoothctl list
```

**预期输出**：`lsusb` 中的 MT7921U 那一行，以及 `iw dev` 中的一个接口。`bluetoothctl list` 中会出现一个蓝牙控制器（蓝牙可能需要 `sudo modprobe btusb`）；第二轮实测为蓝牙 5.2（HCI version 11）。

```mermaid
flowchart LR
    A["AWUS036AXM"] --> B["In-kernel mt7921u (kernel >= 5.18)"]
    B --> C["Wi-Fi 6E interface"]
    B --> D["Bluetooth 5.2"]
```

## 高级使用

### 最高速连接 + 蓝牙配对（我们未测试）

```bash
nmcli device wifi connect "MySSID" password "my-passphrase"
bluetoothctl
power on
scan on
pair <MAC>
```

**预期输出**：Wi-Fi 已激活；你的蓝牙设备显示 `Pairing successful`。AXM 上的客户端连接与蓝牙配对未测试（第二轮测试了蓝牙控制器与 WiFi + 蓝牙共存）。

### 监听模式（ARM 平台 kernel 6.17 未验证；x86 kernel 7.0 实测通过）

```bash
IF=$(ls /sys/class/net | grep '^wlx' | head -1)
sudo nmcli dev set $IF managed no
sudo ip link set dev $IF down
sudo iw dev $IF set type monitor
sudo ip link set dev $IF up
sudo iw dev $IF set channel 36
sudo timeout 8 tcpdump -l -i $IF -nn -e -c 200
```

**预期输出**：在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上收得到帧但收不到 beacon，因此监听模式与注入在本机未验证。在 Ubuntu 24.04 x86（kernel 7.0）上 2.4 与 5 GHz 都收得到 beacon，监听与注入都实测通过。

## 兼容性

| 平台 | 支持 | 注意事项 |
|---|---|---|
| ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 | ✅ AP（2.4 / 5 / 6 GHz）/ WPA3 / 蓝牙已实测 | 监听与注入：Ubuntu 24.04 x86（kernel 7.0）：实测通过；ARM 平台（kernel 6.17）：未验证 |
| Ubuntu 24.04 x86（kernel 7.0） | ✅ 监听与注入已实测（2.4 / 5 GHz） | 注入 `aireplay-ng --test` 皆 30/30（见 [x86 实测页](/alfa-network/ubuntu-x86-compatibility/)） |
| Ubuntu / Kali（其他版本） | ✅ 内置于内核（kernel 5.18+） | 我们未测试 |
| NetHunter / Android | 未测试 | 手机上需要 5.18+ 的 kernel |
| Windows | 我们未测试 | ALFA 官方驱动 |
| Raspberry Pi / Jetson（JetPack 6） | 我们未测试 | 内置于内核驱动；仅在 Ubuntu 24.04（ARM 测试平台与 x86 笔记本电脑）上实测 |

## 疑难排解

| 症状 | 原因 | 修复 |
|---|---|---|
| 在 Ubuntu 20.04 上侦测不到 | Kernel < 5.18 | 升级操作系统／kernel |
| 看得到设备但没有接口 | 缺少固件 | `sudo apt install linux-firmware`；重新插拔 |
| 没有蓝牙 | 未加载 `btusb` | `sudo modprobe btusb` |
| 手机看不到 AP 的 SSID | 监听模式后 `iw` 回报 TX 功率为 3 dBm（第一轮） | 拔下再插回，或把手机靠近 |
| 注入／deauth 找到 0 个 AP | 在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上监听收得到帧但收不到 beacon（未验证）；在 Ubuntu 24.04 x86（kernel 7.0）上实测通过 | 在 ARM 平台上请改用注入已验证的卡（ACM、ACHM、ACH、ACS、EACS、AX、AXER） |

## 相关资源

- [MT7921AUN 驱动页面](/alfa-network/drivers/mt7921aun/)
- [AWUS036AXML](/alfa-network/products/awus036axml/)——同一颗芯片，采用 USB-C 接头（第二轮待测）
- [AWUS036AX](/alfa-network/products/awus036ax/)——较便宜、注入可用的 AX1800 替代款
- [Ubuntu 设置指南](/alfa-network/linux-setup-ubuntu/) / [Kali 设置指南](/alfa-network/linux-setup-kali/)
- [网卡适配器比较](/alfa-network/wifi-adapter-comparison/)
