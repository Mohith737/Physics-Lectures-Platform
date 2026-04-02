# Quickstart Guide

## Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) (Python package manager)
- Node.js 20+
- Docker (for PostgreSQL)

## Setup

### 1. Start PostgreSQL

```bash
docker-compose up -d db
```

### 2. Backend

```bash
cd server
cp .env.example .env          # configure environment variables
uv sync --all-extras           # install all dependencies (including dev tools)
uv run alembic upgrade head    # apply database migrations
uv run uvicorn app.main:app --reload --port 8010
```

The API will be available at http://localhost:8010. The database is seeded automatically on first startup with demo data (20 users, all with password `pass1234`).

### 3. Frontend

```bash
cd client
npm install
npm run dev
```

The frontend will be available at http://localhost:5173.

## Running Quality Gates

### Backend

```bash
cd server
uv run ruff format --check .       # formatting check
uv run ruff check .                # linting
uv run mypy .                      # type checking
uv run python -m importlinter      # module boundary validation
uv run pytest tests/unit -q        # unit tests
uv run pytest tests/integration -q # integration tests
```

### Frontend

```bash
cd client
npm run lint    # ESLint
npm run build   # TypeScript check + production build
```

## Pre-commit Hooks (optional)

Install [prek](https://github.com/nicholasgasior/prek) to run quality gates before each commit:

```bash
uv tool install prek
prek install -f
```

## Default Test Credentials

All 20 seeded users share the password `pass1234`. Usernames: `user1` through `user20`.
