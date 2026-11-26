
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Codomax AI Chat",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Chat Application")
st.caption("Codomax Generative AI Internship - Module 03")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar settings
st.sidebar.title("⚙️ Settings")

instructions = st.sidebar.text_area(
    "Custom Instructions",
    placeholder="Example: Answer in simple English."
)

# Prepare messages for future LLM API connection
def build_messages(history, custom_instructions):
    messages = []

    if custom_instructions.strip():
        messages.append({
            "role": "system",
            "content": custom_instructions.strip()
        })

    messages.extend(history)

    return messages


# Clear chat history
if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()


# Display previous conversation
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


# User input
user_input = st.chat_input("Type your message here...")

if user_input:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Prepare messages for an AI API
    api_messages = build_messages(
        st.session_state.messages,
        instructions
    )

    # Temporary demo response
    assistant_response = (
        "This is a demo response. "
        "The actual AI model connection is still pending."
    )

    # Display assistant response
    with st.chat_message("assistant"):
        st.info(assistant_response)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": assistant_response
    })


# Sidebar status
st.sidebar.divider()
st.sidebar.caption("AI Connection: Pending")
st.sidebar.caption("Mode: Demo")
