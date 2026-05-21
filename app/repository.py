from datetime import datetime, timezone
from typing import Protocol

from app.models import Note, NoteCreate


class NotesRepository(Protocol):
    def create(self, note: NoteCreate) -> Note:
        ...

    def list(self, limit: int = 20) -> list[Note]:
        ...


class DatastoreNotesRepository:
    kind = "Note"

    def __init__(self) -> None:
        from google.cloud import datastore

        self.client = datastore.Client()

    def create(self, note: NoteCreate) -> Note:
        key = self.client.key(self.kind)
        entity = self.client.entity(key=key)
        entity.update(
            {
                "title": note.title,
                "body": note.body,
                "created_at": datetime.now(timezone.utc),
            }
        )
        self.client.put(entity)

        return _entity_to_note(entity)

    def list(self, limit: int = 20) -> list[Note]:
        query = self.client.query(kind=self.kind)
        query.order = ["-created_at"]
        entities = query.fetch(limit=limit)

        return [_entity_to_note(entity) for entity in entities]


def _entity_to_note(entity) -> Note:
    return Note(
        id=entity.key.id,
        title=entity["title"],
        body=entity["body"],
        created_at=entity["created_at"],
    )


def get_notes_repository() -> NotesRepository:
    return DatastoreNotesRepository()
