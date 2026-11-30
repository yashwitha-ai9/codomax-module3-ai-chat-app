# 🤖 AI Chat Application – Module 03

A beginner-friendly AI Chat Application developed as part of the **Codomax Digital Solutions Generative AI Internship**.

The application uses a locally running Large Language Model (LLM) through Ollama and provides an interactive chat interface built with Streamlit.

## ✨ Features

- AI-powered conversations using Qwen 2.5 (1.5B)
- Conversation history during the session
- Custom instructions for AI responses
- Short, Medium, and Detailed response modes
- Clear Chat option
- Input and output token usage display
- Error handling for connection failures and invalid responses
- Local model execution without per-token API charges

## 🛠️ Technologies Used

- Python
- Streamlit
- Ollama
- Qwen 2.5 (1.5B)
- Requests

## ⚙️ Requirements

- Python installed
- Ollama installed and running
- Qwen 2.5 (1.5B) model downloaded

## 🚀 Setup and Run

**1. Clone the repository**

```bash
git clone https://github.com/yashwitha-ai9/codomax-module3-ai-chat-app.git
cd codomax-module3-ai-chat-app
```

**2. Create and activate a virtual environment**

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Download the Ollama model**

```bash
ollama pull qwen2.5:1.5b
```

**5. Run the application**

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`.

## 🔌 Model Connection

The application connects to Ollama's local chat API:

`http://localhost:11434/api/chat`

Ollama must be running on the same computer as the application.

## 📌 Note

This is a locally running application. Model responses are generated on the user's computer, and there are no per-token API charges. Performance depends on the available system resources.