# step01/chapter14.py
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
response = requests.get(url, timeout=10)

print(response.status_code)
print(response.headers["Content-Type"])

data = response.json()
print(type(data))
print(data["id"], data["userId"])
print(data["title"])

response = requests.get(
    "https://jsonplaceholder.typicode.com/comments",
    params={"postId": 1},
    timeout=10,
)
print(response.url)

comments = response.json()
print(type(comments), len(comments))
print(comments[0]["email"])

new_post = {
    "title": "연차 신청 질문",
    "body": "연차는 며칠 전까지 신청해야 하나요?",
    "userId": 1,
}
response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=new_post,
    timeout=10,
)
print(response.status_code)
print(response.json())

# 예시
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[1] / ".env")
api_key = os.getenv("OPENAI_API_KEY")
if not api_key or not api_key.strip():
    raise RuntimeError("OPENAI_API_KEY를 프로젝트의 .env 파일이나 실행 환경에 설정하세요.")

response = requests.post(
    "https://api.openai.com/v1/chat/completions",
    headers={"Authorization": f"Bearer {api_key}"},
    json={
        "model": "gpt-6-luna",
        "messages": [
            {"role": "system", "content": "너는 사내 규정 도우미다."},
            {"role": "user", "content": "연차는 며칠이야?"},
        ],
    },
    timeout=30,
)

# try:
#     result = response.json()
# except requests.exceptions.JSONDecodeError as exc:
#     raise RuntimeError(f"OpenAI 응답을 JSON으로 읽을 수 없습니다 (HTTP {response.status_code})") from exc

# if not response.ok or "choices" not in result:
#     message = result.get("error", {}).get("message", "응답에 choices가 없습니다")
#     raise RuntimeError(f"OpenAI API 요청 실패 (HTTP {response.status_code}): {message}")

# reply = result["choices"][0]["message"]["content"]
# print(reply)


import requests

# 도전
import functools
import time

def retry(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        for attempt in range(1, 4):
            try:
                return func(*args, **kwargs)
            except (requests.ConnectionError, requests.Timeout) as e:
                print(f"[retry] {attempt}번째 실패: {type(e).__name__}")
                if attempt == 3:
                    raise
                time.sleep(1)
    return wrapper


@retry
def fetch_post(post_id: int) -> dict | None:
    url = f"http://127.0.0.1:9999"
    # try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()             # 4xx, 5xx이면 예외를 일으킨다
    return response.json()
    # except requests.HTTPError as e:
    #     print(f"HTTP 에러: {e}")
    # except requests.Timeout:
    #     print("응답 시간 초과")
    # except requests.ConnectionError:
    #     print("서버에 연결할 수 없다")
    # return None


try:
    print(fetch_post(1)["id"])
    print(fetch_post(999))
except (requests.ConnectionError, requests.Timeout) as e:
    print(f"재시도 후 요청 실패: {type(e).__name__}")

try:
    requests.get("http://127.0.0.1:9999", timeout=3)
except requests.ConnectionError as e:
    print("연결 실패:", type(e).__name__)


todos = requests.get(
    "https://jsonplaceholder.typicode.com/todos",
    params={"userId": 1},
    timeout=10,
).json()
done = [t for t in todos if t["completed"]]
print(len(todos), len(done))

# 기본
user = requests.get("https://jsonplaceholder.typicode.com/users/1", timeout=10).json()
print(user["name"], "/", user["company"]["name"])