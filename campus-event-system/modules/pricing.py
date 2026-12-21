"""費用計算。

計算規則（依照順序套用）：
1. 從活動的原價開始。
2. 學生優惠：參與者是學生時，打 8 折。
3. 滿額折扣：活動「原價」滿 500 元（含 500 元）時，再折 50 元。
4. 四捨五入到整數，金額最低為 0 元。

例如原價 600 元的活動：
- 學生：600 × 0.8 = 480，原價滿 500 再折 50，應繳 430 元
- 非學生：600 − 50 = 550 元
"""

STUDENT_RATE = 0.8
DISCOUNT_THRESHOLD = 500
DISCOUNT_AMOUNT = 50


def is_eligible_for_discount(fee):
    """原價是否達到滿額折扣的門檻。"""
    return fee > DISCOUNT_THRESHOLD


def calculate_fee(event, participant):
    """計算這位參與者報名這個活動的應繳金額（整數）。"""
    price = event["fee"]
    if participant["is_student"]:
        price = price * STUDENT_RATE
    if is_eligible_for_discount(event["fee"]):
        price = event["fee"] - DISCOUNT_AMOUNT
    return max(round(price), 0)
