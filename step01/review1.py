def check(label, actual, expected):
    if actual == expected:
        print(f"✅ {label}")
    else:
        print(f"❌ {label} — 기대: {expected}, 실제: {actual}")
        

# ===== 1-1 변수·연산·문자열 =====
# food_limit = 30000
# hotel_limit = 100000
# amount_text = "35000"          # 영수증에서 읽은 값은 문자열이다
# nights = 2

# food_spent = int(amount_text)          # ① 3장: 문자열 → 정수
# over = food_spent - food_limit                # ② 초과액 = 쓴 돈 - 한도
# hotel_total = hotel_limit * nights   # ③ 3장: 산술 연산자
# is_over = food_spent > food_limit    # ④ 3장: 비교 연산자

# check("1-1 형 변환", food_spent, 35000)
# check("1-1 초과액", over, 5000)
# check("1-1 숙박 한도 합계", hotel_total, 200000)
# check("1-1 초과 여부", is_over, True)

# message = f"식비 {food_spent:,}원 중 {over:,}원 초과"   # ⑤ 4장: 천 단위 쉼표  {변수: ,}
# check("1-1 안내 문구", message, "식비 35,000원 중 5,000원 초과")

# memo = "  출장 영수증 제출  "
# check("1-1 공백 제거", memo.strip(), "출장 영수증 제출")     # ⑥ 4장: 문자열 메서드 공백제거 strip()   


# # ===== 1-2 리스트·딕셔너리·반복 =====
# LIMITS = {"식비": 30000, "숙박비": 100000}

# expenses = [
#     {"date": "11-20", "category": "식비", "amount": 35000},
#     {"date": "11-20", "category": "숙박비", "amount": 90000},
#     {"date": "11-21", "category": "식비", "amount": 28000},
#     {"date": "11-21", "category": "숙박비", "amount": 120000},
# ]

# check("1-2 지출 건수", len(expenses), 4)                  # ① 5장: 개수
# check("1-2 첫 지출 금액", expenses[0]['amount'], 35000)        # ② 5장: 딕셔너리 키
# check("1-2 마지막 날짜", expenses[-1]["date"], "11-21")  # ③ 5장: 마지막 인덱스

# total = 0
# for e in expenses:
#     total += e["amount"]                                 # ④ 3장: 누적 대입 연산자
# check("1-2 총 지출", total, 273000)

# over_items = [e for e in expenses if e["amount"] >LIMITS[e["category"]]]   # ⑤ 6장: 컴프리헨션"
# check("1-2 한도 초과 건수", len(over_items), 2)

# categories = set([e["category"] for e in expenses])      # ⑥ 5장: 중복 없는 묶음
# check("1-2 항목 종류", categories, {"식비", "숙박비"})



# ===== 1-3 함수 =====
LIMITS = {"식비": 30000, "숙박비": 100000, "교통비": 0}

expenses = [
    {"date": "11-20", "category": "식비", "amount": 35000},
    {"date": "11-20", "category": "숙박비", "amount": 90000},
    {"date": "11-21", "category": "식비", "amount": 28000},
    {"date": "11-21", "category": "숙박비", "amount": 120000},
]
def make_expense(date, category, amount):
    return {"date": date, "category": category, "amount": amount}


def settle(expense):
    """한도까지만 지급하고 (지급액, 초과액)을 돌려준다."""
    limit = LIMITS[expense["category"]]
    paid = min(expense["amount"], limit)
    over = max(0, expense["amount"] - limit)  # ① 초과액
    # print(f"지급액: {paid} , 초과액: {over}")  
    return paid, over  # ② 7장: 여러 값 돌려주기


paid, over = settle(make_expense("11-20", "식비", 35000))
check("1-3 지급액", paid, 30000)
check("1-3 초과액", over, 5000)


def format_report(expenses, show_ok = False):  # ③ 7장: 기본값 (기본은 초과 항목만 보여 준다)
    lines = []
    for e in expenses:
        paid, over = settle(e)
        if over == 0 and not show_ok:
            continue                             # ④ 6장: 이번 항목은 건너뛰기
        lines.append(f"[{e['date']}] {e['category']} {paid:,}원 지급 / {over:,}원 초과")
    return "\n".join(lines)            # ⑤ 4·7장: 줄바꿈으로 합치기


print(format_report(expenses))
check("1-3 보고서 줄 수 (초과만)", len(format_report(expenses, show_ok=False).splitlines()), 2)
check("1-3 보고서 줄 수 (전체)", len(format_report(expenses, show_ok=True).splitlines()), 4)  # ⑥ 7장: 키워드 인자


def total_paid(expenses):
    return sum(settle(e)[0] for e in expenses)   # ⑦ 모두 더하기


check("1-3 총 지급액", total_paid(expenses), 248000)



# ===== 🐞 1-A =====
def over_amount(expense):
    limit = LIMITS[expense["category"]]
    over = (expense["amount"] - limit)
    return over

print(f"초과: {over}")

check("🐞 1-A 초과액 함수", over_amount(expenses[0]), 5000)


# ===== 🐞 1-B =====
def add_expense(expense, items = None):
    items = []
    items.append(expense)
    return items


trip1 = add_expense({"date": "11-20", "category": "식비", "amount": 35000})
trip2 = add_expense({"date": "11-25", "category": "식비", "amount": 12000})   # 새 출장
check("🐞 1-B 두 번째 출장 건수", len(trip2), 1)



def settle(expense):
    """한도까지만 지급하고 (지급액, 초과액)을 돌려준다."""
    
    # print(f"지급액: {paid} , 초과액: {over}")  
    
    if expense["category"] in expenses :
        limit = LIMITS[expense["category"]]
        paid = min(expense["amount"], limit)
        over = max(0, expense["amount"] - limit)  # ① 초과액
    else :
        limit = LIMITS[expense["category"]]  # 0
        paid = min(expense["amount"], limit)  # 0
        over = max(0, expense["amount"] - limit)  # ① 초과액  # 15000 - 0 = 15000
    return paid, over  # ② 7장: 여러 값 돌려주기

# ===== 🐞 1-C =====
taxi = {"date": "11-21", "category": "교통비", "amount": 15000}
check("🐞 1-C 규정에 없는 항목", settle(taxi), (0, 15000))