from pydantic import BaseModel


class Citation(BaseModel):
    source: str
    chunk_id: str


class RAGAnswer(BaseModel):
    answer: str
    citations: list[Citation]