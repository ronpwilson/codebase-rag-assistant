from pydantic import BaseModel, HttpUrl
from typing import List, Optional

class RepoIngestRequest(BaseModel):
    github_url: str  # Change from HttpUrl to str

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    answer: str
    sources: List[str]