# Sebtask: project management web app
Learning/portfolio project: a project manager with auth, a per-project Kanban board, list view,
calendar view and task detail. Read docs/SPEC.md before backend or feature work. UI rules: read docs/UI_GUIDELINES.md before any frontend/UI work.

## Stack
- Backend: Python 3.12, FastAPI, SQLAlchemy 2.0 (async, asyncpg), Alembic, Pydantic v2,
  argon2 password hashing, httpOnly cookie sessions. Managed with uv.
- DB: Postgres 18 via docker compose (Adminer on :8080 for local inspection).
- Frontend: Vite + React + TypeScript, React Router, TanStack Query, CSS Modules + CSS variables
  (tokens in frontend/src/styles/tokens.css), lucide-react icons, dnd-kit for the board.
- Dev tooling: ruff (lint + format), ESLint + Prettier; uv dev group: ruff, jupyter, pgcli.

## Layout
```
backend/   app/{api,core,db,models,schemas,services}, alembic/, tests/
frontend/  src/{api,components,features,routes,styles}
docs/      SPEC.md, UI_GUIDELINES.md, reference/Tracky_Design.md (source style reference)
```

## Commands
```
docker compose up -d                              # Postgres + Adminer
cd backend && uv sync                             # install deps
uv run alembic upgrade head                       # migrate
uv run alembic revision --autogenerate -m "..."   # new migration
uv run fastapi dev app/main.py                    # API on :8000 (docs at /docs)
uv run ruff check --fix . && uv run ruff format .
cd frontend && npm install && npm run dev         # UI on :5173 (proxies /api to :8000)
npm run lint && npm run format
```

## Conventions
- API under /api/v1; Pydantic schemas are separate from ORM models; business logic in services/.
- Every schema change ships with an Alembic migration; never edit applied migrations.
- Every project/task mutation writes an activity event (see SPEC "Update log").
- Authorization is enforced server-side per role (SPEC "Permissions"), never only in the UI.
- Secrets only in .env (gitignored); keep .env.example updated.
- Frontend: use tokens via CSS variables only, no hard-coded hex/px values in components.

## UI hard rules
- No emojis in the product (UI, copy) or code comments. Commit messages may use emojis (gitmoji style).
- No glowing/pulsing dots for status. Status is shown as a text badge per UI_GUIDELINES.
- Icons only from lucide-react.
- Respect prefers-reduced-motion.

## Definition of done
- Lint and format pass on every touched side (ruff / eslint + prettier).
- New endpoints are reachable in /docs; UI changes are checked in the browser.
