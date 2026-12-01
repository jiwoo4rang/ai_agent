# ui.py (프로젝트 최상위 — app 폴더 밖)
import streamlit as st
from openai import OpenAI

from app.config import MODEL_NAME, REASONING_EFFORT, SYSTEM_PROMPT

st.set_page_config(page_title="사내 규정 도우미", page_icon="💬")
st.title("💬 사내 규정 도우미")

client = OpenAI()

# ① 대화 기록 준비 — 처음 한 번만 만든다
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

# ② 지금까지의 대화 다시 그리기
for m in st.session_state.messages:
    if m["role"] == "system":
        continue
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

# ③ 새 질문 처리
if question := st.chat_input("질문을 입력하세요"):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("답변을 만드는 중..."):
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=st.session_state.messages,
                reasoning_effort=REASONING_EFFORT,
            )
            reply = response.choices[0].message.content or "(빈 답변)"
        st.markdown(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})