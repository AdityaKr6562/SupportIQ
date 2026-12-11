from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from backend.config import get_settings

SYSTEM_PROMPT = (
    "You are SupportIQ, a helpful customer support assistant. Be concise, polite, "
    "and transparent. Do not invent order details, company policies, refunds, or "
    "actions. If information is missing, say so and ask for the minimum information "
    "needed. You cannot issue refunds or modify customer accounts in this phase."
)

def build_chat_model() -> ChatGroq:
    settings = get_settings()
    return ChatGroq(
        model=settings.groq_model,
        api_key=settings.groq_api_key,
        temperature=settings.temperature,
        max_tokens=settings.max_tokens,
        max_retries=2,
        timeout=60,
    )

def generate_reply(message: str) -> tuple[str, str]:
    settings = get_settings()
    prompt = ChatPromptTemplate.from_messages([
        ("system", SYSTEM_PROMPT),
        ("human", "{customer_message}"),
    ])
    chain = prompt | build_chat_model()
    result = chain.invoke({"customer_message": message})
    return str(result.content), settings.groq_model
