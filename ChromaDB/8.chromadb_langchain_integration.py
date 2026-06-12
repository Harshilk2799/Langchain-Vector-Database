__import__("pysqlite3")
import sys

sys.modules["sqlite3"] = sys.modules.pop("pysqlite3")

from uuid import uuid4
from decouple import config
from langchain_core.documents import Document
from langchain_chroma.vectorstores import Chroma
from langchain_google_genai.embeddings import GoogleGenerativeAIEmbeddings

embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001", api_key=config("GOOGLE_API_KEY"))

documents = [
    Document(
        page_content="Django REST Framework is great for building APIs in Python.",
        metadata={"source": "blog", "topic": "backend"},
        id=1,
    ),
    Document(
        page_content="LangGraph helps build stateful multi-agent AI workflows.",
        metadata={"source": "tweet", "topic": "ai"},
        id=2,
    ),
    Document(
        page_content="Chroma is an open-source AI-native vector database.",
        metadata={"source": "docs", "topic": "ai"},
        id=3,
    ),
    Document(
        page_content="Scrapy is a fast web scraping framework for Python.",
        metadata={"source": "blog", "topic": "scraping"},
        id=4,
    ),
    Document(
        page_content="Celery with Redis is used for async task queues in Django.",
        metadata={"source": "blog", "topic": "backend"},
        id=5,
    ),
]

# Way 1: In-Memory (no persistence, dev/testing ke liye)
# vector_store = Chroma(
#     collection_name="demo",
#     embedding_function=embeddings
# )


# Way 2: Local with Persistence (production local setup)
# vector_store = Chroma(
#     collection_name="my_collection_new",
#     embedding_function=embeddings,
#     persist_directory="./chroma_db",  # folder automatically banta hai
# )


# Way 3: 
vector_store = Chroma(
    collection_name="my_collection_new",
    embedding_function=embeddings,
    chroma_cloud_api_key=config("CHROMA_API_KEY"),
    tenant=config("CHROMA_TENANT"),
    database=config("CHROMA_DATABASE")
)


uuids = [str(uuid4()) for _ in range(len(documents))]

# Add Document
vector_store.add_documents(documents=documents, ids=uuids)

# Update Documents

# updated_doc = Document(
#     page_content="Django REST Framework with JWT auth is great for secure APIs.",
#     metadata={"source": "blog", "topic": "backend"},
#     id=1,
# )

# vector_store.update_document(document_id=uuids[0], document=updated_doc)


# Delete Document

# vector_store.delete(ids=[uuids[-1]])


# Basic Similarity Search
results = vector_store.similarity_search(
    query="Python framework for building APIs",
    k=2,
    filter={"topic": "backend"},
)

for doc in results:
    print(f"Content: {doc.page_content}")
    print(f"Metadata: {doc.metadata}\n")
