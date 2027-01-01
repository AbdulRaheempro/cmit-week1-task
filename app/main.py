
from datetime import datetime, timezone
from time import monotonic
from uuid import uuid4

import json
import logging

from fastapi import FastAPI, Request, HTTPException

from app.config import settings
from app.schemas import IntakeItem, IntakeResponse
from app.services.intake_service import process_batch


app = FastAPI(
    title=settings.app_name,
)

START_TIME = monotonic()


# Request ID Middleware
@app.middleware("http")
async def request_id_middleware(request: Request, call_next):
    request_id = request.headers.get("X-Request-ID", "").strip()

    if not request_id:
        request_id = str(uuid4())

    request.state.request_id = request_id

    response = await call_next(request)
    response.headers["X-Request-ID"] = request_id

    return response


# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(message)s",
)

logger = logging.getLogger("intake-api")


# Health Check
@app.get("/health")
async def health_check() -> dict[str, str | float]:
    uptime = monotonic() - START_TIME

    return {
        "status": "healthy",
        "environment": settings.app_env,
        "uptime_seconds": round(uptime, 2),
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


# Batch Intake Endpoint
@app.post("/v1/intake/batch")
async def intake_batch(
    items: list[IntakeItem],
    request: Request,
) -> IntakeResponse:

    # Get request ID from middleware
    request_id = request.state.request_id

    # Reject an empty batch
    if not items:
        raise HTTPException(
            status_code=422,
            detail="Batch cannot be empty",
        )

    # Check maximum batch size
    if len(items) > settings.max_batch_size:
        raise HTTPException(
            status_code=422,
            detail=f"Maximum batch size is {settings.max_batch_size}",
        )

    # Process all records asynchronously
    results = await process_batch(items)

    # Count successful records
    successful = sum(
        1 for result in results
        if not isinstance(result, Exception)
    )

    # Count failed records
    failed = len(results) - successful

    # Record structured JSON log
    logger.info(
        json.dumps({
            "event": "batch_processed",
            "request_id": request_id,
            "total_received": len(items),
            "successful": successful,
            "failed": failed,
        })
    )

    # Return processing summary
    return IntakeResponse(
        request_id=request_id,
        status="completed",
        total_received=len(items),
        successful=successful,
        failed=failed,
    )
