import requests
import streamlit as st

st.set_page_config(page_title="SupportIQ", page_icon="💬", layout="wide")
api_url = st.sidebar.text_input("Backend URL", "http://127.0.0.1:8000")
st.sidebar.caption("Phase 1 · Groq-powered chat foundation")
st.sidebar.caption("Use synthetic examples only. Do not enter real customer or payment information.")

st.title("💬 SupportIQ")
st.subheader("AI Customer Support Copilot")
st.write("Ask a customer support question. Responses are generated using the Groq API.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

prompt = st.chat_input("How can I help you today?")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        slot = st.empty()
        slot.markdown("Thinking...")
        try:
            response = requests.post(
                f"{api_url.rstrip('/')}/chat",
                json={"message": prompt},
                timeout=90,
            )
            response.raise_for_status()
            data = response.json()
            answer = data["reply"]
            slot.markdown(answer)
            st.caption(f"Provider: {data['provider']} · Model: {data['model']}")
        except requests.exceptions.ConnectionError:
            answer = "Cannot connect to the backend. Start FastAPI and retry."
            slot.error(answer)
        except requests.exceptions.Timeout:
            answer = "The request timed out. Please retry."
            slot.error(answer)
        except requests.exceptions.HTTPError:
            try:
                detail = response.json().get("detail", "Backend request failed.")
            except Exception:
                detail = "Backend request failed."
            answer = f"Request failed: {detail}"
            slot.error(answer)
        except Exception:
            answer = "An unexpected error occurred."
            slot.error(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})

if st.sidebar.button("Clear conversation"):
    st.session_state.messages = []
    st.rerun()
