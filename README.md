# 🧠 HumanizeAI PRO

A fully dynamic, agentic AI-content humanization pipeline built with **LangGraph**, **FastAPI**, **ChromaDB**, **Groq**, and **React**.

Unlike simple text-spinners, HumanizeAI PRO leverages a sophisticated multi-agent LangGraph workflow. It uses raw statistical and linguistic analyses (custom Python tools) to detect if text sounds robotic, dynamically retrieves human-writing templates via local RAG (ChromaDB), and iteratively critiques its own LLM generations to break out of common "AI-sounding" patterns.

## 🚀 Key Features

- **Strict AI Pattern Detection**: Detects minimal traces of AI generation (sentence length uniformity, corporate buzzwords, transition phrase density) using regex math + LLM evaluation.
- **Dynamic Self-Correcting Loop**: If generated text sounds too much like an AI, the `quality_check` agent creates a rigorous critique and feeds it *back* to the humanizer up to 3 times to force a genuinely human-sounding output.
- **Agentic RAG Engine**: Uses local `ChromaDB` embeddings to retrieve actual human-writing techniques (like intentional hedging, fragment sentences, and emotional texturing) to guide generation.
- **Blazing Fast**: Powered entirely by the **Groq API** (`llama-3.3-70b-versatile`), meaning complex multi-agent iterations take seconds rather than minutes.
- **Premium Glassmorphism UI**: Beautiful, fully responsive React frontend with real-time detection score gauges and pipeline progress animations.

---

## 🏗️ Architecture

```mermaid
graph TD
    A[React JSX Frontend<br>Vite + Glass UI] -->|REST API| B[FastAPI Server]
    B --> C{LangGraph Workflow}
    C --> D[AI Detector Agent]
    C --> E[Humanizer Agent]
    
    D -->|Pattern Analyzer| F[Regex Linguist Tool]
    D -->|Stats Analyzer| G[Statistical Metrics Tool]
    
    E -->|Retrieval| H[(ChromaDB Vector Store)]
    H -->|Human Examples| E
    
    C --> I[Quality Critic Agent]
    I -->|Critique Fail Loop| E
    I -->|Pass| B
```

---

## 🛠️ Installation & Setup

### Prerequisites
- Node.js (for React frontend)
- Python 3.10+ (using `uv` or `pip`)
- A [Groq Console](https://console.groq.com/) API key

### 1. Clone the Repository
```bash
git clone https://github.com/Sibghat-629/AI_Humanizer_1.0.git
cd AI_Humanizer_1.0
```

### 2. Configure the Environment
Create a `.env` file in the root directory and add your keys:
```env
GROQ_API_KEY=gsk_your_groq_api_key_here
CHROMA_PERSIST_DIR=./chroma_db
MAX_CONTEXT_WINDOW=5000
```

### 3. Setup the Backend
The backend utilizes FastAPI running through `uvicorn`.
```bash
cd backend
# Create your virtual environment with your tool of choice (eg: uv)
uv venv
# Activate the venv (.venv\Scripts\activate on Windows, source .venv/bin/activate on Mac/Linux)

# Install dependencies
uv pip install -r requirements.txt

# Start the uvicorn API hot-reloader
python -m uvicorn app.main:app --reload --port 8000
```
*(On first execution, the backend will take a minute to download the local ONNX embedding model for ChromaDB pattern retrieval).*

### 4. Setup the Frontend
The frontend uses Vite, React, and Vanilla CSS Tokens.
```bash
cd frontend

# Install dependencies
npm install

# Start the client
npm run dev
```

### 5. Start Humanizing 🚀
Open `http://localhost:5173/` in your browser. Paste AI generated text into the input field, switch your intensity between `Light`, `Balanced`, or `Aggressive` (depending on how human vs. perfectly structured you want it to be), and execute the LangGraph pipeline!

---

## 🛡️ License
Built by Sibghat-629. Feel free to fork and extend the LangGraph nodes for deeper custom generation workflows!
