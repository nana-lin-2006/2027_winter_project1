# Debugging Journal

每處理一個問題就新增一筆紀錄。請寫下真實的過程，包含走錯的路。

---

## 紀錄 01

| 項目 | 內容 |
|---|---|
| 日期 | YYYY-MM-DD |
| Issue ID | （例如 QA-002，或自己發現的 SELF-01） |

**Observation：我觀察到什麼異常？**

**Reproduction：我如何重現這個問題？**

- 步驟：
- 輸入：
- 預期結果：
- 實際結果：

**AI Analysis：AI 認為原因是什麼？**

- 我問 AI 的問題（原文）：
- AI 的回答重點：

**AI Solution：AI 建議怎麼修改？**

```python
# AI 建議的程式碼
```

**My Challenge：我對 AI 的解法提出什麼質疑？**

- 質疑 1：
- 我怎麼驗證這個質疑：
- AI 對質疑的回應：

**My Decision：我是否採用 AI 的修改？為什麼？**

- [ ] 完全採用　[ ] 部分採用　[ ] 不採用
- 理由：

**Verification：我如何證明修復成功？**

**Regression Test：修改後有沒有影響其他功能？我測了哪些？**

---

## 紀錄 01

| 項目 | 內容 |
|---|---|
| 日期 | 2026-12-31 |
| Issue ID | QA-001 |

**Observation：我觀察到什麼異常？**

新增的活動直接覆蓋掉原本的活動（編號相同時）

**Reproduction：我如何重現這個問題？**

- 步驟：輸入2
- 輸入：輸入相同編號的活動
- 預期結果：應該要報錯
- 實際結果：直接覆蓋掉原本的活動

**AI Analysis：AI 認為原因是什麼？**

- 我問 AI 的問題（原文）：我現在發現我新增新活動會覆蓋到舊活動，請先幫我分析可能的原因和改善的方法
- AI 的回答重點：活動編號儲存在 Dictionary 的 Key，但目前卻使用 .values() 搜尋，建議直接檢查dictionary的key

**AI Solution：AI 建議怎麼修改？**

```python
return event_id in db["events"].keys()
```

**My Challenge：我對 AI 的解法提出什麼質疑？**

- 質疑 1：無
- 我怎麼驗證這個質疑：無
- AI 對質疑的回應：無

**My Decision：我是否採用 AI 的修改？為什麼？**

- [✅] 完全採用　[ ] 部分採用　[ ] 不採用
- 理由：和我原本的猜想相同

**Verification：我如何證明修復成功？**

修改後就沒有覆蓋到原本活動的問題

**Regression Test：修改後有沒有影響其他功能？我測了哪些？**

無，目前pytest都有過，加上他是小問題，沒有牽連到模組之間的問題

---

## 紀錄 02

| 項目 | 內容 |
|---|---|
| 日期 | 2027-01-01 |
| Issue ID | QA-002 |

**Observation：我觀察到什麼異常？**

同一個人可以重複報名同一個活動（只有後面新增的人重複才會這樣）

**Reproduction：我如何重現這個問題？**

- 步驟： 1.按5
        2.輸入E005
        3.輸入P004
        4.重複 1~3
        5.按8
        6.輸入E005，可以發現名字有重複
- 輸入：
- 預期結果：應該要報錯
- 實際結果：新增成功

**AI Analysis：AI 認為原因是什麼？**

- 我問 AI 的問題（原文）：
- AI 的回答重點：

**AI Solution：AI 建議怎麼修改？**

```python
def is_registered(db, event_id, participant_id):
    for record in db["registrations"]:
        if (record["event_id"] == event_id
                and record["participant_id"] == participant_id
                and record["status"] == "registered"):
            return True

    return False
```
方法二：

```python
def is_registered(db, event_id, participant_id):
    return any(
        record["event_id"] == event_id
        and record["participant_id"] == participant_id
        and record["status"] == "registered"
        for record in db["registrations"]
    )
```

**My Challenge：我對 AI 的解法提出什麼質疑？**

- 質疑 1：無
- 我怎麼驗證這個質疑：無
- AI 對質疑的回應：無

**My Decision：我是否採用 AI 的修改？為什麼？**

- [✅] 完全採用　[ ] 部分採用　[ ] 不採用
- 理由：和我判斷的原因相同

**Verification：我如何證明修復成功？**

重複報名的有報錯了

**Regression Test：修改後有沒有影響其他功能？我測了哪些？**

無，目前pytest都有過，並且新增報名人員功能正常

---

## 紀錄 03

| 項目 | 內容 |
|---|---|
| 日期 | 2027-01-02 |
| Issue ID | QA-003 |

**Observation：我觀察到什麼異常？**

報名人數在報名成功後沒有正確的減少，並且沒有位置之後還是可以正常報名

**Reproduction：我如何重現這個問題？**

- 步驟： 1.按5
        2.輸入E005
        3.輸入P001
        4.按1會發現報名剩餘人數沒有改
- 輸入：
- 預期結果：剩餘人數減少
- 實際結果：完全沒有變化

**AI Analysis：AI 認為原因是什麼？**

- 我問 AI 的問題（原文）：系統報名人數不會減少，導致滿員還是可以報名的狀況
- AI 的回答重點：問題主要發生在 modules/capacity.py，其中有兩個邏輯錯誤，分別造成剩餘名額不會減少，以及滿員後仍能報名，將減號改成加號以及大於等於改成等於

**AI Solution：AI 建議怎麼修改？**

```python
new_remaining = event["remaining"] + change
```

```python
def has_space(event):
    return event["remaining"] > 0
```

**My Challenge：我對 AI 的解法提出什麼質疑？**

- 質疑 1：無
- 我怎麼驗證這個質疑：無
- AI 對質疑的回應：無

**My Decision：我是否採用 AI 的修改？為什麼？**

- [✅] 完全採用　[ ] 部分採用　[ ] 不採用
- 理由：和我判斷相同
**Verification：我如何證明修復成功？**
報名後人數有正常減少，
**Regression Test：修改後有沒有影響其他功能？我測了哪些？**
無，目前pytest都有過，並且報名後人數有正常減少
但是因為cancel還有問題，所以整個系統還沒有完善，會在QA005修改
目前測了報名後的人數名額有確實減少

---

## 紀錄 04

| 項目 | 內容 |
|---|---|
| 日期 | 2027-01-02 |
| Issue ID | QA004 |

**Observation：我觀察到什麼異常？**

滿500沒有折扣50，或是會只有-50

**Reproduction：我如何重現這個問題？**

- 步驟： 1.按5
        2.輸入E004(E003)
        3.輸入P001(P002)
        4.會發現折扣沒有扣50(發現只有-50沒有八折)
- 輸入：
- 預期結果："報名成功，應繳 300 元"
- 實際結果："報名成功，應繳 400 元"

**AI Analysis：AI 認為原因是什麼？**

- 我問 AI 的問題（原文）：系統在計算價錢時也會有錯誤，應該要有滿500折扣以及學生八折折扣，幫我分析可能原因以及解決方法
- AI 的回答重點：剛好 500 元無法享有折扣，滿額折扣會覆蓋學生優惠

**AI Solution：AI 建議怎麼修改？**

```python
return fee >= DISCOUNT_THRESHOLD
```

```python
price -= DISCOUNT_AMOUNT
```

**My Challenge：我對 AI 的解法提出什麼質疑？**

- 質疑 1：無
- 我怎麼驗證這個質疑：無
- AI 對質疑的回應：無

**My Decision：我是否採用 AI 的修改？為什麼？**

- [✅] 完全採用　[ ] 部分採用　[ ] 不採用
- 理由：和我判斷相同，並且也沒有什麼跨模組的錯誤
**Verification：我如何證明修復成功？**
修改後計算正確
**Regression Test：修改後有沒有影響其他功能？我測了哪些？**
無，目前pytest都有過，且金額計算正確
手動看報表也是對的

---