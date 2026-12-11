from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from backend.config import get_settings
from backend.llm import generate_reply
from backend.schemas import ChatRequest, ChatResponse, HealthResponse

import logging

logger = logging.getLogger(__name__)

settings = get_settings()
app = FastAPI(title="SupportIQ API", description="SupportIQ customer support copilot API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501", "http://127.0.0.1:8501"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "SupportIQ API is running", "docs": "/docs"}

@app.get("/health", response_model=HealthResponse)
def health():
    return HealthResponse(status="ok", app="SupportIQ", provider="Groq", model=settings.groq_model)


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:
        reply, model_name = generate_reply(request.message)

        return ChatResponse(
            reply=reply,
            provider="Groq",
            model=model_name
        )

    except Exception as exc:

        # Print the actual exception in the Uvicorn terminal
        logger.exception("Groq LLM request failed")

        raise HTTPException(
            status_code=502,
            detail=f"LLM request failed: {type(exc).__name__}: {str(exc)}"
        ) from exc

