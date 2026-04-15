import os

from app.utils.file_loader import load_pdf, load_text
from app.utils.chunking import split_text
from app.services.embeddings import VertexEmbeddings
from app.services.vectordb import VectorDB
from app.config import UPLOAD_DIR
import time

MAX_CALLS_PER_MIN = 5

def ingest_files(files):
    print("🚀 INGESTION FUNCTION CALLED")
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    embedder = VertexEmbeddings()
    vectordb = VectorDB()

    all_chunks = []
    all_embeddings = []

    for file in files:
        path = os.path.join(UPLOAD_DIR, file.name)

        with open(path, "wb") as f:
            f.write(file.getbuffer())

        if file.name.endswith(".pdf"):
            text = load_pdf(path)
        else:
            text = load_text(path)

        chunks = split_text(text)

        print(f"🔥 Total chunks BEFORE embedding: {len(chunks)}") 

        call_counter = 0
        start_time = time.time()

        for chunk in chunks:
            # ---- RATE LIMIT ---- 
            if call_counter >= MAX_CALLS_PER_MIN:
                elapsed = time.time() - start_time

                if elapsed < 60:
                    sleep_time = 60 - elapsed
                    print(f"Sleeping {sleep_time:.2f}s to avoid quota...")
                    time.sleep(sleep_time)
            
                call_counter = 0
                start_time = time.time()

            # if len(chunk.strip()) < 100: 
            #     continue
            # emb = embedder.embed_document(chunk)
            try:
                emb = embedder.embed(chunk)
                all_chunks.append(chunk)
                all_embeddings.append(emb)

                call_counter += 1

                time.sleep(0.3) # 🔥 5 requests/sec (safe)
            except Exception as e:
                print("❌ Embedding failed:", str(e))
                break

    if not all_chunks:
        raise ValueError("No valid text chunks found in uploaded files.")
    
    print(f"Total chunks: {len(all_chunks)}")
    vectordb.add(all_chunks, all_embeddings)

    return vectordb

