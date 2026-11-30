# ... while 문 안에 추가
save_conversation(SESSION_ID, conversation)

conversation = [
    {"role": "system", "content": "너는 사내 규정 도우미다."},
    {"role": "user", "content": "연차는 며칠이야?"},
    {"role": "assistant", "content": "입사 1년 이상이면 연 15일이다."},
    {"role": "user", "content": "출장비 한도는?"},
    {"role": "assistant", "content": "식비 30,000원, 숙박비 100,000원이다."},
]




# 기본 — conversation에서 assistant의 답변만 🤖 답변 형태로 출력한다.
for message in conversation:
    if message["role"] == "assistant":
        print(f"🤖 {message['content']}")
        
# 확장 — 컴프리헨션으로 content가 10글자 이dk만든다.
coversation_roles = [m["role"] for m in conversation if len(m["content"]) >= 10]
print(coversation_roles)

# 도전 — 앵무새 챗봇(step01/parrot.py)을 개선한다. 
# ① 기록을 입력하면 지금까지의 대화를 보여 준다.
# ② 금칙어가 들어 있으면 대화에 저장하지 않고 경고만 출력한다.
banned = ["비밀번호", "주민번호", "계좌"]
conversation = []

while True:
    user_input = input("👤 ").strip()
    if user_input == "종료":
        break
    if user_input == "기록":
        for m in conversation:
            print(f"   [{m['role']}] {m['content']}")
        continue
    if any(word in user_input for word in banned):
        print("🤖 민감한 정보는 입력하지 마세요.")
        continue
    conversation.append({"role": "user", "content": user_input})
    reply = f"'{user_input}'라고 하셨네요."
    conversation.append({"role": "assistant", "content": reply})
    print(f"🤖 {reply}")