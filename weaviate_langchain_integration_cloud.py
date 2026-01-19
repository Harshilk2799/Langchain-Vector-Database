from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from langchain_weaviate import WeaviateVectorStore
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import weaviate
from weaviate.classes.init import Auth
from decouple import config

documents = [
    Document(page_content="LangChain is a framework for building LLM-powered applications."),
    Document(page_content="It supports chatbots, agents, and retrieval augmented generation."),
    Document(page_content="Recursive text splitting preserves semantic meaning."),
    Document(page_content="Chunking is important for embeddings and vector databases."),
    Document(page_content="Python is widely used in AI and machine learning."),
    Document(page_content="LangChain integrates with OpenAI, HuggingFace, and others."),
    Document(page_content="Vector databases store embeddings for fast similarity search."),
    Document(page_content="RAG combines retrieval with language models."),
    Document(page_content="Text splitters help manage large documents efficiently."),
    Document(page_content="Good chunk size improves LLM response quality.")
]

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=50,
    chunk_overlap=10,
    separators=["\n\n", "\n", " ", ""]
)

split_docs = text_splitter.split_documents(documents)

embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001", google_api_key=config("GOOGLE_API_KEY"))

weaviate_client = weaviate.connect_to_weaviate_cloud(
        cluster_url=config("WEAVIATE_URL"), 
        auth_credentials=Auth.api_key(config("WEAVIATE_API_KEY")), 
        skip_init_checks=True
    )

try:
    weaviate_vector_db = WeaviateVectorStore(embedding=embeddings, client=weaviate_client, index_name="langchainweaviatelearningnew", text_key="text")
    weaviate_vector_db.add_documents(split_docs)
    result = weaviate_vector_db.similarity_search("What is Langchain")
    print(result)

finally:
    weaviate_client.close()


# Delete single index
# try:
#     weaviate_client.collections.delete("langchainweaviatelearningnew")
#     print("Index deleted successfully")
# finally:
#     weaviate_client.close()

# Check exists
# if weaviate_client.collections.exists("langchainweaviatelearningnew"):
#     weaviate_client.collections.delete("langchainweaviatelearningnew")
#     print("Index deleted")
# else:
#     print("Index does not exist")

# Delete all (Only for local/dev)
# weaviate_client.collections.delete_all()