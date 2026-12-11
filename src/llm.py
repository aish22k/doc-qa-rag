from src import config

def get_llm():
    if config.LLM_PROVIDER=="groq":
        from langchain_groq import ChatGroq
        return ChatGroq(model=config.GROQ_MODEL,temperature=0)

    from langchain_google_genai import ChatGoogleGenerativeAI
    return ChatGoogleGenerativeAI(model=config.GEMINI_MODEL, temperature=0)