import os

from dotenv import load_dotenv
from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings,
)

load_dotenv()

chat_model = os.getenv("GEMINI_CHAT_MODEL")
embedding_model = os.getenv("GEMINI_EMBED_MODEL")

if not os.getenv("GOOGLE_API_KEY"):
    raise RuntimeError("Missing GOOGLE_API_KEY in .env")
if not chat_model:
    raise RuntimeError("Missing GEMINI_CHAT_MODEL in .env")
if not embedding_model:
    raise RuntimeError("Missing GEMINI_EMBED_MODEL in .env")

# Run embeddings first so their result is available if chat quota is exhausted.
embeddings = GoogleGenerativeAIEmbeddings(model=embedding_model)
vector = embeddings.embed_query("ATLAS is an enterprise RAG application.")

print("--- GEMINI EMBEDDING RESPONSE ---")
print("Vector dimensions:", len(vector))
print("First 5 values:", vector[:5])

llm = ChatGoogleGenerativeAI(model=chat_model)
response = llm.invoke("Explain RAG in 3 simple sentences.")

print("\n--- GEMINI LLM RESPONSE ---")
print(response.content)
