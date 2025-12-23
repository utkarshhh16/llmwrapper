import streamlit as st
import requests

st.set_page_config(page_title="AI ChatBot", layout="centered")

st.title("AI-AGENT")

backend_url = "http://127.0.0.1:8000/chat"


st.sidebar.title("⚙️ Settings")
model_name = st.sidebar.selectbox("Choose Model", ["llama-3.3-70b-versatile", "gpt-4o-mini"])
system_prompt = st.sidebar.text_area("System Prompt", "You are a helpful assistant.")


if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input("Type your message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    payload = {
        "model_name": model_name,
        "system_prompt": system_prompt,
        "messages": [m["content"] for m in st.session_state.messages if m["role"] == "user"]
    }

    try:
        response = requests.post(backend_url, json=payload)
        if response.status_code == 200:
            reply = response.json().get("response", " No response")
        else:
            reply = f" Error {response.status_code}: {response.text}"
    except Exception as e:
        reply = f" Backend not running: {e}"

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)