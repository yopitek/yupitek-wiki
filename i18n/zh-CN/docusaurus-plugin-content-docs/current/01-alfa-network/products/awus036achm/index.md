---
id: alfa-product-awus036achm
title: ALFA AWUS036ACHM——平价双频 AC600
sidebar_position: 7
description: ALFA AWUS036ACHM——平价 MT7610U AC600 双频网卡适配器，内置于内核的驱动（mt76x0u），监听模式与数据包注入实测可用。已在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 与 x86_64、Ubuntu 24.04.5 LTS、kernel 7.0 实测。绝佳的平价 Kali 入门款。
tags: [alfa, 网卡适配器, mt7610u, ac433, 平价]
keywords: [AWUS036ACHM, MT7610U, 平价网卡适配器, AC600 Kali]
---

# ALFA AWUS036ACHM——平价双频 AC600

> **一句话定位（Quick Summary）**：**AWUS036ACHM** 是平价双频 ALFA——一支 **MT7610U AC600** 网卡适配器，配一支可拆卸的 5 dBi 双频天线，而且关键的是**内置于内核的驱动**（自 Linux 4.19 起的 `mt76x0u`）。已在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17（第二轮）实测：2.4 与 5 GHz 的监听与注入（两频段皆 100 %）、2.4 GHz HT20 与 5 GHz 80 MHz 的 WPA2 与 WPA3 热点。在自有网络上的端到端 WPA handshake 捕获于第一轮通过。仅限在自有或已授权的网络使用。

## 规格总览 (Spec overview)

| 项目 | 规格 |
|---|---|
| 芯片 | MediaTek MT7610U |
| Wi-Fi 等级 | AC600（150 + 433 Mbps） |
| 接口 | USB 2.0 |
| 频段 | 2.4 + 5 GHz |
| 天线 | 1 × 可拆卸 5 dBi 双频偶极天线，RP-SMA |
| Linux 驱动 | `mt76x0u`——**自 4.19 起内置于内核** |
| 监听模式 | ✅ 2.4 + 5 GHz（ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 实测） |
| 数据包注入 | ✅ 2.4 GHz 100 %、5 GHz 100 %（ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 实测） |

## 实测：ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17

**测试环境**：ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel `6.17.0-1014-nvidia`。第二轮：2026-11-23 至 2026-12-01，测试设备为 iPhone。标注（第一轮）的项目来自第一轮探索测试（2026-11-16 至 2026-11-20），第二轮未重测。

| 项目 | 结果 |
|---|---|
| 芯片 | MediaTek MT7610U |
| USB ID | `0e8d:7610` |
| 内核驱动 | `mt76x0u`（内置于内核） |
| 固件 | `mt7610u.bin`（linux-firmware） |
| 是否需要 DKMS | 否（kernel ≥ 4.19 内置，不需要） |

| 功能 | 2.4 GHz | 5 GHz |
|---|---|---|
| Monitor | ✅ | ✅ |
| Injection | ✅ 100 % | ✅ 100 % |
| AP 热点 | ✅（HT20） | ✅（VHT80，80 MHz） |
| WPA3-SAE（AP 端） | ✅ | ✅（80 MHz） |

| 高级功能 | 结果 |
|---|---|
| WPA handshake 捕获 | ✅ 端到端（第一轮；第二轮未抓 handshake）——在 5 GHz ch36 捕获：deauth 自有手机、捕获完整 4-way M1–M4、转出 hashcat `.22000` |
| VIF | ✅ STA+AP（同频；未测试客户端连入 VIF AP）、✅ STA+monitor |
| Active monitor | 🟡 可设置，ACK 未验证（第一轮） |
| IBSS（Ad-hoc） | 未验证——`iw` 有列出此模式，但未加入网络 |
| Mesh（802.11s） | ✅ 在 2.4 GHz ch1 加入 mesh |
| Wi-Fi Direct（P2P） | 未测试（需第二台设备） |

在你自己的机器上验证：

```bash
lsusb | grep 0e8d:7610
sudo dmesg | grep mt76x0u | tail -3
iw phy $(cat /sys/class/net/$(ls /sys/class/net | grep '^wlx' | head -1)/phy80211/name) info | sed -n '/Supported interface modes/,/Band 1/p'
iw dev
```

完整测试报告：[AWUS036ACHM 于 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 的实测报告](https://yupitek.com/zh-cn/blog/awus036achm-asus-gx10-ubuntu-test-report/)。

**备注**：
- 单天线 1×1 网卡适配器（AC600 等级）。我们未将它与 ACM 做吞吐量对比；STA+AP VIF 测试在 5 GHz 连接下的下载速度为 198 Mbit/s（第一轮）。
- 实测 USB 连接：480M（MT7610U 是 USB 2.0 芯片）。
- `hcxdumptool` 在网卡刚重插时可以被动捕获；同一次插入跑过多轮监听／AP 后可能停止捕获，重插即可恢复。
- AP：第二轮跑了 2.4 GHz HT20 与 5 GHz VHT80（80 MHz）热点，手机在两个频段都完成 WPA2 与 WPA3 握手。第一轮曾需停用 802.11n（纯 `hw_mode=g`／`hw_mode=a`），已由第二轮取代。
- WPA3：使用 `sae_pwe=2` 时 iPhone 7 Plus 连不上；`sae_pwe=0` 可用（第一轮）。
- 6 GHz：不适用。Kali 与 NetHunter：未实机测试。

## 总览

ACHM 是 [AWUS036ACM](/alfa-network/products/awus036acm/) 的「小弟」。它使用 **1×1 MT7610U** 射频，所以 AC600 的速度上限大约只有 ACM 的 AC1200 的一半——但在大学生真正需要它做的两件事上，它的表现毫不逊色：

1. **它在内核里。** 没有 DKMS、不需编译、不会「升级后坏掉」。在 Ubuntu 或 Kali 上插上，接口就存在。
2. **监听模式 + 注入可用**，走的是标准 `mac80211` 路径，要感谢 MediaTek 的主线驱动。

如果你的课程作业是「捕获并分析 Wi-Fi 管理帧」或「示范数据包注入」，ACHM 能以 ALFA 产品线中最低的价格完成。若你想要 2×2 射频，再改买 [ACM](/alfa-network/products/awus036acm/)（第二轮两张卡的 5 GHz 注入都有实测：ACM 90%，ACHM 100%）。

## 安装与驱动

因为驱动在内核里，**不需要安装任何东西**——请见 [MT7610U 驱动页面](/alfa-network/drivers/mt7610u/)。验证：

```bash
lsusb | grep -i mediatek
iw dev
```

**预期输出**：

```text
Bus 003 Device 005: ID 0e8d:7610 MediaTek Inc. WiFi
phy#0
	Interface wlx00c0caxxxxxx
		ifindex 3
		type managed
```

```mermaid
flowchart LR
    A["AWUS036ACHM"] --> B["In-kernel driver (nothing to do)"]
    B --> C["iw dev shows the interface"]
    C --> D["iw set type monitor"]
    D --> E["monitor + injection (2.4 / 5 GHz)"]
```

## 高级使用

### 监听模式（不需安装）

在桌机上不要运行 `airmon-ng check kill`（会关闭 NetworkManager），请改用 `iw`：

```bash
IF=$(ls /sys/class/net | grep '^wlx' | head -1)
sudo nmcli dev set $IF managed no
sudo ip link set dev $IF down
sudo iw dev $IF set type monitor
sudo ip link set dev $IF up
sudo iw dev $IF set channel 6
sudo aireplay-ng --test $IF
```

**预期输出**：`Injection is working!`（第二轮实测 2.4 与 5 GHz 皆 100 %）。

### 天线升级

如果原厂偶极天线不够用，RP-SMA 端口可以接 [ALFA 天线](/alfa-network/products/apa-m25/)——但要注意 1×1 射频无法用两支天线做 MIMO，所以为了距离请只接一支高增益天线。

## 兼容性

| 平台 | 支持 | 注意事项 |
|---|---|---|
| ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 | ✅ 已实测 | 内置 `mt76x0u` |
| Kali Linux | ✅ 内置于内核（我们未实机测试） | |
| Ubuntu（其他版本） | ✅ | 自 4.19 起内置于内核 |
| NetHunter / Android | ✅ 内置于内核（我们未实机测试） | |
| Windows | 我们未测试 | ALFA 官方驱动 |
| Raspberry Pi / Jetson | 我们未测试 | 内置于内核驱动；仅在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 与 x86_64、Ubuntu 24.04.5 LTS、kernel 7.0 实测 |

## 疑难排解

| 症状 | 原因 | 修复 |
|---|---|---|
| 不在 `lsusb` 中 | 电源 / 数据线 | 换端口 / 使用有供电的 hub——[疑难排解](/alfa-network/troubleshooting/) |
| 没有接口 | 驱动未加载（罕见） | `sudo modprobe mt76x0u` |
| 吞吐量低于 2×2 的卡 | 1×1 硬件（AC600 等级） | 不是故障；我们未做吞吐量对比 |
| 注入失败 | 空频道 | `sudo iw $IF set channel 6` |
| iPhone 无法加入你的 AP（显示「密码错误」） | 激活了 802.11n（第一轮出现；第二轮 HT20／VHT80 热点可用） | 检查 hostapd 设置；必要时改用纯 `hw_mode=g` / `hw_mode=a` |
| iPhone 7 Plus 无法加入 WPA3 AP | `sae_pwe=2`（第一轮） | 改设 `sae_pwe=0` |

## 相关资源

- [MT7610U 驱动页面](/alfa-network/drivers/mt7610u/)
- [Ubuntu 设置指南](/alfa-network/linux-setup-ubuntu/)与 [Kali 设置指南](/alfa-network/linux-setup-kali/)
- [AWUS036ACM](/alfa-network/products/awus036acm/)——速度更快的兄弟款
- [网卡适配器比较](/alfa-network/wifi-adapter-comparison/)
