from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/health", summary="Process health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/ready", summary="Readiness")
def readiness() -> dict[str, str]:
    # Add real dependency checks when databases, caches or queues are introduced.
    return {"status": "ready"}
