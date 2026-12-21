"""統計報表。

所有統計都只計算「有效報名」（status 為 "registered"），已取消的報名不列入。
"""

from modules.event_manager import get_event, list_events


def registration_count(db, event_id):
    """這個活動目前的有效報名人數。"""
    count = 0
    for record in db["registrations"]:
        if record["event_id"] == event_id and record["status"] == "registered":
            count += 1
    return count


def remaining_seats(db, event_id):
    """這個活動的剩餘名額；活動不存在時回傳 None。"""
    event = get_event(db, event_id)
    if event is None:
        return None
    return event["remaining"]


def fill_rate(db, event_id):
    """報名率（%）= 有效報名人數 ÷ 總名額 × 100，四捨五入到小數 1 位。

    活動不存在時回傳 None。
    """
    event = get_event(db, event_id)
    if event is None:
        return None
    return round(registration_count(db, event_id) / event["capacity"] * 100, 1)


def total_income(db, event_id=None):
    """有效報名的應繳金額總和。

    event_id 為 None 時計算所有活動；有給 event_id 時只計算該活動。
    已取消的報名不列入收入。
    """
    total = 0
    for record in db["registrations"]:
        if event_id is None or record["event_id"] == event_id:
            total += record["amount"]
    return total


def event_report(db):
    """產生每個活動的統計資料 list，給主選單顯示報表使用。"""
    report = []
    for event in list_events(db):
        event_id = event["id"]
        report.append({
            "id": event_id,
            "name": event["name"],
            "count": registration_count(db, event_id),
            "remaining": remaining_seats(db, event_id),
            "fill_rate": fill_rate(db, event_id),
            "income": total_income(db, event_id),
        })
    return report
