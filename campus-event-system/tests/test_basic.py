"""公開的基本測試。

執行方式（在 campus-event-system 資料夾中）：
    python -m pytest

注意：這些測試只涵蓋最基本的正常操作。
「全部測試通過」不代表系統沒有問題，請自行補充更多測試案例。
"""

from data.sample_data import new_db
from modules import event_manager, participant, pricing, registration, statistics, validator


def make_db():
    """每個測試都建立一份新的資料，測試之間才不會互相影響。"""
    db = new_db()
    event_manager.create_event(db, "E001", "Python 入門工作坊", "2027-01-20", "工作坊", 30, 300)
    participant.create_participant(db, "P001", "王小明", True)
    participant.create_participant(db, "P002", "林大同", False)
    return db


# ---------- 活動管理 ----------

def test_create_and_get_event():
    db = make_db()
    event = event_manager.get_event(db, "E001")
    assert event["name"] == "Python 入門工作坊"
    assert event["capacity"] == 30


def test_create_event_rejects_invalid_capacity():
    db = make_db()
    assert event_manager.create_event(db, "E002", "講座", "2027-01-21", "講座", 0, 100) is False
    assert event_manager.get_event(db, "E002") is None


def test_update_event_name():
    db = make_db()
    assert event_manager.update_event(db, "E001", name="Python 進階工作坊") is True
    assert event_manager.get_event(db, "E001")["name"] == "Python 進階工作坊"


# ---------- 報名 ----------

def test_register_success():
    db = make_db()
    assert registration.register(db, "E001", "P001") is True
    assert statistics.registration_count(db, "E001") == 1
    assert participant.get_event_participants(db, "E001") == ["王小明"]


def test_register_unknown_event():
    db = make_db()
    assert registration.register(db, "E999", "P001") is False


def test_cancel_registration():
    db = make_db()
    registration.register(db, "E001", "P001")
    assert registration.cancel(db, "E001", "P001") is True
    assert statistics.registration_count(db, "E001") == 0


# ---------- 費用 ----------

def test_student_price():
    event = {"fee": 300}
    student = {"is_student": True}
    assert pricing.calculate_fee(event, student) == 240


def test_non_student_price():
    event = {"fee": 300}
    person = {"is_student": False}
    assert pricing.calculate_fee(event, person) == 300


# ---------- 驗證 ----------

def test_empty_text_is_invalid():
    assert validator.is_valid_text("") is False
    assert validator.is_valid_text("Python") is True
