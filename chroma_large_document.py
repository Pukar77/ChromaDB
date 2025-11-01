import chromadb

# Function to split long text into smaller chunks
def chunk_text(text, chunk_size=300):
    """
    Splits text into chunks of roughly 'chunk_size' characters.
    Prevents cutting words in half by finding the nearest space.
    """
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        if end < len(text):
            # Try not to cut words in the middle
            while end < len(text) and text[end] != " ":
                end += 1
        chunks.append(text[start:end].strip())
        start = end
    return chunks


# Initialize Chroma client
chroma_client = chromadb.Client()
collection = chroma_client.create_collection(name="Pukar_Collection")

# Read your essay text
with open("essay.txt", "r", encoding="utf-8") as f:
    docs = f.read()

# Split the essay into chunks
chunks = chunk_text(docs, chunk_size=300)  # You can adjust chunk_size

# Add each chunk as a separate document
collection.add(
    ids=[f"id{i}" for i in range(len(chunks))],
    documents=chunks
)

# Query to find the most relevant chunks
results = collection.query(
    query_texts=["the most powerful country in the world"],
    n_results=3,
)
print(results)

# Print the matching chunks (not the entire dictionary)
print("\n🔍 Top matching chunks:\n")
for i, doc in enumerate(results["documents"][0]):
    print(f"{i+1}. {doc}\n")
