"""活動管理：建立、查詢、修改活動。

活動資料存放在 db["events"]（dictionary），以活動編號為鍵：

    db["events"]["E001"] = {
        "id": "E001",
        "name": "Python 入門工作坊",
        "date": "2027-01-20",
        "category": "工作坊",
        "capacity": 30,     # 總名額
        "remaining": 30,    # 剩餘名額
        "fee": 300,         # 報名費（元）
    }
"""

from modules import validator


def event_exists(db, event_id):
    """活動編號已經存在時回傳 True。"""
    return event_id in db["events"].values()


def create_event(db, event_id, name, date, category, capacity, fee):
    """建立新活動，成功回傳 True。

    以下情況不建立活動，回傳 False：
    - 任何欄位格式不正確（規則見 validator.py）
    - 活動編號已經存在（不可以覆蓋原有的活動）
    """
    if not validator.is_valid_id(event_id, "E"):
        return False
    if not validator.is_valid_text(name) or not validator.is_valid_date(date):
        return False
    if not validator.is_valid_category(category):
        return False
    if not validator.is_valid_capacity(capacity) or not validator.is_valid_fee(fee):
        return False
    if event_exists(db, event_id):
        return False

    db["events"][event_id] = {
        "id": event_id,
        "name": name.strip(),
        "date": date,
        "category": category,
        "capacity": capacity,
        "remaining": capacity,
        "fee": fee,
    }
    return True


def get_event(db, event_id):
    """依編號取得活動資料，找不到時回傳 None。"""
    return db["events"].get(event_id)


def event_date(event):
    """排序用：取出活動日期。"""
    return event["date"]


def list_events(db):
    """回傳所有活動的 list，依日期由早到晚排序。"""
    return sorted(db["events"].values(), key=event_date)


def find_events(db, keyword=None, category=None):
    """搜尋活動，回傳符合條件的活動 list（依日期排序）。

    - keyword：活動名稱包含這段文字；None 表示不限
    - category：活動類別完全相同；None 表示不限
    兩個條件都有給的時候，必須「同時符合」才會被選出。
    """
    results = []
    for event in list_events(db):
        match_keyword = keyword is None or keyword in event["name"]
        match_category = category is None or event["category"] == category
        if match_keyword or match_category:
            results.append(event)
    return results


def update_event(db, event_id, name=None, date=None, fee=None):
    """修改活動的名稱、日期或費用，成功回傳 True。

    參數為 None 表示該欄位不修改。
    活動不存在、或任何一個新資料格式錯誤時，什麼都不改並回傳 False。
    已經完成的報名，應繳金額不會因為改價而改變。
    """
    event = get_event(db, event_id)
    if event is None:
        return False
    if name is not None and not validator.is_valid_text(name):
        return False
    if date is not None and not validator.is_valid_date(date):
        return False
    if fee is not None and not validator.is_valid_fee(fee):
        return False

    if name is not None:
        event["name"] = name.strip()
    if date is not None:
        event["date"] = date
    if fee is not None:
        event["fee"] = fee
    return True
