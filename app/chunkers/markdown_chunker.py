from langchain_text_splitters import MarkdownHeaderTextSplitter

from app.chunkers.base_chunker import BaseChunker
from app.schemas.response_schema import DocumentChunk


class MarkdownChunker(BaseChunker):

    def chunk(
        self,
        content: str,
        chunk_size: int,
        chunk_overlap: int,
        metadata: dict | None = None,
    ) -> list[DocumentChunk]:

        splitter = MarkdownHeaderTextSplitter(
            headers_to_split_on=[
                ("#", "H1"),
                ("##", "H2"),
                ("###", "H3"),
            ]
        )

        documents = splitter.split_text(content)

        return [
            DocumentChunk(
                id=index + 1,
                content=document.page_content,
                metadata=document.metadata,
            )
            for index, document in enumerate(documents)
        ]