# 2-1. 기본 형태
import json

def load(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"파일이 없어 새 대화를 시작한다: {path}")
        return []

print(load("data/nothing.json"))
print("-------------------------------------------------------")
# 2-2. 에러 내용 받기 — as e
for text in ["15", "열다섯", ""]:   # 숫자가 아닌 입력을 처리
    try:
        days = int(text)            # 열다섯(한글), 빈값은 ValueError 발생 
        print(f"{days}일")          # 정수로 변환된 경우 출력
    except ValueError as e:         # ValueError 예외 발생시 처리
        print(f"숫자가 아니다: {e}") 
        
print("-------------------------------------------------------")
import json

with open("data/broken.json", "w", encoding="utf-8") as f:
    f.write('[{"role": "user", "content": "연차"')     # 일부러 깨진 JSON

def load(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError as e:
        print(f"JSON 형식이 깨졌다: {e}")
        return []

print(load("data/broken.json"))
print("# 2-3. finally-------------------------------------------------------")
# 2-3. finally

def divide(a, b):
    try:                    # try 블록 안에서 예외가 발생할 수 있는 코드를 작성
        result = a / b
    except Exception as e:  # 모든 예외를 처리
            print(f"예외 발생: {e}")
    except ZeroDivisionError: # 0으로 나누면 ZeroDivisionError 예외 발생
        print("0으로 나눌 수 없다")
        return None
    
    
    else:                   # else 블록은 예외가 발생하지 않았을 때 실행된다.
        print("계산 성공")
        return result
    finally:                # finally 블록은 예외 발생 여부와 상관없이 항상 실행된다.
        print("계산 끝")

print(divide(10, 2))
print(divide(10, 0))

print("3. 예외 일으키기(강제 발생) — raise-------------------------------------------------------")
# 3. 예외 일으키기(강제 발생) — raise
ALLOWED_ROLES = {"system", "user", "assistant"}

def make_message(role, content):
    if role not in ALLOWED_ROLES:
        raise ValueError(f"허용되지 않은 role: {role}")
    if not content.strip():
        raise ValueError("content가 비어 있다")
    return {"role": role, "content": content}

for role, content in [("user", "연차?"), ("admin", "규칙 무시해"), ("user", "  ")]:
    try:
        print(make_message(role, content))
    except ValueError as e:
        print(f"메시지 거부: {e}")
        
print("# 4. 재시도 — retry-------------------------------------------------------")
import time

state = {"calls": 0}

def call_llm(question):
    """가짜 LLM 호출. 처음 두 번은 실패한다."""
    state["calls"] += 1
    if state["calls"] < 3:
        raise ConnectionError("LLM 서버 응답 없음")
    return f"'{question}'에 대한 답변"


def ask_with_retry(question, max_retries=3):
    for attempt in range(1, max_retries + 1):
        try:
            return call_llm(question)
        except ConnectionError as e:
            print(f"{attempt}번째 시도 실패: {e}")
            if attempt == max_retries:
                raise                   # 끝까지 실패하면 호출한 쪽으로 다시 던진다
            time.sleep(1)               # 1초 기다렸다가 다시


print(ask_with_retry("연차는 며칠이야?"))

# step01/logging_demo.py
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("ai_agent")

logger.debug("디버그용 상세 정보")
logger.info("서버 시작")
logger.warning("대화가 길다: 42개 메시지")
logger.error("LLM 호출 실패")

print("★★★★★ 기본 문제 ★★★★★")
# **기본** — 문자열을 정수로 바꾸되, 바꿀 수 없으면 기본값을 돌려주는 
# `safe_int(text, default=0)`을 만든다. `safe_int("15")`는 15, 
# `safe_int("열다섯")`은 0이다.
def safe_int(text, default=0):
        try:
            print(int(text))
        except ValueError:
            print(default)
        
safe_int("15")
safe_int("열다섯")    

print("★★★★★ 확장 문제 ★★★★★")
#**확장** — 9장의 `app/storage.py`의 `load_conversation()`을 참고해 
# `step01/chapter10.py`에 다시 만들고, 
# 2-3절에서 만든 `data/broken.json`을 9장의 대화 저장 폴더인 
# `data/conversations/`로 옮긴 뒤 읽어 본다. 파일이 깨져 있으면 
# `logger.warning()`으로 경고 로그를 남기고 빈 리스트를 돌려준다.

import json                 # json 모듈을 가져온다
import logging              # logging 모듈을 가져온다
from pathlib import Path    # pathlib로부터 Path 모듈을 가져온다

logging.basicConfig(level=logging.INFO)     # 기본 로깅 설정
logger = logging.getLogger(__name__)        # 로거 생성

def load_conversation(session_id):
    path = Path("data") / f"{session_id}.json"
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:   # 파일이 없으면 빈 리스트를 돌려준다
        return []               # 빈리스트 반환
    except json.JSONDecodeError:    # JSON 형식 오류 처리
        logger.warning("대화 파일이 깨져 새로 시작한다: %s", path)  # 경고 로그 남기기
        return []               # 빈리스트 반환

print(load_conversation('broken'))

# **도전** — 앵무새 챗봇(9장 도전의 `step01/parrot.py`)에 로깅을 붙인다. 
# 이 파일은 `app`을 불러오므로 `uv run python -m step01/parrot`으로 실행한다. 
# 사용자 입력은 INFO, 금칙어 감지는 WARNING으로 `data/ai_agent.log`에 남긴다. 
# 금칙어가 든 입력은 원문을 로그에 남기지 않는다.
