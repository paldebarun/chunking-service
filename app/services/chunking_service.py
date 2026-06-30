from app.chunkers.factory import ChunkerFactory
from app.schemas.request_schema import ChunkRequest
from app.schemas.response_schema import ChunkResponse


class ChunkingService:

    def chunk(self, request: ChunkRequest) -> ChunkResponse:

        chunker = ChunkerFactory.get(request.strategy)

        chunks = chunker.chunk(
            content=request.content,
            chunk_size=request.chunk_size,
            chunk_overlap=request.chunk_overlap,
            metadata=request.metadata,
        )

        return ChunkResponse(
            strategy=request.strategy.value,
            total_chunks=len(chunks),
            chunks=chunks,
        )