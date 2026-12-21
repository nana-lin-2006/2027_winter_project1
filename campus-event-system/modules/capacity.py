"""名額管理。

每個活動有兩個名額欄位：
- capacity：總名額，建立後不會改變
- remaining：剩餘名額，永遠介於 0 到 capacity 之間
"""


def get_remaining(event):
    """回傳活動的剩餘名額。"""
    return event["remaining"]


def has_space(event):
    """還有剩餘名額可以報名時回傳 True。"""
    return event["remaining"] >= 0


def update_remaining(event, change):
    """依照變化量更新剩餘名額，成功回傳 True。

    change 是「剩餘名額」的變化量：
    - 有人報名：change = -1（剩餘名額少 1）
    - 有人取消：change = +1（剩餘名額多 1）
    更新後如果小於 0 或大於 capacity，就不修改並回傳 False。
    """
    new_remaining = event["remaining"] - change
    if new_remaining < 0 or new_remaining > event["capacity"]:
        return False
    event["remaining"] = new_remaining
    return True
