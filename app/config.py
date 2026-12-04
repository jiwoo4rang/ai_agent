# app/config.py
import os

from dotenv import load_dotenv
from app.prompts import load_prompt


load_dotenv()

MODEL_NAME = os.getenv("MODEL_NAME", "gpt-6-luna")   #getenv()로 읽어온 환경변수 값이 없으면 기본값 "gpt-6-luna"를 사용
REASONING_EFFORT = os.getenv("REASONING_EFFORT", "none")
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "500"))
SYSTEM_PROMPT = load_prompt("system", company="에이랩 주식회사")
HISTORY_TOKEN_BUDGET = int(os.getenv("HISTORY_TOKEN_BUDGET", "3000"))

# app/config.py (추가)
JUDGE_EFFORT = os.getenv("JUDGE_EFFORT", "medium")