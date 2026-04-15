import chromadb
from app.config import CHROMA_DIR

class VectorDB:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=CHROMA_DIR)
        self.collection = self.client.get_or_create_collection(
            name="rag_collection"
            )

    def add(self, texts, embeddings):
        ids = [str(i) for i in range(len(texts))]

        self.collection.add(
            documents=texts,
            embeddings=embeddings,
            ids=ids
        )

    def query(self, embedding, k=3):
        results = self.collection.query(
            query_embeddings=[embedding],
            n_results=k
        )
        return results["documents"][0]

