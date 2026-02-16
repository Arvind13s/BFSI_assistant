import streamlit as st
import time
from app import BFSI_Assistant 

st.set_page_config(page_title="BFSI AI Assistant")

st.title("BFSI Compliance Assistant")
st.markdown(" ")

@st.cache_resource
def load_agent():
    return BFSI_Assistant()

if "agent" not in st.session_state:
    with st.spinner("Initializing AI Brain..."):
        st.session_state.agent = load_agent()
    st.success("System Online")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask about loans, EMIs, or policies..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        message_placeholder.markdown("Thinking...")
        
        response_text = st.session_state.agent.generate_response(prompt)
        
        displayed_response = ""
        for char in response_text:
            displayed_response += char
            message_placeholder.markdown(displayed_response + "▌")
            time.sleep(0.005)
        message_placeholder.markdown(response_text)
    
    st.session_state.messages.append({"role": "assistant", "content": response_text})