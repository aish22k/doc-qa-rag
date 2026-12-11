import os
from dotenv import load_dotenv

load_dotenv()

EMBED_MODEL="sentence-transformers/all-MiniLM-L6-v2"

CHUNK_SIZE=800
CHUNK_OVERLAP=100

TOP_K=4

LLM_PROVIDER = "groq"
#GEMINI_MODEL=os.getenv("GEMINI_MODEL","llama-3.3-70b-versatile")
GROQ_MODEL=os.getenv("GROQ_MODE","openai/gpt-oss-120b")