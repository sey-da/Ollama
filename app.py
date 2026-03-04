import streamlit as st
import ollama

st.title("Local ChatGPT with Ollama")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    st.write(message["role"] + ": " + message["content"])

user_input = st.text_input("Ask something")

if st.button("Send"):
    st.session_state.messages.append({"role": "user", "content": user_input})

    response = ollama.chat(
        model="gemma:2b",
        messages=st.session_state.messages
    )

    answer = response["message"]["content"]

    st.session_state.messages.append({"role": "assistant", "content": answer})

    st.write("Assistant:", answer)