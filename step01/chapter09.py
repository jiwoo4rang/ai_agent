from pathlib import Path

p = Path("data") / "conversations" / "user01.json"
# print(p)
# print(p.name, p.stem, p.suffix)
# print(p.parent)
# print(p.exists())
# print(Path("data/regulations.txt").exists())

# 기본
def search_regulations(keyword, path="data/regulations.txt"):
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if keyword in line]

for line in search_regulations("보안"):
    print(line)
    
# 확장 
# 규정 문서를 조항별로 나눠 -> if line.startswith("제") and "조 (" in line:   # 조항 제목이면
# {"제1조 (근무 시간)": [본문 줄들], ...} 형태의 딕셔너리를 만들고,  -> sessions = {}   # 딕셔너리 생성
# 조항별 본문 줄 수를 출력한다.  -> print(title, len(body))

sections = {}   # 딕셔너리 생성
current = None  # 현재 조항 제목을 저장할 변수

with open("data/regulations.txt", "r", encoding="utf-8") as f:  # regulation.txt규정 문서 열기
    for line in f:                                     # 규정 문서의 각 줄을 반복
        line = line.strip()                            # 줄 양쪽 공백 제거
        if line.startswith("제") and "조 (" in line:   # 조항 제목이면
            current = line                             # 현재 조항 제목을 저장
            sections[current] = []                     # 조항 제목을 키로 하고, 본문 줄들을 담을 빈 리스트를 값으로 딕셔너리에 추가
        elif line and current:                         # 현재 조항 제목이 있고, 줄이 비어있지 않으면
            sections[current].append(line)             # 현재 조항 제목의 본문 줄들을 리스트에 추가

for title, body in sections.items():                   # sections 딕셔너리의 각 조항 제목과 본문 줄들을 반복
    print(title, len(body))                            # 조항 제목과 본문 줄 수를 출력
    
    
#도전
# 6장에서 만든 앵무새 챗봇(step01/parrot.py)에 app/storage.py를 연결한다.
# 시작할 때 이전 대화를 불러오고, 메시지가 추가될 때마다 저장한다.
# 다시 실행해서 기록을 입력하면 이전 대화가 보여야 한다. 
# 실행은 uv run python -m step01.parrot으로 한다.

