from app.services.llm import GeminiLLM
from app.services.embeddings import VertexEmbeddings
import time

llm = GeminiLLM()
embedder = VertexEmbeddings()

def format_chat_history(chat_history, max_turns=5):
    history = chat_history[-max_turns:]

    text = "" 
    for role, msg in history: 
        text += f"{role}: {msg}\n" 
    
    return text

def generate_answer(query, vectordb, chat_history):
    print("⏳ Waiting before query embedding to avoid quota...")
    time.sleep(12) # 🔥 required for quota=5/min
    
    # query_emb = embedder.embed_query(query)
    query_emb = embedder.embed(query)
    docs = vectordb.query(query_emb)

    print("Query:", query)
    print("Retrieved docs count:", len(docs))

    context = "\n".join(docs)

    history_text = format_chat_history(chat_history)


    prompt = f"""
    You are a helpful assistant.

    Conversation so far:
    {history_text}

    Use the context below to answer:

    {context}

    User question: 
    {query}
    """

    return llm.generate(prompt)