import os
from llama_index.core import VectorStoreIndex, StorageContext, Settings, SimpleDirectoryReader
from llama_index.llms.groq import Groq
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.core.node_parser import SentenceSplitter
import chromadb


class RAGEngine:
    def __init__(self):
        # Configure free-tier LLM and Local Embeddings
        Settings.llm = Groq(model="llama-3.1-8b-instant", api_key=os.getenv("GROQ_API_KEY"))
        Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")

        # Initialize Local ChromaDB
        self.db = chromadb.PersistentClient(path="./chroma_db")
        self.chroma_collection = self.db.get_or_create_collection("codebase")
        self.vector_store = ChromaVectorStore(chroma_collection=self.chroma_collection)
        self.storage_context = StorageContext.from_defaults(vector_store=self.vector_store)

    def index_documents(self, directory_path: str):
        print("started indexing")

        splitter = SentenceSplitter(
            chunk_size=800,
            chunk_overlap=100
        )

        # Load code files with specific extensions
        reader = SimpleDirectoryReader(
            input_dir=directory_path,
            recursive=True,
            required_exts=[".py", ".ts", ".js", ".html", ".md"]
        )



        documents = reader.load_data(show_progress=True)

        # Create/Update index
        index = VectorStoreIndex.from_documents(
            documents,
            transformations=[splitter],
            storage_context=self.storage_context
        )
        print(len(documents))
        return len(documents)

    def query(self, question: str):
        index = VectorStoreIndex.from_vector_store(
            self.vector_store, storage_context=self.storage_context
        )
        query_engine = index.as_query_engine(similarity_top_k=3)
        response = query_engine.query(question)

        sources = [n.metadata.get("file_path", "unknown") for n in response.source_nodes]
        return str(response), list(set(sources))