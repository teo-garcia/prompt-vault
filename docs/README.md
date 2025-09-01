# Prompt Vault – Design Doc

## Purpose
A clean place to save, version, discover, and reuse high-quality AI prompts.

## MVP Scope
- Auth: Email/password (JWT).
- Prompts: CRUD, variables like {{name}}, tags, visibility.
- Versioning: Each save creates a version.
- Browse/Search: tag filters, query on title/body.
- Favorites & Ratings.
- Collections (optional in MVP).

## Architecture
- Client: React SPA (react-template-rr + shadcn/ui)
- Server: FastAPI + SQLModel/SQLAlchemy + Alembic + JWT
- DB: Postgres
- Infra: Docker Compose (client, api, db, optional pgadmin)

## Data Model (initial)
- users(id, email, password_hash, created_at)
- prompts(id, owner_id, title, body, is_public, created_at, updated_at)
- prompt_versions(id, prompt_id, body, notes, created_at)
- tags(id, name)
- prompt_tags(prompt_id, tag_id)
- favorites(user_id, prompt_id)
- ratings(user_id, prompt_id, score)

## API Sketch
- POST /auth/signup, POST /auth/login, GET /me
- POST /prompts, GET /prompts/:id, PATCH /prompts/:id, DELETE /prompts/:id
- GET /prompts?query=&tags=&owner=&public=
- POST /prompts/:id/fork, POST /prompts/:id/favorite, DELETE /prompts/:id/favorite
- POST /prompts/:id/rate
- GET /prompts/:id/versions, POST /prompts/:id/versions

## Milestones
1) Scaffolding + Compose
2) Auth + Prompt CRUD
3) Search/Filter + Favorites
4) Versions
5) Collections (optional)
