
import os
from dotenv import load_dotenv
from pinecone import Pinecone

load_dotenv()

api_key = os.getenv("PINECONE_API_KEY")
host = os.getenv("PINECONE_INDEX_HOST")

if not api_key or not host:
    raise ValueError("Pinecone API key or index host is missing!")

pc = Pinecone(api_key=api_key)

index = pc.Index(host=host)

print("Pinecone index object created!")
print("Index host:", host)

stats = index.describe_index_stats()

print("Connection successful!")
print("Index statistics:", stats)
