# Codebase AI Assistant (RAG)

An AI-powered assistant that can **analyze and answer questions about any GitHub repository**.
The system uses **Retrieval-Augmented Generation (RAG)** to index source code and retrieve relevant context before generating answers.

Users can provide a GitHub repository URL, and the assistant will:

* Clone the repository
* Index the codebase
* Store embeddings in a vector database
* Answer questions about the code with file references

---

## Architecture

The system follows a typical **RAG pipeline**:

```
GitHub Repository
        │
        ▼
Clone Repository
        │
        ▼
Document Loader (Code Files)
        │
        ▼
Code Chunking / Splitting
        │
        ▼
Embeddings Generation
        │
        ▼
Vector Storage (ChromaDB)
        │
        ▼
User Query
        │
        ▼
Vector Retrieval
        │
        ▼
LLM Answer Generation
```

---

## Tech Stack

**Backend**

* Python
* FastAPI

**RAG Framework**

* LlamaIndex

**LLM**

* Groq (llama-3.1-8b-instant)

**Embeddings**

* HuggingFace Embeddings (BAAI/bge-small-en-v1.5)

**Vector Database**

* ChromaDB

---

## Features

* Index any public GitHub repository
* Supports nested folder structures
* Code-aware chunking for Python files
* Supports multiple file types
* Returns source file references with answers
* Persistent vector storage
* Clean API architecture

---

## Supported File Types

Currently the system indexes:

```
.py
.ts
.js
.html
.md
```

---

## API Endpoints

### 1. Ingest Repository

Clone and index a GitHub repository.

```
POST /ingest
```

Request:

```json
{
  "github_url": "https://github.com/user/repository"
}
```

Response:

```json
{
  "message": "Successfully indexed 120 files.",
  "repo": "repository"
}
```

---

### 2. Query Codebase

Ask questions about the indexed repository.

```
POST /query
```

Request:

```json
{
  "repo_name": "repository",
  "query": "How does authentication work?"
}
```

Response:

```json
{
  "answer": "Authentication is implemented using JWT tokens...",
  "sources": [
    "auth/routes.py",
    "auth/utils.py"
  ]
}
```

---

### 3. Inspect Vector Database

Debug endpoint to inspect stored embeddings.

```
GET /inspect-db
```

Response:

```json
{
  "total_records_in_db": 500,
  "sample_metadata": [...],
  "sample_document_snippets": [...]
}
```

---

## Installation

### 1. Clone the Repository

```
git clone https://github.com/yourusername/codebase-rag-assistant
cd codebase-rag-assistant
```

---

### 2. Create Virtual Environment

```
python -m venv .venv
```

Activate environment:

Windows:

```
.venv\Scripts\activate
```

Mac/Linux:

```
source .venv/bin/activate
```

---

### 3. Install Dependencies

```
pip install -r requirements.txt
```

Required dependencies include:

```
fastapi
uvicorn
llama-index
chromadb
huggingface
groq
gitpython
```

---

### 4. Configure Environment Variables

Create a `.env` file:

```
GROQ_API_KEY=your_groq_api_key
```

---

### 5. Run the Server

```
uvicorn app.main:app --reload
```

Server will start at:

```
http://127.0.0.1:8000
```

API documentation available at:

```
http://127.0.0.1:8000/docs
```


## Example Workflow

1. Send repository URL to `/ingest`
2. System clones and indexes the repository
3. Ask questions using `/query`
4. The assistant retrieves relevant code and generates answers

Example query:

```
How does authentication work in this repository?
```

Example response:

```
Authentication is implemented using JWT tokens in auth/routes.py
```

---

## Future Improvements

* Multi-language code parsing
* Streaming responses
* GitHub pull request analysis
* Code summarization
* Repository architecture visualization
* Support for private repositories

---

## License

MIT License

---

## Author

Built as a **Retrieval-Augmented Generation (RAG) project** for exploring AI-powered developer tools.
