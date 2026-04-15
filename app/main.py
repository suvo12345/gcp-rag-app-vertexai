import streamlit as st
import os
from app.core.ingestion import ingest_files
from app.core.rag_pipeline import generate_answer

st.title("📄 Chat with Your Documents")

if st.button("Clear Chat"):
    st.session_state.chat_history = []
    st.rerun()

if "vectordb" not in st.session_state:
    st.session_state.vectordb = None

if "last_query" not in st.session_state:
    st.session_state.last_query = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

uploaded_files = st.file_uploader(
    "Upload PDFs or TXT files",
    type=["pdf", "txt"],
    accept_multiple_files=True
)

if uploaded_files:
    with st.spinner("Processing files..."):
        st.session_state.vectordb = ingest_files(uploaded_files)
        st.success("Files processed!")

# DISPLAY CHAT

for role, message in st.session_state.chat_history:
    with st.chat_message(role):
        st.markdown(message)

query = st.text_input("Ask a question")

if (query and st.session_state.vectordb and query != st.session_state.last_query):
    # Mark as processed
    st.session_state.last_query = query

# if query and st.session_state.vectordb:
    # Add user message 
    st.session_state.chat_history.append(("user", query))

    # with st.chat_message("user"): 
    #     st.markdown(query)

    # Generate answer with history 
    answer = generate_answer( 
                        query, 
                        st.session_state.vectordb, 
                        st.session_state.chat_history 
                        )
    
    # Add assistant message 
    st.session_state.chat_history.append(("assistant", answer))

    # with st.chat_message("assistant"): 
    #     st.markdown(answer)

    # Force rerun to render properly 
    st.rerun()

    #st.write(answer)
    