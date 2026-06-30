class ChunkingException(Exception):
    """Base exception for chunking service."""
    pass


class InvalidChunkingStrategyException(ChunkingException):
    """Raised when an unsupported chunking strategy is requested."""
    pass


class InvalidChunkRequestException(ChunkingException):
    """Raised when the request payload is invalid."""
    pass