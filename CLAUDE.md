# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

사내 규정 질문에 답하는 LLM 챗봇(가상 회사 "에이랩")이며, 장(STEP)별로 확장해 가는 수업 실습 저장소다. 주석·docstring·문서는 한국어로 쓴다.

## 명령어

프로젝트 루트에서 실행한다. 데이터·로그·평가 경로가 상대 경로다. `.env`(`.env.example` 복사)에 OpenAI API 키가 필요하다.

```powershell
uv sync
uv run uvicorn app.main:app --reload     # 서버 http://127.0.0.1:8000/docs
uv run streamlit run ui.py               # 화면 http://127.0.0.1:8501 (서버가 먼저 떠 있어야 한다)

uv run pytest tests/test_graders.py                              # LLM을 부르지 않는 테스트
uv run pytest tests/test_graders.py::test_injection_detector     # 테스트 하나
uv run pytest                                                    # test_eval.py 포함: 실제 LLM 호출, 비용 발생

uv run python -m evals.run_eval --label <이름> [--runs 3] [--with-rules]   # 비용 발생, evals/results/에 저장
uv run python -m evals.compare <이전.json> <이후.json>
uv run python -m step03.split_basic      # app을 import하는 실습 스크립트는 -m으로 실행
```

린터·포매터는 설정되어 있지 않다. `test_eval.py`의 통과 기준은 `MIN_PASS_RATE`(기본 0.8)다.

## 구조

- 요청 흐름: `ui.py` → `POST /chat`(`app/chat.py`, `app/routers/`가 아니다) → 입력 검증(`models.py`) → 대화 로드(`data/conversations/{session_id}.json`) → 토큰 예산으로 기록 자르기(`history.py`) → `llm.generate_answer` → 출력 점검(`guards.py`) → 저장.
- LLM 호출은 LangChain `ChatOpenAI`(Responses API)의 구조화 출력이다. 답변 형식은 `schemas.ChatAnswer`이고, 필드의 `description`이 모델에 전달되므로 프롬프트의 일부로 다룬다. 실패는 모두 `LLMError`로 바꾸며 API는 503을 돌려준다.
- 설정은 `config.py`(환경 변수: `MODEL_NAME`, `REASONING_EFFORT`, `MAX_OUTPUT_TOKENS`, `HISTORY_TOKEN_BUDGET`, `JUDGE_EFFORT`). 프롬프트는 `prompts/*.md`이고 `load_prompt`가 `{{키}}`를 채우며, 남은 자리가 있으면 에러다.
- 평가(`evals/`)는 `dataset.jsonl` 문항을 형식 → 규칙(`graders.grade_rule`, `guards` 재사용) → LLM 채점자(`judge.py`) 순으로 채점한다.
- `app/rag/`는 `load_document`(txt·md·pdf·hwp·docx)와 `split_by_article`(조항 하나 = 청크 하나)을 제공한다. PDF만 페이지마다 `Document`가 나뉜다.

## 알아둘 점

- 챗봇은 아직 규정 문서를 프롬프트에 넣지 않는다. `app/rag/`와 `prompts/grounded.md`는 서버에 연결되어 있지 않고, `grounded.md`는 평가에서만 쓴다. 따라서 평가 점수가 실제 챗봇 동작과 다를 수 있다.
- `evals/run_eval.py`의 `clean_context` 호출은 함수의 `return` 뒤에 있어 실행되지 않는다.
- `app/routers/memos.py`(메모리 저장), `app/chat_utils.py`, 루트 `main.py`는 챗봇 흐름과 무관하다.
- `README.md`는 UTF-16 인코딩이다.