---
slug: linux-compatibility-matrix
id: alfa-linux-compatibility-matrix
title: ALFA Linux 相容性矩陣
sidebar_position: 3
description: 哪款 ALFA 無線網路卡能在哪個作業系統上運作——含驅動程式、晶片、內建於核心的版本需求，以及 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 與 x86_64、Ubuntu 24.04.5 LTS、kernel 7.0 的實測結果。
tags: [alfa, 相容性, kali, ubuntu, nethunter, 驅動程式]
keywords: [ALFA 相容性, Kali Linux 無線網路卡, Ubuntu Wi-Fi 無線網路卡, NetHunter, MT7612U, RTL8812AU, kernel 版本]
---

# ALFA Linux 相容性矩陣

> **結論先行（Bottom line）**：九款無線網路卡在 **kernel ≥ 6.17** 上都由 **kernel 內建驅動程式**支援，插上即可用，**不需要 DKMS**（ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 與 x86_64、Ubuntu 24.04.5 LTS、kernel 7.0 實測）。MediaTek mt76 系列（ACM、ACHM、AXM、AXML）更早就內建（`mt76x2u` / `mt76x0u` 自 4.19、`mt7921u` 自 5.18）；Realtek 系列各有自己的起始版本（EACS 6.2、ACH / ACS 6.14、AX / AXER 6.17），**kernel 低於該版本時才需要社群 DKMS 驅動程式**（ACM、ACHM、AXM、AXML 完全不需要 DKMS）。另有一項注意事項：AXM / AXML 的監聽模式與封包注入：**ARM 平台（kernel 6.17）：未驗證；Ubuntu 24.04 x86（kernel 7.0）：實測通過**（見 [x86 實測頁](./ubuntu-x86-compatibility.md)）。

> **x86 實測**：9 款網卡在 x86 筆電＋Ubuntu 24.04（kernel 7.0）上的實測結果，見 [ALFA USB 網卡 × Ubuntu 24.04（x86）相容性實測](./ubuntu-x86-compatibility.md)。

```mermaid
flowchart TD
    A["Your ALFA adapter's chipset?"] --> B{"MediaTek or Realtek?"}
    B -->|"MediaTek: MT7612U / MT7610U / MT7921AUN"| C["Driver is in the Linux kernel (4.19 / 5.18+)"]
    C --> D["Plug in, works on Ubuntu 24.04"]
    B -->|"Realtek: RTL8812AU / RTL8811AU / RTL8821CU / RTL8832BU"| E{"kernel new enough? EACS 6.2 / ACH, ACS 6.14 / AX, AXER 6.17"}
    E -->|"Yes"| F["In-kernel rtw88 / rtw89 driver - plug in, no DKMS"]
    E -->|"No"| G["Community DKMS driver (one-time build, only if kernel is older than the card's in-kernel version)"]
    D --> J["You are good to go"]
    F --> J
    G --> J
```


![ALFA Linux 相容性矩陣——三條驅動路徑](/img/linux-compatibility-matrix/linux-compatibility-matrix-overview.svg)

*💡 點擊上方圖片可開啟高解析度放大燈箱，清晰檢視三條驅動路徑圖解。*

## 矩陣

圖例：✅ 通過 · 🟡 部分 / 僅單機 · ⚠️ 有限制 · ❌ 不支援或失敗 · 未測試 = 尚未實機驗證

### 驅動程式與 DKMS 需求

| 無線網路卡 | 晶片 | 驅動程式 | 內建於核心的版本 | 是否需要 DKMS | ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 實測 | Kali Linux | NetHunter / Android |
|---|---|---|---|---|---|---|---|
| AWUS036ACM | MT7612U | `mt76x2u` | ✅ 自 4.19 起 | 否 | ✅ 插上即用 | 未實機測試 | 未實機測試 |
| AWUS036ACHM | MT7610U | `mt76x0u` | ✅ 自 4.19 起 | 否 | ✅ 插上即用 | 未實機測試 | 未實機測試 |
| AWUS036ACH | RTL8812AU | `rtw88_8812au` | ✅ kernel ≥ 6.14 | kernel ≥ 6.14：否；舊 kernel（< 6.14）：需社群 DKMS | ✅ 插上即用 | 未實機測試 | 未實機測試 |
| AWUS036ACS | RTL8811AU | `rtw88_8821au` | ✅ kernel ≥ 6.14 | kernel ≥ 6.14：否；舊 kernel（< 6.14）：需社群 DKMS | ✅ 插上即用（僅第一輪） | 未實機測試 | 未實機測試 |
| AWUS036EACS | RTL8821CU | `rtw88_8821cu` | ✅ kernel ≥ 6.2 | kernel ≥ 6.2：否；舊 kernel（< 6.2）：需社群 DKMS | ✅ 插上即用（含藍芽） | 未實機測試 | 未實機測試 |
| AWUS036AX | RTL8832BU | `rtw89_8852bu` | ✅ kernel ≥ 6.17 | kernel ≥ 6.17：否；舊 kernel（< 6.17）：需社群 DKMS | ✅ 插上即用 | 未實機測試 | 未實機測試 |
| AWUS036AXER | RTL8832BU | `rtw89_8852bu` | ✅ kernel ≥ 6.17 | kernel ≥ 6.17：否；舊 kernel（< 6.17）：需社群 DKMS | ✅ 插上即用 | 未實機測試 | 未實機測試 |
| AWUS036AXM | MT7921AUN | `mt7921u` | ✅ 自 5.18 起 | 否 | ✅ AP（2.4 / 5 / 6 GHz）／ WPA3 ／藍芽；監聽與注入：ARM（kernel 6.17）未驗證；x86（kernel 7.0）實測通過 | 未實機測試 | 未實機測試 |
| AWUS036AXML | MT7921AUN | `mt7921u` | ✅ 自 5.18 起 | 否 | ✅ AP ／ WPA3 ／ 6 GHz ／藍芽（第一輪；第二輪待測）；監聽與注入：ARM（kernel 6.17）未驗證；x86（kernel 7.0）實測通過 | 未實機測試 | 未實機測試 |

### 功能簡表（ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 實測）

第二輪：2026-11-23 至 2026-12-01，測試裝置為 iPhone。ACS（第二輪缺貨）與 AXML（第二輪待測）列的是第一輪結果（2026-11-16 至 2026-11-20）。注入百分比為 `aireplay-ng --test` 回應率。AP 與 WPA3：手機完成 WPA2／WPA3 交握。

| 無線網路卡 | Monitor（2.4G / 5G） | Injection 2.4G | Injection 5G | AP（2.4G / 5G） | WPA3-SAE AP（頻段） |
|---|---|---|---|---|---|
| AWUS036ACM | ✅ / ✅ | ✅ 73% | ✅ 90% | 🟡 2.4 GHz 只有 WPA3（WPA2：手機沒有連上）／ ✅ 80 MHz | ✅（2.4 + 5 GHz） |
| AWUS036ACHM | ✅ / ✅ | ✅ 100% | ✅ 100% | ✅ HT20 ／ ✅ 80 MHz | ✅（2.4 + 5 GHz） |
| AWUS036ACH | ✅ / ✅ | ✅ 100% | ✅ 100% | ✅ HT20 ／ ✅ 80 MHz | ✅（2.4 + 5 GHz） |
| AWUS036ACS（僅第一輪） | ✅ / ✅ | ✅ 100% | ✅ 96% | ✅ ／ ✅（802.11a 20 MHz） | ✅（5 GHz） |
| AWUS036EACS | ✅ / ✅ | ✅ 100% | ✅ 100% | ✅ HT20 ／ ✅ 80 MHz | ✅（2.4 + 5 GHz） |
| AWUS036AX | ✅ / ✅ | ✅ 100% | ✅ 100% | ✅ ／ ✅ 80 MHz，Wi-Fi 6（HE） | ✅（2.4 + 5 GHz；5 GHz 為 WPA3 + HE） |
| AWUS036AXER | ✅ / ✅ | ✅ 100% | ✅ 100% | ✅ ／ ✅ 80 MHz | ✅（2.4 + 5 GHz） |
| AWUS036AXM | Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證 | Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證 | Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證 | ✅ HT20 ／ ✅ 80 MHz；✅ 6 GHz HE20 | ✅（2.4 + 5 + 6 GHz；只有 6 GHz HE20 為 WPA3 + HE） |
| AWUS036AXML（第一輪；第二輪待測） | Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證 | Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證 | Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證 | ✅ ／ ✅ 80 MHz；✅ 6 GHz | ✅（2.4 + 6 GHz） |

> AXM / AXML 的監聽模式與注入：在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上，MT7921 的卡在監聽模式收得到訊框但收不到 beacon，因此 `aireplay-ng --test` 無法開始。兩者在**本機上都未驗證**——這不代表這兩張卡不能做監聽或注入。在 Ubuntu 24.04 x86（kernel 7.0）上兩者都實測通過（見 [x86 實測頁](./ubuntu-x86-compatibility.md)）。AXM 的 WPA3：2.4 與 5 GHz 時手機以 HT／VHT 速率連線；只有 6 GHz HE20 證實 WPA3 + Wi-Fi 6（HE）。端到端 WPA handshake 擷取（`.22000`）在第一輪有七張卡通過（第二輪未擷取 handshake）。`hcxdumptool` 在網卡剛重新插上時可以被動擷取（ACM、ACHM、ACH、AX、AXER）。Kali Linux 與 NetHunter 皆未實機測試，僅在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 與 x86_64、Ubuntu 24.04.5 LTS、kernel 7.0 實測。

## 「內建於核心」對你意味著什麼

當某顆晶片的驅動程式位於 Linux 核心內，你的作業系統會隨附預先安裝。插上無線網路卡後 `dmesg` 會顯示它被驅動程式認領——不需要編譯、不需要 DKMS、不會因核心更新而壞掉。MediaTek mt76 系列很早就內建；Realtek 的 rtw88 / rtw89 USB 驅動程式則依機型分別自 kernel 6.2（EACS）、6.14（ACH、ACS）、6.17（AX、AXER）起涵蓋，因此判斷標準是 **kernel 版本，而不是品牌**。

只有 kernel 低於該機型內建版本的舊系統，Realtek 機型才需要社群 DKMS 驅動程式；[Kali 指南](/alfa-network/linux-setup-kali/) 與 [Ubuntu 指南](/alfa-network/linux-setup-ubuntu/) 保留了該情境的建置步驟（ACH、ACS < 6.14；EACS < 6.2；AX、AXER < 6.17）。若核心更新後 DKMS 驅動程式失效，請查[疑難排解索引](/alfa-network/troubleshooting/)。

## 各作業系統注意事項

### Kali Linux
未實機測試（本表僅在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 與 x86_64、Ubuntu 24.04.5 LTS、kernel 7.0 實測）。Kali（rolling 發行版）核心通常較新，kernel ≥ 6.17 時預期九款都可使用內建驅動程式；若你的 Kali 核心較舊，只有內建版本高於你核心的 Realtek 機型（ACH、ACS 6.14；EACS 6.2；AX、AXER 6.17）才需要社群 DKMS 驅動程式。Kali/NetHunter 未實機測試，版本判斷依 kernel 版本。完整教學：[Kali 設定指南](/alfa-network/linux-setup-kali/)。

### Ubuntu
**Ubuntu 24.04 + HWE / kernel 6.17 實測**：九款全部插上即可用，不需 DKMS。MediaTek 機型的內建需求較低（`mt7921u` 需 kernel ≥ 5.18）；Realtek 機型需 EACS ≥ 6.2、ACH / ACS ≥ 6.14、AX / AXER ≥ 6.17。Ubuntu 24.04 GA kernel 6.8 內建 ACM、ACHM、AXM、AXML、EACS 的驅動；HWE 6.14 再加上 ACH、ACS；AX 與 AXER 需 kernel 6.17 以上。核心低於該版本時，Realtek 機型另需社群 DKMS 驅動程式。完整教學：[Ubuntu 設定指南](/alfa-network/linux-setup-ubuntu/)。

### NetHunter / Android
未實機測試。NetHunter 搭配 OTG 是最嚴苛的環境：Android 核心因手機而異，需確認手機核心版本與是否內建對應驅動程式；在舊核心上 Realtek 機型需要社群 DKMS 驅動程式（EACS < 6.2、ACH / ACS < 6.14、AX / AXER < 6.17），常常失敗。Kali/NetHunter 未實機測試，版本判斷依 kernel 版本。請參閱 [NetHunter 指南](/alfa-network/linux-setup-nethunter/)。

## 如何檢查你的核心

不確定你用的是哪個核心？執行：

```bash
uname -r
```

**預期輸出**（範例）：

```text
6.17.0-1014-nvidia      # ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 / Ubuntu 24.04 — 實測平台，全部內建
6.8.0-51-generic        # Ubuntu 24.04 GA — ACM / ACHM / AXM / AXML / EACS 內建；ACH、ACS、AX、AXER 需 DKMS
6.14.0-27-generic       # Ubuntu 24.04 HWE — 再加上 ACH、ACS 內建；AX、AXER 仍需 DKMS
5.15.0-91-generic       # Ubuntu 22.04 base — 低於 5.18，mt7921u 不可用
```

判斷方式：核心 **≥ 6.17** → 九款全部內建，插上即可用；低於 6.17 時對照各卡版本：EACS 6.2、ACH / ACS 6.14、AX / AXER 6.17（更舊 → 需社群 DKMS），ACM / ACHM 永遠不需要 DKMS；核心 **< 5.18** → `mt7921u`（AXM / AXML）亦不可用，請先更新作業系統。

下一步：依照你的作業系統閱讀 [Ubuntu](/alfa-network/linux-setup-ubuntu/) 或 [Kali](/alfa-network/linux-setup-kali/) 指南，或跳到[晶片驅動程式頁面](/alfa-network/drivers/mt7612u/) 深入探討。
