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