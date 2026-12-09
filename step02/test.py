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
# slow_answer = timer(slow_answer)와 동일
# timer 외부 함수의 반환 값은 wrapper 함수이므로
# slow_answer에는 wrapper 함수가 들어간다.
# timer 함수의 매개 변수로는 slow_answer가 들어가고
# wrapper 함수의 매개 변수로는
# slow_answer의 매개 변수였던 question이 들어간다.
# 매개 변수도 지역 변수다.
# 클로저 함수로 구성했기 때문에
# 내부 함수 wrapper가 매개 변수로 넘어온 slow_answer를 까먹지 않는다.
# result = func()구문을 통해
# 매개 변수로 넘어온 slow_answer 함수를 실행시키면서도
# result에 저장할 수 있다.
# 즉, 기존의 func(= slow_answer)의 역할을 다하면서
# 시간을 측정하는 기능을 추가한 함수가 wrapper가 된다.
# slow_answer에 wrapper를 반환한다고 했으니
# 우리는 slow_answer()를 통해서 업그레이드된 함수를 사용할 수 있게 된다.