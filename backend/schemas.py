from pydantic import BaseModel, Field

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=6000)

class ChatResponse(BaseModel):
    reply: str
    provider: str
    model: str

class HealthResponse(BaseModel):
    status: str
    app: str
    provider: str
    model: str
