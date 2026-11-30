Message = dict[str, str]
Conversation = list[Message]
# 함수 정의
def greet():
    print("안녕하세요. 사내 규정 도우미입니다.")

# 함수 호출(실행)
greet()
greet()

def make_message(role, content):
    return {"role": role, "content": content}

msg = make_message("user", "연차는 며칠이야?")
print(msg)

def add_message(conversation, role, content):
    conversation.append(make_message(role, content))

conversation = []
add_message(conversation, "system", "너는 사내 규정 도우미다.")
add_message(conversation, "user", "연차는 며칠이야?")
add_message(conversation, "assistant", "입사 1년 이상이면 연 15일이다.")
add_message(conversation, "user", "출장비 한도는?")

print(len(conversation)) 

def last_messages(conversation, n=2):
    return conversation[-n:]

print(len(last_messages(conversation)))       # n을 안 주면 2
print(len(last_messages(conversation, 3)))    # 위치로 전달
print(last_messages(conversation, n=1))       # 이름으로 전달

# 줄바꿈
print('user','User', sep='\n')

# 숫자를 입력받아서 합계 구하는 프로그램
# total = 0
# for _ in range(5):
#     total += int(input("숫자를 입력하세요: "))
# print(total)                

def format_history(conversation, show_system=False):
    lines = []
    for m in conversation:
        if m["role"] == "system" and not show_system:
            continue
        lines.append(f"[{m['role']}] {m['content']}")
    return "\n".join(lines)

print(format_history(conversation))
print("---")
print(format_history(conversation, show_system=True))

# 5. 여러 값 돌려주기
def count_by_role(conversation):
    user_count = 0
    assistant_count = 0
    for m in conversation:
        if m["role"] == "user":
            user_count += 1
        elif m["role"] == "assistant":
            assistant_count += 1
    return user_count, assistant_count

users, assistants = count_by_role(conversation)
print(users, assistants)

# 6. 6. 독스트링 — 함수 설명서
def contains_banned(text, banned=("비밀번호", "주민번호", "계좌")):
    """금칙어가 하나라도 있으면 True를 돌려준다."""
    return any(word in text for word in banned)

print(contains_banned("비밀번호 바꾸는 법"))
print(contains_banned("연차 신청 방법"))
print(contains_banned("메신저 전송", banned=["메신저"]))

# 7. 변수의 범위 — 함수 안과 밖
total = 0

def add_cost(cost):
    global total
    total = cost        # 함수 안에서 새로 만든 변수
    return total

add_cost(5)
print(total)

def start_message(role, content, conversation=None):
    if conversation is None:
        conversation = []
    conversation.append({"role": role, "content": content})
    return conversation

print(start_message("user", "첫 대화"))
print(start_message("user", "새 대화"))

a= 1
def test(a):
    a += 1
test(a)
print(a)


# 메시지 하나를 받아 올바른지 검사하는 is_valid_message(message)를 만든다. 
# role이 system·user·assistant 중 하나이고, content가 공백만으로 된 것이 아니면 True다.

roles = ("system", "user", "assistant")
def is_valid_message(message: Message) -> bool:
    content = message.get("content")
    return message.get("role") in roles and content is not None and content != ""

print(is_valid_message({"role": "user", "content": "연차는 며칠이야?"}))
print(is_valid_message({"role": "user", "content": ""}))
print(is_valid_message({"role": "user", "content": "   "}))
print(is_valid_message({"role": "user", "content": None}))
print(is_valid_message({"role": "admin", "content": "연차는 며칠이야?"}))
print(is_valid_message({"role": "user"}))
print(is_valid_message({"content": "연차는 며칠이야?"}))
print(is_valid_message({"role": "user", "content": 123}))



# print(f"chat_utils 모듈의 __name__: {__name__}")

if __name__ == "__main__":
    test = []
    add_message(test, "user", "테스트 메시지")
    print(format_history(test))
    
