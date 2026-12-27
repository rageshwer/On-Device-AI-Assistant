"""
This config file contains the necessary methods for ease of use
"""
from pathlib import Path
from huggingface_hub import hf_hub_download
from langchain_chroma import Chroma
from langchain_community.chat_models import ChatLlamaCpp
from langchain_community.embeddings import LlamaCppEmbeddings

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

#============================================================================================

def resolve_model(path, repo_id):
    path = Path(path)
    if not path.is_absolute():
        path = Path(__file__).resolve().parents[1] / path
    if path.is_file() and path.stat().st_size:
        return str(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    return hf_hub_download(repo_id=repo_id, filename=path.name, local_dir=path.parent)


def get_embedding_model(path):
    path = resolve_model(path, "nomic-ai/nomic-embed-text-v1.5-GGUF")
    return LlamaCppEmbeddings(model_path=path,verbose=False)


def build_vector_store(path:str, embedding_model):
    loader = PyMuPDFLoader(path)
    doc = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=2000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(doc)

    vector_store = Chroma.from_documents(chunks,embedding_model)
    return vector_store

#============================================================================================
def get_llm(path):
    path = resolve_model(path,"bartowski/Qwen2.5-1.5B-Instruct-GGUF")
    chat_llm = ChatLlamaCpp(
        model_path = path,
        max_tokens=4096,        # max completion token
        n_ctx = 8192,        # context window
        verbose=False
    )
    return chat_llm

#============================================================================================
def get_context_chunks(retriever,question):
    """This will return the chunks and the page number of the context chunks."""
    context_docs = retriever.invoke(question)
    context_list = "\n\n".join(doc.page_content for doc in context_docs)

    pages = [doc.metadata['page']+1 for doc in context_docs]
    return context_list,pages