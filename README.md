# SupportIQ — AI Customer Support Copilot

Phase 1: Groq-hosted LLM via LangChain ChatGroq, FastAPI backend, Streamlit UI,
Pydantic request validation.

## Requirements
- Python 3.12
- uv
- Groq API key: https://console.groq.com/keys

## Setup (Windows PowerShell)
```powershell
uv sync
Copy-Item .env.example .env
```
Put your real `GROQ_API_KEY` in `.env`. Never commit `.env`.

## Run (two terminals)
```powershell
uv run uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```
```powershell
uv run streamlit run frontend/app.py
```
API docs: http://127.0.0.1:8000/docs
Streamlit: http://localhost:8501

## Test
```powershell
uv run pytest -v
```

Default model: `llama-3.3-70b-versatile`. Check Groq's current model catalogue
before changing it: https://console.groq.com/docs/models

## Roadmap
1. Groq chat foundation
2. LangChain RAG, local sentence-transformer embeddings, FAISS, database
3. LangGraph workflows, controlled tools, guardrails
4. Evaluation, tracing, tests and demo polish

Use synthetic data only. This prototype is not production-ready.
