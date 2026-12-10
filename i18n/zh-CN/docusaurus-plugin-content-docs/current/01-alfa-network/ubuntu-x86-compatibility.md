---
slug: ubuntu-x86-compatibility
id: alfa-ubuntu-x86-compatibility
title: ALFA USB 网卡 × Ubuntu 24.04（x86）兼容性实测
sidebar_position: 3.5
description: 9 款 ALFA USB 无线网卡在 x86 笔记本电脑 + Ubuntu 24.04.5 + kernel 7.0 上的实测结果：驱动、即插即用、监听、数据包注入、AP（WPA2／WPA3）、STA＋监听，以及两个常见问题的解法。
tags: [alfa, ubuntu, 兼容性, x86, 驱动程序]
keywords: [ALFA Ubuntu 24.04, ALFA x86, kernel 7.0, mt76x2u, mt7921u, rtw88, rtw89, 监听模式, 数据包注入]
---

# ALFA USB 网卡 × Ubuntu 24.04（x86）兼容性实测

> **结论先行**：9 款 ALFA USB 无线网卡在 **x86 笔记本电脑（Intel Core i5）＋ Ubuntu 24.04.5 ＋ kernel 7.0** 上，全部由 **kernel 内建驱动程序**支持，插上就能用，不需要安装 DKMS 或原厂驱动。9 款的监听模式、数据包注入（2.4 GHz 与 5 GHz）、AP（WPA2 与 WPA3）都实测通过。使用时有两件事要注意，见文末「常见问题与解法」。

> **合法使用声明**：监听模式与数据包注入只能用于已取得授权的测试，或你自己的网络。

## 测试环境

| 项目 | 内容 |
|---|---|
| 主机 | x86 笔记本电脑（Intel Core i5） |
| 作业系统 | Ubuntu 24.04.5 LTS |
| kernel | 7.0（Ubuntu HWE） |
| 驱动程序 | 全部是 kernel 内建，没有安装 DKMS 或原厂驱动 |
| 接法 | USB-A 头的网卡直接插笔记本电脑 USB-A；USB-C 网卡用 ALFA 原厂 USB-C 对 USB-A 线；AWUS036ACHM 用 USB-A 对 mini-USB 线 |
| 测试期间 | 2026 年 12 月 |

## 兼容性总表

图例：✅ 实测通过、❌ 不支持、— 驱动程序未声明此功能。

| 型号 | 驱动程序（kernel 内建） | 即插即用 | 监听模式 | 数据包注入（2.4G／5G） | AP（WPA2／WPA3） | STA＋监听同时使用 |
|---|---|---|---|---|---|---|
| [AWUS036ACM](https://yupitek.com/zh-cn/products/alfa/awus036acm/) | `mt76x2u` | ✅ | ✅ | ✅／✅ | ✅／✅ | ✅ |
| [AWUS036ACH](https://yupitek.com/zh-cn/products/alfa/awus036ach/) | `rtw88_8812au` | ✅ | ✅ | ✅／✅ | ✅／✅ | ✅ |
| [AWUS036AXM](https://yupitek.com/zh-cn/products/alfa/awus036axm/) | `mt7921u` | ✅ | ✅（注 1） | ✅／✅（注 1） | ✅／✅ | ✅（注 4） |
| [AWUS036AXML](https://yupitek.com/zh-cn/products/alfa/awus036axml/) | `mt7921u` | ✅ | ✅（注 1） | ✅／✅（注 1） | ✅／✅ | ✅（注 2） |
| [AWUS036AX](https://yupitek.com/zh-cn/products/alfa/awus036ax/) | `rtw89_8852bu` | ✅ | ✅ | ✅／✅ | ✅／✅ | ✅ |
| [AWUS036AXER](https://yupitek.com/zh-cn/products/alfa/awus036axer/) | `rtw89_8852bu` | ✅ | ✅ | ✅／✅ | ✅／✅ | ✅ |
| [AWUS036EACS](https://yupitek.com/zh-cn/products/alfa/awus036eacs/) | `rtw88_8821cu` | ✅ | ✅ | ✅／✅ | ✅／✅ | ✅ |
| [AWUS036ACHM](https://yupitek.com/zh-cn/products/alfa/awus036achm/) | `mt76x0u` | ✅ | ✅ | ✅／✅ | ✅／✅ | ✅ |
| [AWUS036ACS](https://yupitek.com/zh-cn/products/alfa/awus036acs/) | `rtw88_8821au` | ✅ | ✅ | ✅／✅ | ✅／✅ | ✅ |

- **注 1**：AWUS036AXM／AXML 的监听模式与数据包注入：**Ubuntu 24.04 x86（kernel 7.0）：实测通过；ARM 平台（kernel 6.17）：未验证**。
- **注 2**：AWUS036AXML 的 STA＋监听：监听可以正常收包；其中一次测试 STA 连接的 ping 没有回应，另一次重测正常。
- **注 4**：AWUS036AXM 的 STA＋监听：第一次执行时，经 STA 连接的 ping 3 次回复 0 次；重插网卡后补测 3 次回复 3 次；原因未确定。
- AWUS036AXM／AXML 另外实测了 6 GHz AP：AXML 在 6 GHz（20 MHz 与 80 MHz）都能让手机连上；AXM 在 6 GHz 20 MHz 可以连上，80 MHz 时手机看不到网络。
- 「STA＋AP 同时使用」只有部分型号的驱动程序支持，本页不列。

## 5 GHz 速率（单次实测，只供参考）

以下是 iperf3 在 5 GHz 80 MHz 带宽下、下载／上传 3 次的中位数（Mbit/s）。**条件：近距离、单次实测**；数字受空间串流数（1×1 或 2×2）与 USB 速度（USB 2.0 或 3.0）影响很大，不代表各型号的规格上限。

| 型号 | 空间串流 | 实测 USB | 下载／上传（Mbit/s） |
|---|---|---|---|
| AWUS036AXM | 2×2 | USB 3.0 | 748／603 |
| AWUS036AXML | 2×2 | USB 3.0 | 720／603 |
| AWUS036ACH | 2×2 | USB 3.0 | 426／420 |
| AWUS036ACM | 2×2 | USB 3.0 | 354／360 |
| AWUS036AXER | 2×2 | USB 2.0（注 3） | 292／265 |
| AWUS036AX | 2×2 | USB 2.0（注 3） | 289／259 |
| AWUS036EACS | 1×1 | USB 2.0 | 233／223 |
| AWUS036ACHM | 1×1 | USB 2.0 | 233／148 |
| AWUS036ACS | 1×1 | USB 2.0 | 204／176 |

- **注 3**：AWUS036AX／AXER 在 Linux 内建 `rtw89` 驱动程序下以 USB 2.0 运作；是否能切换到 USB 3、原厂驱动程序下的速度，未验证。

## 常见问题与解法

### 1. 连过 Wi-Fi 之后切到监听模式，频道可能卡住

**症状**：网卡先连过一般 Wi-Fi（STA 模式），之后即使已经断线，切到监听模式并设定频道，指令显示成功，但实际上只收得到原本连接那个频道的数据包。

**解法**：重新加载驱动程序（或把网卡拔掉再插回）。只卸载网卡本身的驱动程序模组，不要动其他模组：

```bash
# 以 AWUS036ACM（mt76x2u）为例；其他型号请换成上表的驱动程序名称
sudo rmmod mt76x2u
sudo modprobe mt76x2u
# 确认网卡接口回来了
iw dev
```

重新加载时，kernel 会重新初始化 USB 装置，效果接近插拔。我们实测 `mt76x2u`、`mt7921u`、`mt76x0u`、`rtw88_8821cu`、`rtw88_8821au`、`rtw89_8852bu` 用这个方法都能恢复；`rtw88_8812au`（AWUS036ACH）还没验证，建议直接插拔。

### 2. 开 AP 前，先让 NetworkManager 不要管理这张网卡

**症状**：用 hostapd 开 AP，程序显示已启动，但手机看不到这个网络。

**原因**：开 AP 前，NetworkManager 可能已经自动让这张网卡连上某个 Wi-Fi。

**解法**：开 AP 前，先让 NetworkManager 不要管理这张网卡，否则 AP 可能无法正常发送信号。

```bash
# 把 wlxXXXXXXXXXXXX 换成你的网卡接口名称（用 iw dev 查询）
sudo nmcli device set wlxXXXXXXXXXXXX managed no
# 确认没有连着任何网络，应显示 Not connected.
iw dev wlxXXXXXXXXXXXX link
```

如果网卡已经被自动连接过，建议先把网卡拔掉再插回，再执行上面的指令后开 AP。测完要恢复一般使用时，执行 `sudo nmcli device set wlxXXXXXXXXXXXX managed yes`。

## 延伸阅读

- [ALFA Linux 兼容性矩阵](./linux-compatibility-matrix.md)
- [ALFA 无线网络卡比较](./wifi-adapter-comparison.md)

---

实测结果只代表上述环境；规格以各型号产品页为准：
[AWUS036ACM](https://yupitek.com/zh-cn/products/alfa/awus036acm/)、
[AWUS036ACH](https://yupitek.com/zh-cn/products/alfa/awus036ach/)、
[AWUS036AXM](https://yupitek.com/zh-cn/products/alfa/awus036axm/)、
[AWUS036AXML](https://yupitek.com/zh-cn/products/alfa/awus036axml/)、
[AWUS036AX](https://yupitek.com/zh-cn/products/alfa/awus036ax/)、
[AWUS036AXER](https://yupitek.com/zh-cn/products/alfa/awus036axer/)、
[AWUS036EACS](https://yupitek.com/zh-cn/products/alfa/awus036eacs/)、
[AWUS036ACHM](https://yupitek.com/zh-cn/products/alfa/awus036achm/)、
[AWUS036ACS](https://yupitek.com/zh-cn/products/alfa/awus036acs/)。
