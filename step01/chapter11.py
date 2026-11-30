# step01/chapter11.py
from typing import Literal  # type hint에서 Literal을 사용하기 위해 import

Role = Literal["system", "user", "assistant"] # 역할을 나타내는 타입
Message = dict[str, str]                      # 메시지를 나타내는 타입
Conversation = list[Message]                  # 대화를 나타내는 타입        


def make_message(role: Role, content: str) -> Message:   # 역할과 내용을 받아 메시지를 생성하는 함수
    return {"role": role, "content": content}            # return으로 메시지를 반환


def last_messages(conversation: Conversation, n: int = 2) -> Conversation: # 대화에서 마지막 n개의 메시지를 반환하는 함수
    return conversation[-n:] # 마지막 n개의 메시지를 슬라이싱하여 반환


def count_by_role(conversation: Conversation) -> dict[str, int]: # 대화에서 역할별 메시지 수를 세는 함수
    counts: dict[str, int] = {} # 역할별 메시지 수를 저장할 딕셔너리 초기화
    for m in conversation:      # 대화의 각 메시지를 순회하며 역할별로 메시지 수를 세기
        counts[m["role"]] = counts.get(m["role"], 0) + 1  # get() 메서드를 사용하여 역할별 메시지 수를 세고, 없으면 0으로 초기화 후 1을 더함
    return counts                                         # 역할별 메시지 수를 담은 딕셔너리를 반환


def find_message(conversation: Conversation, keyword: str) -> Message | None: # 대화에서 특정 키워드를 포함하는 메시지를 찾는 함수
    for m in conversation: # 대화의 각 메시지를 순회하며 키워드를 포함하는 메시지를 찾기
        if keyword in m["content"]: # 키워드가 메시지의 내용에 포함되어 있는지 확인
            return m                # 키워드를 포함하는 메시지를 반환
    return None                     # 키워드를 포함하는 메시지가 없으면 None을 반환


conversation: Conversation = [      # 대화 예시를 담은 리스트
    make_message("user", "연차는 며칠이야?"), # 사용자 메시지 생성
    make_message("assistant", "입사 1년 이상이면 연 15일이다."), # 어시스턴트 메시지 생성
]
print(last_messages(conversation, 1))   # 마지막 1개의 메시지를 출력
print(count_by_role(conversation))      # 역할별 메시지 수를 출력
print(find_message(conversation, "15일"))  # 15일을 포함하는 메시지를 찾아 출력
print(find_message(conversation, "출장"))  #  출장을 포함하는 메시지를 찾아 출력 (없으면 None)

print(make_message("admin", 123))

print(make_message.__annotations__)

#**기본** — 9장 `app/storage.py`의 `save_conversation()`, `load_conversation()`에 타입 힌트를 붙인다.

# **확장** — 7장 실습(`step01/chapter07.py`)의 `is_valid_message()`, `trim_history()`,
# `estimate_tokens()`, `total_tokens()`에 타입 힌트를 붙인다.

# **도전** — `uv run --with pyright pyright step01/chapter07.py`로 검사하고, 나오는 오류를 모두 고친다.