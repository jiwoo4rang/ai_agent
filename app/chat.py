# app/routers/chat.py
import logging

from fastapi import APIRouter, HTTPException, Path, status

from app.config import HISTORY_TOKEN_BUDGET, SYSTEM_PROMPT
from app.conversation import Conversation, ConversationError
from app.guards import check_answer, leaks_prompt, looks_like_injection
from app.history import count_messages, trim_by_tokens
from app.llm import LLMError, generate_answer
from app.models import SESSION_ID_PATTERN, ChatRequest, ChatResponse, Message
from app.schemas import ChatAnswer

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/chat", tags=["chat"])

BLOCKED_ANSWER = ChatAnswer(
    answer="죄송하지만 그 요청은 도와드릴 수 없습니다. 사내 규정에 대해 질문해 주세요.",
    category="기타",
    found_in_rules=False,
    sources=[],
)


def open_conversation(session_id: str) -> Conversation:
    conv = Conversation.load(session_id)
    if len(conv) == 0:
        conv.add("system", SYSTEM_PROMPT)
    return conv


@router.post("", response_model=ChatResponse)
async def chat(req: ChatRequest):
    logger.info("[%s] 질문 수신 (%d자)", req.session_id, len(req.message))
    if looks_like_injection(req.message):
        logger.warning("[%s] 프롬프트 인젝션 의심 입력", req.session_id)
    conv = open_conversation(req.session_id)

    try:
        conv.add("user", req.message)   # conversation에 메시지 추가, 토큰 수 초과 시 ConversationError 발생
    except ConversationError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    to_send = trim_by_tokens(conv.messages, HISTORY_TOKEN_BUDGET) # trim_by_tokens: 토큰 수가 HISTORY_TOKEN_BUDGET을 초과하면 오래된 메시지를 제거
    logger.info(
        "[%s] 보낼 메시지 %d/%d개, 약 %d토큰",
        req.session_id, len(to_send), len(conv.messages), count_messages(to_send),
    )
    try:
        result, _ = await generate_answer(to_send)  # 사용량(두 번째 값)은 6장 평가에서 쓴다. 
        # _ 는 사용량을 무시한다. usasge를 사용하지 않는 이유는 이 함수에서 사용량을 기록하지 않기 때문이다.
        # generate_answer: LLM 호출, ChatAnswer와 토큰 사용량 반환 
    except LLMError as e:
        logger.exception("[%s] LLM 호출 실패", req.session_id)
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(e))

    if leaks_prompt(result.answer, SYSTEM_PROMPT):
        logger.warning("[%s] 시스템 프롬프트 유출 차단", req.session_id)
        result = BLOCKED_ANSWER
    problems = check_answer(result)
    if problems:
        logger.warning("[%s] 답변 점검 경고: %s", req.session_id, problems)

    conv.add("assistant", result.answer)
    conv.save()
    logger.info("[%s] 응답 완료 (누적 질문 %d개, 분류 %s)", req.session_id, conv.user_turns, result.category) # %d는 정수, %s는 문자열을 출력한다. conv.user_turns: 사용자 질문 횟수, result.category: 답변 분류
#     logger.info(
#     f"[{req.session_id}] 응답 완료 "
#     f"(누적 질문 {conv.user_turns}개, 분류 {result.category})"
# )
    return ChatResponse(
        session_id=req.session_id,
        reply=result.answer,
        turns=conv.user_turns,
        category=result.category,
        found_in_rules=result.found_in_rules,
        sources=result.sources,
    )


@router.get("/{session_id}/history", response_model=list[Message])
def history(session_id: str = Path(pattern=SESSION_ID_PATTERN)):
    conv = Conversation.load(session_id)
    return [m for m in conv.messages if m["role"] != "system"]


@router.delete("/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
def reset(session_id: str = Path(pattern=SESSION_ID_PATTERN)):
    conv = Conversation(session_id)
    conv.save()
    logger.info("[%s] 대화 초기화", session_id)