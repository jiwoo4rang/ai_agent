# 기본 — text = "제 비밀번호는 abc123 입니다"에서 비밀번호를 ******로 가린 문장을 출력한다.

text = "제 비밀번호는 abc123입니다"
# masked_text = text.replace("abc123", "******")
pw = len("abc123")
masked_text = pw*"*"
print(f"제 비밀번호는 {masked_text}입니다")


# 확장 — header = "제3조 (출장)"에서 조항 번호(제3조)와 제목(출장)을 따로 뽑아 제3조 / 출장으로 출력한다. (힌트: split, strip("()"))
header = "제3조 (출장)"

article_number, title = header.split(maxsplit=1)
title = title.strip("()")
print(f"{article_number} / {title}")


header = "제3조 (출장)"
a = header.split()  # ['제3조', '(출장)']

print(a[0], "/", a[1].strip("()"))


# 도전 — role과 content를 받아 대화 기록처럼 한 줄로 출력한다. role은 9칸 오른쪽 정렬로 맞춰 줄이 가지런히 보이게 한다.
role = input()
content = input()

print(f"[{'role':>9}] content")