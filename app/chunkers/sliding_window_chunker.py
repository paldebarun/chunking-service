from app.chunkers.base_chunker import BaseChunker
from app.schemas.response_schema import DocumentChunk


class SlidingWindowChunker(BaseChunker):

    def chunk(
        self,
        content: str,
        chunk_size: int,
        chunk_overlap: int,
        metadata: dict | None = None,
    ) -> list[DocumentChunk]:

        chunks = []

        start = 0
        chunk_id = 1

        while start < len(content):

            end = start + chunk_size

            chunks.append(
                DocumentChunk(
                    id=chunk_id,
                    content=content[start:end],
                    metadata=metadata or {},
                )
            )

            start += chunk_size - chunk_overlap
            chunk_id += 1

        return chunks