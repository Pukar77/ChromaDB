import chromadb
from nltk.tokenize import sent_tokenize
import nltk

#tokenizer model
nltk.download('punkt_tab')
nltk.download('punkt')

chroma_client = chromadb.Client()  #it is same as we create connection in relational databases, it acts as a bridge for communication with chromadb

collections = chroma_client.create_collection(name="Pukar_Collection")
#this creates a collection, in this collections generally files are kept so that we can applly chromadb queries on it

with open("essay.txt", "r",  encoding='utf-8') as f:
    docs = f.read()
sentences = sent_tokenize(docs)  #we can use nltk for chunking if the size of the doc is small, else we can use other chunking method.

collections.add(
    ids=[f"id{i}" for i in range(len(sentences))],
    documents=sentences
)

results = collections.query(
    query_texts = ["the most powerful country in the world"],
    n_results=3,  # this specify how many results will be outputed
     
)
print(results)