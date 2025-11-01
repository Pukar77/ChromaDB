import chromadb

client = chromadb.Client()
col = client.create_collection("TestCollection")

# Add
col.add(ids=["id1"], documents=["Hello ChromaDB"])

# Read
print(col.get(ids=["id1"]))

# Query
print(col.query(query_texts=["Hello"], n_results=1))

# Update
col.update(ids=["id1"], documents=["Hello updated"])

# Delete
col.delete(ids=["id1"])
