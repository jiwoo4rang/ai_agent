print("앵무새 챗봇입니다. '종료'를 입력하면 끝납니다.")
conversation = [] # 빈 리스트

while True:  #무한반복
    user_input = input("👤 ").strip()   #input()으로 사용자 입력을 받고, strip()으로 공백 제거
    
    if user_input == "종료":  
        print("대화를 종료합니다.") 
        break # while문 종료
    if not user_input: # 사용자가 아무것도 입력하지 않았을 때
        print("질문을 입력해 주세요.")
        continue # 다음 반복으로 이동

    conversation.append({"role": "user", "content": user_input})
    reply = f"'{user_input}'라고 하셨네요."
    conversation.append({"role": "assistant", "content": reply})
    print(f"🤖 {reply}")

print(f"총 메시지 수: {len(conversation)}")