__import__("pysqlite3")
import sys

sys.modules["sqlite3"] = sys.modules.pop("pysqlite3")

import chromadb

#  Persistent (data saved to disk)
client = chromadb.PersistentClient(path="./sample")

# Create or reuse a collection
collection = client.get_or_create_collection("my_collection")

print("Collection ready: ", collection.name)

# Add documents
collection.add(ids=["doc1", "doc2", "doc3", "doc4"], 
    documents=[
        "Car runs on land",
        "Plane flies in the sky",
        "Boat travels on water",
        "Bus is public transport on road"    
    ],
)

# data = collection.get()

# for i, doc in zip(data["ids"], data["documents"]):
#     print(f"{i} -> {doc}")

# Fetch by ids or filters

# print(collection.get(ids=["doc1"]))


# Update an existing document 

# collection.update(ids=["doc1"], documents=["Car runs on land11111"])
# print(collection.get(ids=["doc1"]))

# Total documents in collection
# print(collection.count())

# Delete an existing documet by ids or where filter

print(collection.delete(ids=["doc1"]))