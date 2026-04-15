import vertexai
# from vertexai.generative_models import GenerativeModel
from vertexai.language_models import TextEmbeddingModel

from app.config import PROJECT_ID, REGION

vertexai.init(project=PROJECT_ID, location=REGION)
# call_count = 0
class VertexEmbeddings:  
    call_count=0  
    def __init__(self):
        # self.model = GenerativeModel("gemini-embedding-001")
        # self.model = TextEmbeddingModel.from_pretrained("textembedding-gecko@003")
        self.model = TextEmbeddingModel.from_pretrained("gemini-embedding-001")
        # self.call_count = 0 # 🔥 counter

    def embed(self, text):
        # self.call_count += 1
        VertexEmbeddings.call_count += 1
        print(f"[Embedding Call #{VertexEmbeddings.call_count}] Length: {len(text)}")

        response = self.model.get_embeddings([text])
        return response[0].values
    
    # def embed_query(self, text):
    #     print("[Query Embedding]") 

    #     response = self.model.get_embeddings(text)
    #     return response[0].values
    
    # def embed_query(self, text): 
    #     print("[Query Embedding]") 

    #     response = self.model.embed_content( content=text, task_type="RETRIEVAL_QUERY" )
    #     return response["embedding"]    
    
    # def embed_document(self, text):
    #     self.call_count += 1
    #     # print(f"[Doc Embedding #{self.call_count}]")
    #     print(f"[Embedding Call #{self.call_count}] Length: {len(text)}")

    #     response = self.model.embed_content( content=text, task_type="RETRIEVAL_DOCUMENT" ) 
    #     return response["embedding"]
    
    # def embed_query(self, text): 
    #     print("[Query Embedding]") 

    #     response = self.model.embed_content( content=text, task_type="RETRIEVAL_QUERY" )
    #     return response["embedding"]
