# test_aipipe_embeddings.py
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url=os.getenv("OPENAI_BASE_URL")
)

try:
    response = client.embeddings.create(
        model="text-embedding-ada-002",
        input="test embedding"
    )
    print("✓ Embeddings:", len(response.data[0].embedding), "dimensions")
except Exception as e:
    print("✗ Embeddings failed:", e)
    exit(1)