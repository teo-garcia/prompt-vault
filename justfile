# Justfile for Prompt Vault development commands

# Default recipe
default:
    just --list

# Development commands
dev:
    docker-compose up --build

dev-logs:
    docker-compose logs -f

stop:
    docker-compose down

clean:
    docker-compose down -v
    docker system prune -f

# Server commands
server-dev:
    cd server && uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

server-install:
    cd server && uv sync

server-lint:
    cd server && uv run ruff check . --fix

server-format:
    cd server && uv run ruff format .

server-test:
    cd server && uv run pytest

# Client commands
client-dev:
    cd client && pnpm dev

client-install:
    cd client && pnpm install

client-build:
    cd client && pnpm build

client-lint:
    cd client && pnpm lint

client-test:
    cd client && pnpm test

# Database commands
db-migrate:
    cd server && uv run alembic upgrade head

db-reset:
    cd server && uv run alembic downgrade base
    cd server && uv run alembic upgrade head

# Setup commands
install:
    just server-install
    just client-install

lint:
    just server-lint
    just client-lint

format:
    just server-format

test:
    just server-test
    just client-test