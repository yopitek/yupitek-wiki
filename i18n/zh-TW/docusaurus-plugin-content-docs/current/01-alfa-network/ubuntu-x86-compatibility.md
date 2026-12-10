---
slug: ubuntu-x86-compatibility
id: alfa-ubuntu-x86-compatibility
title: ALFA USB 網卡 × Ubuntu 24.04（x86）相容性實測
sidebar_position: 3.5
description: 9 款 ALFA USB 無線網卡在 x86 筆電 + Ubuntu 24.04.5 + kernel 7.0 上的實測結果：驅動、隨插即用、監聽、封包注入、AP（WPA2／WPA3）、STA＋監聽，以及兩個常見問題的解法。
tags: [alfa, ubuntu, 相容性, x86, 驅動程式]
keywords: [ALFA Ubuntu 24.04, ALFA x86, kernel 7.0, mt76x2u, mt7921u, rtw88, rtw89, 監聽模式, 封包注入]
---

# ALFA USB 網卡 × Ubuntu 24.04（x86）相容性實測

> **結論先行**：9 款 ALFA USB 無線網卡在 **x86 筆電（Intel Core i5）＋ Ubuntu 24.04.5 ＋ kernel 7.0** 上，全部由 **kernel 內建驅動程式**支援，插上就能用，不需要安裝 DKMS 或原廠驅動。9 款的監聽模式、封包注入（2.4 GHz 與 5 GHz）、AP（WPA2 與 WPA3）都實測通過。使用時有兩件事要注意，見文末「常見問題與解法」。

> **合法使用聲明**：監聽模式與封包注入只能用於已取得授權的測試，或你自己的網路。

## 測試環境

| 項目 | 內容 |
|---|---|
| 主機 | x86 筆電（Intel Core i5） |
| 作業系統 | Ubuntu 24.04.5 LTS |
| kernel | 7.0（Ubuntu HWE） |
| 驅動程式 | 全部是 kernel 內建，沒有安裝 DKMS 或原廠驅動 |
| 接法 | USB-A 頭的網卡直接插筆電 USB-A；USB-C 網卡用 ALFA 原廠 USB-C 對 USB-A 線；AWUS036ACHM 用 USB-A 對 mini-USB 線 |
| 測試期間 | 2026 年 12 月 |

## 相容性總表

圖例：✅ 實測通過、❌ 不支援、— 驅動程式未宣告此功能。

| 型號 | 驅動程式（kernel 內建） | 隨插即用 | 監聽模式 | 封包注入（2.4G／5G） | AP（WPA2／WPA3） | STA＋監聽同時使用 |
|---|---|---|---|---|---|---|
| [AWUS036ACM](https://yupitek.com/zh-tw/products/alfa/awus036acm/) | `mt76x2u` | ✅ | ✅ | ✅／✅ | ✅／✅ | ✅ |
| [AWUS036ACH](https://yupitek.com/zh-tw/products/alfa/awus036ach/) | `rtw88_8812au` | ✅ | ✅ | ✅／✅ | ✅／✅ | ✅ |
| [AWUS036AXM](https://yupitek.com/zh-tw/products/alfa/awus036axm/) | `mt7921u` | ✅ | ✅（註 1） | ✅／✅（註 1） | ✅／✅ | ✅（註 4） |
| [AWUS036AXML](https://yupitek.com/zh-tw/products/alfa/awus036axml/) | `mt7921u` | ✅ | ✅（註 1） | ✅／✅（註 1） | ✅／✅ | ✅（註 2） |
| [AWUS036AX](https://yupitek.com/zh-tw/products/alfa/awus036ax/) | `rtw89_8852bu` | ✅ | ✅ | ✅／✅ | ✅／✅ | ✅ |
| [AWUS036AXER](https://yupitek.com/zh-tw/products/alfa/awus036axer/) | `rtw89_8852bu` | ✅ | ✅ | ✅／✅ | ✅／✅ | ✅ |
| [AWUS036EACS](https://yupitek.com/zh-tw/products/alfa/awus036eacs/) | `rtw88_8821cu` | ✅ | ✅ | ✅／✅ | ✅／✅ | ✅ |
| [AWUS036ACHM](https://yupitek.com/zh-tw/products/alfa/awus036achm/) | `mt76x0u` | ✅ | ✅ | ✅／✅ | ✅／✅ | ✅ |
| [AWUS036ACS](https://yupitek.com/zh-tw/products/alfa/awus036acs/) | `rtw88_8821au` | ✅ | ✅ | ✅／✅ | ✅／✅ | ✅ |

- **註 1**：AWUS036AXM／AXML 的監聽模式與封包注入：**Ubuntu 24.04 x86（kernel 7.0）：實測通過；ARM 平台（kernel 6.17）：未驗證**。
- **註 2**：AWUS036AXML 的 STA＋監聽：監聽可以正常收包；其中一次測試 STA 連線的 ping 沒有回應，另一次重測正常。
- **註 4**：AWUS036AXM 的 STA＋監聽：第一次執行時，經 STA 連線的 ping 3 次回覆 0 次；重插網卡後補測 3 次回覆 3 次；原因未確定。
- AWUS036AXM／AXML 另外實測了 6 GHz AP：AXML 在 6 GHz（20 MHz 與 80 MHz）都能讓手機連上；AXM 在 6 GHz 20 MHz 可以連上，80 MHz 時手機看不到網路。
- 「STA＋AP 同時使用」只有部分型號的驅動程式支援，本頁不列。

## 5 GHz 速率（單次實測，只供參考）

以下是 iperf3 在 5 GHz 80 MHz 頻寬下、下載／上傳 3 次的中位數（Mbit/s）。**條件：近距離、單次實測**；數字受空間串流數（1×1 或 2×2）與 USB 速度（USB 2.0 或 3.0）影響很大，不代表各型號的規格上限。

| 型號 | 空間串流 | 實測 USB | 下載／上傳（Mbit/s） |
|---|---|---|---|
| AWUS036AXM | 2×2 | USB 3.0 | 748／603 |
| AWUS036AXML | 2×2 | USB 3.0 | 720／603 |
| AWUS036ACH | 2×2 | USB 3.0 | 426／420 |
| AWUS036ACM | 2×2 | USB 3.0 | 354／360 |
| AWUS036AXER | 2×2 | USB 2.0（註 3） | 292／265 |
| AWUS036AX | 2×2 | USB 2.0（註 3） | 289／259 |
| AWUS036EACS | 1×1 | USB 2.0 | 233／223 |
| AWUS036ACHM | 1×1 | USB 2.0 | 233／148 |
| AWUS036ACS | 1×1 | USB 2.0 | 204／176 |

- **註 3**：AWUS036AX／AXER 在 Linux 內建 `rtw89` 驅動程式下以 USB 2.0 運作；是否能切換到 USB 3、原廠驅動程式下的速度，未驗證。

## 常見問題與解法

### 1. 連過 Wi-Fi 之後切到監聽模式，頻道可能卡住

**症狀**：網卡先連過一般 Wi-Fi（STA 模式），之後即使已經斷線，切到監聽模式並設定頻道，指令顯示成功，但實際上只收得到原本連線那個頻道的封包。

**解法**：重新載入驅動程式（或把網卡拔掉再插回）。只卸下網卡本身的驅動程式模組，不要動其他模組：

```bash
# 以 AWUS036ACM（mt76x2u）為例；其他型號請換成上表的驅動程式名稱
sudo rmmod mt76x2u
sudo modprobe mt76x2u
# 確認網卡介面回來了
iw dev
```

重新載入時，kernel 會重新初始化 USB 裝置，效果接近拔插。我們實測 `mt76x2u`、`mt7921u`、`mt76x0u`、`rtw88_8821cu`、`rtw88_8821au`、`rtw89_8852bu` 用這個方法都能恢復；`rtw88_8812au`（AWUS036ACH）還沒驗證，建議直接拔插。

### 2. 開 AP 前，先讓 NetworkManager 不要管理這張網卡

**症狀**：用 hostapd 開 AP，程式顯示已啟動，但手機看不到這個網路。

**原因**：開 AP 前，NetworkManager 可能已經自動讓這張網卡連上某個 Wi-Fi。

**解法**：開 AP 前，先讓 NetworkManager 不要管理這張網卡，否則 AP 可能無法正常發送訊號。

```bash
# 把 wlxXXXXXXXXXXXX 換成你的網卡介面名稱（用 iw dev 查詢）
sudo nmcli device set wlxXXXXXXXXXXXX managed no
# 確認沒有連著任何網路，應顯示 Not connected.
iw dev wlxXXXXXXXXXXXX link
```

如果網卡已經被自動連線過，建議先把網卡拔掉再插回，再執行上面的指令後開 AP。測完要恢復一般使用時，執行 `sudo nmcli device set wlxXXXXXXXXXXXX managed yes`。

## 延伸閱讀

- [ALFA Linux 相容性矩陣](./linux-compatibility-matrix.md)
- [ALFA 無線網路卡比較](./wifi-adapter-comparison.md)

---

實測結果只代表上述環境；規格以各型號產品頁為準：
[AWUS036ACM](https://yupitek.com/zh-tw/products/alfa/awus036acm/)、
[AWUS036ACH](https://yupitek.com/zh-tw/products/alfa/awus036ach/)、
[AWUS036AXM](https://yupitek.com/zh-tw/products/alfa/awus036axm/)、
[AWUS036AXML](https://yupitek.com/zh-tw/products/alfa/awus036axml/)、
[AWUS036AX](https://yupitek.com/zh-tw/products/alfa/awus036ax/)、
[AWUS036AXER](https://yupitek.com/zh-tw/products/alfa/awus036axer/)、
[AWUS036EACS](https://yupitek.com/zh-tw/products/alfa/awus036eacs/)、
[AWUS036ACHM](https://yupitek.com/zh-tw/products/alfa/awus036achm/)、
[AWUS036ACS](https://yupitek.com/zh-tw/products/alfa/awus036acs/)。
