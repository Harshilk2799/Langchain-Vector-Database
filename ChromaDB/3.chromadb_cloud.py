__import__("pysqlite3")
import sys

sys.modules["sqlite3"] = sys.modules.pop("pysqlite3")

import chromadb
from decouple import config

# Cloud
client = chromadb.CloudClient(
    database="Dev-test",
    api_key=config("CHROMA_API_KEY"))

collection = client.get_or_create_collection("my_collection")

print("Collection created: ", collection.name)

# Add documents
collection.add(ids=["doc1", "doc2", "doc3", "doc4"], 
    documents=[
        "Car runs on land",
        "Plane flies in the sky",
        "Boat travels on water",
        "Bus is public transport on road"    
    ],
)

# print(collection.get(ids=["doc1"]))
# print(collection.count())
# print(collection.delete(ids=["doc1"]))

# collection.query() is the heart of Chroma.
# You pass query_texts and and n_results.
# It returns the most similar documents ranked by distance — lower distance = more similar.
results = collection.query(
    query_texts=["Which all can carry more than 20 people."],
    n_results=2,
    include=["documents", "metadatas", "distances"]
)

# Access results
for doc, meta, dist in zip(
    results["documents"][0],
    results["metadatas"][0],
    results["distances"][0]
):
    print(f"[{dist:.3f}] {doc}  ({meta})")