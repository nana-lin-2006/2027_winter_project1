"""參與者管理。

參與者資料存放在 db["participants"]（dictionary），以參與者編號為鍵：

    db["participants"]["P001"] = {
        "id": "P001",
        "name": "王小明",
        "is_student": True,   # 一定是 True 或 False
        "events": ["E001"],   # 目前有效報名的活動編號
    }
"""

from modules import validator


def create_participant(db, participant_id, name, is_student):
    """建立參與者，成功回傳 True。

    is_student 傳入 True 或 False，表示是否為學生。
    編號格式錯誤、姓名空白、或編號已經存在時回傳 False。
    """
    if not validator.is_valid_id(participant_id, "P"):
        return False
    if not validator.is_valid_text(name):
        return False
    if participant_id in db["participants"]:
        return False

    db["participants"][participant_id] = {
        "id": participant_id,
        "name": name.strip(),
        "is_student": is_student,
        "events": [],
    }
    return True


def get_participant(db, participant_id):
    """依編號取得參與者資料，找不到時回傳 None。"""
    return db["participants"].get(participant_id)


def add_event(participant, event_id):
    """把活動編號加入參與者的 events 清單（已經存在就不重複加入）。"""
    if event_id not in participant["events"]:
        participant["events"].append(event_id)


def remove_event(participant, event_id):
    """把活動編號從參與者的 events 清單移除（不存在就不做任何事）。"""
    if event_id in participant["events"]:
        participant["events"].remove(event_id)


def get_registration_history(db, participant_id):
    """回傳這位參與者目前有效報名的活動編號 list（依報名順序）。"""
    history = []
    for record in db["registrations"]:
        if record["event_id"] == participant_id and record["status"] == "registered":
            history.append(record["event_id"])
    return history


def get_event_participants(db, event_id):
    """回傳這個活動目前有效報名的參與者姓名 list（依報名順序）。"""
    names = []
    for record in db["registrations"]:
        if record["event_id"] == event_id and record["status"] == "registered":
            person = db["participants"][record["participant_id"]]
            names.append(person["name"])
    return names
