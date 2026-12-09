# RAG 챗봇, 초등학생도 이해하는 설명

## 0. 한 문장으로

> **RAG = "시험 보기 전에 교과서에서 관련 쪽을 찾아 펴 놓고 답하는 것"**

AI(LLM)는 아주 똑똑하지만 **우리 회사 규정은 모른다.**
그래서 질문이 오면 ① 규정집에서 관련 조항을 **찾아서** ② 질문과 **함께 건네주고** ③ "이것만 보고 답해"라고 시킨다.

---

## 1. 먼저 알아야 할 말 4개

### 함수 = 자판기

무언가를 넣으면, 정해진 일을 하고, 결과를 내놓는다.

```python
def 두배(숫자):        # def = "함수를 만들겠다", 숫자 = 넣는 것
    return 숫자 * 2    # return = 내놓는 것

결과 = 두배(5)         # 결과는 10
```

- `def`는 자판기를 **만드는 것**이다. 만들기만 하면 아무 일도 안 일어난다.
- `두배(5)`처럼 **괄호를 붙여 불러야** 움직인다.

### 클래스 = 붕어빵 틀, 객체 = 붕어빵

```python
class 강아지:
    def __init__(self, 이름):   # 태어날 때 자동으로 실행된다
        self.이름 = 이름        # self = "나 자신". 내 이름표를 붙인다

    def 짖기(self):             # 클래스 안의 함수 = 메서드 (이 강아지가 할 수 있는 행동)
        print(self.이름, "멍!")

바둑이 = 강아지("바둑이")       # 틀로 하나 찍어낸다 (객체)
바둑이.짖기()                   # "바둑이 멍!"
```

점(`.`)은 **"~의"** 라고 읽으면 된다. `바둑이.짖기()` = "바둑이**의** 짖기를 해라".

### import = 다른 상자에서 도구 빌려오기

```python
from app.rag.loader import load_document
# app 폴더 > rag 폴더 > loader.py 파일에서 > load_document 함수를 빌려온다
```

**파일끼리 연결되는 방법이 바로 이것이다.** 코드를 읽다가 모르는 이름이 나오면 파일 맨 위의 `import`를 보면 어디서 왔는지 알 수 있다.

### Document = 쪽지 한 장

이 프로젝트의 RAG에서 계속 주고받는 물건이다. `Document`는 남(LangChain)이 만들어 둔 클래스다.

```python
Document(
    page_content="제42조 (정산 기한) 출장비는 출장 종료 후 7일 이내에 ...",   # 쪽지에 적힌 글
    metadata={"article": "제42조", "title": "정산 기한"},                    # 쪽지에 붙인 이름표
)
```

---

## 2. 등장인물 (도서관 비유)

| 파일 | 별명 | 하는 일 | 넣는 것 → 나오는 것 |
|---|---|---|---|
| `app/rag/loader.py` | 읽는 사람 | 파일을 열어 글자를 꺼낸다 | 파일 경로 → 쪽지 묶음 |
| `app/rag/hwp_loader.py` | 한글 파일 전문가 | HWP만 읽는다 | HWP 파일 → 쪽지 묶음 |
| `app/rag/splitter.py` | 가위질하는 사람 | 조항별로 자른다 | 긴 글 → 조항 쪽지 62장 |
| `app/rag/store.py` | 사서 | 쪽지에 번호를 매겨 서랍에 보관하고 찾아준다 | 쪽지들 → 검색되는 서랍(벡터 DB) |
| `app/prompts.py` | 편지 쓰는 사람 | 빈칸 `{{...}}`을 채운다 | 양식 이름 + 값 → 완성된 지시문 |
| `app/llm.py` | 대답하는 박사님 | AI에게 묻는다 | 메시지 → 답변 |
| `app/config.py` | 설정 메모판 | 모델 이름, 파일 위치, 몇 개 찾을지(`TOP_K=4`) | |

### 임베딩과 벡터 DB는 뭘까?

컴퓨터는 글의 뜻을 바로 비교하지 못한다. 그래서 문장을 **숫자 좌표**로 바꾼다. 이것이 **임베딩**이다.
뜻이 비슷한 문장은 좌표도 가깝다. 지도에서 가까운 가게를 찾듯이, **질문 좌표와 가까운 조항**을 찾는다.
이 좌표들을 저장해 두는 서랍이 **벡터 DB**(여기서는 `Chroma`)이다.

---

## 3. 어떻게 움직일까?

RAG는 **두 가지 일**로 나뉜다.

### 일 A. 준비하기 (처음 한 번만)

```
alab_rules.pdf
   │  load_document()      파일 읽기
   ▼
쪽지 여러 장 (PDF는 한 쪽 = 한 장)
   │  split_by_article()   조항별로 자르기
   ▼
조항 쪽지 62장
   │  Chroma.from_documents()   숫자로 바꿔 저장
   ▼
서랍 (data/vectordb 폴더)
```

### 일 B. 대답하기 (질문할 때마다)

```
"출장비 정산은 언제까지 해야 해?"
   │  ① store.similarity_search()   가까운 조항 4개 찾기
   ▼
제42조 같은 관련 조항들
   │  ② load_prompt("grounded")     지시문 빈칸에 끼워 넣기
   ▼
"너는 규정 도우미야. <규정> ...조항... </규정>"  +  질문
   │  ③ generate_answer()           AI에게 묻기
   ▼
"7일 이내에 신청해야 합니다. (제42조)"
```

(그림 속 검색 결과와 답은 예시다.)

---

## 4. 코드를 한 줄씩 따라가기

가장 좋은 교재는 `step03/rag_by_hand.py`이다. 전체 흐름이 29줄에 다 있다.

```powershell
uv run python -m step03.rag_by_hand    # 실행하면 OpenAI 비용이 조금 든다
```

### 4-1. 시작: 서랍 열기

```python
store = get_vectorstore()
```

→ `app/rag/store.py`로 이동한다.

```python
def get_vectorstore():
    if Path(VECTORDB_DIR).exists():        # 서랍 폴더가 있고
        store = Chroma(...)                #   열어 봤더니
        if store._collection.count() > 0:  #   뭔가 들어 있으면
            return store                   #   그대로 쓴다 (여기서 함수 끝)
    return build_vectorstore()             # 아니면 새로 만든다
```

새로 만드는 함수는 이렇다.

```python
def build_vectorstore(path=RULES_PATH):    # =RULES_PATH : 안 알려주면 이 값을 쓴다
    chunks = split_by_article(load_document(path))
    ...
    store = Chroma.from_documents(chunks, get_embeddings(), ...)
    return store
```

**괄호가 겹쳐 있으면 안쪽부터** 실행한다. `load_document(path)`의 결과가 그대로 `split_by_article()`에 들어간다.

### 4-2. 파일 읽기: `load_document`

```python
suffix = path.suffix.lower()      # 확장자 확인 (.pdf)
if suffix == ".pdf":
    return load_pdf(path)         # PDF 담당에게 맡긴다
```

**안내 데스크**와 같다. 직접 읽지 않고 확장자를 보고 담당 함수를 부른다.

HWP만 `HWPLoader(path).load()`처럼 클래스를 쓴다.

- `HWPLoader(path)` : 붕어빵 틀로 하나 찍는다 (`__init__`이 파일 경로를 기억한다)
- `.load()` : 일을 시킨다
- 그런데 `HWPLoader` 안에는 `load`가 없다. `class HWPLoader(BaseLoader)`의 괄호가 **"BaseLoader의 능력을 물려받는다(상속)"** 는 뜻이라서, 부모가 가진 `load()`를 쓰는 것이다. 자식은 `lazy_load()`만 만들면 된다.

`hwp_loader.py`의 나머지(바이트 계산)는 HWP 파일 해석용이라 **지금은 몰라도 된다.**

### 4-3. 자르기: `split_by_article`

1. 나뉘어 있던 쪽들을 하나의 긴 글로 붙인다 (조항이 두 쪽에 걸칠 수 있어서)
2. `2 / 5` 같은 쪽 번호를 지운다
3. `제○조 (제목)` 모양이 있는 위치를 모두 찾는다 (`ARTICLE_PATTERN`)
4. **이번 조항 시작부터 다음 조항 시작 직전까지** 자른다
5. 이름표(조항 번호, 제목, 장)를 붙여 쪽지를 만든다

`re.compile(...)`의 암호 같은 글자는 **정규표현식**이다. "이런 모양의 글자를 찾아라"라는 뜻이다.

### 4-4. 질문하기: `ask`

```python
async def ask(question, k=TOP_K):
    docs = store.similarity_search(question, k=k)                 # ① 쪽지 4장 찾기
    regulations = "\n\n".join(d.page_content for d in docs)       # 4장의 글만 꺼내 이어 붙이기
    system = load_prompt("grounded", system=SYSTEM_PROMPT,
                         regulations=regulations)                 # ② 빈칸 채우기
    messages = [{"role": "system", "content": system},            # 박사님이 지킬 규칙
                {"role": "user", "content": question}]            # 사용자의 질문
    answer, usage = await generate_answer(messages)               # ③ 묻기
    return docs, answer, usage                                    # 세 개를 한꺼번에 돌려준다
```

- `async` / `await` : AI의 대답은 몇 초 걸린다. **"라면 물 끓는 동안 다른 일 해도 돼"** 라는 표시다.
- `asyncio.run(ask(question))` : 이런 `async` 함수를 처음 출발시키는 버튼이다.
- `answer`는 `ChatAnswer`(`app/schemas.py`)라는 **답안지 양식**이다. 그래서 `answer.answer`(답), `answer.sources`(근거 조항)처럼 칸별로 꺼낸다.

---

## 5. 꼭 알아야 할 사실: 챗봇에는 아직 RAG가 연결되지 않았다

지금 이 저장소에는 **길이 두 개** 있다.

```
[웹 챗봇]   ui.py → app/chat.py → llm.py              ← 규정을 찾지 않는다
[RAG 실습]  rag_by_hand.py → rag/store.py → llm.py    ← 규정을 찾는다
```

웹 챗봇의 흐름은 이렇다.

| 순서 | 하는 일 | 파일 |
|---|---|---|
| 1 | 화면에서 질문을 입력해 서버로 보낸다 | `ui.py` |
| 2 | 질문이 올바른지 검사한다 | `app/models.py` |
| 3 | 이전 대화를 불러온다 | `app/conversation.py`, `app/storage.py` |
| 4 | 대화가 너무 길면 오래된 것을 뺀다 | `app/history.py` |
| 5 | AI에게 묻는다 | `app/llm.py` |
| 6 | 답에 문제가 없는지 검사한다 | `app/guards.py` |
| 7 | 대화를 저장하고 화면에 돌려준다 | `app/chat.py` |

나중에 4번과 5번 사이에 **"관련 조항 찾아서 끼워 넣기"** 가 들어가면 RAG 챗봇이 된다.

---

## 6. 헷갈리기 쉬운 점

- **`store.py`가 두 개다.** `app/rag/store.py`가 진짜 사서(벡터 DB)이다. `app/store.py`는 이름과 달리 `step03/rag_by_hand.py`와 같은 실습 코드이다.
- **규정 파일을 바꿔도 서랍은 그대로다.** `get_vectorstore()`는 서랍에 뭔가 있으면 다시 만들지 않는다. 새로 만들려면 `data/vectordb` 폴더를 지운다.
- **`step03`의 파일들은 연습장이다.** 부품을 하나씩 시험해 보는 파일이다.

---

## 7. 이 순서로 공부하기

| 순서 | 파일 | 확인할 것 | 비용 |
|---|---|---|---|
| 1 | `step03/load_txt.py` | 쪽지(Document)가 어떻게 생겼나 | 없음 |
| 2 | `step03/split_articles.py` | 조항별로 잘린 모습 | 없음 |
| 3 | `step03/embed_basic.py` | 문장이 숫자가 되는 모습 | 조금 |
| 4 | `step03/rank_articles.py` | 가까운 조항 순위 | 조금 |
| 5 | `step03/chroma_basic.py` | 서랍에 저장하고 찾기 | 조금 |
| 6 | `step03/rag_by_hand.py` | 전부 합치기 | 조금 |

실행 방법: `uv run python -m step03.파일이름` (`.py`는 빼고, 프로젝트 맨 위 폴더에서)

**공부 팁:** 중간에 `print()`를 넣어 보자.

```python
docs = store.similarity_search(question, k=k)
print(type(docs), len(docs))     # 어떤 종류이고 몇 개인가?
print(docs[0])                   # 첫 번째 쪽지는 어떻게 생겼나?
```

함수를 만날 때마다 **"뭘 넣었고, 뭐가 나왔지?"** 두 가지만 확인하면 연결이 보인다.
