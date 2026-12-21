# Campus Event Management System

校園活動管理系統：活動主辦單位可以管理活動，學生可以報名活動。

## 執行方式

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # macOS
pip install -r requirements.txt

python main.py                  # 啟動文字選單
python -m pytest                # 執行測試
```

## 功能

| 模組 | 功能 |
|---|---|
| `modules/event_manager.py` | 建立、查詢、搜尋、修改活動 |
| `modules/registration.py` | 報名、取消報名、防止重複報名 |
| `modules/participant.py` | 參與者資料、報名紀錄、活動參與者名單 |
| `modules/capacity.py` | 剩餘名額檢查與更新 |
| `modules/pricing.py` | 學生優惠與滿額折扣 |
| `modules/statistics.py` | 報名人數、剩餘名額、報名率、收入 |
| `modules/validator.py` | 輸入資料驗證 |

詳細的資料結構與功能規則，請見各模組開頭的說明，以及任務文件的「系統功能規格」。

## 文件

| 文件 | 內容 |
|---|---|
| `docs/BUG_REPORT.md` | 問題清單與分析 |
| `docs/DEBUGGING_JOURNAL.md` | 除錯與 AI 協作紀錄 |
| `docs/TEST_REPORT.md` | 測試報告 |
| `docs/TECHNICAL_SUMMARY.md` | 技術說明與交接 |
