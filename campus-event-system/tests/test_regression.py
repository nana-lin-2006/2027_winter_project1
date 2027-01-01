from data.sample_data import new_db
from modules import event_manager
import copy
from data.sample_data import load_sample_data
from modules import registration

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