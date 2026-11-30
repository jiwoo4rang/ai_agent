from app.storage import load_conversation, save_conversation
from app.conversation import Conversation, ConversationError
import logging

logging.basicConfig(filename="data/ai_agent.log", level=logging.INFO)  # 로그를 파일에 남기도록 설정
# SESSION_ID = "me"       #앵무새 챗봇의 대화 기록을 저장할 세션 ID를 지정한다.
conv = Conversation.load("me")
print(f"이전 대화 {len(conv)}개를 불러왔다.")

# conversation = load_conversation(SESSION_ID)  
# 앵무새 챗봇의 대화 기록을 불러온다. 파일이 없으면 빈 리스트를 돌려준다.

print("앵무새 챗봇입니다. '종료'를 입력하면 끝납니다.")
banned = ["비밀번호", "주민번호", "계좌"]


# while True:
#     user_input = input("👤 ").strip()
#     if user_input == "종료":
#         break
    # if user_input == "기록":
    #     for m in conversation:
    #         print(f"   [{m['role']}] {m['content']}")
    #     continue
    # if any(word in user_input for word in banned):
    #     logging.warning("금칙어가 포함된 입력을 차단했다")
    #     print("🤖 민감한 정보는 입력하지 마세요.")
    #     continue

#     logging.info("사용자 입력: %s", user_input)
#     conversation.append({"role": "user", "content": user_input})
#     reply = f"'{user_input}'라고 하셨네요."
#     conversation.append({"role": "assistant", "content": reply})
#     save_conversation(SESSION_ID, conversation)
#     print(f"🤖 {reply}")

while True:
    user_input = input("👤 ")
    if user_input.strip() == "종료":
        break
    if user_input == "기록":
        for m in conv.messages:
            print(f"   [{m['role']}] {m['content']}")
            continue
    if any(word in user_input for word in banned):
            logging.warning("금칙어가 포함된 입력을 차단했다")
            print("🤖 민감한 정보는 입력하지 마세요.")
            continue
    
    try:
        conv.add("user", user_input)
    except ConversationError as e:
        print(f"🤖 {e}")
        continue
    reply = f"'{user_input.strip()}'라고 하셨네요."
    conv.add("assistant", reply)
    conv.save()
    print(f"🤖 {reply}")

print(f"총 메시지 수: {len(conv)}")