---
id: alfa-driver-mt7612u
title: MT7612U 驱动指南（AWUS036ACM）
sidebar_position: 1
description: MT7612U 芯片组深度解析——AWUS036ACM 使用的内核内置 mt76x2u 驱动，含监听模式、验证步骤与故障排查。
tags: [alfa, 驱动程序, mt7612u, 监听模式, 内核]
keywords: [MT7612U 驱动, AWUS036ACM, mt76x2u, Linux 监听模式]
---

# MT7612U 驱动指南（AWUS036ACM）

> **一句话定位（One-liner）**：**MediaTek MT7612U** 是 **AWUS036ACM** 内部的芯片组——它的 `mt76x2u` 驱动**自 Linux 内核 4.19 起内置**。仅此一点就让 ACM 成为 Linux 上摩擦最小的 ALFA 网卡适配器：无需安装、无需 DKMS、无需维护。

**实测平台**：ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17.0-1014-nvidia（第二轮：2026-11-23 至 2026-12-01）；USB ID `0e8d:7612`；固件 `mt7662_rom_patch.bin` / `mt7662.bin`。Monitor 2.4 / 5 GHz ✅；注入 2.4 GHz 73 %、5 GHz 90 %；5 GHz 80 MHz 的 WPA2 与 WPA3 热点 ✅，2.4 GHz 只有 WPA3 热点连上（手机未连上 WPA2 热点）；STA+AP、STA+monitor ✅；IBSS ❌（可切换模式，未加入网络）；mesh 🟡（单机启动，双机未测）。第一轮：AP+monitor VIF ✅、active monitor 🟡（可设置，ACK 未验证）；P2P 未测试。（kernel ≥ 4.19 同样无需 DKMS——MediaTek mt76 自 4.19 起内置。）

**实测平台（x86）**：x86_64、Ubuntu 24.04.5 LTS、kernel 7.0（Ubuntu HWE），2026 年 12 月；使用 kernel 内建的 `mt76x2u`，没有安装 DKMS 或原厂驱动。

- AWUS036ACM：即插即用 ✅；监听模式 ✅；数据包注入 2.4 GHz ✅／5 GHz ✅；AP WPA2 ✅／WPA3 ✅；STA＋监听同时使用 ✅。
- 资料来源：[ALFA USB 网卡 × Ubuntu 24.04（x86）兼容性实测](/alfa-network/ubuntu-x86-compatibility/) 的兼容性总表。

## 概念：「内核内置」对 MT7612U 意味着什么

MT7612U 是一款 **2T2R**（2 发 / 2 收）双频 802.11ac 无线电——即 AC1200 规格中的「300 + 867 Mbps」。由于 MediaTek 把驱动上游进了主线内核（`drivers/net/wireless/mediatek/mt76/`），每个 Linux 发行版都预编译了它。

对学生来说，实际影响巨大：

- **Ubuntu / Kali / Debian / Fedora**：插上 → `wlan0` 就存在。零命令。
- **无 DKMS**：内核更新时无需重建任何东西。网卡适配器不会像 Realtek DKMS 模块那样「升级后坏掉」。
- **监听模式 + 数据包注入**通过标准 `mac80211` 接口工作——无需特殊工具。

```mermaid
flowchart LR
    A["AWUS036ACM plugged in"] --> B["USB core sees 0e8d:7612"]
    B --> C["mt76x2u driver binds (in-kernel)"]
    C --> D["wlan0 appears"]
    D --> E["iw dev shows type managed"]
    E --> F["airmon-ng start wlan0 → wlan0mon"]
```

## 前置需求

- [ ] 内核 **4.19 或更新**的 Linux（`uname -r`——Ubuntu 22.04+ / 任意较新 Kali 均可；在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS 实测 kernel 6.17.0-1014-nvidia）
- [ ] `sudo` 权限
- [ ] AWUS036ACM（或任意 MT7612U 适配器）

## 第 1 步：验证驱动已加载

插上网卡适配器并检查：

```bash
lsusb | grep 0e8d:7612
sudo dmesg | grep -E 'mt76x2u|usb .*: (Product|Manufacturer)' | tail -8
```

**预期输出**（ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 实测；总线／设备编号与 `wlx` MAC 因机器而异）：

```text
Bus 003 Device 003: ID 0e8d:7612 MediaTek Inc. MT7612U 802.11a/b/g/n/ac Wireless Adapter
usb 3-1: Product: Wireless
usb 3-1: Manufacturer: MediaTek Inc.
mt76x2u 3-1:1.0: ASIC revision: 76120044
mt76x2u 3-1:1.0: ROM patch build: 20141115060606a
mt76x2u 3-1:1.0: Firmware Version: 0.0.00
mt76x2u 3-1:1.0: Build: 1
mt76x2u 3-1:1.0: Build Time: 201507311614____
mt76x2u 3-1:1.0 wlx00c0caxxxxxx: renamed from wlan0
```

出现 `mt76x2u` 行说明驱动认领了你的网卡适配器；固件为 `mt7662.bin` 与 `mt7662_rom_patch.bin`。（如果 `lsusb` 能看到设备但没有 `mt76x2u` 行，运行 `sudo modprobe mt76x2u`。）

## 第 2 步：确认接口

```bash
iw dev
```

**预期输出**（示例；在测试主机上接口名为 `wlx` + MAC）：

```text
phy#0
	Interface wlan0
		ifindex 3
		addr 00:c0:ca:xx:xx:xx
		type managed
```

> **你可能想知道**——*「为什么我的 MAC 是 00:c0:ca:...？」* 因为 `00:c0:ca` 是 **ALFA MAC OUI**——每款 ALFA 网卡适配器都以这三个字节开头。在满是适配器的实验室里识别设备时很方便。

## 第 3 步：连接（managed 模式）

```bash
nmcli device wifi connect "MySSID" password "my-passphrase"
```

**预期输出**：`Device 'wlan0' successfully activated with 'MySSID'.`

## 第 4 步：监听模式（有趣的部分）

```bash
sudo ip link set wlan0 down
sudo iw wlan0 set monitor none
sudo ip link set wlan0 up
iw dev
```

**预期输出**：接口行现在显示 `type monitor`。或者使用 Aircrack-ng 辅助工具：

```bash
sudo airmon-ng start wlan0
```

**预期输出**（仅为示例——我们的测试刻意未使用 `airmon-ng`，改用 `iw`）：

```text
PHY	Interface	Driver		Chipset
phy0	wlan0		mt76x2u		MediaTek Inc. MT7612U
		(mac80211 monitor mode vif enabled for [phy0]wlan0 on [phy0]wlan0mon)
```

注入自测（广播——在任何信道上都安全）：

```bash
sudo aireplay-ng --test wlan0mon
```

**预期输出**：`Injection is working!`；第二轮实测回应率 2.4 GHz 为 73 %、5 GHz 为 90 %（不一定是 30/30）。在测试主机或任何由 NetworkManager 提供网络的桌面机上，切勿执行 `airmon-ng check kill`（会停掉 NetworkManager）；`hcxdumptool` 在网卡刚重插时可以被动捕获；同一次插入跑过多轮监听／AP 后可能停止捕获，重插即可恢复。若先用这张卡连过 Wi-Fi 再切 monitor，请先重新插拔网卡。

## 第 5 步：把它关回去

```bash
sudo airmon-ng stop wlan0mon
sudo systemctl restart NetworkManager
```

## 故障排查

| 症状 | 原因 | 修复 |
|---|---|---|
| `lsusb` 什么都没有 | 供电 / 线缆问题 | 换一个端口、带供电的集线器、另一根线缆——参见[故障排查索引](/alfa-network/troubleshooting/) |
| `lsusb` 正常，没有 `wlan0` | 驱动未加载（非常罕见） | `sudo modprobe mt76x2u`；检查 `dmesg \| grep mt76` |
| `airmon-ng` 报告「monitor mode not supported」 | 内核低于 4.19 | 升级内核 / 操作系统 |
| 监听模式正常但注入失败 | 信道错误 / 无射频信号区域 | `sudo iw wlan0mon set channel 6`；在接入点附近测试 |
| 监听模式只收到单一信道 | 切换前接口曾连上 Wi-Fi | 拔下再重新插上，然后再切换到监听模式 |
| 挂起/恢复后 WLAN 消失 | 某些笔记本上已知的 USB 怪癖 | 恢复后重新插拔网卡适配器 |

## 参考

- [AWUS036ACM 产品页面](/alfa-network/products/awus036acm/)
- [Ubuntu 设置指南](/alfa-network/linux-setup-ubuntu/)和 [Kali 设置指南](/alfa-network/linux-setup-kali/)
- [兼容性矩阵](/alfa-network/linux-compatibility-matrix/)
- 主线驱动源码：Linux 内核树中的 `drivers/net/wireless/mediatek/mt76/mt76x2/`