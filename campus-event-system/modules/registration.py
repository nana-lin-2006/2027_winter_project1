"""報名管理：報名、取消報名、檢查是否已報名。

報名紀錄存放在 db["registrations"]（list），每一筆紀錄是：

    {"event_id": "E001", "participant_id": "P001", "amount": 240, "status": "registered"}

- amount：報名當下計算出的應繳金額
- status："registered" 表示有效報名，"cancelled" 表示已取消
取消報名時不刪除紀錄，只把 status 改成 "cancelled"，保留歷史。

報名成功時必須同時更新三個地方，三者要保持一致：
1. db["registrations"] 新增一筆有效紀錄
2. 參與者的 events 清單加入這個活動
3. 活動的剩餘名額少 1
取消報名時則反過來更新這三個地方。
"""

from modules import capacity, participant, pricing
from modules.event_manager import get_event


def is_registered(db, event_id, participant_id):
    """這位參與者目前是否「有效報名」了這個活動。"""
    for record in db["registrations"]:
        if (record["event_id"] == event_id
                and record["participant_id"] == participant_id
                and record["status"] == "registered"):
            return True
        else:
            return False
    return False


def register(db, event_id, participant_id):
    """報名活動，成功回傳 True。

    以下情況報名失敗，回傳 False，而且不修改任何資料：
    - 活動或參與者不存在
    - 已經有效報名過這個活動
    - 活動已經額滿
    """
    event = get_event(db, event_id)
    person = participant.get_participant(db, participant_id)
    if event is None or person is None:
        return False
    if is_registered(db, event_id, participant_id):
        return False
    if not capacity.has_space(event):
        return False

    amount = pricing.calculate_fee(event, person)
    db["registrations"].append({
        "event_id": event_id,
        "participant_id": participant_id,
        "amount": amount,
        "status": "registered",
    })
    participant.add_event(person, event_id)
    capacity.update_remaining(event, -1)
    return True


def cancel(db, event_id, participant_id):
    """取消報名，成功回傳 True。

    只會取消「這位參與者」在「這個活動」的有效報名。
    找不到對應的有效報名時回傳 False，而且不修改任何資料。
    """
    event = get_event(db, event_id)
    person = participant.get_participant(db, participant_id)
    if event is None or person is None:
        return False

    for record in db["registrations"]:
        if record["participant_id"] == participant_id and record["status"] == "registered":
            record["status"] = "cancelled"
            break

    participant.remove_event(person, event_id)
    capacity.update_remaining(event, 1)
    return True
