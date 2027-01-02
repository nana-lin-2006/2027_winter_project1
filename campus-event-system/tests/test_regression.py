from data.sample_data import new_db
from modules import event_manager, registration, participant, pricing
import copy
from data.sample_data import load_sample_data


#QA001
def test_create_duplicate_event():
    db = new_db()

    # 新增第一個活動
    event_manager.create_event(
        db, "E001", "Python 工作坊", "2027-01-20", "工作坊", 30, 300
    )

    # 使用相同編號新增另一個活動
    result = event_manager.create_event(
        db, "E001", "AI 講座", "2027-01-21", "講座", 50, 100
    )

    # 確認新增失敗
    assert result is False

    # 確認原本的活動沒有被覆蓋
    event = event_manager.get_event(db, "E001")
    assert event["name"] == "Python 工作坊"
    assert event["capacity"] == 30
    assert event["fee"] == 300

#QA002

def test_duplicate_registration():
    db = load_sample_data()

    # 備份報名前的資料
    before = copy.deepcopy(db)

    # P002 已經報名 E001，且該紀錄不在第一筆
    result = registration.register(db, "E001", "P002")

    # 確認系統拒絕重複報名
    assert result is False

    # 確認原本的資料完全沒有改變
    assert db == before

    #QA003

def test_event_capacity():
    db = new_db()

    # 建立只有一個名額的活動
    event_manager.create_event(
        db, "E001", "Python 工作坊", "2027-01-20", "工作坊", 1, 300
    )

    # 建立兩位參與者
    participant.create_participant(db, "P001", "王小明", True)
    participant.create_participant(db, "P002", "李小華", True)

    # 第一位報名成功
    assert registration.register(db, "E001", "P001") is True

    # 確認剩餘名額減少至 0
    assert db["events"]["E001"]["remaining"] == 0

    # 備份滿員時的資料
    before = copy.deepcopy(db)

    # 第二位因為滿員，應報名失敗
    assert registration.register(db, "E001", "P002") is False

    # 確認報名失敗後資料沒有改變
    assert db == before

#QA004

def test_pricing_discount():
    student = {"is_student": True}
    non_student = {"is_student": False}

    # 1. 非學生，超過 500 元
    assert pricing.calculate_fee({"fee": 600}, non_student) == 550

    # 2. 非學生，未滿 500 元
    assert pricing.calculate_fee({"fee": 300}, non_student) == 300

    # 3. 非學生，剛好 500 元
    assert pricing.calculate_fee({"fee": 500}, non_student) == 450

    # 4. 學生，超過 500 元
    assert pricing.calculate_fee({"fee": 600}, student) == 430

    # 5. 學生，未滿 500 元
    assert pricing.calculate_fee({"fee": 300}, student) == 240

    # 6. 學生，剛好 500 元
    assert pricing.calculate_fee({"fee": 500}, student) == 350