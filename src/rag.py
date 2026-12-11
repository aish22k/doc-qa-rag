from langchain_core.prompts import ChatPromptTemplate
from src import config 
from src.llm import get_llm

PROMPT=ChatPromptTemplate.from_template(
    """"
    You are a document assistant. Answer the question ONLY using the context below.
    If the answer is not in the context, say: "I couldn't find this in the document."
    Mention the page number(s) you used, like (Page 12).

    Context:{context}

    Question:{question}

    Answer:

    """
)

def answer(question , index, k=config.TOP_K):
    docs=index.similarity_search(question,k=k)

    context="\n\n".join(
        f"[Page{d.metadata.get('page',0)+1}]\n{d.page_content}" for d in docs
    )


    messages=PROMPT.format_messages(context=context, question=question)
    response=get_llm().invoke(messages)

    pages = sorted({d.metadata.get("page", 0) + 1 for d in docs})
    return {"answer": response.content, "sources": pages, "chunks": docs}