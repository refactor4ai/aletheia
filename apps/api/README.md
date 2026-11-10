# API application

Planned stack: Python 3.12+, FastAPI, Pydantic, SQLAlchemy/Alembic.

Suggested initial modules:
- `api/`: HTTP routes and dependency wiring
- `domain/`: canon, text, entity, claim, evidence, source models
- `services/`: search, graph, chronology, geography, research assistant
- `ingestion/`: adapters, parsers, normalization, validation

Codex should implement this in small vertical slices with tests. Do not generate fake corpus content.
