from typing import Any

from pydantic import BaseModel


class DocumentChunk(BaseModel):

    id: int

    content: str

    metadata: dict[str, Any] = {}


class ChunkResponse(BaseModel):

    strategy: str

    total_chunks: int

    chunks: list[DocumentChunk]