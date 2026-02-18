# llm_helper.py

from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os
import time

# ---------------------------------------------------
# LOAD ENV VARIABLES
# ---------------------------------------------------
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("❌ GROQ_API_KEY not found in .env file")

# ---------------------------------------------------
# INITIALIZE GROQ LLM
# ---------------------------------------------------
llm = ChatGroq(
    api_key=GROQ_API_KEY,
    model_name="llama-3.1-8b-instant",
    temperature=0.7,
    max_retries=3,
    timeout=60,
)

# ---------------------------------------------------
# SAFE INVOKE (Prevents Streamlit Crash)
# ---------------------------------------------------
def safe_llm_invoke(prompt, retries=3, delay=2):
    """
    Calls LLM safely with retry + fallback.
    Prevents app crash if Groq fails.
    """
    for attempt in range(retries):
        try:
            return llm.invoke(prompt)
        except Exception as e:
            print(f"⚠️ LLM error (attempt {attempt+1}): {e}")
            if attempt < retries - 1:
                time.sleep(delay)
            else:
                # fallback response
                class DummyResponse:
                    content = (
                        "AI is transforming industries rapidly.\n\n"
                        "The future of work will be driven by automation, "
                        "AI agents, and human-AI collaboration.\n\n"
                        "#AI #FutureOfWork"
                    )
                return DummyResponse()

# ---------------------------------------------------
# TEST
# ---------------------------------------------------
if __name__ == "__main__":
    response = safe_llm_invoke("What is the future of work in the age of AI?")
    print(response.content)
