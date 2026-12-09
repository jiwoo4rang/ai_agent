# app/conversation.py
from app.storage import load_conversation, save_conversation
from pydantic import ValidationError
from app.models import Message as MessageModel

Message = dict[str, str]

class ConversationError(Exception):
    """대화 처리 중 발생하는 에러"""


class Conversation:
    ALLOWED_ROLES = {"system", "user", "assistant"}           # 클래스 변수

    def __init__(self, session_id: str, system_prompt: str | None = None):
        self.session_id = session_id                         # 인스턴스 변수
        self.messages: list[Message] = []
        if system_prompt:
            self.add("system", system_prompt)

    def add(self, role: str, content: str) -> None:
        try:
            message = MessageModel(role=role, content=content)
        except ValidationError as e:
            raise ConversationError("올바르지 않은 메시지다") from e
        self.messages.append(message.model_dump())

    def last(self, n: int = 2) -> list[Message]:
        return self.messages[-n:]

    @property       
    def user_turns(self) -> int:
        return sum(1 for m in self.messages if m["role"] == "user")  # 1은 user 역할의 메시지 수를 세는 것

    def to_text(self, show_system: bool = False) -> str:      
        lines = []
        for m in self.messages:         
            if m["role"] == "system" and not show_system:
                continue
            lines.append(f"[{m['role']}] {m['content']}") 
        return "\n".join(lines)

    def save(self) -> None:
        save_conversation(self.session_id, self.messages)

    @classmethod        # 객체 생성없이 사용할 수 있음
    def load(cls, session_id: str) -> "Conversation": # cls는 클래스 자체를 나타내며, 이 메서드가 호출될 때 어떤 클래스에서 호출되었는지를 나타냄
        conv = cls(session_id)  # Conversation 객체를 생성하고, session_id를 전달하여 초기화
        conv.messages = load_conversation(session_id) # load_conversation 함수를 호출하여 해당 session_id에 대한 메시지 목록을 불러와서 conv.messages에 할당
        return conv

    def __len__(self) -> int:       
        return len(self.messages)

    def __str__(self) -> str:
        return f"Conversation({self.session_id}, 메시지 {len(self)}개)"
    
    