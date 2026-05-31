# AI Study Assistant

A RAG-powered conversational study assistant built with LangChain, FastAPI, and Streamlit. Upload your study documents and ask questions — the assistant answers from your document context, searches the web when needed, and remembers your conversation history.

---

## Features

- Document ingestion from PDF and TXT files
- RAG-based question answering using FAISS vector store
- Conversational memory with session management
- Agentic web search for questions outside the document
- Current date tool for time-aware queries
- FastAPI REST backend with Swagger documentation
- Streamlit chat interface

---

## Tech Stack

| Component       | Tool                          |
|----------------|-------------------------------|
| Chat Model      | Groq (llama-3.1-8b-instant)  |
| Embeddings      | HuggingFace (all-MiniLM-L6-v2) |
| Vector Store    | FAISS (local)                 |
| Memory          | LangChain Message History     |
| Agent Framework | LangChain Tool Calling Agent  |
| Web Search      | DuckDuckGo                    |
| Backend         | FastAPI                       |
| Frontend        | Streamlit                     |

---

## Project Structure

```
ai-study-assistant/
├── backend/
│   ├── main.py         # FastAPI endpoints
│   ├── rag.py          # Document ingestion and retrieval
│   ├── agent.py        # Agent, tools, and response logic
│   ├── memory.py       # Session memory management
│   └── .env            # API keys (not committed)
├── frontend/
│   └── app.py          # Streamlit chat interface
├── uploads/            # Uploaded documents (not committed)
├── faiss_index/        # Vector store (not committed)
├── requirements.txt
├── .gitignore
└── .env.example
```

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/DebugSaad/ai-study-assistant.git
cd ai-study-assistant
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Copy the example env file and fill in your API key:

```bash
cp .env.example backend/.env
```

Edit `backend/.env`:

```
GROQ_API_KEY=your-groq-key-here
```

Get your free Groq API key at https://console.groq.com

---

## Running the Project

### Start the FastAPI backend

```bash
cd backend
uvicorn main:app --reload --port 8000
```

### Start the Streamlit frontend

Open a second terminal:

```bash
cd frontend
streamlit run app.py
```

### Access the application

- Streamlit UI: http://localhost:8501
- FastAPI Swagger Docs: http://localhost:8000/docs

---

## Usage

1. Open the Streamlit UI in your browser
2. Upload a PDF or TXT study document from the sidebar
3. Wait for the document to be processed and indexed
4. Ask questions in the chat input
5. The assistant will answer from your document, search the web if needed, and remember the conversation

---

## API Endpoints

### POST /upload

Accepts a file upload, saves it, and ingests it into the vector store.

Request: multipart/form-data with a file field

Response:
```json
{
  "status": "success",
  "filename": "document.pdf",
  "saved_at": "uploads/document.pdf",
  "details": "Successfully ingested"
}
```

### POST /chat

Accepts a question and session ID, returns an AI-generated response.

Request:
```json
{
  "question": "What does section 4 say about third-party data tracking?",
  "session_id": "student_session_99"
}
```

Response:
```json
{
  "status": "success",
  "session_id": "student_session_99",
  "response": "Section 4 states that..."
}
```

---

## Environment Variables

| Variable      | Description              | Required |
|--------------|--------------------------|----------|
| GROQ_API_KEY | Groq API key for LLM     | Yes      |

---

## License

MIT
