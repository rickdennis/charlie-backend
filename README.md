# charlie-backend

Backend API for team charlie

## Quick Start

```bash
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

Open http://localhost:8000/docs for the interactive API docs.

## Development

```bash
pytest tests/ -v       # run tests
ruff check .           # lint
ruff format .          # format
```

## Configuration

Environment variables (prefix `APP_`):

| Variable | Default | Description |
|----------|---------|-------------|
| `APP_DEBUG` | `false` | Enable debug mode |
| `APP_CORS_ORIGINS` | `["http://localhost:5173","http://localhost:3000"]` | Allowed CORS origins |

## Docker

```bash
docker compose up
```
