# RAG Document Q&A

**A production-ready, full-stack AI application** that enables users to upload PDF documents and receive accurate, context-aware answers using Retrieval-Augmented Generation (RAG).

> Live Demo: [Frontend](https://rag-bot-documents-gi8h6occy68y3thvj7v3wi.streamlit.app) · [Backend API](https://rag-bot-documents.onrender.com/docs#/default)

---

## Overview

This project demonstrates end-to-end ownership of an AI-powered application — from document ingestion and semantic chunking to vector retrieval, LLM inference, and a fully deployed user-facing interface.

It showcases practical experience with modern AI/ML tooling, RESTful API design, stateful frontend development, and cloud deployment — built and shipped independently.

---

## Key Features

- **PDF Upload & Parsing** — Documents are ingested and parsed page-by-page using PyMuPDF, extracting clean full-text for downstream processing
- **Sliding Window Chunking** — Text is split into 1,500-character chunks with a 500-character overlap to preserve context across chunk boundaries
- **Vector Storage with Upsert** — Chunks are stored in ChromaDB using an upsert strategy, ensuring re-uploads cleanly overwrite previous document state
- **Semantic Retrieval** — Top-2 most relevant chunks are retrieved per query using ChromaDB's built-in embedding and similarity search
- **Grounded LLM Inference** — Answers are generated using Groq's LLaMA 3.1 (8B) model with a strict context-only prompt, actively preventing hallucinations
- **Chat Interface with Session History** — Streamlit frontend maintains full conversation history and document processing state across interactions
- **Production-Grade API** — FastAPI backend with structured logging, input validation, and meaningful HTTP error responses throughout

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI, Uvicorn |
| Vector Database | ChromaDB |
| PDF Parsing | PyMuPDF |
| LLM Inference | Groq API (LLaMA 3.1 8B Instant) |
| Deployment | Render (backend), Streamlit Cloud (frontend) |

---

## System Architecture

```
User (Browser)
    │
    ▼
Streamlit Frontend
    │
    │  POST /upload (PDF bytes)
    ▼
FastAPI Backend
    ├── PyMuPDF → Extract full text
    ├── Sliding window chunker (1500 chars / 500 overlap)
    └── ChromaDB upsert → Vector store

    │  POST /query (user question)
    ▼
FastAPI Backend
    ├── ChromaDB similarity search → Top-2 chunks
    ├── Groq LLaMA 3.1 → Context-grounded answer
    └── Response → User
```

**Design decision:** The RAG prompt explicitly instructs the model to answer *only* from retrieved context and respond with "I don't know" if the answer isn't present — ensuring factual grounding and preventing hallucinations.

---

## Project Structure

```
.
├── app.py                  # Streamlit frontend — file upload, chat UI, session state
├── api.py                  # FastAPI backend — REST endpoints, logging, validation
├── full_rag_pipeline.py    # Core RAG logic — chunking, embedding, retrieval, generation
├── requirements.txt        # Python dependencies
└── README.md
```

---

## Getting Started

### Prerequisites
- Python 3.9+
- A [Groq API key](https://console.groq.com)

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/rag-bot-documents.git
cd rag-bot-documents
```

### 2. Create a Virtual Environment
```bash
python -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
```bash
export GROQ_API_KEY="your_api_key_here"
```

### 5. Start the Backend
```bash
uvicorn api:app --reload
```

### 6. Launch the Frontend
```bash
streamlit run app.py
```

---

## API Reference

### `POST /upload`
Accepts a PDF file, extracts and chunks the text, and stores embeddings in ChromaDB.

| Field | Type | Notes |
|---|---|---|
| `file` | `multipart/form-data` | Must be a `.pdf` file |

**Responses:**
- `200` — Document processed successfully
- `400` — Invalid file type
- `500` — Processing error

---

### `POST /query`
Accepts a natural language query and returns a grounded answer based on the uploaded document.

**Request body:**
```json
{ "query": "What are the key findings in section 3?" }
```

**Responses:**
- `200` — `{ "answer": "..." }`
- `400` — No document uploaded, or empty query
- `500` — Query processing error

---

## Deployment

### Backend — Render
- Deployed as a FastAPI web service at `https://rag-bot-documents.onrender.com`
- API keys managed securely via environment variables
- Structured logging enabled for observability in production

### Frontend — Streamlit Cloud
- Connected to GitHub for continuous deployment
- Communicates with the live backend via the deployed API URL
- Session state persists document processing status and full chat history within a session

---

## Environment Variables

| Variable | Required | Description |
|---|---|---|
| `GROQ_API_KEY` | ✅ | API key for Groq LLM inference |

---

## Current Limitations

- In-memory ChromaDB instance — vector store is scoped to a single server session and does not persist across restarts
- Single-user architecture — concurrent users share the same in-memory collection
- Backend may experience cold start delays on Render's free tier

---

## Roadmap

- [ ] Persistent vector storage (cloud-hosted ChromaDB or Pinecone)
- [ ] Multi-user support with per-session document isolation
- [ ] User authentication and access control
- [ ] Streaming LLM responses for real-time UX
- [ ] Multi-document support and document management UI
- [ ] Configurable chunking parameters via UI

---

## Acknowledgements

Built with [FastAPI](https://fastapi.tiangolo.com/), [Streamlit](https://streamlit.io/), [ChromaDB](https://www.trychroma.com/), [PyMuPDF](https://pymupdf.readthedocs.io/), and the [Groq API](https://groq.com/).
