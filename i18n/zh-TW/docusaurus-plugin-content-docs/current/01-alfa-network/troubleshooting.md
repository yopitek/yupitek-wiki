---
slug: troubleshooting
id: alfa-troubleshooting
title: ALFA 無線網路卡——疑難排解索引
sidebar_position: 7
description: 診斷任何 ALFA Wi-Fi 無線網路卡問題——症狀、診斷指令、根本原因與修復，並附上各晶片驅動程式頁面的連結。
tags: [alfa, 疑難排解, 驅動程式, 監聽模式, dkms]
keywords: [ALFA 疑難排解, 無線網路卡偵測不到, 監聽模式無法運作, DKMS 失敗, WiFi 無線網路卡修復]
---

# ALFA 無線網路卡——疑難排解索引

> **排查鐵律（Diagnosis iron rule）**：**先硬體 → 再驅動程式 → 最後設定。**多數「我的 ALFA 壞了」的回報其實是電源問題、kernel 版本過舊（Realtek 機型需 EACS ≥ 6.2、ACH / ACS ≥ 6.14、AX / AXER ≥ 6.17 才有內建驅動程式），或舊 kernel 上 DKMS 重建失敗——而不是無線網路卡壞了。在責怪硬體之前，先依照下方的決策樹。

```mermaid
flowchart TD
    A["Adapter misbehaving?"] --> B{"Does lsusb see it?"}
    B -->|"No"| C["Hardware / power path:<br/>try another port, powered hub,<br/>another cable, another PC"]
    C -->|"Still invisible"| D["Return / RMA the adapter"]
    B -->|"Yes"| E{"Does iw dev list an interface?"}
    E -->|"No"| F["Driver problem:<br/>check uname -r (Realtek needs EACS 6.2 / ACH, ACS 6.14 / AX, AXER 6.17, else DKMS),<br/>check dmesg for firmware errors"]
    E -->|"Yes"| G{"Works in managed mode?"}
    G -->|"No"| H["Config problem:<br/>NetworkManager, rfkill, reg domain"]
    G -->|"Yes"| I{"Monitor mode is the goal?"}
    I -->|"Yes, but fails"| J["Check channel and RF environment first;<br/>MT7921 cards: injection unverified on ARM kernel 6.17,<br/>passed on Ubuntu 24.04 x86 kernel 7.0;<br/>on an older kernel Realtek DKMS driver may lack monitor support"]
    I -->|"All fine"| K["You are done — enjoy!"]
```


![ALFA 網路卡疑難排解決策樹——先硬體、再驅動、最後設定](/img/troubleshooting/troubleshooting-decision-tree.svg)
## 問題分類索引

| 類別 | 典型問題 |
|---|---|
| **偵測** | 無線網路卡不在 `lsusb` 中、沒有介面、重新開機後消失 |
| **驅動程式** | kernel 版本過舊、（舊 kernel）DKMS 建置失敗、模組未載入、`dmesg` 中的韌體錯誤 |
| **連線** | 無法關聯、持續斷線、連結緩慢 |
| **監聽模式** | `airmon-ng` 失敗、注入測試失敗、沒有擷取到訊框 |
| **電源** | 高負載下無線網路卡失效、在一臺電腦可用但另一臺不行 |
| **法規** | 頻道設定錯誤、TX 功率被限制、「5 GHz 頻道消失」 |

**每顆晶片都有自己的深入探討頁面**——把屬於你的加入書籤：

| 晶片 | 無線網路卡 | 驅動程式頁面 |
|---|---|---|
| MT7612U | AWUS036ACM | [mt7612u](/alfa-network/drivers/mt7612u/) |
| MT7610U | AWUS036ACHM | [mt7610u](/alfa-network/drivers/mt7610u/) |
| MT7921AUN | AWUS036AXM / AWUS036AXML | [mt7921aun](/alfa-network/drivers/mt7921aun/) |
| RTL8812AU | AWUS036ACH | [rtl8812au](/alfa-network/drivers/rtl8812au/) |
| RTL8811AU | AWUS036ACS | [rtl8811au](/alfa-network/drivers/rtl8811au/) |
| RTL8832BU | AWUS036AX / AWUS036AXER | [rtl8832bu](/alfa-network/drivers/rtl8832bu/) |
| RTL8821CU | AWUS036EACS | [rtl8821cu](/alfa-network/drivers/rtl8821cu/) |

---

## 問題 1：無線網路卡完全偵測不到（`lsusb` 為空）

### 症狀
已插上，LED 可能亮也可能不亮，`lsusb` 沒有顯示 Realtek/MediaTek 那一行。

### 診斷
```bash
lsusb
dmesg | tail -30
```
在 `dmesg` 中尋找 `device descriptor read/64, error -71` 或 `device not accepting address`——典型的電源握手失敗。

### 根本原因
幾乎都是 **USB 電源或傳輸線**——尤其是高功率機型（AWUS036AXM/AXML、AWUS036AX）接到前面板連線埠或未供電的 hub 時。

### 修復
1. 試**後方 USB 連線埠**（或透過轉接頭使用 USB-C 連線埠）。
2. 試**不同的傳輸線**——某些便宜的 USB-C 傳輸線只能充電。
3. 使用**供電的 USB hub**。
4. 在筆電上，拔掉其他高功率 USB 裝置。
5. 如果在*兩臺不同的電腦*上仍然看不見，無線網路卡有問題——請聯絡支援。

---

## 問題 2：`lsusb` 看得到，但沒有 `wlanX` 介面

### 症狀
`lsusb` 顯示無線網路卡；`iw dev` / `ip link` 什麼都沒顯示。

### 診斷
```bash
dmesg | grep -iE "wlan|firmware|error"
lsmod | grep -iE "mt76|8812|8811|88x2|8821"
```

### 根本原因
幾個常見原因：
- **Realtek 晶片**：kernel 低於內建版本時沒有內建驅動程式（EACS ≥ 6.2、ACH / ACS ≥ 6.14、AX / AXER ≥ 6.17 才內建 rtw88 / rtw89）；舊 kernel 上則是 DKMS 模組從未載入（或核心更新後建置失敗）。
- **MediaTek Wi-Fi 6 / 6E**：核心比 5.18 舊（缺少 `mt7921u`）或韌體 blob 不存在。
- **BT+WiFi 複合裝置（EACS、AXML）重插**：WiFi probe 卡死，`lsusb` 有裝置但沒有 `wlx` 介面。

### 修復
- Realtek：先 `uname -r`。**kernel 夠新（EACS ≥ 6.2、ACH / ACS ≥ 6.14、AX / AXER ≥ 6.17）**：驅動程式已內建，確認 `dmesg | grep -iE 'rtw88|rtw89'`，並嘗試拔插網路卡。**僅適用舊 kernel**：`sudo modprobe 8812au`（對應你的晶片），並把它加入 `/etc/modules-load.d/alfa.conf` 讓它開機時自動載入；如果 `modprobe` 顯示 `Module not found`，重建：`sudo dkms autoinstall`；或升級到該機型的內建 kernel 版本以上改用內建驅動程式。
- EACS / AXML 重插後沒有 `wlx` 介面：**換一個 USB 孔重插**（`modprobe -r` 或手動 `bind` 多半無效）。
- MediaTek：`sudo apt install linux-firmware` 然後重新開機。核心太舊？升級作業系統——請見[相容性矩陣](/alfa-network/linux-compatibility-matrix/)。

---

## 問題 3：核心更新後 DKMS 建置失敗（僅適用舊 kernel 的 DKMS 安裝）

> kernel 夠新（EACS ≥ 6.2、ACH / ACS ≥ 6.14、AX / AXER ≥ 6.17）時使用內建驅動程式，不會有 DKMS 問題。以下僅適用於舊 kernel 上安裝了社群 DKMS 驅動程式的情況。

### 症狀
`apt upgrade` 後「無線網路卡不能用了」；`dmesg` 顯示 `8812au: version magic ... should be ...`。

### 診斷
```bash
dkms status
```
如果你的模組顯示 `Error!` 或損壞的核心版本專案，那就是問題所在。

### 根本原因
驅動程式的 DKMS 配方無法針對新核心重建——通常是缺少標頭檔，或 repo 對全新核心來說太舊。

### 修復
1. 安裝標頭檔：`sudo apt install linux-headers-$(uname -r)`
2. 強制重建：`sudo dkms autoinstall`
3. 仍然失敗？更新驅動程式 repo 並重新安裝：
   ```bash
   cd /opt/rtl8812au && sudo git pull && sudo make dkms_install
   ```
4. 重新開機並再次檢查 `dkms status`——它應該把你的模組列為 `installed`。

---

## 問題 4：監聽模式啟動了但注入測試失敗

### 症狀
`airmon-ng start` 成功、`wlan0mon` 存在，但 `aireplay-ng --test` 回報 `0/30` 或 `Failed`。

### 診斷
```bash
sudo aireplay-ng --test wlan0mon
sudo iw dev wlan0mon info   # confirm it really is type monitor
```

### 根本原因
- 你在一個沒有 AP 使用的頻道上（注入需要 AP beacon 來回覆），或 RF 環境是空的（隔離的實驗室）。
- **AWUS036AXM / AXML（`mt7921u`）**：在 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 上，監聽模式收得到訊框但收不到 beacon，因此 `aireplay-ng --test` 無法開始，監聽與注入在該處未驗證，這不是設定問題；在 ARM 平台上請改用已驗證注入的 ACM / ACHM / ACH / ACS / EACS / AX / AXER 等型號做注入。在 Ubuntu 24.04 x86（kernel 7.0）上，AXM / AXML 的監聽與注入都實測通過（2.4／5 GHz 注入皆 30/30，見 [x86 實測頁](/alfa-network/ubuntu-x86-compatibility/)）。
- **5 GHz 注入**：需先 `sudo iw reg set US` 解鎖 TX，測完還原（例如 `sudo iw reg set TW`）。
- 僅適用舊 kernel 的 Realtek DKMS 驅動程式：驅動程式建置時可能沒有正確的監聽/注入支援。

### 修復
1. 鎖定有活躍 AP 的頻道：`sudo iw dev wlan0mon set channel 6`
2. 重測。還是 0/30？kernel 低於內建版本的 Realtek 機型可改用社群驅動程式 repos 重建（僅適用舊 kernel）：[rtl8812au](/alfa-network/drivers/rtl8812au/)、[rtl8811au](/alfa-network/drivers/rtl8811au/)、[rtl8832bu](/alfa-network/drivers/rtl8832bu/)；或升級到該機型的內建 kernel 版本以上。
3. 在無 RF 的區域，用手機熱點在同一個頻道上建立你自己的 AP。
---

## 問題 4b：ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 平台共通注意事項

以下為 ARM64（NVIDIA GB10）、Ubuntu 24.04 LTS、kernel 6.17 實測得到的平台注意事項：

1. **不要執行 `airmon-ng check kill`**：會關閉 NetworkManager 使主機斷網；改用 `sudo nmcli dev set <介面> managed no` 並只操作 `wlx*` 介面。
2. **RX stall**：反覆切換 monitor / AP 後掃不到東西 → **拔插網路卡**復原（USB 重新列舉）。
3. **BT+WiFi 複合裝置（EACS / AXML）**：重插後若 WiFi probe 卡死、沒有 `wlx` 介面 → **換一個 USB 孔**。
4. **5 GHz 注入 / deauth**：先 `sudo iw reg set US`，測完還原（`sudo iw reg set TW`）。
5. **hcxdumptool**：網卡剛重新插上時可以被動擷取（第二輪：ACM、ACHM、ACH、AX、AXER）；同一次插入跑過多輪監聽／AP 測試後可能停止擷取——拔下再插回即可恢復。
6. **ARM64**：aircrack-ng 需自原始碼編譯；wifite 請用 git 版。
7. 本頁所有監聽 / 注入操作僅限在自有或已授權的網路使用。

---

## 問題 5：Wi-Fi 一直斷線或很慢

### 症狀
連結連上後每隔幾分鐘就斷；吞吐量遠低於等級標示。

### 診斷
```bash
iw dev wlan0 link          # signal + tx rate
iw reg get | head -20      # regulatory domain
```

### 根本原因
- **法規領域**：如果 `iw reg get` 顯示 `country 00`（未設定），TX 功率會被限制在預設的 20 dBm 上限。
- **省電**：激進的 USB 電源管理會節流無線電。
- **過熱**：高功率無線網路卡持續 TX。

### 修復
1. 設定你的地區：`sudo iw reg set TW`（或你的國家程式碼）。
2. 設定 TX 功率：`sudo iwconfig wlan0 txpower 30`（你領域的法定上限）。
3. 停用省電：`sudo iwconfig wlan0 power off`。
4. AC1200+ 無線網路卡優先使用 USB 3.0 連線埠——USB 2.0 會限制吞吐量。

---

## 問題 6：5 GHz 頻道消失

### 症狀
只看到 2.4 GHz 網路；`iwlist wlan0 freq` 沒有 5 GHz 專案。

### 根本原因
法規領域未設定或被限制（全新安裝時通常是 `country 00`），所以驅動程式拒絕 5 GHz 頻道。

### 修復
```bash
sudo iw reg set TW    # replace with your country code
sudo ip link set wlan0 down && sudo ip link set wlan0 up
```

---

## 還是沒解決？

在放棄之前，收集這些確切資訊並聯絡我們（或[驅動程式專案](/alfa-network/drivers/mt7612u/)）——這是維護者協助你所需要的：

```bash
uname -r
lsusb
dkms status   # 僅適用舊 kernel 的 DKMS 安裝
dmesg | tail -50
iw dev
```

附上以上所有內容，再加上：你的無線網路卡型號、作業系統/核心，以及輸出讓你意外的確切指令。還有一件事值得檢查——如果你在跑 Jetson、Raspberry Pi 或 Unitree 機器人，請看[硬體整合指南](/alfa-network/hardware/jetson/)；嵌入式主機板有自己的電源與驅動程式怪癖。