'''
# step01/chapter16.py
import time

def fake_llm(question):
    time.sleep(1)                     # 응답을 기다리는 1초
    return f"'{question}' 답변"

start = time.perf_counter()
text = ["연차", "출장", "보안"]
for q in text:
    print(fake_llm(q))
print(f"걸린 시간: {time.perf_counter() - start:.1f}초")

import asyncio   #비동기 작업 관리 도구 가져오기
import time      

async def fake_llm(question):    # 비동기 함수 만들기
    await asyncio.sleep(1)            # 기다리는 동안 다른 일을 하도록 양보한다. 그리고 다른 작업을 막지 않고 1초 기다림
    return f"'{question}' 답변"

async def main():
    start = time.perf_counter()
    results = await asyncio.gather(             # asyncio.gather(a, b, c) : 여러 코루틴을 동시에 실행하고, 모두 끝나면 결과를 순서대로 리스트로 돌려준다
        fake_llm("연차"),
        fake_llm("출장"),
        fake_llm("보안"),
    )
    print(results)
    print(f"걸린 시간: {time.perf_counter() - start:.1f}초")

asyncio.run(main())         # 비동기 프로그램의 시작점. 일반 코드에서 코루틴을 실행한다

## 비동기 예시 사례
import asyncio

async def coffee(name):
    print(name, "커피 만들기 시작")
    await asyncio.sleep(3)
    print(name, "커피 완성")

async def main():
    await asyncio.gather(
        coffee("A"),
        coffee("B"),
        coffee("C")
    )

asyncio.run(main())


async def fake_llm(q):
    print(f"{q} 시작")
    start = time.perf_counter()
    await asyncio.sleep(1)
    print(f"{q} 끝")
    end = time.perf_counter()
    p = end - start
    return q , p

async def main():
    start = time.perf_counter()  # erf_counter() : 코드가 실행되는 데 얼마나 시간이 걸렸는지 정밀하게 측정하는 함수
    a = await fake_llm("연차")
    b = await fake_llm("출장")
    print(f"await 연달아: {time.perf_counter() - start:.1f}초")

    start = time.perf_counter()
    await asyncio.gather(fake_llm("연차"), fake_llm("출장"))
    print(f"gather: {time.perf_counter() - start:.1f}초")
    

asyncio.run(main())

async def slow_llm(q):
    await asyncio.sleep(5)
    return q

async def main():
    try:
        r = await asyncio.wait_for(slow_llm("연차"), timeout=2)
    except TimeoutError:
        print("2초 안에 답이 없어 취소했다")

asyncio.run(main())

'''

# 1. 실습
# fake_llm()을 다섯 개의 질문으로 동시에 부르는 코드를 만들고 걸린 시간을 잰다.
# 질문(questions)은 리스트[ ]로 주고, 컴프리헨션과 gather(*...)를 쓴다. 
import asyncio
import time

async def fake_llm(q):
    print(f"{q} 시작")
    start = time.perf_counter() # 처음 코드부터 실행되는데 얼마나 시간이 걸렸는지 측정하는 함수
    await asyncio.sleep(1)
    print(f"{q} 끝")
    end = time.perf_counter() # 마지막 코드가 실행되는데 얼마나 시간이 걸렸는지 측정하는 함수
    p = end - start
    return q , p

async def main():
    questions = ["나이", "이름", "주소", "학교", "취미"]
    start = time.perf_counter()   # 코드가 실행되는데 얼마나 시간이 걸렸는지 측정하는 함수
    results = await asyncio.gather(*[fake_llm(q) for q in questions])
    print(results, f"{time.perf_counter() - start:.1f}초")   # 약 1.0초

asyncio.run(main())

# 확장 — 가장 오래 걸리는 3초
async def fake_llm(question, seconds):
    await asyncio.sleep(seconds)
    return f"'{question}' 답변"


async def main():
    start = time.perf_counter()
    results = await asyncio.gather(fake_llm("연차", 1), fake_llm("출장", 3), fake_llm("보안", 2))
    print(results, f"{time.perf_counter() - start:.1f}초")


asyncio.run(main())


# 도전
async def ask(question, seconds):
    try:
        return await asyncio.wait_for(fake_llm(question, seconds), timeout=2.5)
    except TimeoutError:
        return f"'{question}' 시간 초과"


async def main():
    start = time.perf_counter()
    results = await asyncio.gather(ask("연차", 1), ask("출장", 3), ask("보안", 2))
    print(results, f"{time.perf_counter() - start:.1f}초")   # ["'연차' 답변", "'출장' 시간 초과", "'보안' 답변"]  — 약 2.5초


asyncio.run(main())