"""校園活動管理系統：文字選單介面。

執行方式（在 campus-event-system 資料夾中）：
    python main.py

程式啟動時會載入 data/sample_data.py 的範例資料，所有資料只存在記憶體中，
關閉程式後不會保留。
"""

from data.sample_data import load_sample_data
from modules import event_manager, participant, registration, statistics

MENU = """
========== 校園活動管理系統 ==========
1. 活動列表        2. 建立活動        3. 搜尋活動
4. 新增參與者      5. 報名活動        6. 取消報名
7. 查詢報名紀錄    8. 活動參與者名單  9. 統計報表
0. 離開"""


def show_events(events):
    """把活動 list 印成表格。"""
    if len(events) == 0:
        print("（沒有符合的活動）")
        return
    for e in events:
        print(f"{e['id']}  {e['date']}  [{e['category']}]  {e['name']}"
              f"  費用 {e['fee']} 元  剩餘 {e['remaining']}/{e['capacity']}")


def handle_create_event(db):
    event_id = input("活動編號（例如 E006）：").strip()
    name = input("活動名稱：")
    date = input("日期（YYYY-MM-DD）：").strip()
    category = input("類別（講座／工作坊／競賽）：").strip()
    capacity_text = input("名額：").strip()
    fee_text = input("費用：").strip()
    if not capacity_text.isdigit() or not fee_text.isdigit():
        print("建立失敗：名額與費用必須是整數")
        return
    ok = event_manager.create_event(db, event_id, name, date, category,
                                    int(capacity_text), int(fee_text))
    if ok:
        print("活動已建立")
    else:
        print("建立失敗：請檢查資料格式，或活動編號是否重複")


def handle_search(db):
    keyword = input("名稱關鍵字（不限請直接按 Enter）：").strip()
    category = input("類別（不限請直接按 Enter）：").strip()
    # 空字串代表「不限」，轉成 None 再傳給 find_events
    if keyword == "":
        keyword = None
    if category == "":
        category = None
    show_events(event_manager.find_events(db, keyword, category))


def handle_create_participant(db):
    participant_id = input("參與者編號（例如 P006）：").strip()
    name = input("姓名：")
    is_student = input("是否為學生？(y/n)：").strip().lower()
    ok = participant.create_participant(db, participant_id, name, is_student)
    if ok:
        print("參與者已建立")
    else:
        print("建立失敗：請檢查編號格式、姓名，或編號是否重複")


def handle_register(db):
    event_id = input("活動編號：").strip()
    participant_id = input("參與者編號：").strip()
    if registration.register(db, event_id, participant_id):
        amount = db["registrations"][-1]["amount"]
        print(f"報名成功，應繳 {amount} 元")
    else:
        print("報名失敗：請確認編號是否正確、是否已經報名，以及活動是否額滿")


def handle_cancel(db):
    event_id = input("活動編號：").strip()
    participant_id = input("參與者編號：").strip()
    if registration.cancel(db, event_id, participant_id):
        print("已取消報名")
    else:
        print("取消失敗：找不到這筆有效報名")


def handle_history(db):
    participant_id = input("參與者編號：").strip()
    person = participant.get_participant(db, participant_id)
    if person is None:
        print("找不到這位參與者")
        return
    event_ids = participant.get_registration_history(db, participant_id)
    print(f"{person['name']} 的有效報名：")
    if len(event_ids) == 0:
        print("（沒有報名紀錄）")
    for event_id in event_ids:
        event = event_manager.get_event(db, event_id)
        print(f"- {event_id} {event['name']}（{event['date']}）")


def handle_participants(db):
    event_id = input("活動編號：").strip()
    event = event_manager.get_event(db, event_id)
    if event is None:
        print("找不到這個活動")
        return
    names = participant.get_event_participants(db, event_id)
    print(f"{event['name']} 的參與者（{len(names)} 人）：")
    for i, name in enumerate(names, start=1):
        print(f"{i}. {name}")


def handle_report(db):
    print("編號  報名人數  剩餘名額  報名率  收入  活動名稱")
    for row in statistics.event_report(db):
        print(f"{row['id']}  {row['count']:>6}  {row['remaining']:>8}"
              f"  {row['fill_rate']:>5}%  {row['income']:>5}  {row['name']}")
    print(f"總收入：{statistics.total_income(db)} 元")


def main():
    db = load_sample_data()
    while True:
        print(MENU)
        choice = input("請選擇：").strip()
        if choice == "1":
            show_events(event_manager.list_events(db))
        elif choice == "2":
            handle_create_event(db)
        elif choice == "3":
            handle_search(db)
        elif choice == "4":
            handle_create_participant(db)
        elif choice == "5":
            handle_register(db)
        elif choice == "6":
            handle_cancel(db)
        elif choice == "7":
            handle_history(db)
        elif choice == "8":
            handle_participants(db)
        elif choice == "9":
            handle_report(db)
        elif choice == "0":
            print("再見！")
            break
        else:
            print("請輸入 0～9")


# 只有直接執行 python main.py 時才會啟動選單；被 import（例如測試）時不會執行。
# 作用就像 C/C++ 的 main() 進入點。
if __name__ == "__main__":
    main()
