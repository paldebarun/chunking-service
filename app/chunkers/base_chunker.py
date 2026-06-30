from abc import ABC, abstractmethod

from app.schemas.response_schema import DocumentChunk


class BaseChunker(ABC):

    @abstractmethod
    def chunk(
        self,
        content: str,
        chunk_size: int,
        chunk_overlap: int,
        metadata: dict | None = None,
    ) -> list[DocumentChunk]:
        """
        Split the input content into chunks.
        """
        pass