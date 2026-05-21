from datetime import datetime, timezone

from fastapi.testclient import TestClient

from app.main import app
from app.models import Note, NoteCreate
from app.repository import get_notes_repository


class FakeNotesRepository:
    def __init__(self) -> None:
        self.notes: list[Note] = []
        self.next_id = 1

    def create(self, note: NoteCreate) -> Note:
        created = Note(
            id=self.next_id,
            title=note.title,
            body=note.body,
            created_at=datetime.now(timezone.utc),
        )
        self.next_id += 1
        self.notes.insert(0, created)
        return created

    def list(self, limit: int = 20) -> list[Note]:
        return self.notes[:limit]


def test_create_and_list_notes() -> None:
    fake_repository = FakeNotesRepository()
    app.dependency_overrides[get_notes_repository] = lambda: fake_repository
    client = TestClient(app)

    create_response = client.post(
        "/notes",
        json={"title": "First deploy", "body": "App Engine is serving FastAPI."},
    )
    list_response = client.get("/notes")

    app.dependency_overrides.clear()

    assert create_response.status_code == 201
    assert create_response.json()["id"] == 1
    assert list_response.status_code == 200
    assert list_response.json()[0]["title"] == "First deploy"


def test_note_title_is_required() -> None:
    fake_repository = FakeNotesRepository()
    app.dependency_overrides[get_notes_repository] = lambda: fake_repository
    client = TestClient(app)

    response = client.post("/notes", json={"title": "", "body": "No title"})

    app.dependency_overrides.clear()

    assert response.status_code == 422
