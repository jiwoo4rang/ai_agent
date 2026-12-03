# step02/token_demo.py
import tiktoken

enc = tiktoken.get_encoding("o200k_base")

samples = [
    "How many vacation days do I have?",
    "연차는 며칠이야?",
    "연차는 사용일 3일 전까지 전자결재로 신청해야 한다.",
    "너가 할 수 있는 걸 알려줘.",
    "Tell me what you can do."
]
for text in samples:
    tokens = enc.encode(text)
    print(f"{len(text):>3}글자 → {len(tokens):>3}토큰 | {text}")

print(enc.encode("연차"))
print([enc.decode([t]) for t in enc.encode("전자결재")])

questions = [
    ("이 코드는 왜 오류가 나나요?", "Why does this code throw an error?"),
    ("이 이메일을 더 정중하게 고쳐 주세요.", "Could you make this email more polite?"),
    ("이번 주말에 서울에서 뭐 하면 좋을까요?", "What should I do in Seoul this weekend?"),
]

print("\n한국어·영어 질문 토큰 수 비교 (한국어 ÷ 영어)")
for korean, english in questions:
    korean_tokens = len(enc.encode(korean))
    english_tokens = len(enc.encode(english))
    ratio = korean_tokens / english_tokens

    print(f"\n한국어 ({korean_tokens}토큰) | {korean}")
    print(f"영어   ({english_tokens}토큰) | {english}")
    print(f"한국어는 영어의 {ratio:.2f}배")
