# step03/rag_fail_cases.py — 6장: 헷갈리는 질문에서 검색이 맞는 조항을 가져오는지 보기
from app.rag.store import get_vectorstore

store = get_vectorstore()   # 크로마 객체가 없으면 만들고, 있으면 연다 (app/rag/store.py)

cases = [
    ("출장비 정산은 언제까지?", "제42조"),
    ("출장 보고서는 언제까지?", "제43조"),
    ("비밀번호는 며칠마다 바꿔?", "제52조"),
    ("노트북 보안 점검은 얼마나 자주 해?", "제57조"),
    ("할머니 돌아가시면 휴가 며칠?", "제27조"),
    ("할머니 돌아가시면 경조금 얼마?", "제65조"),
    ("제53조가 뭐야?", "제53조"),
]
hit = 0     # 맞힌 개수 (int 타입)
for question, gold in cases:    # 문제를 하나씩 꺼낸다
    found = [d.metadata["article"] for d in store.similarity_search(question, k=4)]  # d에는 doucument 객체가 들어있음
    ok = gold in found      # 정답이 찾은 것 안에 있나?
    hit += ok               # true = 1, false = 0 으로 더한다
    print(f"{'O' if ok else 'X'} {question:<22} 정답 {gold} / 검색 {found}")
print(f"\n정답 조항이 검색 결과 4개 안에 든 비율: {hit}/{len(cases)}")