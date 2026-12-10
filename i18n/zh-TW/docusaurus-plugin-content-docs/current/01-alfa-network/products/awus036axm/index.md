---
id: alfa-product-awus036axm
title: ALFA AWUS036AXM——Wi-Fi 6E AXE3000 + 藍牙 5.2
sidebar_position: 12
description: ALFA AWUS036AXM——Wi-Fi 6E MT7921AUN AXE3000 三頻無線網路卡，含藍牙 5.2、USB 3.2 與內建於核心的 mt7921u 驅動程式。已在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 實測——2.4／5／6 GHz AP、WPA3 與藍牙 5.2 可用；監聽模式與封包注入在 ARM 平台（kernel 6.17）上未驗證，在 Ubuntu 24.04 x86（kernel 7.0）上實測通過。
tags: [alfa, 無線網路卡, mt7921au, wifi-6, 藍牙, ax3000]
keywords: [AWUS036AXM, MT7921AUN, AX3000, 藍牙 5.2 無線網路卡, 內建於核心 WiFi 6]
---

# ALFA AWUS036AXM——Wi-Fi 6E AXE3000 + 藍牙 5.2

> **一句話定位（Quick Summary）**：**AWUS036AXM** 是 ALFA 的 **Wi-Fi 6E** 三頻 dongle——一支 **MT7921AUN AXE3000** 無線網路卡（2.4 / 5 / 6 GHz，與 AXML 使用相同的 `mt7921u` 驅動程式），含 **藍牙 5.2**、USB 3.2、兩支天線，以及**內建於核心的驅動程式**（自 Linux 5.18 起的 `mt7921u`）。已在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 實測（第二輪）：2.4 GHz、5 GHz（80 MHz）與 6 GHz（HE20）AP、三個頻段的 WPA3 交握、藍牙 5.2 與 STA + AP 皆可用。**只有 6 GHz HE20 證實 WPA3 + Wi-Fi 6（HE）**——2.4 與 5 GHz 時手機以 HT／VHT 速率連線。**監聽模式與封包注入：ARM 平台（kernel 6.17）未驗證**（monitor 收得到訊框，但收不到 beacon）；**Ubuntu 24.04 x86（kernel 7.0）：實測通過**（見 [x86 實測頁](/alfa-network/ubuntu-x86-compatibility/)）。僅限在自有或已授權的網路使用。

## 規格總覽 (Spec overview)

| 項目 | 規格 |
|---|---|
| 晶片 | MediaTek MT7921AUN（與 AXML 的 MT7921AUN 屬同一個 `mt7921u` 驅動程式家族） |
| Wi-Fi 等級 | Wi-Fi 6E，AXE3000 等級——最高 600 / 1200 / 1200 Mbps（2.4 / 5 / 6 GHz），依 ALFA 規格表 |
| 介面 | USB 3.2（經 USB 2.0 OTG 線測試，480M；USB 3 未驗證） |
| 頻段 | 2.4 + 5 + 6 GHz（三個頻段皆已在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 以 AP 實測；x86_64、Ubuntu 24.04.5 LTS、kernel 7.0：AP 實測通過；6 GHz AP：AXM 在 6 GHz 20 MHz 可以連上，80 MHz 時手機看不到網路） |
| 天線 | 2 × 外接 5 dBi，RP-SMA |
| 藍牙 | **BT 5.2**（已測試：HCI version 11） |
| MIMO | 2×2 |
| Linux 驅動程式 | `mt7921u`——**自 5.18 起內建於核心** |
| 監聽模式 | ARM 平台（kernel 6.17）：未驗證（monitor 收得到訊框，但收不到 beacon）；Ubuntu 24.04 x86（kernel 7.0）：實測通過（2.4／5 GHz 皆收得到 beacon） |
| 封包注入 | ARM 平台（kernel 6.17）：未驗證（monitor 收不到 beacon，測試無法開始）；Ubuntu 24.04 x86（kernel 7.0）：實測通過（2.4／5 GHz 皆 30/30） |

## 實測：ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17

**測試環境**：ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel `6.17.0-1014-nvidia`。第二輪：2026-11-23 至 2026-12-01，測試裝置為 iPhone。標示（第一輪）的項目來自探索性的第一輪（2026-11-16 至 2026-11-20），第二輪沒有重跑。

| 項目 | 結果 |
|---|---|
| 晶片 | MediaTek MT7921AUN |
| USB ID | `0e8d:7961` |
| 核心驅動程式 | `mt7921u`（內建於核心） |
| 韌體 | `WIFI_RAM_CODE_MT7961`（linux-firmware） |
| 是否需要 DKMS | 否（kernel ≥ 5.18 不需要） |

| 功能 | 2.4 GHz | 5 GHz | 6 GHz |
|---|---|---|---|
| Monitor | Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證 | Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證 | — |
| Injection | Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證 | Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證 | — |
| AP 熱點 | ✅（HT20） | ✅（80 MHz） | ✅ HE20（iPhone 15 Pro，HE-MCS 11，2 串流）；HE80：AP 可啟動，手機用戶端未驗證（ARM 平台，kernel 6.17）；Ubuntu 24.04 x86（kernel 7.0）：AXM 在 6 GHz 20 MHz 可以連上，80 MHz 時手機看不到網路 |
| WPA3-SAE（AP 端） | ✅（用戶端為 HT 速率） | ✅（用戶端為 VHT 速率） | ✅ HE20——**唯一證實 WPA3 + Wi-Fi 6（HE）的頻段** |

| 進階功能 | 結果 |
|---|---|
| WPA2 下的 Wi-Fi 6（HE）AP | ✅ 用戶端以 HE 連線 |
| WPA3 用戶端 | 未測試 |
| iPhone 7 Plus 需要 `sae_pwe=0` | 第一輪需要（第一輪） |
| 藍牙 | ✅ 藍牙 5.2（HCI version 11）；WiFi 與藍牙可共存 |
| WPA handshake 擷取 | 未驗證（第二輪未擷取 handshake；第一輪無法進行注入；注入：Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證） |
| VIF | ✅ STA + AP；🟡 STA + monitor 可建立；監聽：Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證 |
| Active monitor | 🟡 `iw` 接受設定，ACK 未驗證（第一輪） |
| IBSS（Ad-hoc） | ❌ `iw` 沒有列出 |
| Mesh（802.11s） | ❌ `iw` 沒有列出 |
| Mesh（802.11s） | N/A |
| Wi-Fi Direct（P2P） | 未測試（需第二台設備） |

在你自己的機器上驗證：

```bash
lsusb | grep 0e8d:7961
sudo dmesg | grep mt7921u | tail -3
iw phy $(cat /sys/class/net/$(ls /sys/class/net | grep '^wlx' | head -1)/phy80211/name) info | sed -n '/Supported interface modes/,/Band 1/p'
iw dev
```

完整測試報告：[AWUS036AXM 於 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 的實測報告](https://yupitek.com/zh-tw/blog/awus036axm-asus-gx10-ubuntu-test-report/)。

**備註**：
- 監聽模式與注入：在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上，這張卡在監聽模式收得到訊框但收不到 beacon，因此 `aireplay-ng --test` 無法開始。這是本機上的觀察，**不代表**這張卡不能做監聽或注入；兩者在此都未驗證。`hcxdumptool` 的情況相同（0 個 beacon）。在 Ubuntu 24.04 x86（kernel 7.0）上，監聽模式與注入都實測通過（`aireplay-ng --test` 2.4 與 5 GHz 皆 30/30）。
- WPA3：2.4、5、6 GHz 都完成交握。2.4 與 5 GHz 即使 AP 開啟 HE，手機仍以 HT／VHT 速率連線，所以不能解讀為「WPA3 全頻段 HE」。
- 6 GHz：已驗證 HE20 搭配 WPA3（iPhone 15 Pro，HE-MCS 11，2 串流）。6 GHz 80 MHz 時 AP 可啟動，但手機用戶端未驗證（ARM 平台，kernel 6.17）。Ubuntu 24.04 x86（kernel 7.0）：AXM 在 6 GHz 20 MHz 可以連上，80 MHz 時手機看不到網路。不宣稱 160 MHz。
- 實測 USB 連線：經 USB-A 母轉 USB-C 公 OTG 線為 480M；這張卡是 USB 3 接頭，USB 3 未驗證。不宣稱吞吐量數字與發射功率。
- Kali 與 NetHunter：未實機測試。
- 若你目前就需要注入或 handshake 擷取，請選擇已驗證注入的卡（見[比較頁](/alfa-network/wifi-adapter-comparison/)）。

## 總覽

就速度與功能而言，AXM 是備受喜愛的 [AWUS036ACM](/alfa-network/products/awus036acm/) 的現代接班人——MediaTek 無線電、內建驅動程式、沒有 DKMS 的麻煩——但整整升級了一個世代：**AX3000** 速度（5 GHz 最高 1200 Mbps，依 ALFA 規格表）、同一支 USB 裝置上的**藍牙 5.2**，以及更新的無線電。

就日常 Linux 使用而言，它的吸引力和 ACM 相同：作為用戶端或 AP 無線網路卡，**它就是能用**。驅動程式在核心裡（5.18+）、三個頻段的 AP、WPA3 與藍牙 5.2 都已測試，而且 WiFi 與藍牙共用同一個 USB 連接埠。不過，若你的資安課程需要注入，請注意監聽模式與注入在 ARM 平台（kernel 6.17）上未驗證——在 ARM 平台上請改用已驗證注入的卡，例如 ACM 或 Realtek 的卡；在 Ubuntu 24.04 x86（kernel 7.0）上，AXM 的監聽與注入已實測通過。

## 安裝與驅動程式

自 5.18 起內建於核心——不需要編譯。請見 [MT7921AUN 驅動程式頁面](/alfa-network/drivers/mt7921aun/)。驗證：

```bash
lsusb | grep -i mediatek
iw dev
bluetoothctl list
```

**預期輸出**：`lsusb` 中的 MT7921U 那一行，以及 `iw dev` 中的一個介面。`bluetoothctl list` 中會出現一個藍牙控制器（藍牙可能需要 `sudo modprobe btusb`）；第二輪實測為藍牙 5.2（HCI version 11）。

```mermaid
flowchart LR
    A["AWUS036AXM"] --> B["In-kernel mt7921u (kernel >= 5.18)"]
    B --> C["Wi-Fi 6E interface"]
    B --> D["Bluetooth 5.2"]
```

## 進階使用

### 最高速連線 + 藍牙配對（我們未測試）

```bash
nmcli device wifi connect "MySSID" password "my-passphrase"
bluetoothctl
power on
scan on
pair <MAC>
```

**預期輸出**：Wi-Fi 已啟用；你的藍牙裝置顯示 `Pairing successful`。AXM 上的用戶端連線與藍牙配對都未測試（第二輪測試了藍牙控制器與 WiFi + 藍牙共存）。

### 監聽模式（ARM 平台 kernel 6.17 未驗證；Ubuntu 24.04 x86 kernel 7.0 實測通過）

```bash
IF=$(ls /sys/class/net | grep '^wlx' | head -1)
sudo nmcli dev set $IF managed no
sudo ip link set dev $IF down
sudo iw dev $IF set type monitor
sudo ip link set dev $IF up
sudo iw dev $IF set channel 36
sudo timeout 8 tcpdump -l -i $IF -nn -e -c 200
```

**預期輸出**：在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上收得到訊框但收不到 beacon，因此監聽模式與注入在本機上未驗證。在 Ubuntu 24.04 x86（kernel 7.0）上，2.4 與 5 GHz 都收得到 beacon，監聽與注入皆實測通過。

## 相容性

| 平臺 | 支援 | 注意事項 |
|---|---|---|
| ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 | ✅ AP（2.4 / 5 / 6 GHz）／ WPA3 ／藍牙已實測 | 監聽與注入：Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證 |
| Ubuntu 24.04 x86（kernel 7.0） | ✅ 監聽與注入實測通過 | 監聽：2.4／5 GHz 皆收得到 beacon；注入：2.4／5 GHz 皆 30/30；見 [x86 實測頁](/alfa-network/ubuntu-x86-compatibility/) |
| Ubuntu / Kali（其他版本） | ✅ 內建於核心（kernel 5.18+） | 我們未測試 |
| NetHunter / Android | 未測試 | 手機上需要 5.18+ 的 kernel |
| Windows | 我們未測試 | ALFA 官方驅動程式 |
| Raspberry Pi / Jetson（JetPack 6） | 我們未測試 | 內建於核心驅動；僅在 Ubuntu 24.04（ARM 測試平台與 x86 筆電）上實測 |

## 疑難排解

| 症狀 | 原因 | 修復 |
|---|---|---|
| 在 Ubuntu 20.04 上偵測不到 | Kernel < 5.18 | 升級作業系統／kernel |
| 看得到裝置但沒有介面 | 缺少韌體 | `sudo apt install linux-firmware`；重新插拔 |
| 沒有藍牙 | 未載入 `btusb` | `sudo modprobe btusb` |
| 手機看不到 AP 的 SSID | 切過監聽模式後 `iw` 回報 TX 功率為 3 dBm（第一輪） | 拔下再插回，或把手機靠近 |
| 注入／deauth 找到 0 個 AP | 在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上 monitor 收不到 beacon（未驗證）；在 Ubuntu 24.04 x86（kernel 7.0）上注入實測通過 | 在 ARM 平台上注入請改用已驗證注入的卡（ACM、ACHM、ACH、ACS、EACS、AX、AXER） |

## 相關資源

- [MT7921AUN 驅動程式頁面](/alfa-network/drivers/mt7921aun/)
- [AWUS036AXML](/alfa-network/products/awus036axml/)——同晶片，採用 USB-C 接頭（第二輪待測）
- [AWUS036AX](/alfa-network/products/awus036ax/)——較便宜、注入可用的 AX1800 替代款
- [Ubuntu 設定指南](/alfa-network/linux-setup-ubuntu/) / [Kali 設定指南](/alfa-network/linux-setup-kali/)
- [無線網路卡比較](/alfa-network/wifi-adapter-comparison/)
