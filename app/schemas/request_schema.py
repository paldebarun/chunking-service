from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class ChunkingStrategy(str, Enum):
    recursive = "recursive"
    token = "token"
    markdown = "markdown"
    heading = "heading"
    semantic = "semantic"
    sliding_window = "sliding_window"


class ChunkRequest(BaseModel):
    strategy: ChunkingStrategy

    content: str | None = None

    file_path: str | None = None

    chunk_size: int = 512

    chunk_overlap: int = 128

    metadata: dict | None = None