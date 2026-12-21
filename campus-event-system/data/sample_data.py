"""範例資料。

new_db() 建立一個空的資料庫；load_sample_data() 建立一個裝好範例資料的資料庫。
整個系統的資料都放在同一個 dictionary 裡：

    db = {
        "events": {...},        # 活動，見 modules/event_manager.py
        "participants": {...},  # 參與者，見 modules/participant.py
        "registrations": [...], # 報名紀錄，見 modules/registration.py
    }
"""

from modules import event_manager, participant, registration


def new_db():
    """建立一個空的資料庫。"""
    return {"events": {}, "participants": {}, "registrations": []}


def load_sample_data():
    """建立範例資料，並透過系統的函式完成報名。"""
    db = new_db()

    event_manager.create_event(db, "E001", "Python 入門工作坊", "2027-01-20", "工作坊", 30, 300)
    event_manager.create_event(db, "E002", "AI 應用講座", "2027-01-21", "講座", 50, 0)
    event_manager.create_event(db, "E003", "校園黑客松", "2027-01-23", "競賽", 20, 600)
    event_manager.create_event(db, "E004", "網頁設計工作坊", "2027-01-22", "工作坊", 3, 500)
    event_manager.create_event(db, "E005", "資料分析講座", "2027-01-24", "講座", 1, 200)

    participant.create_participant(db, "P001", "王小明", True)
    participant.create_participant(db, "P002", "李小華", True)
    participant.create_participant(db, "P003", "林大同", False)
    participant.create_participant(db, "P004", "陳美美", True)
    participant.create_participant(db, "P005", "張志強", False)

    registration.register(db, "E001", "P001")
    registration.register(db, "E003", "P001")
    registration.register(db, "E001", "P002")
    registration.register(db, "E004", "P003")
    registration.register(db, "E002", "P004")

    return db
