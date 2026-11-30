import os

from app.config import MODEL_NAME, MAX_TOKENS
from dotenv import load_dotenv

print(MODEL_NAME, MAX_TOKENS, type(MAX_TOKENS))

from app.chat_utils import is_valid_message, trim_history

load_dotenv()          # .env 파일을 읽어 환경 변수로 등록

api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("MODEL_NAME", "gpt-6-luna")
timeout = os.getenv("TIMEOUT_SECONDS", "30")

print("API 키 설정 여부:", bool(api_key))
print(f"모델: {model}")
print(f"타임아웃: {timeout} ({type(timeout).__name__})")
print(os.getenv("NOT_EXIST"))

# **기본** — `app/chat_utils.py`에 7장 실습의 `is_valid_message()`와 `trim_history()`를 추가하고,
# `step01/chapter08.py`에서 import해 사용한다(실행은 `uv run python -m step01.chapter08`).

conversation = [
    {"role": "user", "content": "연차는 며칠이야?"},
    {"role": "assistant", "content": "1년 이상 근무하면 15일이야."},
]
print("첫 메시지 유효 여부:", is_valid_message(conversation[0]))
print("최근 대화:", trim_history(conversation, max_tokens=4))

# **확장** — `make_message()`가 메시지에 `"time"` 키로 현재 시각(`"%H:%M"` 형식)을 함께 넣도록 고친다.




# **도전** — `app/config.py`를 만들어 `.env`에서 `MODEL_NAME`과 `MAX_TOKENS`(정수)를 읽어 두고,
# `step01/chapter08.py`에서 `from app.config import MODEL_NAME, MAX_TOKENS`로 가져다 출력한다.
# `MAX_TOKENS`가 `.env`에 없으면 500을 쓴다.
