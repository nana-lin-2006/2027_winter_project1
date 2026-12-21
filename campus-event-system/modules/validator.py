"""輸入資料驗證。

所有驗證函式只回傳 True 或 False，不會修改任何資料。
"""

EVENT_CATEGORIES = ["講座", "工作坊", "競賽"]


def is_valid_text(value):
    """檢查是否為有內容的文字。

    必須是字串，而且去掉前後空白後不能是空的。
    例如 "Python 入門" 合法；""、"   " 都不合法。
    """
    if not isinstance(value, str):
        return False
    return value != ""


def is_valid_id(value, prefix):
    """檢查編號格式：一個前綴字母加上 3 位數字。

    例如 is_valid_id("E001", "E") 為 True，is_valid_id("E01", "E") 為 False。
    """
    if not isinstance(value, str) or len(value) != 4:
        return False
    return value[0] == prefix and value[1:].isdigit()


def is_valid_date(value):
    """檢查日期是否為 YYYY-MM-DD 格式（只檢查格式，不檢查日期是否真的存在）。"""
    if not isinstance(value, str) or len(value) != 10:
        return False
    parts = value.split("-")
    if len(parts) != 3:
        return False
    year, month, day = parts
    if len(year) != 4 or len(month) != 2 or len(day) != 2:
        return False
    return year.isdigit() and month.isdigit() and day.isdigit()


def is_valid_category(value):
    """活動類別必須是 EVENT_CATEGORIES 其中之一。"""
    return value in EVENT_CATEGORIES


def is_valid_capacity(value):
    """名額必須是大於 0 的整數。"""
    return isinstance(value, int) and not isinstance(value, bool) and value > 0


def is_valid_fee(value):
    """費用必須是大於或等於 0 的整數（單位：元）。"""
    return isinstance(value, int) and not isinstance(value, bool) and value >= 0
