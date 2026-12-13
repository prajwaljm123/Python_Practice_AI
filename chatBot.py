from typing import Literal, TypedDict, cast

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types


class ChatMessage(TypedDict):
    role: Literal["user", "assistant"]
    content: str


load_dotenv()


@st.cache_resource
def get_client():
    return genai.Client()


st.set_page_config(page_title="Gemini Chatbot")
st.title("Gemini Chatbot")
st.caption("Ask a question to start a conversation.")

if "messages" not in st.session_state:
    st.session_state.messages = []

messages = cast(list[ChatMessage], st.session_state["messages"])

for message in messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Type your message..."):
    messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            conversation = [
                types.Content(
                    role="user" if message["role"] == "user" else "model",
                    parts=[types.Part.from_text(text=message["content"])],
                )
                for message in messages
            ]

            with st.spinner("Thinking..."):
                response = get_client().models.generate_content(
                    model="gemini-3.8-flash",
                    contents=conversation,
                )

            if not response.text:
                raise ValueError("The model returned an empty response.")

            reply = response.text
            st.markdown(reply)
            messages.append({"role": "assistant", "content": reply})
        except Exception as exc:
            st.error(f"Could not generate a response: {exc}")
