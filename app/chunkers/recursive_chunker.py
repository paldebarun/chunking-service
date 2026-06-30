from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.chunkers.base_chunker import BaseChunker
from app.schemas.response_schema import DocumentChunk


class RecursiveChunker(BaseChunker):

    def chunk(
        self,
        content: str,
        chunk_size: int,
        chunk_overlap: int,
        metadata: dict | None = None,
    ) -> list[DocumentChunk]:

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )

        chunks = splitter.split_text(content)

        return [
            DocumentChunk(
                id=index + 1,
                content=chunk,
                metadata=metadata or {},
            )
            for index, chunk in enumerate(chunks)
        ]