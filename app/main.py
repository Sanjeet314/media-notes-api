import os
import logging
from datetime import datetime, timezone

from fastapi import FastAPI

from app.debug import router as debug_router
from app.notes import router as notes_router

logging.basicConfig(level=logging.INFO)


app = FastAPI(
    title="Media Notes API",
    version="0.1.0",
    description="Learning project for App Engine, GitHub Actions, storage, database, and observability.",
)

app.include_router(notes_router)
app.include_router(debug_router)


@app.get("/health")
def health() -> dict[str, str]:
    return {
        "status": "ok",
        "service": "media-notes-api",
        "time": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/version")
def version() -> dict[str, str | None]:
    return {
        "app_version": app.version,
        "gae_service": os.getenv("GAE_SERVICE"),
        "gae_version": os.getenv("GAE_VERSION"),
        "gae_runtime": os.getenv("GAE_RUNTIME"),
        "project_id": os.getenv("GOOGLE_CLOUD_PROJECT"),
    }
