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


# import asyncio

# async def coffee(name):
#     print(name, "커피 만들기 시작")
#     await asyncio.sleep(3)
#     print(name, "커피 완성")

# async def main():
#     await asyncio.gather(
#         coffee("A"),
#         coffee("B"),
#         coffee("C")
#     )

# asyncio.run(main())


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

