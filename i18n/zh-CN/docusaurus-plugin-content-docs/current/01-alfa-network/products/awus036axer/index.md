---
id: alfa-product-awus036axer
title: ALFA AWUS036AXER——Wi-Fi 6 Nano（内置天线）
sidebar_position: 11
description: ALFA AWUS036AXER——10.5 g 的 Wi-Fi 6 nano 网卡适配器，内置天线，RTL8832BU AX1800、WPA3 与 USB 3.2。kernel ≥ 6.17 内置 rtw89_8852bu 驱动，已在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 与 x86_64、Ubuntu 24.04.5 LTS、kernel 7.0 实测。
tags: [alfa, 网卡适配器, rtl8832bu, wifi-6, nano, 内置天线]
keywords: [AWUS036AXER, rtw89_8852bu, RTL8832BU nano, 10.5g 网卡适配器, 内置天线 Wi-Fi 6]
---

# ALFA AWUS036AXER——Wi-Fi 6 Nano（内置天线）

> **一句话定位（Quick Summary）**：**AWUS036AXER** 是 ALFA 的 **10.5 g nano** 机种——与大型 AWUS036AX 采用相同的 **RTL8832BU AX1800** Wi-Fi 6 引擎，但配备**内置天线**与 USB 3.2，插入后几乎与端口齐平、毫不显眼。在 **kernel 6.17 或更新版本**使用内置的 `rtw89_8852bu` 驱动（不需 DKMS）。已在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 实测（第二轮）：2.4 与 5 GHz 监听、两频段注入皆 100 %、2.4 GHz 与 5 GHz 80 MHz 的 WPA2 与 WPA3 热点，以及 2.4 GHz Wi-Fi 6（HE）客户端连线（5 GHz HE 客户端未验证）。监听接收极强（60 秒跳频扫描找到 63 个 AP + 12 个客户端）与端到端 handshake 捕获为第一轮结果。仅限在自有或已授权的网络使用。

## 规格总览 (Spec overview)

| 项目 | 规格 |
|---|---|
| 芯片 | Realtek RTL8832BU |
| Wi-Fi 等级 | AX1800（574 + 1201 Mbps） |
| 接口 | USB 3.2 Gen 1（ALFA 规格；我们实测未验证 USB 3，见备注） |
| 频段 | 2.4 + 5 GHz |
| 天线 | **内置**（无外置 RP-SMA） |
| 重量 | 10.5 g |
| 安全性 | WPA3 |
| MIMO | 2×2 |
| Linux 驱动 | `rtw89_8852bu`——**kernel ≥ 6.17 内置**；较旧的 kernel（< 6.17）：社区 `rtl8852bu` DKMS |
| 监听模式 | ✅ 2.4 + 5 GHz（ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 实测） |
| 数据包注入 | ✅ 2.4 GHz 100 %、5 GHz 100 %（ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 实测） |

## 实测：ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17

**测试环境**：ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel `6.17.0-1014-nvidia`。第二轮：2026-11-23 至 2026-12-01，测试设备为 iPhone。标注（第一轮）的项目来自第一轮探索测试（2026-11-16 至 2026-11-20），第二轮未重测。

| 项目 | 结果 |
|---|---|
| 芯片 | Realtek RTL8832BU（与 AWUS036AX 相同） |
| USB ID | `0bda:b832` |
| 内核驱动 | `rtw89_8852bu`（内置于内核） |
| 固件 | `rtw89/rtw8852b_fw-1.bin` |
| 是否需要 DKMS | 否（kernel ≥ 6.17 不需要） |

| 功能 | 2.4 GHz | 5 GHz |
|---|---|---|
| Monitor | ✅ | ✅ |
| Injection | ✅ 100 % | ✅ 100 % |
| AP 热点 | ✅ | ✅（80 MHz） |
| WPA3-SAE（AP 端） | ✅ | ✅（80 MHz） |
| Wi-Fi 6（HE）客户端 | ✅ | 未验证 |

| 高级功能 | 结果 |
|---|---|
| WPA3 客户端 | 未测试 |
| WPA handshake 捕获 | ✅ 端到端（第一轮；第二轮未抓 handshake）——已转出 `.22000` |
| VIF | ✅ STA + AP、✅ STA + monitor |
| Active monitor | N/A（驱动未提供）（第一轮） |
| IBSS（Ad-hoc） | ❌ `iw` 未列出 |
| Mesh（802.11s） | ❌ `iw` 未列出 |
| Wi-Fi Direct（P2P） | 未测试（需第二台设备） |

在你自己的机器上验证：

```bash
lsusb | grep -iE '0bda:b832|0bda:1a2b'
sudo dmesg | grep rtw89_8852bu | tail -3
iw phy $(cat /sys/class/net/$(ls /sys/class/net | grep '^wlx' | head -1)/phy80211/name) info | sed -n '/Supported interface modes/,/Band 1/p'
iw dev
```

若 `lsusb` 显示 `0bda:1a2b`（光盘模式），请运行 `sudo usb_modeswitch -v 0bda -p 1a2b -K`。

完整测试报告：[AWUS036AXER 于 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 的实测报告](https://yupitek.com/zh-cn/blog/awus036axer-asus-gx10-ubuntu-test-report/)。

**备注**：
- 我们这一张卡上没有出现蓝牙接口。
- 尽管是内置天线，60 秒跳频扫描仍找到 63 个 AP 与 12 个客户端，是这次测试中接收表现最好的结果之一（第一轮）。
- 工作温度 0–40 °C；ALFA 规格书只列 Windows——在 Linux 上我们报告的是用内置 `rtw89` 驱动实测的结果。
- 请勿运行 `airmon-ng check kill`。`hcxdumptool` 在网卡刚重插时可以被动捕获（本次只扫到 2.4 GHz）；同一次插入跑过多轮监听／AP 后可能停止捕获，重插即可恢复。
- USB（AX／AXER）：ALFA 官方规格为 USB 3.2 Gen 1。实测：设备宣告 bcdUSB 2.00，测试经 USB 2.0 OTG 线。USB 3 未验证，重测待排。
- 6 GHz：不适用。Kali 与 NetHunter：未实机测试。

## 总览

AXER 沿用 AWUS036AX 的射频，并去掉了体积。它不使用两支外置天线，而是把**内置天线**收进 **10.5 g 的机身**——插进笔记本端口后几乎不凸出。你保有 Wi-Fi 6 速度、WPA3 与 2×2 MIMO；代价是失去用外置天线延伸距离的途径，以及升级天线的选项。

对于坐在阶梯教室里的学生，它是一支很适合日常随身携带的 Wi-Fi 6 网卡适配器；在我们的测试中，它在 kernel 6.17+ 上也能做监听模式与注入（第二轮两频段注入皆 100 %，与 AWUS036AX 相同）。

## 安装与驱动

驱动的状况与 [AWUS036AX](/alfa-network/products/awus036ax/) 相同——请见 [RTL8832BU 驱动页面](/alfa-network/drivers/rtl8832bu/)。

**Kernel 6.17 或更新版本**：不需要安装任何东西。

### 较旧的 kernel（仅限 < 6.17）：DKMS

```bash
cd /opt && sudo git clone https://github.com/morrownr/rtl8852bu-20250826.git
cd rtl8852bu-20250826 && sudo sh install-driver.sh
sudo modprobe 8852bu
```

**预期输出**：安装程序完成（若提示请重开机），然后 `iw dev` 中出现接口。

```mermaid
flowchart TD
    A["AWUS036AXER (10.5 g)"] --> B{"Kernel version?"}
    B -->|"6.17 or newer"| C["In-kernel rtw89_8852bu"]
    B -->|"older than 6.17"| D["DKMS build rtl8852bu"]
    C --> E["Connect / monitor - fast and flush"]
    D --> E
```

## 高级使用

### 客户端模式（我们未测试）

```bash
nmcli device wifi connect "MySSID" password "my-passphrase"
iw dev $(ls /sys/class/net | grep '^wlx' | head -1) link
```

**预期输出**：已连接，并在 `iw ... link` 输出中显示连接速率。我们未将这张卡当作客户端测试，也未量测连接速率；原厂标示 5 GHz 最高 1201 Mbps。

### 监听模式与注入

```bash
IF=$(ls /sys/class/net | grep '^wlx' | head -1)
sudo nmcli dev set $IF managed no
sudo ip link set dev $IF down
sudo iw dev $IF set type monitor
sudo ip link set dev $IF up
sudo iw dev $IF set channel 6
sudo aireplay-ng --test $IF
```

**预期输出**：`Injection is working!`（第二轮实测 2.4 与 5 GHz 皆为 30/30 = 100 %）。在 5 GHz 请用 `sudo aireplay-ng --test -a <AP-BSSID> $IF` 对指定 AP 测试，实测会显示 `Injection is working!`。

## 兼容性

| 平台 | 支持 | 注意事项 |
|---|---|---|
| ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 | ✅ 已实测 | 内置于内核，不需 DKMS |
| Linux kernel ≥ 6.17 | ✅ | 内置 `rtw89_8852bu` |
| Linux kernel < 6.17 | 🔧 | 社区 DKMS 驱动 |
| Kali Linux | ✅（我们未实机测试） | kernel ≥ 6.17 时内置于内核 |
| NetHunter / Android | ⚠️ | 未测试；属 Realtek 芯片、内置天线，优先度低 |
| Windows | 我们未测试 | ALFA 官方驱动 |
| Raspberry Pi / Jetson | 我们未测试 | kernel ≥ 6.17 时内置于内核；仅在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 与 x86_64、Ubuntu 24.04.5 LTS、kernel 7.0 实测 |

## 疑难排解

| 症状 | 原因 | 修复 |
|---|---|---|
| 距离比外置天线的 ALFA 短 | 设计上就是内置天线 | 属预期——长距离连接请改用外置天线的卡 |
| 看不到 WPA3 网络 | 操作系统太旧 | 更新操作系统／kernel |
| （仅 kernel < 6.17）DKMS 建置失败 | 新 kernel | `git pull && sudo sh install-driver.sh` |
| `lsusb` 显示 `0bda:1a2b` | 光盘模式 | `sudo usb_modeswitch -v 0bda -p 1a2b -K` |
| 在 USB 2.0 端口上很慢 | 带宽上限 | 改用 USB 3.x 端口 |

## 相关资源

- [RTL8832BU 驱动页面](/alfa-network/drivers/rtl8832bu/)
- [AWUS036AX](/alfa-network/products/awus036ax/)——相同引擎、外置天线、注入成功率更高
- [AWUS036AXM](/alfa-network/products/awus036axm/)——采用 MediaTek 芯片的 Wi-Fi 6E 款（监听与注入：Ubuntu 24.04 x86（kernel 7.0）：实测通过；ARM 平台（kernel 6.17）：未验证；蓝牙 5.2 已测试）
- [网卡适配器比较](/alfa-network/wifi-adapter-comparison/)
