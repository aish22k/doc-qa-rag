from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from  langchain_community.vectorstores import FAISS

from src import config

def load_pdf(Path):
    return PyPDFLoader(Path).load()

def chunk_docs(docs ,chunk_size=config.CHUNK_SIZE,overlap=config.CHUNK_OVERLAP):
    splitter=RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=overlap
    )
    return splitter.split_documents(docs)

def get_embeddings():
    return HuggingFaceEmbeddings(model_name=config.EMBED_MODEL)

def build_index(pdf_path,chunk_size=config.CHUNK_SIZE,overlap=config.CHUNK_OVERLAP):
    docs=load_pdf(pdf_path)
    chunks=chunk_docs(docs,chunk_size,overlap)
    print(f"Loaded {len(docs)} pages->{len(chunks)} chunks")
    return FAISS.from_documents(chunks,get_embeddings()
    )
