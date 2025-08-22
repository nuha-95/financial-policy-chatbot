
"""
Streamlit chat app that answers questions about the financial policy doc.
"""

import sys, os
sys.path.append(os.path.dirname(__file__))



import streamlit as st
from retriever import retrieve
from memory import Memory
from utils import format_answer

st.set_page_config(page_title="Finance Policy Chatbot", layout="centered")

if "memory" not in st.session_state:
    st.session_state.memory = Memory()

st.title("📘 Finance Policy Chatbot")

user_msg = st.chat_input("Ask about the policy...")

if user_msg:
    # Retrieve
    hits = retrieve(user_msg, top_k=3)
    answer, cites = format_answer(hits, user_msg)

    # Memory update
    st.session_state.memory.remember(user_msg, answer)

    # Display
    with st.chat_message("user"):
        st.write(user_msg)
    with st.chat_message("assistant"):
        st.write(answer)
        if cites:
            st.caption("Sources: " + ", ".join(cites))
