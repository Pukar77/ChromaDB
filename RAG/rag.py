import os
import chromadb
from google import genai
from dotenv import load_dotenv

# Load environment variables from .env (make sure file has GEMINI_API_KEY=…)
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable not set")

# Configure GenAI Client
client = genai.Client(api_key=api_key)

# Connect to ChromaDB
chroma_client = chromadb.Client()
collection = chroma_client.get_or_create_collection(name="Pukar_Collection")

def rag_query(question: str, k: int = 3) -> str:
    """
    Retrieve top-k chunks from ChromaDB and generate an answer using Gemini models via GenAI SDK.
    """
    # 1. Retrieve relevant chunks
    results = collection.query(
        query_texts=[question],
        n_results=k
    )
    retrieved_chunks = results["documents"][0]
    context = "\n".join(retrieved_chunks)

    # 2. Generate answer using GenAI
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=context + "\n\nQuestion: " + question
    )
    # Extract generated text
    answer = response.text
    return answer

if __name__ == "__main__":
    question = "Which country is the most powerful country in the world?"
    answer = rag_query(question, k=3)
    print("🔹 Question:", question)
    print("🔹 Answer:", answer)
