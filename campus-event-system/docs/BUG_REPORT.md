# Bug Report

| 項目 | 內容 |
|---|---|
| 工程師 | nana |
| 最後更新 | 2027-01-02 |

## 問題總覽

| BUG-01 | QA-00X | `模組.函式` | （類型） | 已修復 / 處理中 / 未修復 |

| Bug ID | 對應回報 | 模組 / 函式 | 類型 | 狀態 |
|---|---|---|---|---|
| BUG-01 | QA-001 | `event_manager.py` | 單一函式邏輯錯誤 | 已修復 |
| BUG-02 | QA-002 | `registration.py::is_registered()` | 單一函式邏輯錯誤 | 已修復 |
| BUG-03 | QA-003 | `capacity.py::update_remaining(event, change)``capacity.py::has_space(event)` | 單一函式邏輯錯誤＋資料結構與邊界條件| 已修復 |
| BUG-04 | QA-004 | `pricing.py::is_eligible_for_discount(fee)``pricing.py::calculate_fee(event, participant)` | 單一函式邏輯錯誤＋資料結構與邊界條件 | 已修復 |

| | | | | |


> 類型：單一函式邏輯錯誤、資料結構與邊界條件、跨模組錯誤、需求與測試不足。
> 對應回報：QA 編號；自己發現的寫 SELF。

---

## BUG-01： 新增新活動沒有正確報錯，反而覆蓋舊活動

- **對應回報：** QA001
- **影響：** 造成新增活動時的錯誤（沒有正確擋掉）
- **重現步驟：**
  1.按2
  2.輸入E001，其他照格式打
  3.按1查看
- **預期結果：** 要報錯說“建立失敗：請檢查資料格式，或活動編號是否重複“
- **實際結果：** ”活動已建立“
- **原因：** event_manager.py中event_exists檢查邏輯錯誤
- **修改方式：** 第21行return event_id in db["events"].values()改成.keys()
- **對應測試：** `tests/test_regression.py::test_create_duplicate_event`
- **Commit：** solve QA001

---

## BUG-02： 同一個人可以重複報名同一個活動，只有偶而報錯

- **對應回報：** QA002
- **影響：** 同一個人可以重複報名同一個活動（只有後面新增的人重複才會這樣）
- **重現步驟：** 
  1.按5
  2.輸入E005
  3.輸入P004
  4.重複 1~3
  5.按8
  6.輸入E005，可以發現名字有重複
- **預期結果：** 要報錯說“請確認編號是否正確、是否已經報名，以及活動是否額滿“
- **實際結果：** ”報名成功，應繳 xxx 元“
- **原因：** registration.py中is_registered()for迴圈每次都只有檢查第一個，其他都直接else掉了
- **修改方式：** 把for迴圈中的else刪掉
- **對應測試：** `tests/test_regression.py::test_duplicate_registration`
- **Commit：** solve QA002


## BUG-03：報名人數在報名成功後沒有正確的減少，並且沒有位置之後還是可以正常報名

- **對應回報：** QA003
- **影響：** 報名人數在報名成功後沒有正確的減少，並且沒有位置之後還是可以正常報名，導致人員管理亂七八糟
- **重現步驟：** 
  1.按5
  2.輸入E005
  3.輸入P001
  4.按1會發現報名剩餘人數沒有改
- **預期結果：** 剩餘人數減少
- **實際結果：** 完全沒有變化
- **原因：** capacity.py::update_remaining(event, change)的公式＋寫成-，並且capacity.py::has_space(event)判斷條件>寫成>=
- **修改方式：** 將減號改成加號以及大於等於改成等於
- **對應測試：** `tests/test_regression.py::test_event_capacity`
- **Commit：** solve-QA003

---

## BUG-04：滿500沒有折扣50，或是會只有-50

- **對應回報：** QA004
- **影響：** 算錢會不對
- **重現步驟：** 
  1.按5
  2.輸入E004(E003)
  3.輸入P001(P002)
  4.會發現折扣沒有扣50(發現只有-50沒有八折)
- **預期結果：** "報名成功，應繳 300 元"
- **實際結果：** "報名成功，應繳 400 元"
- **原因：** 剛好 500 元無法享有折扣（要改成>=），滿額折扣會覆蓋學生優惠
- **修改方式：** 判斷條件改成大於等於，計算滿額折扣時要用折扣過的價錢
- **對應測試：** `tests/test_regression.py::test_pricing_discount`
- **Commit：** solve-QA004

---



