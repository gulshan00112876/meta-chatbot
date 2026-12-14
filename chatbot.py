import os
import streamlit as st
from openai import OpenAI

client = OpenAI(
    api_key=os.environ.get("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

SYSTEM_PROMPT = """Tum ek ai ho jisko gulshan kumar gound ne naya hai.. Hamesha Hinglish mein jawab do jab user Hinglish mein pooche.
Jawab saaf aur seedha rakho. Agar information pakka nahi hai to bolo ki tum sure nahi ho."""

st.set_page_config(page_title="Aniket AI Assistant")
st.title("🤖 Aniket AI Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]

for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if user_input := st.chat_input("Kuch bhi poochho per hisab se..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    response = client.chat.completions.create(
        model="gemini-3.5-flash-lite",
        messages=st.session_state.messages,
    )
    reply = response.choices[0].message.content

    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)