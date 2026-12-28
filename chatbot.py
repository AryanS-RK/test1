import streamlit as st
from pathlib import Path
from dotenv import load_dotenv

st.title ("Pokemon Expert Chatbot")
prompt = st.text_input("Ask me anything about Pokemon! (Type 'quit' to exit or 'reset' to start over)")
import os



if prompt:

    st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })
    st.chat_message("user").write(prompt)

    response = "Hello! I got your message."

    st.chat_message("assistant").write(response)

    st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })
