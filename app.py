
import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="Codomax AI Chat",
    page_icon="🤖"
)

st.title("🤖 AI Chat Application")
st.caption("Codomax Generative AI Internship - Module 03")

MODEL = "qwen2.5:1.5b"
API_URL = "http://localhost:11434/api/chat"

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "usage" not in st.session_state:
    st.session_state.usage = {
        "input": 0,
        "output": 0
    }

# Sidebar settings
st.sidebar.title("⚙️ Settings")

instructions = st.sidebar.text_area(
    "Custom Instructions",
    placeholder="Example: Answer in simple English."
)

response_length = st.sidebar.selectbox(
    "Response Length",
    ["Short", "Medium", "Detailed"]
)

length_instructions = {
    "Short": "Answer in 1-2 simple sentences.",
    "Medium": "Answer in one short paragraph with 3-5 key points.",
    "Detailed": "Give a detailed explanation with examples."
}

# Clear chat
if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.session_state.usage = {"input": 0, "output": 0}
    st.rerun()

# Display conversation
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

    system_prompt = length_instructions[response_length]

    if instructions.strip():
        system_prompt += " " + instructions.strip()

    api_messages = [
        {
            "role": "system",
            "content": system_prompt
        }
    ]

    api_messages.extend(st.session_state.messages)

    # Approximate input token count
    input_tokens = sum(
        len(message["content"]) for message in api_messages
    ) // 4

    try:
        with st.spinner("AI is thinking..."):

            response = requests.post(
                API_URL,
                json={
                    "model": MODEL,
                    "messages": api_messages,
                    "stream": False,
                    "options": {
                        "num_predict": {
                            "Short": 100,
                            "Medium": 300,
                            "Detailed": 600
                        }[response_length]
                    }
                },
                timeout=120
            )

            response.raise_for_status()

            result = response.json()

            assistant_response = result["message"]["content"]

            if not assistant_response.strip():
                raise ValueError("The AI returned an empty response.")

        # Save assistant response
        st.session_state.messages.append({
            "role": "assistant",
            "content": assistant_response
        })

        # Record token usage
        st.session_state.usage["input"] = result.get(
            "prompt_eval_count", input_tokens
        )

        st.session_state.usage["output"] = result.get(
            "eval_count", 0
        )

        st.rerun()

    except requests.exceptions.ConnectionError:
        st.error(
            "Cannot connect to Ollama. "
            "Please check whether Ollama is running."
        )

    except requests.exceptions.Timeout:
        st.error(
            "The AI is taking too long to respond. "
            "Please try again."
        )

    except requests.exceptions.HTTPError as error:
        st.error(f"Ollama API error: {error}")

    except (ValueError, KeyError):
        st.error("Invalid or empty response received from the AI.")

    except requests.exceptions.RequestException as error:
        st.error(f"Request failed: {error}")

# Token usage display
st.sidebar.divider()
st.sidebar.subheader("📊 Token Usage")

st.sidebar.write(
    f"Input tokens: {st.session_state.usage['input']}"
)

st.sidebar.write(
    f"Output tokens: {st.session_state.usage['output']}"
)

st.sidebar.caption("Input estimate is used if Ollama does not report usage.")
st.sidebar.caption("Local model usage — no per-token API billing.")

# Application status
st.sidebar.divider()
st.sidebar.caption("AI Connection: Local Ollama")
st.sidebar.caption(f"Model: {MODEL}")
st.sidebar.caption("Mode: Local")
