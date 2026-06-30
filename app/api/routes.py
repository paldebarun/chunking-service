from fastapi import APIRouter, HTTPException

from app.exceptions import ChunkingException
from app.schemas.request_schema import ChunkRequest
from app.services.chunking_service import ChunkingService

router = APIRouter()

chunking_service = ChunkingService()


@router.get("/")
def health():
    return {
        "status": "healthy",
        "service": "Chunking Service",
    }


@router.post("/chunk")
def chunk(request: ChunkRequest):

    try:

        return chunking_service.chunk(request)

    except ChunkingException as e:

        raise HTTPException(
            status_code=400,
            detail=str(e),
        )

    except NotImplementedError as e:

        raise HTTPException(
            status_code=501,
            detail=str(e),
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e),
        )