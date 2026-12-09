---
id: alfa-driver-mt7612u
title: MT7612U 驅動程式指南（AWUS036ACM）
sidebar_position: 1
description: MT7612U 晶片深入探討——AWUS036ACM 使用的內建於核心 mt76x2u 驅動程式，含監聽模式、驗證步驟與疑難排解。
tags: [alfa, 驅動程式, mt7612u, 監聽模式, 核心]
keywords: [MT7612U 驅動程式, AWUS036ACM, mt76x2u, Linux 監聽模式]
---

# MT7612U 驅動程式指南（AWUS036ACM）

> **一句話定位（One-liner）**：**MediaTek MT7612U** 是 **AWUS036ACM** 內部的晶片——它的 `mt76x2u` 驅動程式**自版本 4.19 起內建於 Linux 核心**。光是這個事實就讓 ACM 成為 Linux 上摩擦最小的 ALFA 無線網路卡：不需要安裝、不需要 DKMS、不需要維護。

## 實測：ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17

測試平台：ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17.0-1014-nvidia（第二輪：2026-11-23 至 2026-12-01）。AWUS036ACM（USB ID `0e8d:7612`）由內建的 `mt76x2u` 驅動，插上即可用，不需 DKMS。實測：monitor 2.4G / 5G ✅；injection 2.4G 73%、5G 90%；AP 5G（80 MHz）✅（WPA2 與 WPA3）；2.4G 只有 WPA3 AP 連上（手機沒有連上 WPA2 AP）；STA+AP（同頻道）、STA+monitor ✅；IBSS ❌（可切換模式，但沒有加入網路）；mesh 🟡（單機啟動，雙機未測試）；AP+monitor VIF ✅、active monitor 🟡（可設定，ACK 未驗證）、handshake 端到端（皆為第一輪；第二輪未擷取 handshake）；P2P 未測試（需第二台設備）。

## 實測：x86_64、Ubuntu 24.04.5 LTS、kernel 7.0

- 測試平台：x86_64、Ubuntu 24.04.5 LTS、kernel 7.0（Ubuntu HWE），2026 年 12 月；使用 kernel 內建的 `mt76x2u`，沒有安裝 DKMS 或原廠驅動。
- AWUS036ACM：隨插即用 ✅；監聽模式 ✅；封包注入 2.4 GHz ✅／5 GHz ✅；AP WPA2 ✅／WPA3 ✅；STA＋監聽同時使用 ✅。
- 資料來源：[ALFA USB 網卡 × Ubuntu 24.04（x86）相容性實測](/alfa-network/ubuntu-x86-compatibility/) 的相容性總表。

## 概念：「內建於核心」對 MT7612U 意味著什麼

MT7612U 是一顆 **2T2R**（2 傳 / 2 收）雙頻 802.11ac 無線電——就是 AC1200 規格中的「300 + 867 Mbps」。因為 MediaTek 把驅動程式上游到主線核心（`drivers/net/wireless/mediatek/mt76/`），每個 Linux 發行版都隨附預先編譯。

對學生來說，實際影響非常大：

- **Ubuntu / Kali / Debian / Fedora**：插上 → `wlan0` 就存在。零指令。
- **沒有 DKMS**：核心更新時沒有需要重建的東西。無線網路卡不會像 Realtek DKMS 模組那樣「升級後壞掉」。
- **監聽模式（monitor mode）+ 封包注入（packet injection）**透過標準 `mac80211` 介面運作——不需要特殊工具。

```mermaid
flowchart LR
    A["AWUS036ACM plugged in"] --> B["USB core sees 0e8d:7612"]
    B --> C["mt76x2u driver binds (in-kernel)"]
    C --> D["wlan0 appears"]
    D --> E["iw dev shows type managed"]
    E --> F["airmon-ng start wlan0 → wlan0mon"]
```

## 前置需求

- [ ] 核心 **4.19 或更新**的 Linux（`uname -r`；本機以 Ubuntu 24.04 + kernel 6.17.0-1014-nvidia 實測）
- [ ] `sudo` 權限
- [ ] AWUS036ACM（或任何 MT7612U dongle）

## 步驟 1：驗證驅動程式已載入

插上無線網路卡並檢查：

```bash
lsusb | grep 0e8d:7612
sudo dmesg | grep -E 'mt76x2u|usb .*: (Product|Manufacturer)' | tail -8
```

**預期輸出**（ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 實測；匯流排／裝置編號與 `wlx` MAC 會因機器而異）：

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

出現 `mt76x2u` 的行代表驅動程式認領了你的無線網路卡；韌體為 `mt7662.bin` 與 `mt7662_rom_patch.bin`。（如果 `lsusb` 看得到裝置但沒有 `mt76x2u` 行，執行 `sudo modprobe mt76x2u`。）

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

> **你可能會想問**——*「為什麼我的 MAC 是 00:c0:ca:...？」* 因為 `00:c0:ca` 是 **ALFA MAC OUI**——每支 ALFA 無線網路卡都以這三個位元組開頭。在塞滿 dongle 的實驗室裡識別無線網路卡時很方便。

## 步驟 3：連線（managed 模式）

```bash
nmcli device wifi connect "MySSID" password "my-passphrase"
```

**預期輸出**：`Device 'wlan0' successfully activated with 'MySSID'.`

## 步驟 4：監聽模式（有趣的部分）

```bash
sudo ip link set wlan0 down
sudo iw wlan0 set monitor none
sudo ip link set wlan0 up
iw dev
```

**預期輸出**：介面那一行現在顯示 `type monitor`。或者使用 Aircrack-ng 輔助工具：

```bash
sudo airmon-ng start wlan0
```

> 在測試主機或任何由 NetworkManager 提供網路的桌機上，**請勿執行 `airmon-ng check kill`**（會停掉 NetworkManager）。

**預期輸出**（僅為範例——我們的測試刻意未使用 `airmon-ng`，改用 `iw`）：

```text
PHY	Interface	Driver		Chipset
phy0	wlan0		mt76x2u		MediaTek Inc. MT7612U
		(mac80211 monitor mode vif enabled for [phy0]wlan0 on [phy0]wlan0mon)
```

注入自我測試（廣播——在任何頻道上都安全）：

```bash
sudo aireplay-ng --test wlan0mon
```

**預期輸出**：`Injection is working!`；第二輪本機實測 2.4G 為 73%、5G 為 90%（依頻道與距離而異）。5G 注入前先 `sudo iw reg set US`，測完還原。

## 步驟 5：把它關掉

```bash
sudo airmon-ng stop wlan0mon
sudo systemctl restart NetworkManager
```

## 疑難排解

| 症狀 | 原因 | 修復 |
|---|---|---|
| `lsusb` 什麼都沒顯示 | 電源 / 傳輸線問題 | 試另一個連線埠、供電 hub、另一條傳輸線——請見[疑難排解索引](/alfa-network/troubleshooting/) |
| `lsusb` 正常，沒有 `wlan0` | 驅動程式未載入（非常罕見） | `sudo modprobe mt76x2u`；檢查 `dmesg \| grep mt76` |
| `airmon-ng` 回報「monitor mode not supported」 | 核心比 4.19 舊 | 升級你的核心 / 作業系統 |
| 監聽模式可用但注入失敗 | 頻道錯誤 / 無 RF 區域 | `sudo iw wlan0mon set channel 6`；在 AP 附近測試 |
| 監聽模式只收到單一頻道 | 切換前介面曾連上 Wi-Fi | 拔下再重新插上，然後再切換到監聽模式 |
| 暫停/恢復後 WLAN 消失 | 某些筆電上已知的 USB 怪癖 | 恢復後拔下/重新插上無線網路卡 |

## 參考資料

- [AWUS036ACM 產品頁面](/alfa-network/products/awus036acm/)
- [Ubuntu 設定指南](/alfa-network/linux-setup-ubuntu/) 與 [Kali 設定指南](/alfa-network/linux-setup-kali/)
- [相容性矩陣](/alfa-network/linux-compatibility-matrix/)
- 主線驅動程式原始碼：Linux 核心樹中的 `drivers/net/wireless/mediatek/mt76/mt76x2/`