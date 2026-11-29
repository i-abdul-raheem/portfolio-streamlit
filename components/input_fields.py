from typing import Literal
import streamlit as st


def text_input(
    label: str,
    value: str | None = None,
    type: Literal["url", "password", "default", "search", "phone", "email"] = "default",
) -> str | None:
    return st.text_input(label=label, value=value, type=type)


def chat_input(
    label: str,
    value: str | None = None,
    type: Literal["url", "password", "default", "search", "phone", "email"] = "default",
):
    with st.chat_message("user"):
        st.write("Hello 👋")
    with st.chat_message("ai"):
        st.write("Hi 👋")
    with st.chat_message("assistant"):
        st.write("Hi 👋")
    with st.chat_message("human"):
        st.write("Hi 👋")
    return st.chat_input(placeholder="Your message")
