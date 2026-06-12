__import__("pysqlite3")
import sys

sys.modules["sqlite3"] = sys.modules.pop("pysqlite3")

import chromadb

# Step 1: Connect to persistent storage
client = chromadb.PersistentClient(path="./sample")

# Step 2: Create or reuse a collection
collection = client.get_or_create_collection("my_collection")

print("Collection ready: ", collection.name)

# Step 3: Add documents with metadata
collection.add(
    documents=[
        "Bus carries passengers on road",
        "Plane flies across countries",
        "Boat travels on water",
        "Bicycle runs without fuel"
    ],
    ids=["bus1", "plane1", "boat1", "bike1"],
    metadatas=[
        {"type": "public_transport", "fuel": "diesel"},
        {"type": "air_transport", "fuel": "jet"},
        {"type": "water_transport", "fuel": "diesel"},
        {"type": "personal_transport", "fuel": "manual"},
    ]
)

print("Data with metadata added successfully!")

# Filter OR condition
# results = collection.get(
#     where={
#         "$or": [
#             {"type": {"$eq": "air_transport"}},
#             {"type": {"$eq": "water_transport"}}
#         ]
#     },
#     include=["documents", "metadatas"]
# )

# for doc, meta in zip(results["documents"], results["metadatas"]):
#     print(doc, " | ", meta)


# Filter AND Condition
# results = collection.get(
#     where={
#         "$and": [
#             {"type": {"$eq": "water_transport"}},
#             {"fuel": {"$eq": "diesel"}}
#         ]
#     },
#     include=["documents", "metadatas"]
# )

# for doc, meta in zip(results["documents"], results["metadatas"]):
#     print(doc, " | ", meta)


# Filter Not In Condition
# results = collection.get(
#     where={
#         "fuel": {"$nin": ["jet", "manual"]}
#     },
#     include=["documents", "metadatas"]
# )

# for doc, meta in zip(results["documents"], results["metadatas"]):
#     print(doc, " | ", meta)


# Semantic Search + Where Filter
# results = collection.query(
#     query_texts=["vehicle that moves on water"],
#     n_results=2,
#     where={"fuel": {"$eq": "diesel"}},
#     include=["documents", "metadatas", "distances"]
# )

# for doc, meta, dist in zip(results["documents"][0], results["metadatas"][0], results["distances"][0]):
#     print(f"dist={dist:.4f} | {doc} | {meta}")



# Filter: Not Equal  
# result = collection.get(
#     where={"fuel": {"$ne": "manual"}},
#     include=["documents", "metadatas"]
# )
# for doc, meta in zip(result["documents"], result["metadatas"]):
#     print(doc, "|", meta)



# Filter: Fetch only bus1 and boat1 by their IDs
# result = collection.get(
#     ids=["bus1", "boat1"],
#     include=["documents", "metadatas", "embeddings"]
# )
# for doc, meta in zip(result["documents"], result["metadatas"]):
#     print(doc, "|", meta)


# Filter: Pure semantic (no filter)
result = collection.query(
    query_texts=["something that flies in the sky"],
    n_results=3,
    include=["documents", "distances"]
)
for doc, dist in zip(result["documents"][0], result["distances"][0]):
    print(f"dist={dist:.4f} | {doc}")
