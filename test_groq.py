
from backend.config import get_settings
from langchain_groq import ChatGroq


def test_groq():

    settings = get_settings()

    print("Testing Groq connection...")
    print("Model:", settings.groq_model)

    try:

        llm = ChatGroq(
            model=settings.groq_model,
            api_key=settings.groq_api_key,
            temperature=0.2,
            max_tokens=100,
            timeout=30
        )

        response = llm.invoke("Say hello in one sentence.")

        print("\nSUCCESS!")
        print("Response:", response.content)

    except Exception as exc:

        print("\nFAILED!")
        print("Error type:", type(exc).__name__)
        print("Error:", str(exc))


if __name__ == "__main__":
    test_groq()
