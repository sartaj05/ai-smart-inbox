# AI Smart Inbox

Your messages. Your priority. Your control.

AI Smart Inbox is a personal communication workspace for collecting permitted message
notification previews, prioritizing important conversations, and preparing AI-assisted
reply drafts. The product brief is preserved in [project_idea2.txt](project_idea2.txt).

## Current status

This repository now contains the Phase 1 foundation:

- Separate `frontend/` web application
- Separate `backend/` FastAPI service
- Separate `app/` Android companion foundation
- Docker Compose services for PostgreSQL and Redis
- SQLAlchemy message model with an Alembic migration
- Backend tests and GitHub Actions checks
- Environment template and repository hygiene

Messaging integrations, authentication, persistence, and AI features are intentionally not
implemented yet. They will be added as separate, reviewable features.

## Prerequisites

- Python 3.11 or 3.12
- Node.js 22 LTS and npm
- Docker Desktop with Docker Compose
- Android Studio and an Android SDK when mobile work begins

## Local setup

From the repository root:

```powershell
Copy-Item .env.example .env

docker compose up -d postgres redis

python -m venv backend/.venv
backend/.venv/Scripts/python -m pip install --upgrade pip
backend/.venv/Scripts/pip install -e "./backend[dev]"
backend/.venv/Scripts/alembic -c backend/alembic.ini upgrade head

backend/.venv/Scripts/python -m uvicorn app.main:app --reload --app-dir backend
```

In a second terminal:

```powershell
Set-Location frontend
npm install
npm run dev
```

Open `http://localhost:3000`. The API health check is available at
`http://localhost:8000/health` and `http://localhost:8000/api/v1/health`.

## Verification

```powershell
backend/.venv/Scripts/python -m pytest backend/tests
backend/.venv/Scripts/python -m ruff check backend

Set-Location frontend
npm run lint
npm run typecheck
npm run build
```

## Project layout

```text
frontend/      Next.js web application
backend/       FastAPI service
app/           Android companion application foundation
docs/          Product and architecture documentation
infrastructure/Local infrastructure definitions
project_idea2.txt
```

## Development rules

- Use a feature branch for each feature.
- Keep generated replies as drafts until the user explicitly approves sending.
- Treat notification previews and authorized message history as different data sources.
- Never commit secrets or assume a messaging platform capability that has not been verified.
- Use Conventional Commits.

## License

MIT
