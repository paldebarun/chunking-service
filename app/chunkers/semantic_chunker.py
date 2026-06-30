from app.chunkers.base_chunker import BaseChunker


class SemanticChunker(BaseChunker):

    def chunk(
        self,
        content: str,
        chunk_size: int,
        chunk_overlap: int,
        metadata: dict | None = None,
    ):
        raise NotImplementedError(
            "SemanticChunker is under development."
        )