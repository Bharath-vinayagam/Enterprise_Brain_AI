import streamlit as st

import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            ".."
        )
    )
)

from src.rag.rag_pipeline import ask_question


# -----------------------------------
# Page Config
# -----------------------------------

st.set_page_config(
    page_title="Enterprise Brain AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Enterprise Brain AI")


# -----------------------------------
# Chat History
# -----------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# -----------------------------------
# Display Previous Messages
# -----------------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# -----------------------------------
# User Input
# -----------------------------------

prompt = st.chat_input(
    "Ask about AWS..."
)

if prompt:

    # User Message

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    # Assistant Response

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            answer = ask_question(prompt)

            st.markdown(answer)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )