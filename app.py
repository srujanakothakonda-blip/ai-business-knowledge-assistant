import streamlit as st
from document_loader import load_document
from text_chunker import chunk_text
from vector_store import store_chunks, search_chunks
from llm_service import ask_llm

text = load_document("documents/company_policy.txt")
chunks = chunk_text(text)

store_chunks(chunks)

st.title("AI Business Knowledge Assistant")

question = st.text_input("Ask a question")

if question:

    results = search_chunks(question)

    context = "\n".join(results["documents"][0])

    answer = ask_llm(context, question)

    st.write(answer)