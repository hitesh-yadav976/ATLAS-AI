
import os
from dotenv import load_dotenv

from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings
)

# Load API key
load_dotenv()

# 1. Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-3.8-flash",
    
)

# Test LLM
response = llm.invoke(
    "Explain RAG in 3 simple sentences."
)

print("\n--- GEMINI LLM RESPONSE ---")
print(response.content)


# 2. Initialize Gemini Embedding Model
embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001"
)

# Convert document into vector
document = "ATLAS is an enterprise RAG application."

vector = embeddings.embed_query(document)

print("\n--- GEMINI EMBEDDING RESPONSE ---")
print("Vector dimensions:", len(vector))
print("First 5 values:", vector[:5])
