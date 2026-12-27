import streamlit as st
import os
import tempfile
from config.config import get_embedding_model,build_vector_store,get_llm,get_context_chunks
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
st.set_page_config(page_title="On Device AI Assistant", )
parser = StrOutputParser()

# ---------------------------------------------------------------- state
@st.cache_resource
def load_embedder():
    return get_embedding_model('models/nomic-embed-text-v1.5.f16.gguf')

embedder = load_embedder()

@st.cache_resource(show_spinner=False)
def get_vector_store(file_bytes):
    # Create a temporary file on disk for PyMuPDFLoader
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(file_bytes)
        path = tmp_file.name
    
    db = build_vector_store(path,embedder)

    if os.path.exists(path):
        os.remove(path)
    return db

# ---------------------------------------------------------------- sidebar
with st.sidebar:
    st.header("Select Document")

    option = st.radio(
        "Choose PDF source",
        ["Upload PDF","Use in-built sample"]
    )

    file_bytes = None

    if option == "Use in-built sample":
        with open("samples/CS (AIDS).pdf", "rb") as f:
            file_bytes = f.read()

        st.info("Selected: AICTE curriculum for CS(AI and DS).pdf")

    else:
        uploaded = st.file_uploader("Upload a PDF", type=["pdf"])

        if uploaded:
            file_bytes = uploaded.getvalue()

    if file_bytes:
        with st.spinner("Processing PDF..."):
            with st.spinner("Generating Embeddings..."):
                vector_db = get_vector_store(file_bytes)
                st.success("Embeddings Generated.")
                
                retriever = vector_db.as_retriever(
                    search_type="mmr",
                    search_kwargs={
                        "k": 4,
                        "fetch_k": 10,
                        "lambda_mult": 0.5
                    }
                )
            st.info("Retriever setup.")
            st.success("Vector database ready!")

    if st.button("Clear chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ---------------------------------------------------------------- prompt
prompt = ChatPromptTemplate.from_messages([
('system',"""
            You are an helpful AI assistant. Use ONLY the provided context to answer the
            question. Be clear and concise. Do NOT give answer out of the provided context.
            If the answer is not present in the document, say : "I can't find the answer."
            """),
('human','Context : {context} and Question :{query}')
])
#----------------------------------------------------------------- main
st.title("On Device PDF AI Assistant")

if file_bytes is None:
    st.info("Upload a PDF in the sidebar to get started.")
    st.stop()

# chat input
if question := st.chat_input("Ask something from the document"):
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        model = get_llm('models/Qwen2.5-1.5B-Instruct-Q4_K_L.gguf')
        context_chunks,pages = get_context_chunks(retriever,question)
                                    
        chain = prompt | model | parser
        answer = chain.invoke({'context':context_chunks,
                            'query':question})

        st.markdown(answer)
        st.markdown(pages)