# Enterprise 360

![tests](https://github.com/jitendraiitk2023-dotcom/enterprise-360/actions/workflows/tests.yml/badge.svg)

Backend foundation for a **multi-agent workflow intelligence platform**: a FastAPI service that keeps the organisation's employees, projects, issues, meetings and messages in one place, with cross-entity search and dashboard analytics. This is the data and API layer that AI agents will read from.

**Stack:** Python · FastAPI · SQLAlchemy 2.0 · Pydantic v2 · SQLite / MySQL · pytest · GitHub Actions

---

## Features

- **REST API for five entities**: employees, projects, issues, meetings (with action items) and messages
- **Generic repository layer** (`SQLAlchemyRepository`): CRUD, pagination, exact-match filters, multi-field search and allow-listed sorting, shared by every entity
- **Issue listing** with filters (project, status, priority, assignee), search, sorting and pagination metadata (`total`, `count`, `has_more`)
- **Cross-entity search** across all five tables (`GET /search/?q=`)
- **Dashboard analytics**: employees by department, projects by status, issues by status/priority, overdue issues, meeting action-item completion
- **Validation** with Pydantic schemas, plus referential checks when creating issues (the project and the assignee must exist)
- **Consistent error responses** through global exception handlers
- **Configurable database**: SQLite by default, MySQL when `DB_HOST` is set
- **Agent response schemas** (`AgentResponse`, `Finding`, `Evidence`) ready for the agent layer

## Architecture

```
HTTP request
   │
   ▼
routes/      FastAPI routers: parameters, status codes, 404/409 handling
   │
   ▼
service/     business logic: filters, search fields, pagination metadata
   │
   ▼
*_repository.py → repository.py   generic SQLAlchemy CRUD / list / count
   │
   ▼
db_models.py  SQLAlchemy 2.0 typed models  →  SQLite or MySQL
```

## API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| GET, POST | `/employees/` | List (paginated) / create employees |
| GET, PUT, DELETE | `/employees/{employee_id}` | Read / update / delete an employee |
| GET, POST | `/projects/` | List with filter, search, sort / create |
| GET, PUT, DELETE | `/projects/{project_id}` | Read / update / delete a project |
| GET, POST | `/issues/` | List with filter, search, sort, pagination / create |
| GET | `/issues/project/{project_id}` | Issues for one project |
| GET, PUT, DELETE | `/issues/{issue_id}` | Read / update / delete an issue |
| GET, POST | `/meetings/` | List / create meetings with action items |
| GET, PUT, DELETE | `/meetings/{meeting_id}` | Read / update / delete a meeting |
| GET, POST | `/messages/` | List / create messages |
| GET, PUT, DELETE | `/messages/{message_id}` | Read / update / delete a message |
| GET | `/dashboard/summary` | Organisation-wide statistics |
| GET | `/search/?q=` | Search across all entities |

Interactive docs: `http://127.0.0.1:8000/docs` once the server is running.

## Run locally

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
cp .env.example .env                                 # SQLite by default

python -m scripts.seed_database                      # optional: load sample data
uvicorn app.app:app --reload
```

Example:

```bash
curl "http://127.0.0.1:8000/issues/?priority=High&sort_by=due_date&sort_order=asc&limit=5"
curl "http://127.0.0.1:8000/search/?q=dashboard"
```

To use MySQL, set `DB_HOST`, `DB_USER`, `DB_PASSWORD` and `DB_NAME` in `.env`, then check the connection with `python -m scripts.check_mysql_connection`.

## Tests

```bash
pytest
```

- `tests/unit`: schema validation and business validators (mocked sessions)
- `tests/integration`: repository filtering, search, sorting and pagination on in-memory SQLite
- `tests/api`: end-to-end API tests through FastAPI's `TestClient` with an isolated database

Tests run automatically on every push through GitHub Actions.

## Project structure

```
app/
  app.py               FastAPI app, lifespan, routers, exception handlers
  config.py            settings from .env (SQLite or MySQL URL)
  database.py          engine, session factory, get_db dependency
  db_models.py         SQLAlchemy models
  repository.py        generic repository (CRUD, list, count)
  *_repository.py      per-entity repositories
  routes/              API routers
  service/             business logic, search and dashboard services
  schemas/             request/response schemas
  validators/          business validators
  response_models.py   agent response schemas (for the agent layer)
scripts/               init, seed and database check utilities
tests/                 unit, integration and API tests
```

## Roadmap

- [ ] Agent layer: LangGraph agents that analyse projects, issues and meetings and return `AgentResponse` findings with evidence
- [ ] Natural-language queries over enterprise data
- [ ] Authentication and role-based access control
- [ ] Alembic migrations
- [ ] Docker and docker-compose (API + MySQL)
