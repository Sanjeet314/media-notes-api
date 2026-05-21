from typing import Annotated
import logging

from fastapi import APIRouter, Depends, Query

from app.models import Note, NoteCreate
from app.repository import NotesRepository, get_notes_repository


router = APIRouter(prefix="/notes", tags=["notes"])
logger = logging.getLogger(__name__)


@router.post("", response_model=Note, status_code=201)
def create_note(
    note: NoteCreate,
    repository: Annotated[NotesRepository, Depends(get_notes_repository)],
) -> Note:
    created = repository.create(note)
    logger.info(
        "note_created",
        extra={"note_id": created.id, "note_title": created.title},
    )
    return created


@router.get("", response_model=list[Note])
def list_notes(
    repository: Annotated[NotesRepository, Depends(get_notes_repository)],
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
) -> list[Note]:
    notes = repository.list(limit=limit)
    logger.info("notes_listed", extra={"note_count": len(notes), "limit": limit})
    return notes
