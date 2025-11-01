import chromadb

chroma_client = chromadb.Client()  #it is same as we create connection in relational databases, it acts as a bridge for communication with chromadb

collections = chroma_client.create_collection(name="Pukar_Collection")
#this creates a collection, in this collections generally files are kept so that we can applly chromadb queries on it

collections.add(
    ids=["id1", "id2"],
    documents = [
        "Hey this is pukar rimal learning chromadb",
        "hey, its me pukar again"
    ]
)

results = collections.query(
    query_texts = ["pukar rimal"],
    n_results=1,  # this specify how many results will be outputed
     include=["documents", "embeddings", "distances"]
)
print(results)