from typing import Literal
from pydantic import BaseModel, ValidationError

from pydantic import Field

class Settings(BaseModel):
    model: str = "gpt-6-luna"
    max_tokens: int = Field(500, ge=1, le=4000)
    temperature: float = Field(0.7, ge=0, le=2)
    stream: bool = False


s = Settings(max_tokens="1000", temperature="3", stream="true")
print(s)
print(type(s.max_tokens))

try:
    Settings(max_tokens="많이")
except ValidationError as e:
    print(e)

class Message(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str


msg = Message(role="user", content="연차는 며칠이야?")
print(msg)
print(msg.role)
print(msg.model_dump())
print(msg.model_dump_json())


try:
    Message(role="admin", content=123)
except ValidationError as e:
    print(e)
    
