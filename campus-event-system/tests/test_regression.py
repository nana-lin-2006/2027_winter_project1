from data.sample_data import new_db
from modules import event_manager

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