# Media Notes API

Hands-on learning project for Google App Engine, GitHub Actions CI/CD, database access, Cloud Storage, and observability.

## Stage 1: Local FastAPI app

Install dependencies:

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Run tests:

```bash
pytest
```

Run locally:

```bash
uvicorn app.main:app --reload
```

Check:

- <http://127.0.0.1:8000/health>
- <http://127.0.0.1:8000/docs>
- <http://127.0.0.1:8000/version>

## Stage 2: Manual App Engine deploy

We will do this after Stage 1 works locally.

## Stage 3: Datastore notes API

App Engine apps created with `databaseType: CLOUD_DATASTORE_COMPATIBILITY` use Firestore in Datastore mode.

Endpoints:

- `POST /notes`
- `GET /notes`

Before deploying this stage, enable Datastore/Firestore in Datastore mode for the project and make sure the App Engine service account can access it.
