
import os
from dotenv import load_dotenv

from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings,
)

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
chat_model = os.getenv("GEMINI_CHAT_MODEL")
embedding_model = os.getenv("GEMINI_EMBED_MODEL")
embedding_dimension = int(os.getenv("EMBED_DIM", "2048"))

if not api_key:
    raise RuntimeError("Missing GOOGLE_API_KEY in .env")
if not chat_model:
    raise RuntimeError("Missing GEMINI_CHAT_MODEL in .env")
if not embedding_model:
    raise RuntimeError("Missing GEMINI_EMBED_MODEL in .env")

# Test embeddings first so they still run if the chat model quota is exhausted.
embeddings = GoogleGenerativeAIEmbeddings(
    model=embedding_model,
    api_key=api_key,
    output_dimensionality=embedding_dimension,
)

document = "ATLAS is an enterprise RAG application."
vector = embeddings.embed_query(document)

print("\n--- GEMINI EMBEDDING RESPONSE ---")
print("Vector dimensions:", len(vector))
print("First 5 values:", vector[:5])

llm = ChatGoogleGenerativeAI(model=chat_model, api_key=api_key)
response = llm.invoke("Explain RAG in 3 simple sentences.")

print("\n--- GEMINI LLM RESPONSE ---")
print(response.content)
