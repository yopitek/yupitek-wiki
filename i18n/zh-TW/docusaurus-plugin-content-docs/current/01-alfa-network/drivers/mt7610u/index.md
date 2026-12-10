---
id: alfa-driver-mt7610u
title: MT7610U 驅動程式指南（AWUS036ACHM）
sidebar_position: 2
description: MT7610U 晶片深入探討——AWUS036ACHM 使用的內建於核心 mt76x0u 驅動程式，含監聽模式、驗證步驟與疑難排解。
tags: [alfa, 驅動程式, mt7610u, 監聽模式, 核心]
keywords: [MT7610U 驅動程式, AWUS036ACHM, mt76x0u, Linux 監聽模式]
---

# MT7610U 驅動程式指南（AWUS036ACHM）

> **一句話定位（One-liner）**：**MediaTek MT7610U** 是 **AWUS036ACHM** 內部的 1T1R（單串流）雙頻晶片——一款平價 AC600（150 + 433 Mbps）無線網路卡，其 `mt76x0u` 驅動程式**自 4.19 起內建於 Linux 核心**。就像它的老大哥 MT7612U 一樣，在任何現代 Linux 上都是隨插即用。

## 實測：ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17

測試平台：ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17.0-1014-nvidia（第二輪：2026-11-23 至 2026-12-01）。AWUS036ACHM（USB ID `0e8d:7610`，韌體 `mt7610u.bin`）由內建的 `mt76x0u` 驅動，插上即可用，不需 DKMS。實測：monitor 2.4G / 5G ✅；injection 2.4G / 5G 皆 100%；AP 2.4G HT20 / 5G 80 MHz ✅，WPA2 與 WPA3 皆可用；STA+AP ✅（同頻道）、STA+monitor ✅；mesh ✅（2.4 GHz ch1 加入）；IBSS 未驗證（`iw` 有列出，但沒有加入網路）；P2P 未測試（需第二台設備）。第一輪曾需要純 802.11g／802.11a 才能開 AP（已由第二輪取代）；WPA3 需要 `sae_pwe=0` 才能讓 iPhone 7 Plus 連上、active monitor 🟡、handshake 端到端（皆為第一輪；第二輪未擷取 handshake）。

## 實測：x86_64、Ubuntu 24.04.5 LTS、kernel 7.0

- 測試平台：x86_64、Ubuntu 24.04.5 LTS、kernel 7.0（Ubuntu HWE），2026 年 12 月；使用 kernel 內建的 `mt76x0u`，沒有安裝 DKMS 或原廠驅動。
- AWUS036ACHM：隨插即用 ✅；監聽模式 ✅；封包注入 2.4 GHz ✅／5 GHz ✅；AP WPA2 ✅／WPA3 ✅；STA＋監聽同時使用 ✅。
- 資料來源：[ALFA USB 網卡 × Ubuntu 24.04（x86）相容性實測](/alfa-network/ubuntu-x86-compatibility/) 的相容性總表。

## 概念：「小老弟」晶片

MT7612U 是 2×2 無線電，而 MT7610U 是 **1×1**——單一空間串流，所以 5 GHz 上限是 433 Mbps 而不是 867。這正是 AWUS036ACHM 的 AC600（150 + 433 Mbps）規格。你在速度上失去的，在簡潔與價格上贏回來：它是最便宜的 ALFA 無線網路卡，同時仍給你**內建於核心的驅動程式 + 雙頻 + 可用的監聽模式（monitor mode）**。

驅動程式位於同一個主線 `mt76` 家族（`drivers/net/wireless/mediatek/mt76/mt76x0/`），所以體驗與 MT7612U 完全相同：

- 插上 → 介面出現。不需要安裝。
- 沒有 DKMS → 核心更新後沒有需要維護的東西。
- 透過標準 `mac80211` 工具支援監聽模式 + 注入。

```mermaid
flowchart LR
    A["AWUS036ACHM plugged in"] --> B["USB core sees 0e8d:7610"]
    B --> C["mt76x0u driver binds (in-kernel)"]
    C --> D["wlan0 appears"]
    D --> E["Managed mode: connect to AP"]
    E --> F["airmon-ng start wlan0 → wlan0mon"]
```

## 前置需求

- [ ] 核心 **4.19 或更新**的 Linux
- [ ] `sudo` 權限
- [ ] AWUS036ACHM（或任何 MT7610U dongle）

## 步驟 1：驗證驅動程式

```bash
lsusb | grep 0e8d:7610
sudo dmesg | grep mt76x0u | tail -3
```

**預期輸出**（ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 實測；匯流排／裝置編號與 `wlx` MAC 會因機器而異）：

```text
Bus 003 Device 005: ID 0e8d:7610 MediaTek Inc. WiFi
mt76x0u 3-1:1.0: ASIC revision: 76100002 MAC revision: 76502000
mt76x0u 3-1:1.0 wlx00c0caxxxxxx: renamed from wlan0
```

如果 `lsusb` 看得到裝置但沒有 `mt76x0u` 行：`sudo modprobe mt76x0u`。

## 步驟 2：確認介面

```bash
iw dev
```

**預期輸出**（範例；在測試主機上介面名稱為 `wlx` + MAC）：

```text
phy#0
	Interface wlan0
		ifindex 3
		addr 00:c0:ca:xx:xx:xx
		type managed
```

## 步驟 3：連線

```bash
nmcli device wifi connect "MySSID" password "my-passphrase"
```

**預期輸出**：`Device 'wlan0' successfully activated with 'MySSID'.`

> 在相同距離下，預期吞吐量大約是 AWUS036ACM 的**一半**——這就是 1×1 無線電。對課堂練習、做筆記與輕量擷取來說完全沒問題。

## 步驟 4：監聽模式

```bash
sudo ip link set wlan0 down
sudo iw wlan0 set monitor none
sudo ip link set wlan0 up
iw dev
```

**預期輸出**：`type monitor`。或使用 Aircrack-ng 的輔助工具：

```bash
sudo airmon-ng start wlan0
```

> 在測試主機或任何由 NetworkManager 提供網路的桌機上，**請勿執行 `airmon-ng check kill`**；只對該網卡的 `wlx...` 介面使用 `iw`。

注入檢查：

```bash
sudo aireplay-ng --test wlan0mon
```

**預期輸出**：`Injection is working!`；第二輪本機實測 2.4G 與 5G 回應率皆為 100%。

## 步驟 5：恢復正常

```bash
sudo airmon-ng stop wlan0mon
sudo systemctl restart NetworkManager
```

## 疑難排解

| 症狀 | 原因 | 修復 |
|---|---|---|
| 不在 `lsusb` 中 | 電源 / 傳輸線 | 不同的連線埠、供電 hub——[疑難排解索引](/alfa-network/troubleshooting/) |
| 沒有介面 | 驅動程式未載入 | `sudo modprobe mt76x0u`；檢查 `dmesg \| grep mt76` |
| 5 GHz 吞吐量卡在 ~150 Mbps | 這就是 1×1 硬體限制 | 不是 bug——5 GHz 連結速率最高 433 Mbps，實際約 150–250 Mbps |
| 監聽模式被拒絕 | 核心 < 4.19 | 升級核心 / 作業系統 |
| 注入測試失敗 | 頻道無訊號 / RF 區域 | `sudo iw wlan0mon set channel 6`，在 AP 附近測試 |

## 參考資料

- [AWUS036ACHM 產品頁面](/alfa-network/products/awus036achm/)
- [Ubuntu 設定指南](/alfa-network/linux-setup-ubuntu/) 與 [Kali 設定指南](/alfa-network/linux-setup-kali/)
- [相容性矩陣](/alfa-network/linux-compatibility-matrix/)
- 主線驅動程式原始碼：Linux 核心樹中的 `drivers/net/wireless/mediatek/mt76/mt76x0/`