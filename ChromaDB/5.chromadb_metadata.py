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

# see metadatas
# result = collection.get(include=["documents", "metadatas"])
# print(result)

# for i, (doc, meta) in enumerate(
#         zip(result["documents"], result["metadatas"]), start=1):
#     print(f"{i}. {doc} | Metadata: {meta}")

# Example 1: Filter by transport type
public_transport = collection.get(where={"type": "public_transport"})
print("Public Transport: ", public_transport)

# Example 2: Filter by fuel type
diesel_vehicles = collection.get(where={"fuel": "diesel"})
print("\n Diesel vehicles: ", diesel_vehicles)
