from pydantic import ValidationError
from app.models import Message, ChatRequest, ChatResponse, ConversationData

print(Message(role="user", content="   연차는 며칠이야?   "))

for bad in [
    {"role": "user", "content": "    "},
    {"role": "user", "content": ""},
    {"role": "user", "content": "가" * 2001},
]:
    try:
        Message(**bad)
    except ValidationError as e:
        err = e.errors()[0]
        print(err["type"], "|", err["msg"])
        
        
    data = {
    "session_id": "user01",
    "messages": [
        {"role": "user", "content": "연차는 며칠이야?"},
        {"role": "assistant", "content": "입사 1년 이상이면 연 15일이다."},
    ],
}
conv = ConversationData.model_validate(data)
print(type(conv.messages[0]))
print(conv.messages[-1].content)
print(len(conv.messages))

bad = {"session_id": "user01", "messages": [
    {"role": "user", "content": "안녕"},
    {"role": "bot", "content": "안녕"},
]}
try:
    ConversationData.model_validate(bad)
except ValidationError as e:
    print(e.errors()[0]["loc"], e.errors()[0]["msg"])