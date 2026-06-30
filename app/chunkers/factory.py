from app.chunkers.heading_chunker import HeadingChunker
from app.chunkers.markdown_chunker import MarkdownChunker
from app.chunkers.recursive_chunker import RecursiveChunker
from app.chunkers.semantic_chunker import SemanticChunker
from app.chunkers.sliding_window_chunker import SlidingWindowChunker
from app.chunkers.token_chunker import TokenChunker

from app.exceptions import InvalidChunkingStrategyException
from app.schemas.request_schema import ChunkingStrategy


CHUNKERS = {
    ChunkingStrategy.recursive: RecursiveChunker,
    ChunkingStrategy.token: TokenChunker,
    ChunkingStrategy.markdown: MarkdownChunker,
    ChunkingStrategy.sliding_window: SlidingWindowChunker,
    ChunkingStrategy.heading: HeadingChunker,
    ChunkingStrategy.semantic: SemanticChunker,
}


class ChunkerFactory:

    @staticmethod
    def get(strategy: ChunkingStrategy):

        chunker_class = CHUNKERS.get(strategy)

        if chunker_class is None:
            raise InvalidChunkingStrategyException(
                f"Unsupported chunking strategy: {strategy}"
            )

        return chunker_class()