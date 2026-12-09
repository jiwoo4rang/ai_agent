# 기본 — step03/doc_stats.py
from app.rag.loader import load_document     #파일 확장자에 맞는 방법으로 문서를 읽는다. (txt·pdf·hwp)

#Document(쪽)마다 글자 수와 메타데이터, 그리고 글자 수 합계를 출력
for path in ["data/docs/alab_rules.txt", "data/docs/alab_rules.pdf", "data/docs/alab_rules.hwp"]:
    docs = load_document(path) 
    print(f"===== {path}")
    for i, d in enumerate(docs):
        print(f"  {i + 1}번째 Document: {len(d.page_content)}자 {d.metadata}")
    print(f"  합계: {sum(len(d.page_content) for d in docs)}자")