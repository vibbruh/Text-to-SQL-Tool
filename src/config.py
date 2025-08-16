import os
from dotenv import load_dotenv
from langchain_community.llms import Ollama
from langchain_openai import ChatOpenAI

load_dotenv()

PROVIDER = os.getenv("PROVIDER", "ollama")  # "ollama" or "openai"
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///data/sample.db")
MODEL_NAME = os.getenv("MODEL_NAME", "mistral")
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.0"))
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "800"))

FORBIDDEN_SQL = [
    "INSERT", "UPDATE", "DELETE", "DROP", "TRUNCATE", "ALTER",
    "CREATE", "ATTACH", "DETACH", "REPLACE", "VACUUM", "PRAGMA"
]

def get_llm():
    if PROVIDER == "openai":
        if not OPENAI_API_KEY:
            raise RuntimeError("OPENAI_API_KEY not set for OpenAI provider")
        return ChatOpenAI(model=MODEL_NAME, temperature=TEMPERATURE, max_tokens=MAX_TOKENS)
    else:  # ollama
        return Ollama(model=MODEL_NAME, temperature=TEMPERATURE)
