import os
import shutil
import git
import tempfile
from pathlib import Path
from fastapi import FastAPI, HTTPException
from dotenv import load_dotenv
from app.engine import RAGEngine
from app.schemas import RepoIngestRequest, QueryRequest, QueryResponse
from app.utils import clone_repository, clean_up_dir, get_repo_name

load_dotenv()
app = FastAPI(title="Codebase AI Assistant")
engine = RAGEngine()

TEMP_REPO_DIR = str(Path(tempfile.gettempdir()) / "codebase_assistant_repo")


@app.post("/ingest", status_code=201)
async def ingest_repository(data: RepoIngestRequest):
    # 1. Clone
    success = clone_repository(str(data.github_url), TEMP_REPO_DIR)
    if not success:
        raise HTTPException(status_code=400, detail="Could not clone repository.")

    try:
        # 2. Index
        num_files = engine.index_documents(TEMP_REPO_DIR)
        return {"message": f"Successfully indexed {num_files} files.", "path": TEMP_REPO_DIR}
    finally:
        # 3. Always clean up raw files (Success or Failure)
        clean_up_dir(TEMP_REPO_DIR)


@app.post("/query", response_model=QueryResponse)
async def ask_codebase(data: QueryRequest):
    try:
        answer, sources = engine.query(data.query)
        return QueryResponse(answer=answer, sources=sources)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/inspect-db")
async def inspect_database():
    try:
        # Access the collection from our engine
        collection = engine.chroma_collection

        # Get the first 5 entries to see what's inside
        data = collection.get(limit=5)

        return {
            "total_records_in_db": collection.count(),
            "sample_metadata": data['metadatas'],
            "sample_document_snippets": [doc[:200] + "..." for doc in data['documents']]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))