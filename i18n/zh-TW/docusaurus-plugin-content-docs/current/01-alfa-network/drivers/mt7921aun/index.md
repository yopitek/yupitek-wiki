---
id: alfa-driver-mt7921aun
title: MT7921AUN 驅動程式指南（AWUS036AXM / AWUS036AXML）
sidebar_position: 3
description: MT7921AUN 晶片深入探討——AWUS036AXM 與 AWUS036AXML（Wi-Fi 6E）背後的內建於核心 mt7921u 驅動程式，含核心需求、2.4／5／6 GHz AP、藍芽，以及監聽模式與封包注入在 ARM 平台（kernel 6.17）上未驗證、在 Ubuntu 24.04 x86（kernel 7.0）上實測通過的說明。
tags: [alfa, 驅動程式, mt7921aun, wifi-6e, 藍芽, 核心]
keywords: [MT7921AUN 驅動程式, mt7921u, AWUS036AXML, Linux Wi-Fi 6E, AWUS036AXM]
---

# MT7921AUN 驅動程式指南（AWUS036AXM / AWUS036AXML）

> **一句話定位（One-liner）**：**MediaTek MT7921AUN** 驅動 **AWUS036AXM** 與 **AWUS036AXML**（兩者皆為 Wi-Fi 6E、含 6 GHz 頻段的 AXE3000），共用 `mt7921u` 驅動程式。它的 `mt7921u` 驅動程式**自核心 5.18 起進入主線**——備受喜愛的 MT7612U 的現代繼任者，也是這個產品線在 Linux 上通往 6 GHz 的路徑。在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上，AXM 的 2.4／5／6 GHz AP、WPA3 與藍芽 5.2 已實測（第二輪），AXML 的 6 GHz AP 與藍芽在第一輪實測；**監聽模式與封包注入：ARM 平台（kernel 6.17）未驗證**（monitor 收得到訊框，但收不到 beacon）；**Ubuntu 24.04 x86（kernel 7.0）：實測通過**（2.4／5 GHz 注入皆 30/30，見 [x86 實測頁](/alfa-network/ubuntu-x86-compatibility/)）。

## 實測：ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17

測試平台：ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17.0-1014-nvidia。AXM：第二輪（2026-11-23 至 2026-12-01）。AXML：第一輪結果（2026-11-16 至 2026-11-20）；第二輪待測。兩張卡皆由內建的 `mt7921u` 驅動（USB ID `0e8d:7961`），插上即可用，不需 DKMS。

| 項目 | AWUS036AXM（第二輪） | AWUS036AXML（第一輪；第二輪待測） |
|---|---|---|
| Monitor 2.4G / 5G | Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證 | Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證 |
| Injection 2.4G / 5G | Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證 | Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證 |
| AP 2.4G / 5G | ✅ HT20 / ✅ 80 MHz | ✅ / ✅（80 MHz） |
| 6 GHz | ✅ HE20 AP（iPhone 15 Pro，HE-MCS 11，2 串流）；HE80：AP 可啟動，手機用戶端未驗證（ARM 平台，kernel 6.17）；Ubuntu 24.04 x86（kernel 7.0）：AXM 在 6 GHz 20 MHz 可以連上，80 MHz 時手機看不到網路 | ✅ 實測可運作（6 GHz WPA3-SAE AP，ch37 / 6135 MHz，iPhone 15 Pro 以 802.11ax 連上） |
| WPA3-SAE（AP 端） | ✅ 2.4／5／6 GHz 皆完成交握；**只有 6 GHz HE20 證實 WPA3 + Wi-Fi 6（HE）**（2.4／5 GHz 用戶端為 HT／VHT） | ✅（2.4 + 6 GHz） |
| VIF | ✅ STA+AP；🟡 STA+monitor 可建立；監聽：Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證 | ✅ |
| WPA handshake 擷取 | 未驗證（第二輪未擷取 handshake） | 未驗證（注入：Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證） |
| Active monitor | 🟡（第一輪） | 🟡 |
| IBSS / mesh | ❌（`iw` 沒有列出） | ❌（`iw` 沒有列出） |
| P2P | 未測試（需第二台設備） | 未測試（需第二台設備） |
| 藍芽 | ✅ 藍芽 5.2（HCI version 11），Wi-Fi 與藍芽可共存 | ✅ 實測可用（控制器 UP、掃到 31 個 BLE + 1 個經典藍芽裝置，Wi-Fi 與藍芽可共存） |

### 監聽模式與注入：ARM 平台（kernel 6.17）未驗證；Ubuntu 24.04 x86（kernel 7.0）實測通過

在這台主機上，MT7921 的卡在監聽模式收得到訊框但**收不到 beacon**，因此 `aireplay-ng --test` 無法開始，`hcxdumptool` 也只看到 0 個 beacon。所以 AXM 與 AXML 的監聽模式、注入、deauth 與 WPA handshake 擷取在 **ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上都未驗證**。這是本機在這個 kernel 與韌體下的觀察，不代表這兩張卡不能做監聽或注入。`iw` 切過監聽模式後曾回報 TX 功率 3 dBm（第一輪）；不宣稱發射功率。若你目前需要在 ARM 平台上做注入或滲透測試，請改選已驗證注入的 [AWUS036ACM](/alfa-network/products/awus036acm/)、[AWUS036ACH](/alfa-network/products/awus036ach/) 等型號。在 Ubuntu 24.04 x86（kernel 7.0）上，AXM 與 AXML 的監聽模式（2.4 與 5 GHz 都收得到 beacon）與封包注入（`aireplay-ng --test` 2.4 與 5 GHz 皆 30/30）都實測通過，見 [x86 實測頁](/alfa-network/ubuntu-x86-compatibility/)。

## 實測：x86_64、Ubuntu 24.04.5 LTS、kernel 7.0

- 測試平台：x86_64、Ubuntu 24.04.5 LTS、kernel 7.0（Ubuntu HWE），2026 年 12 月；使用 kernel 內建的 `mt7921u`，沒有安裝 DKMS 或原廠驅動。
- AWUS036AXM：隨插即用 ✅；監聽模式與封包注入：Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證；AP WPA2 ✅／WPA3 ✅；STA＋監聽同時使用 ✅；6 GHz AP：20 MHz 手機可以連上，80 MHz 時手機看不到網路。
- AWUS036AXML：隨插即用 ✅；監聽模式與封包注入：Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證；AP WPA2 ✅／WPA3 ✅；STA＋監聽同時使用 ✅（監聽可以正常收包；其中一次測試 STA 連線的 ping 沒有回應，另一次重測正常）；6 GHz AP：20 MHz 與 80 MHz 手機都能連上。
- 資料來源：[ALFA USB 網卡 × Ubuntu 24.04（x86）相容性實測](/alfa-network/ubuntu-x86-compatibility/) 的相容性總表。

## 概念：MT7921AUN 給你什麼

這是 ALFA 產品線中 MediaTek 最新的無線電，一個 **2×2:2 802.11ax** 設計，同一個 dongle 上還包含**藍芽 5.2**（AXM 與 AXML 都已實測）。對 Linux 使用者有三件事很重要：

1. **內建於核心的驅動程式**（`drivers/net/wireless/mediatek/mt76/mt7921/`）自 **Linux 5.18** 起——沒有 DKMS、沒有編譯。
2. **Wi-Fi 6E**：AXM 與 AXML 都開啟 **6 GHz 頻段**（5 GHz 以上的頻道 1–233），這是目前可用頻譜中壅塞度最低的。
3. **需要韌體 blob**——驅動程式從 `linux-firmware` 載入 `mt7921` 韌體，所以請保持該套件更新。

主要警告：因為驅動程式需要 **5.18+ 核心**，較舊的作業系統版本看不到這支無線網路卡。Ubuntu 24.04（實測 kernel 6.17）沒問題；Ubuntu 20.04 不行。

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

- [ ] 核心 **5.18 或更新**的 Linux（`uname -r`）
- [ ] 已安裝且夠新的 `linux-firmware` 套件
- [ ] `sudo` 權限
- [ ] AWUS036AXM 或 AWUS036AXML

## 步驟 1：核心檢查

```bash
uname -r
```

**預期輸出**（範例）：

```text
6.8.0-51-generic        # Ubuntu 24.04 GA — OK（範例）
6.17.0-1014-nvidia      # 本次 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 測試平台 — OK（實測）
5.15.0-91-generic       # Ubuntu 22.04 base — TOO OLD for mt7921u（範例）
```

在 5.15 或更舊：`sudo apt update && sudo apt upgrade`（或在 Ubuntu 22.04 上安裝 HWE 核心）。驅動程式在舊核心上不存在——這是硬性需求，不是設定細節。

## 步驟 2：驗證驅動程式與韌體

插上無線網路卡：

```bash
lsusb | grep 0e8d:7961
sudo dmesg | grep mt7921u | tail -3
```

**預期輸出**（ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 以 AWUS036AXML 實測；AXM 的輸出相同，僅匯流排／裝置編號與 `wlx` MAC 不同）：

```text
Bus 004 Device 002: ID 0e8d:7961 MediaTek Inc. Wireless_Device
mt7921u 4-1:1.3: HW/SW Version: 0x8a108a10, Build Time: 20240219110958a
mt7921u 4-1:1.3: WM Firmware Version: ____010000, Build Time: 20240219111038
mt7921u 4-1:1.3 wlx00c0caxxxxxx: renamed from wlan0
```

驅動程式會從 `linux-firmware` 載入 `mediatek/WIFI_MT7961_patch_mcu_1_2_hdr.bin` 與 `mediatek/WIFI_RAM_CODE_MT7961_1.bin`。沒有 `dmesg` 那一行但 `lsusb` 顯示裝置？更新韌體：

```bash
sudo apt install linux-firmware
```

然後重新插上無線網路卡。

## 步驟 3：確認介面與頻段

```bash
iw dev
iwlist wlan0 freq | grep -E "^          Channel" | sort -u | tail -5
```

**預期輸出**：一個介面那一行，而對 AXML 來說頻率清單應包含 **6 GHz 頻道**（「6 GHz band」下的 `Channel 1 ... Channel 233`）。如果 AXML 上只看到 2.4/5 GHz 專案，你的法規領域可能隱藏了 6 GHz——`sudo iw reg set TW`（使用你的國家程式碼）並把介面 down/up。

## 步驟 4：連線

```bash
nmcli device wifi connect "MySSID" password "my-passphrase"
```

**預期輸出**：`Device 'wlan0' successfully activated with 'MySSID'.`

## 步驟 5：監聽模式（僅被動接收）

```bash
IF=$(ls /sys/class/net | grep '^wlx' | head -1)
sudo nmcli dev set $IF managed no
sudo ip link set $IF down
sudo iw dev $IF set type monitor
sudo ip link set $IF up
sudo iw dev $IF set channel 36
```

**預期輸出**：`iw dev $IF info` 顯示 `type monitor`，請勿使用 `airmon-ng check kill`（會關閉 NetworkManager）。在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上 monitor 收不到 beacon，因此監聽與 `aireplay-ng --test` 注入在本機上未驗證（見上方說明）。在 Ubuntu 24.04 x86（kernel 7.0）上兩者都實測通過。

> **你可能會想問**——*「監聽模式在 6 GHz 上可用嗎？」* 6 GHz 監聽未測試；6 GHz AP 已在 AXM（第二輪）與 AXML（第一輪）實測，6 GHz 用戶端模式未測試。

## 步驟 6：藍芽

藍芽 5.2 已在兩張卡上實測：AXML 在第一輪（控制器 UP、掃描正常），AXM 在第二輪（HCI version 11，Wi-Fi 與藍芽可共存）。下列指令兩者都適用。配對方式：

```bash
bluetoothctl
power on
scan on
pair <MAC>
```

**預期輸出**：你的裝置顯示 `Pairing successful`（配對本身不在我們的測試範圍內，我們驗證的是控制器與掃描）。如果 `bluetoothctl` 什麼都沒看到，載入藍芽堆疊模組：`sudo modprobe btusb` 並重試。

## 疑難排解

| 症狀 | 原因 | 修復 |
|---|---|---|
| `lsusb` 什麼都沒顯示 | 電源（AXML 耗電較大）/ 傳輸線 | 供電 hub；含資料線的 USB-C 傳輸線 |
| `lsusb` 正常，沒有 `wlan0` | 核心 < 5.18，或韌體缺失 | 升級核心；`sudo apt install linux-firmware`；重新開機 |
| `dmesg` 顯示韌體載入失敗 | 韌體 blob 過期 | 更新 `linux-firmware`，拔下/重新插上 |
| 6 GHz 頻道消失（AXML） | 法規領域未設定 | `sudo iw reg set <CC>`；重新啟動介面 |
| 找不到 BT 裝置 | `btusb` 未載入 | `sudo modprobe btusb` |
| 監聽模式收得到訊框但收不到 beacon | 在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上觀察到（該處監聽未驗證）；在 Ubuntu 24.04 x86（kernel 7.0）上監聽實測通過；6 GHz 監聽未測試 | 確認附近有 AP；改用其他主機或 kernel 測試 |
| 注入 0/30 / Found 0 APs / deauth 無效 | 在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上 monitor 收不到 beacon（未驗證）；在 Ubuntu 24.04 x86（kernel 7.0）上注入實測通過 | 非設定問題；在 ARM 平台上請改用已驗證注入的型號（如 ACM / ACH） |
| 重插後 `lsusb` 有裝置但沒有 `wlx` 介面（AXML） | BT+WiFi 複合裝置重插競態 | 換一個 USB 孔重插 |

## 參考資料

- [AWUS036AXM 產品頁面](/alfa-network/products/awus036axm/) 與 [AWUS036AXML 產品頁面](/alfa-network/products/awus036axml/)
- [Ubuntu 設定指南](/alfa-network/linux-setup-ubuntu/) 與 [Kali 設定指南](/alfa-network/linux-setup-kali/)
- [相容性矩陣](/alfa-network/linux-compatibility-matrix/)
- 主線驅動程式原始碼：Linux 核心樹中的 `drivers/net/wireless/mediatek/mt76/mt7921/`
- [linux-firmware](https://git.kernel.org/pub/scm/linux/kernel/git/firmware/linux-firmware.git/)——MT7921 的韌體 blob