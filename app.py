
import streamlit as st

st.set_page_config(
    page_title="Codomax AI Chat",
    page_icon="🤖"
)

st.title("🤖 AI Chat Application")
st.caption("Codomax Generative AI Internship - Module 03")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Custom instructions
st.sidebar.title("Settings")
instructions = st.sidebar.text_area(
    "Custom Instructions",
    placeholder="Example: Answer in simple English."
)

# Clear chat
if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    # Temporary demo response
    with st.chat_message("assistant"):
        st.info(
            "AI connection is not configured yet. "
            "This is a demo interface."
        )

    st.session_state.messages.append({
        "role": "assistant",
        "content": "AI connection is not configured yet. This is a demo interface."
    })

st.sidebar.caption("AI connection: Pending")
