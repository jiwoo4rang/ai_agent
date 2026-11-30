class Conversation:
    def __init__(self, session_id):
        self.session_id = session_id
        self.messages = []

    def add(self, role, content):
        self.messages.append({"role": role, "content": content})


a = Conversation("user01")      # 새로운 객체 생성
b = Conversation("user02")      # 새로운 객체 생성
a.add("user", "연차는 며칠이야?")

print(a.session_id, a.messages)
print(b.session_id, b.messages)
print(type(a), type(b))
print(a is b)  # False, 서로 다른 객체
print(a == b)  # False, 서로 다른 객체


def greet():
    return "안녕하세요"

say = greet               # 함수를 변수에 담는다 (괄호 없음)
print(say())


def shout(func):          # 함수를 받아서(함수를 인자로 받는다)
    def wrapper():
        return func() + "!!!"
    return wrapper        # 새 함수를 돌려준다

loud_greet = shout(greet)
print(loud_greet())


print("------------------------------ ")
import functools
import time


def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"[timer] {func.__name__} 실행 시간: {elapsed:.2f}초")
        return result
    return wrapper


@timer
def slow_answer(question):
    time.sleep(0.5)                  # LLM 호출을 흉낸다
    return f"'{question}'에 대한 답변"

print(slow_answer("연차는 며칠이야?"))
print(slow_answer.__name__)


print("----------------------")
def retry(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        for attempt in range(1, 4):
            try:
                return func(*args, **kwargs)
            except ConnectionError as e:
                print(f"[retry] {attempt}번째 실패: {e}")
                if attempt == 3:
                    raise
                time.sleep(0.5)
    return wrapper


state = {"calls": 0}

@retry
def call_llm(question):
    state["calls"] += 1
    if state["calls"] < 3:
        raise ConnectionError("LLM 서버 응답 없음")
    return f"'{question}'에 대한 답변"

print(call_llm("출장비 한도는?"))
print("----------------------------------------------------------------")
print("★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★ ★")
# **기본** — `Conversation`에 대화를 비우는 `clear()` 메서드를 추가한다. 단, system 메시지는 남긴다.
def clear(self) -> None:
    self.messages = [m for m in self.messages if m["role"] == "system"]


# **확장** — 마지막 user 메시지의 content를 돌려주는 `last_question` 속성을 
# `@property`로 만든다. user 메시지가 없으면 `None`을 돌려준다.
@property
def last_question(self) -> str | None:
    for m in reversed(self.messages):
        if m["role"] == "user":
            return m["content"]
    return None


# **도전** — 6장의 앵무새 챗봇을 `Conversation` 클래스로 다시 만든다(`step01/parrot.py`,
# 실행은 `uv run python -m step01.parrot`).
# 시작할 때 `Conversation.load()`로 불러오고, 답변할 때마다 `save()`한다. 
# 잘못된 입력은 `ConversationError`로 처리한다.
