__import__("pysqlite3")
import sys

sys.modules["sqlite3"] = sys.modules.pop("pysqlite3")

import chromadb

# Step 1: Connect to persistent storage
client = chromadb.PersistentClient(path="./sample")

# Step 2: Create or reuse a collection
collection = client.list_collections()

print("Length of Collection: ", len(collection))

for col in collection:
    print("Collection Name: ", col.name)
