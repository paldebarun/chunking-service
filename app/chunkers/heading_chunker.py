from app.chunkers.base_chunker import BaseChunker


class HeadingChunker(BaseChunker):

    def chunk(
        self,
        content: str,
        chunk_size: int,
        chunk_overlap: int,
        metadata: dict | None = None,
    ):
        raise NotImplementedError(
            "HeadingChunker is under development."
        )