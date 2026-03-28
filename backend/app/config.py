"""Configuration settings for the Content Humanizer backend."""
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", "..", ".env"))

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = "llama-3.3-70b-versatile"
CHROMA_PERSIST_DIR = os.getenv("CHROMA_PERSIST_DIR", "./chroma_db")
MAX_CONTEXT_WINDOW = int(os.getenv("MAX_CONTEXT_WINDOW", "5000"))
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
