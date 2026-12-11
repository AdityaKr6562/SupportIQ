# SupportIQ — AI Customer Support Copilot

An AI-powered customer support application built using **Groq, LangChain, FastAPI, and Streamlit**.

SupportIQ aims to automate customer support workflows through conversational AI, retrieval-augmented generation (RAG), controlled tool execution, and AI safety mechanisms.

## Current Features

- Groq API integration using LangChain's `ChatGroq`.
- FastAPI backend.
- Streamlit conversational interface.
- Pydantic request validation.
- Environment-based configuration.
- Configurable Groq model.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core development |
| uv | Dependency management |
| Groq API | LLM inference |
| LangChain | LLM orchestration |
| FastAPI | Backend API |
| Streamlit | Frontend |
| Pydantic | Data validation |

## Architecture

```text
Streamlit Frontend
       |
       v
FastAPI Backend
       |
       v
LangChain
       |
       v
ChatGroq
       |
       v
Groq API
       |
       v
LLM Response
```

## Installation

### Requirements
- Python 3.12
- uv
- Groq API key

### Setup

```bash
git clone https://github.com/AdityaKr6562/SupportIQ.git
cd SupportIQ

uv sync
```

Create your environment file:

```powershell
Copy-Item .env.example .env
```

Add your Groq API key and model configuration to `.env`.

### Run the backend

```bash
uv run uvicorn backend.main:app --reload --port 8000
```

### Run the frontend

```bash
uv run streamlit run frontend/app.py
```

## Project Roadmap

- [x] Phase 1: Groq integration and conversational interface
- [ ] Phase 2: RAG pipeline and database integration
- [ ] Phase 3: LangGraph agentic workflows and guardrails
- [ ] Phase 4: LLM evaluation and observability

## Security

- API credentials are stored in environment variables.
- `.env` is excluded from version control.
- Synthetic data is used during development.

**Note:** SupportIQ is currently a development MVP and is not intended for production customer data.

## Author

Aditya Kumar

[GitHub Repository](https://github.com/AdityaKr6562/SupportIQ)
