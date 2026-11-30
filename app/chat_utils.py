# step01/chat_utils.py
ALLOWED_ROLES = {"system", "user", "assistant"}
Message = dict[str, str]
Conversation = list[Message]
def make_message(role: str, content: str) -> Message:
    return {
        "role": role, 
        "content": content,
        "time": __import__("datetime").datetime.now().strftime("%H:%M")
        }


def add_message(conversation, role, content):
    conversation.append(make_message(role, content))


def format_history(conversation, show_system=False):
    lines = []
    for m in conversation:
        if m["role"] == "system" and not show_system:
            continue
        lines.append(f"[{m['role']}] {m['content']}")
    return "\n".join(lines)


def is_valid_message(message: Message) -> bool:
    if not isinstance(message, dict):
        return False
    if "role" not in message or "content" not in message:
        return False
    if message["role"] not in ALLOWED_ROLES:
        return False
    if not isinstance(message["content"], str):
        return False
    return True


def trim_history(conversation: Conversation, max_tokens: int) -> Conversation:
    # Simplified token count (replace with actual tokenization logic)
    def count_tokens(text):
        return len(text.split())

    total_tokens = sum(count_tokens(m["content"]) for m in conversation)
    while total_tokens > max_tokens and conversation:
        removed = conversation.pop(0)
        total_tokens -= count_tokens(removed["content"])
    return conversation