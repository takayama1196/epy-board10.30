## ePy_Basic — Copilot 指示（專案摘要與本地慣例）

下面為讓 AI 立刻在本專案中有生產力所需的關鍵知識、範例與可遵循規則。內容均來自專案中可發現的檔案（`AGENTS.md`, `README.md`, 以及 `MicroPython_API/` 與 `lib/` 目錄）。請只採用可驗證的模式與約定。

### 1) 大局架構與目的
- 本專案為 ePy MicroPython 範例集合與驅動程式（device drivers / utilities），目的是在實體 ePy MCU 上示範硬體互動（OLED、HTU21D、RGB LED、Mesh/BLE via UART 等）。
- 重要目錄：
  - `lib/`：擴充套件 library（例如 `ssd1306.py`, `htu21d.py`, `mesh_device.py`）。程式直接 import，不需變更 sys.path。
  - `MicroPython_API/`：描述 I2C/UART/TIMER 等硬體 API 與限制的文件（首要參考來源）。
  - 範例檔案分散在根目錄與 `ePy_ExtV1/`, `backup/` 等。

## ePy_Basic — Copilot 指示（精簡、可操作）

以下為讓 AI 工具能快速上手此專案的必備知識與可驗證慣例，請只依據 repo 中可找到的檔案來做改動。

1) 大局與目標
- 本 repo 提供 ePy (MicroPython) 的硬體範例與驅動，目標是在實體開發板示範 OLED、HTU21D、RGB LED 與 Mesh/BLE（透過 UART）等功能。

2) 必遵守的環境與語法限制（嚴格）
- 以 MicroPython 為執行目標：無部分標準庫，請參考 `AGENTS.md` 與 `MicroPython_API/`。
- 禁止使用：f-string、class、decorator、generator、async/await、lambda、中斷、string.encode()/decode()。
- 替代模組：`utime`（取代 time）、`ujson`（取代 json）、`ure`（取代 re）等。
- UART I/O 必須以 bytes 處理（例如 b"AT+...\r\n"）。

3) 重要目錄與範例檔（先看這些）
- `lib/`：驅動與 helper（ssd1306.py、htu21d.py、mesh_device.py）—直接 import 即可。
- `MicroPython_API/`：硬體 API 與 AT command 文件（一定要閱讀 `I2C.md`、`UART.md`、`MESH_Device_ATCMD.md`）。
- 範例：`ePy_ExtV1/oled_demo.py`、`backup/oled.py`（OLED）；`lib/htu21d.py`（溫濕度）；`lib/mesh_device.py`（Mesh/UART）。

4) 編碼風格與範例慣例（實作細則）
- 優先以 function 為單位撰寫範例，避免建立 class 或複雜抽象。
- 時間處理採輪詢：使用 `utime.ticks_ms()` 做差分判斷，避免長時間阻塞。
- 在驅動或範例開頭加入中文註解，說明硬體腳位、I2C 地址與初始化參數。

5) 開發 / 部署提示
- 測試需在實機上執行（不使用模擬器）。
- Repo 未包含上傳腳本；若新增部署說明，請在 PR 說明中列出具體工具與範例命令（例如 ampy / rshell / Thonny）。

6) 寫給 AI 的小契約（inputs / outputs / 成功準則）
- 輸入：修改檔案路徑、目標功能描述、硬體限制（I2C/UART bus）。
- 輸出：僅產生 MicroPython 相容程式碼（無 f-string、無 class），含中文註解與最小範例執行片段。
- 成功準則：程式可以被人員轉到 ePy 開發板執行，且符合 `MicroPython_API/` 中定義的 API 與限制。

7) 常見錯誤與檢查清單
- 別用 bytes <-> str 的 encode/decode；UART 全程使用 bytes。
- 若需 I2C，先檢查 `lib/ssd1306.py` 與 `MicroPython_API/I2C.md` 的 bus 與 address。
- 修改 `lib/` 驅動時，在檔頭加入相容資訊與簡短使用範例。

若有遺漏的硬體腳位表或上傳步驟，請回覆要加入的工具/命令，我會把範例與步驟整合進來。
