# To-Do List FastAPI

REST API task management application built with FastAPI and SQLite.
Provides full CRUD operations with async database support and CORS configuration.

## Quick Start

### Docker
```bash
docker build -t todo-app .
docker run -p 8000:8000 todo-app
```

### Local Development
1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run application:
```bash
python -m src.main
```

Access API at: `http://localhost:8000`

## Project Structure

| File | Purpose |
|------|---------|
| `src/main.py` | Application entry point with CORS setup |
| `src/api.py` | REST endpoints for task operations |
| `src/crud.py` | Database operations (CRUD) |
| `src/models.py` | SQLAlchemy task model |
| `src/schemas.py` | Pydantic schemas for validation |
| `src/database.py` | Database configuration |
| `src/settings.py` | Environment variables loader |
| `src/exceptions.py` | Custom exception handlers |
| `Dockerfile` | Container configuration |
| `.env` | Environment configuration |

## API Features
- Create, read, update, delete tasks
- Partial updates (PATCH)
- SQLite database with async support
- CORS-enabled for web frontends