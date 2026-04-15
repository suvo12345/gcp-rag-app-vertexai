# import requests

# class OllamaLLM:
#     def __init__(self, model):
#         self.model = model
#         self.url = "http://localhost:11434/api/generate"

#     def generate(self, prompt):
#         response = requests.post(self.url, json={
#             "model": self.model,
#             "prompt": prompt,
#             "stream": False
#         })
#         return response.json()["response"]
    
import vertexai
from vertexai.generative_models import GenerativeModel

from app.config import PROJECT_ID, REGION

vertexai.init(project=PROJECT_ID, location=REGION)

class GeminiLLM:
    def __init__(self):
        print("🔥 GeminiLLM INIT CALLED")
        self.model = GenerativeModel("gemini-2.5-flash")

    def generate(self, prompt):
        print("🔥 Using model:", hasattr(self, "model"))
        response = self.model.generate_content(prompt)
        return response.text    