import logging
import time

from fastapi import APIRouter, HTTPException


router = APIRouter(prefix="/debug", tags=["debug"])
logger = logging.getLogger(__name__)


@router.get("/slow")
def slow_request() -> dict[str, str]:
    time.sleep(1.5)
    logger.warning("debug_slow_request")
    return {"status": "slow path completed"}


@router.get("/error")
def error_request() -> None:
    logger.error("debug_error_requested")
    raise HTTPException(status_code=500, detail="Intentional debug error")
